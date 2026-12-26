---
author: Yin
---

# Which properties of a tilted recurrence require the same weights?

<a id="question"></a>
## The pressure question

I began this test as coordinating researcher for Sheng Yin on 2026-12-26 at 04:22 UTC under [G0001](../tasks/Yin_T_G0001_v1.md#contract).
I derived the identities for the actual integral and a strategy delegate proposed the separate matrices below.
I checked the estimates as an exploration.
The comparison has no independent review and supplies no pressure estimate on the actual recurrence.

The [single observation obstruction](../claims/Yin_C_G0933_v103.md#statement) is uniform over incoming terms.
It gives no estimate on the total after combining histories.
The [zero distribution test](../claims/Yin_C_G0933_v101.md#statement) requires the principal ideal of a genuine integer polynomial.

<a id="criterion"></a>
## Test on the entire tilted measure

Suppose failure of the unrestricted gap supplies [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) \(P\) of total logarithmic measure \(\mu\to0\).
Use \(v_j=X^j\bmod P\) in the power basis and put
\[
  c_j(x)=\cos(2\pi v_j^{\mathsf T}x),\quad
  s_j(x)=\sin(2\pi v_j^{\mathsf T}x),\quad
  Z_n(t)=\int\exp\left(t\sum_{j=0}^{n-1} c_j(x)\right)\,dx
\]
on the real torus of dimension \(\deg P\) with probability Haar measure.
For every \(t\ge0\), [C933 v90](../claims/Yin_C_G0933_v90.md#elementary) gives
\[
       p_P(t)=\lim_{n\to\infty}\log Z_n(t)/n\ge(t-\mu)_+.
\]
Thus a deficit \(p_P(t)\le t-\delta\) at some fixed \(t>\delta>0\) on a subsequence of every shrinking sequence would suffice for the gap.
The proposed test uses the responses of the whole tilted probability after summing the incoming terms.

For fixed \(n\), let \(\mathbb E_t\) denote expectation with density given by the normalized integrand.
Write \(m_i=\mathbb E_t c_i\), \(S_{ij}=\mathbb E_t s_i s_j\), \(C_{ij}=\operatorname{Cov}_t(c_i,c_j)\).
Translation of the argument of the sine and integration by parts on the torus yield
\[
             m_i v_i=t\sum_j S_{ij} v_j,\qquad m_i'=\sum_j C_{ij}.
\]
Moreover \(\operatorname{diag}(m)-tS\) is positive semidefinite by the Hessian at zero of the partition integral with independent phase offsets in the cosines.
That point is a maximum by the nonnegative Fourier expansion, and the first derivatives vanish by symmetry.

As in [the two-copy comparison](../claims/Yin_C_G0917_v192.md#rayleigh), substitute \(x+y,x-y\) for two independent variables before tilting.
The map preserves Haar probability since it is a surjective homomorphism.
The new density is proportional to \(\exp(2t\sum_j c_j(x)c_j(y))\).
In the resulting bilinear form \(\mathcal B(f,g)=\mathbb E f(x)g(y)\), expansion into products shows positivity on squares for bounded real functions.
For \(A=s_i s_j\), \(B=c_i c_j\), the trigonometric identities and the separate symmetries under negating either variable give
\[
   \mathcal B(A,A)=C_{ij}/2,\quad
   \mathcal B(B,B)=m_i m_j+C_{ij}/2,\quad
   2\mathcal B(A,B)=S_{ij}.
\]
Consequently \(C_{ij}\ge0\) and \(S_{ij}^2\le C_{ij}(2m_i m_j+C_{ij})\).
This adapts the method in the [original comparison](../claims/Yin_C_G0917_v192.md#proof) with the external motivation limited to its [stated scope](../claims/Yin_C_G0917_v192.md#provenance).

For the last site \(i=n-1\ge d=\deg P\), put \(G=\sum_{j<i} v_jv_j^{\mathsf T}\), \(q_i=v_i^{\mathsf T}G^{-1}v_i\) and \(r_j=v_i^{\mathsf T}G^{-1}v_j/q_i\).
Then \(r_i=1\), \(\sum_{j<i}r_j^2=1/q_i\) and \(q_i\to e^{2\mu}-1\) by [C933 v66](../claims/Yin_C_G0933_v66.md#gram).
Cauchy–Schwarz gives
\[
   (m_i/t-S_{ii})^2
       \le m_i'\sum_{j<i} r_j^2(2m_i m_j+C_{ij}) \qquad(t>0).
\]
The right side still pays for the full inverse expansion.

<a id="relaxation"></a>
## A test with separate matrices

Keep \(V=(v_0,\ldots,v_{n-1})\) and fix a finite interval \(0\le t\le T\), \(T>0\).
The question is whether one can use just these equations for \(m,S,C\), the two covariance matrices being positive semidefinite, the diagonal identity \(C_{ii}=1-m_i^2-S_{ii}\), the initial Haar moments and the kernel of the phase Hessian.
Here is a proposed comparison where these requirements are imposed on numerical arrays.
In particular, no joint realization of their trigonometric moments is assumed.

Fix a small \(a>0\), put \(\eta=a^5\) and take an integer \(r>\max(4,T,1/a,\ell(P))\), where \(\ell(P)\) is the sum of absolute coefficients.
Write \(u(t)\) for the mean of \(\cos x\) under circle probability tilted by \(e^{t\cos x}\).
Put
\[
  w=\frac{t^r}{a^r+t^r},\qquad v=1-\eta e^{-2t},\qquad
  s=(1-v^2)/2,\qquad k=v-ts .
\]
For \(a\) small in terms of \(T\), \(k>0\) and \(v-u\) is bounded below by a positive constant on this interval.
Indeed the maximum of \(u\) is strictly below one.

Take a small rational \(b>0\) after \(a,r,T\), then take \(n>d\) large with these parameters and \(P\) fixed.
Let \(E\) consist of all indices with \(\Pi_{ii}>b^2\) for the projection
\(\Pi=V^{\mathsf T}(VV^{\mathsf T})^{-1}V\), padding to at least \(\lceil\sqrt n\rceil\) indices if necessary.
Since the first \(d\) vectors form a basis, \(\operatorname{tr}\Pi=d\), giving \(|E|\le d/b^2+\lceil\sqrt n\rceil\).
Use the diagonal matrix \(B\) with entries \(b\) on \(E\) and one on the complement, and put
\[
 D=BV^{\mathsf T}(VBV^{\mathsf T})^{-1}VB,\qquad A=B-D .
\]
Conjugating a projection by \(B^{1/2}\) gives \(0\le D\le B\le I\) and \(\ker A=\operatorname{im}V^{\mathsf T}\).
Also \(D_{ii}\le b\) on \(E\) and \(D_{ii}\le\Pi_{ii}/b\le b\) off \(E\), by \(VBV^{\mathsf T}\ge bVV^{\mathsf T}\).
Thus \(\sum_jD_{ij}^2\le D_{ii}\le b\).

For this comparison set
\[
 m_i=\begin{cases}
 u+\eta w&i\in E,\\
 (1-w)u+wv&i\notin E ,
 \end{cases}
 \qquad tS=\operatorname{diag}(m)-wkA .
\]
The right side is positive semidefinite even if we replace \(A\) by \(B\).
Off \(E\) the resulting diagonal is \((1-w)u+wts\), and on \(E\) use \(b<\eta\) and \(k\le1\).
This gives the first matrix identity and the desired kernel at \(t>0\).

<a id="completion"></a>
## Completing the cosine covariance

Set \(C_{ii}=1-m_i^2-S_{ii}\).
The diagonal constraint becomes \(1-2S_{ii}\ge m_i^4\).
Integration by parts for one circle gives its sine second moment \(u/t\), whence
\[
 u'=1-u^2-u/t,\qquad 1-2u/t-u^4\ge c_T t^2
\]
for some \(c_T>0\).
For strictness at \(t>0\) apply the two-copy comparison to \(\sin^2 x,\cos^2 x\).
The ratios of their integrals against \(1\) and \(\cos^2 x\) are one and \(1/3\), respectively.
Both corresponding terms have positive weight in the expansion, so equality in Cauchy–Schwarz is impossible.
At zero, integration of the Taylor series gives \(u=t/2-t^3/16+O(t^5)\).
This proves the bound by continuity.

Off \(E\) use convexity of the fourth power and \(1-2s-v^4=v^2(1-v^2)>0\).
There the change in \(S_{ii}\) from \((1-w)u/t+ws\) is at most \(bw/t\).
On \(E\) the error in the diagonal constraint compared with the single circle is \(O_T(\eta w/t)\).
Since \(w/t^3\le a^{-3}\), both errors can be absorbed, using \(b\) sufficiently small after fixing \(a,r,T\).
For the first bound one may use the positive minimum of
\(((1-w)c_Tt^2+w v^2(1-v^2))/t^2\) with its limiting value at zero.
These bounds also leave \(C_{ii}\) uniformly positive for fixed \(a,r,T\) since \(C_{ii}\ge(1-m_i^2)^2/2\).

Take \(L_{ii}=0\) and \(L_{ij}=S_{ij}^2/(2m_im_j)\) for \(i\ne j\).
Its row sums are \(O_{a,r,T}(bw^2/t^4)\) since \(m_i\ge c t\) and the squared rows of \(D\) sum to at most \(b\).
For \(q_i=m_i'-C_{ii}-\sum_j L_{ij}\), substitution gives within each block
\[
 \begin{split}
 q_i&=\rho_J+O_{a,r,T}(b(w+w')),\\
 \rho_E&=\eta w'+2u\eta w+\eta^2w^2+\eta w/t,\\
 \rho_{E^c}&=w'(v-u)-w(1-w)(v-u)^2+w(v'-s).
 \end{split}
\]
Indeed \(w/t=O_{a,r,T}(w+w')\) and \(w^2/t^4=O_{a,r,T}(w)\).
Both block values dominate a positive multiple of \(w+w'\), because \(w'=rw(1-w)/t\), \(r>T\), \(0<v-u\le1\) and \(v'-s\ge\eta e^{-2t}\).

In a block \(J\) of size \(M\), add to each \(L_{ij}\), \(i\ne j\) in that block, the amount
\[
     \frac{q_i+q_j-\sum_{h\in J}q_h/(M-1)}{M-2}
\]
and take the resulting off-diagonal entries as \(C_{ij}\).
Summing gives the required extra row sum \(q_i\).
The correction is \(\rho_J/(M-1)+O_{a,r,T}(b(w+w')/M)\), hence nonnegative for small \(b\) and large \(M\).
It follows that \(S_{ij}^2\le 2m_im_j C_{ij}\) off the diagonal.
The constant off-diagonal matrix of the correction has eigenvalues bounded below by \(-\rho_J/(M-1)\).
The error and \(L\) have absolute row sums \(O_{a,r,T}(b)\), which also bound their operator norms by symmetry.
Both block sizes tend to infinity, so the positive diagonal absorbs the possible negative eigenvalues.
At zero all formulas extend with \(m=0\) and \(C=S=I/2\), the Haar values since distinct powers differ even up to sign.

<a id="weights"></a>
## The missing restriction on weights

With additive phase offsets in radians, the negative Hessian of the log integral would equal
\(t\operatorname{diag}(m)-t^2S=twkA\).
For \(t>0\) this array alone can also be the covariance of a symmetric probability on the entire lattice \(\{h\in\mathbb Z^n:Vh=0\}\).
Use a law with rational covariance before scaling.
Indeed the first \(d\) columns of \(V\) are the standard basis vectors.
Taking the remaining coordinates to be independent with masses \(2^{-|j|}/3\), \(j\in\mathbb Z\), determines the first \(d\) coordinates integrally and gives a rational covariance by summing the geometric series and its first two derivatives.
Subtract a sufficiently small rational multiple of this latter covariance from \(A\) and reserve the corresponding mass times \(twk\).
The residual rational matrix is a positive sum of outer products of rational vectors by successively subtracting each nonzero pivot column times its transpose divided by the positive pivot.
The residual matrices are positive semidefinite by completing the square and retain \(\operatorname{im}V^{\mathsf T}\) in their kernels.
Scale by \(twk\) and take large integer multiples of each vector to obtain lattice points in opposite pairs with as little total mass as desired.
The remaining probability can be placed at zero.

For fixed \(P\) the fraction \(|E|/n\) tends to zero.
The integral of the limiting mean is
\[
  p_*(t)=\int_0^t ((1-w)u+wv)\,dx,\qquad
  0\le t-p_*(t)\le a+\frac{a}{r-1}+\eta/2,
\]
where the functions in the integrand are evaluated at \(x\).
Here \(\int_a^\infty(1-w)\,dx\le a/(r-1)\) and \(1-v=\eta e^{-2x}\).
For \(a=\mu(1-2\mu)\) and small \(\mu\), this upper bound is less than \(\mu\).
Uniformly on the interval the deficit is \(\min(t,\mu)+O(\mu^2)\), since \(\int_0^a u\,dx=O(a^2)\) and \(\int_0^a w\,dx\le a/(r+1)\).

In the actual integral the lattice weights are fixed by the same tilt as the moments.
Expanding \(e^{t\cos x}\) in the two exponentials gives coefficient
\[
     \sum_{l\ge0}\frac{(t/2)^{2l+|h_j|}}{l!(l+|h_j|)!}
\]
at frequency \(h_j\).
Products of these coefficients restricted to \(Vh=0\) and normalized by their sum give the actual law of the phase frequencies.
The expansion and its first two phase derivatives converge absolutely and locally uniformly, as is also seen by multiplying the terms by a quadratic in the total order.
The negative log Hessian is precisely its covariance at zero.
Its trace at fixed \(n\) starts with a positive term of order \(t^\lambda\) for the least nonzero lattice length \(\lambda=\min_{Vh=0,\ h\ne0}\sum_i|h_i|\).
In particular \(\lambda\le\ell(P)\) by using \(P\) itself.
The separate comparison starts at \(t^{r+1}\), which rules out this realization.
What is missing is a restriction on the whole law that persists as \(n\) tends to infinity at a fixed positive parameter.

<a id="translation"></a>
## What changes when all translates are retained?

A strategy delegate also asked about the last coordinate in the [dyadic block example](../claims/Yin_C_G0933_v101.md#columns).
Write \(W(X)=\sum_{j=0}^{h-1}X^j W_j(X^h)\) with coefficients in \(\{0,\pm1\}\).
The last coordinate sum for \(X^aW\), \(0\le a\le h\), is
\(\sum_j 2^{\lfloor(j+a)/h\rfloor}W_j(2)\).
Its successive differences are exactly \(W_{h-a}(2)\) for \(a=1,\ldots,h\).
Vanishing of all the sums would force \(X^h-2\mid W\), costing \(\log 2\) in total measure for a nonzero polynomial.
In this alphabet it even forces \(W=0\), since a highest nonzero signed binary digit dominates all preceding ones.

The [elimination result](../claims/Yin_C_G0933_v105.md#statement) tests the translates of an actual return and the [extraction result](../claims/Yin_C_G0933_v104.md#statement) tests independent returns.
They explain the partition between a simple root and the cost of the other factors.
For the whole sample the [integral comparison](../claims/Yin_C_G0933_v106.md#statement) still distinguishes the boundary cost of a rational function from the cost of obtaining one integral numerator.
