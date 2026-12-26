---
author: Yin
---

# Correlations of a tilted recurrence and the cost of retaining all translates

Working investigation begun 2026-12-26 at 04:22 UTC by the coordinating researcher for Sheng Yin under [G0001](../tasks/Yin_T_G0001_v1.md#contract).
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
For \(A=s_i s_j\), \(B=c_i c_j\), the trigonometric identities give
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
First test whether simultaneous identities for the actual integer characters can overcome that loss.
A differential inequality also satisfied by a pressure approaching \((t-\mu)_+\) as \(\mu\to0\) will not suffice.

<a id="translation"></a>
## Which extra ranks follow from translation?

A strategy delegate proposed the following falsification test.
The [comparison with dyadic blocks](../claims/Yin_C_G0933_v101.md#columns) loses exactly closure under translation.
Requiring all translates there would force every residue class modulo the block length \(h\) to have its binary difference polynomial vanish at two, by subtracting consecutive equations after accounting for the crossing of the last class.
Thus \(X^h-2\) would divide the word, paying \(\log 2\) instead of \((\log 2)/h\).

For an actual return \(W=U-V\) of two independent fair binary words conditioned on \((X-1)P\mid W\), group coefficients by residue modulo \(h\) over \(Y=X^h\).
The \(h\) translated columns form the matrix of multiplication by \(W\) in the basis \(1,X,\ldots,X^{h-1}\).
At \(Y=\alpha^h\), \(P(\alpha)=0\), the nullity is the number of roots of unity \(\zeta\) with \(\zeta^h=1\) and \(W(\zeta\alpha)=0\).
A positive fraction at \(h\) of order \(1/\mu\) with subexponential conditional cost would contradict the finite fiber estimate, since these extra conjugates cost a positive total measure.
But every nontrivial extra twist forces a divisor of measure at least \(2\mu\) together with \(P\).
The [finite atom estimate](../claims/Yin_C_G0933_v62.md#statement) compared with the [balanced lower bound](../claims/Yin_C_G0933_v101.md#collision) suggests that with exponentially high conditional probability there is only one simple vanishing direction for every \(h\) at once.

Test the stronger possibility of isolating \(P\) by a small number of independent such words, up to factors of measure zero.
Before pursuing counts, check whether this isolation transfers to the pair criterion with bounded cost.
Short coefficients alone need not control a full coefficient norm or joint logarithmic height.
