---
author: Yin
---

# Quantitative contraction of the reciprocal lift under finite free addition

<a id="origin"></a>
## Can the contraction leave an integral factor?

On 28 December 2026 UTC the strategy delegate for Sheng Yin proposed the construction in working draft D36 for [S37](../strategies/Yin_S_G0037.md#mechanisms) under [Yin's participation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) in the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher requested a further test allowing a single integral factor and an arbitrary cofactor.
I retain the delegate's interlacing, strict contraction, concentration of the radial budget, endpoint and moment arguments.
I add a quantitative loss from a harmonic comparison on each half-disk and allow both lists to have positive measure in that comparison.
The estimates restrict possible integral factors, leaving their construction open.

<a id="test"></a>
## The proposed descent

For a monic polynomial \(U\) of degree \(n\), set \(U^\sharp(Z)=Z^nU(Z+Z^{-1})\).
Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with natural logarithms and the [radial identity](Yin_C_G0948_v6.md#traces)
\[
 \rho(x)=\operatorname{arcosh}\frac{|x-2|+|x+2|}{4},\qquad
 m(U^\sharp)=\sum_{U(x)=0}\rho(x).
\]
Every list counts multiplicities.
Write
\[
 Q(T)=\prod_{i=1}^{g}(T-x_i),\quad P=Q^\sharp,\quad
 \mu=m(P)>0,\quad v=\max_i\rho(x_i).
\]
Take \(0<a<1\), put \(\delta=1-a\), and choose arbitrary real \(b_j\in[-2\delta,2\delta]\).
Let
\[
 A(T;u,b)=\frac{1}{g!}\sum_{\pi\in S_g}\prod_{i=1}^g(T-u_i-b_{\pi(i)}),
 \qquad H(T)=A(T;ax,b).
\]
The product for empty lists is one.
This is the [symmetric additive convolution of MSS15, Definition 1.1](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) on the two monic polynomials with root lists \(ax,b\).
Indeed the probability that a given set of \(j\) entries of \(b\) avoids the \(i\) chosen rows of the first list is \((g-i)!(g-j)!/(g!(g-i-j)!)\) for \(i+j\le g\).
The [integrality failures in degree two](../audits/literature/MSS15/Yin_U001.md#degree-two-integer-counterexamples) and the [coefficient classes in L460](../ledger/Yin_L_G0460_v1.md#binomial-coefficient-classes) concern the normalization of the whole output.
Here the input trace is scaled and every real shift can depend on the input.
The operation mixes coefficients and keeps the original trace degree.
These features change the arithmetic question studied for [diagonal multiplication](Yin_C_G0872_v1.md#statement) and [trace differentiation](Yin_C_G0904_v28.md#statement).

For arbitrary complex \(x_i\) the estimates are
\[
   m(H^\sharp)\le\min\left\{
       \mu-\frac{\delta}{2}\tanh(\mu/2),
       2\sqrt{2a}\sinh(\mu/2)\right\}<\mu .                         \tag{1}
\]
More generally, put \(b_j=\delta y_j\) with arbitrary complex \(y_j\), write \(\nu=\sum_j\rho(y_j)\) and let \(s=\mu+\nu>0\).
Then
\[
  m(H^\sharp)\le s-\frac{\delta\mu+a\nu}{2s}\tanh(s/2).              \tag{1a}
\]
In this estimate either measure may be zero.
In what follows the factor and arithmetic assertions concern the original real shifts.
If \(K\in\mathbb Z[T]\) is monic, divides \(H\) over \(\mathbb C\), and has a root outside \([-2,2]\), then
\[
             0<m(K^\sharp)\le m(H^\sharp)<\mu.
\]
Indeed every monic cofactor contributes nonnegative measure.
The existence of such a \(K\) on a subsequence of every hypothetical shrinking sequence of [strict records](Yin_C_G0933_v35.md#records) would contradict minimality through the same degree.
These records eventually have the [reciprocal unit form](Yin_C_G0345_v1010.md#images) above with \(Q\) monic integral, by pairing the roots or expanding the symmetric Laurent polynomial \(Z^{-g}P(Z)\).

The restrictions below are proved on the larger class of monic irreducible reciprocal integer inputs \(P\) with \(\mu\to0^+\), without minimality.
Suppose each corresponding \(H\) admits an irreducible monic integral factor \(K\) with a root outside the interval and put \(h=\deg K\).
Then
\[
 \boxed{\quad h\longrightarrow\infty,\qquad
 \delta\ll v^2+\frac{\log(2h)}h\ll\mu^2.\quad}                        \tag{2}
\]
If \(g\delta/\sqrt{g\log(2g)}\to\infty\), there is the further restriction
\[
                       \frac{g-h}{g\delta}\longrightarrow\infty.      \tag{3}
\]
For \(0<g\delta=O(1)\), the whole polynomial \(H\) cannot be integral for sufficiently large \(g\), uniformly over all permitted shifts.
That last test allows a proper integral factor.

<a id="real"></a>
## Real roots and variation of a single entry

For real \(b\), the symmetric multiaffine average of \(\prod_i(w_i-b_{\pi(i)})\) is nonzero whenever every \(w_i\) has strictly positive imaginary part.
Here is a direct check of the property used below.
Begin with \(f(V)=\prod_j(V-b_j)\).
At a step with \(n\) free slots, substitute \(w_i\) in one slot and keep the others equal to \(V\).
By symmetry and affinity in each slot the new diagonal polynomial is
\[
                     f(V)+(w_i-V)f'(V)/n.
\]
It has degree at most \(n-1\).
If \(f\) has degree \(k\le n\) and its roots \(z_j\) lie in the closed lower half-plane, for \(\Im V>0\) and \(k>0\) we have
\[
 \Im\frac{n}{\sum_j(V-z_j)^{-1}}
 =\frac{n\sum_j(\Im V-\Im z_j)|V-z_j|^{-2}}
        {|\sum_j(V-z_j)^{-1}|^2}\ge\Im V
\]
by Cauchy–Schwarz.
Vanishing after substitution would require \(w_i=V-n f(V)/f'(V)\), impossible.
A nonzero constant remains unchanged.
Induction gives the assertion.

For real \(u,b\), setting \(w_i=T-u_i\) proves that \(A(T;u,b)\) has only real roots.
They lie between \(\min u+\min b\) and \(\max u+\max b\) by the signs of the products.
They are nondecreasing in every entry.
In fact increasing one \(u_i\) by \(s\) changes the polynomial \(A_0\) to \(A_0-sA_1\) for a monic polynomial \(A_1\) of degree \(g-1\).
For \(\Im T>0\) the quotient \(A_1/A_0\) has nonpositive imaginary part, since any finite \(s\) giving a zero there has \(\Im s>0\) by the same nonvanishing property.
Its poles are real and simple with positive residues, as is seen by approaching a pole at varying angles in the upper half-plane.
Thus the quotient is \(\sum_j c_j/(T-r_j)\) over the distinct poles, with \(c_j>0\) and \(\sum_j c_j=1\).
For \(s>0\) the equation \(A_1/A_0=1/s\) moves one copy of each pole to the interval before the next pole, with the last one moving to the right of the last pole.
All common factors stay fixed.
This proves monotonicity of the ordered roots and interlacing for a one-entry change.
The two lists are interchangeable by inverting the permutation.
Translation of the lists now bounds the change of each ordered root by \(\|\Delta u\|_\infty+\|\Delta b\|_\infty\).

<a id="strict"></a>
## Strict contraction

For each \(i\) write \(x_i=z_i+z_i^{-1}\) with \(0<|z_i|\le1\).
Apply the [maximum principle of C904 v28](Yin_C_G0904_v28.md#contraction) to the polynomial
\[
 G(z;Z)=Z^g\mathbb E_\pi\prod_i
       \big[z_i(Z+Z^{-1}-b_{\pi(i)})-a(1+z_i^2)\big].
\]
Its coefficients are polynomial even when some \(z_i=0\).
The cited argument gives continuity of multiplicative measure through changes of degree and subharmonicity of \(m(G)\) in each parameter, allowing value \(-\infty\) for the zero polynomial.
On the distinguished boundary all \(x_i\) lie in the interval, so all roots of \(H\) lie there by the real-root assertion.
Thus \(m(G)=0\) on that boundary, and \(m(G)\le0\) on the closed polydisk.

At \(z_i=0\) we get \(-aZ\) times the analogous expression on the remaining rows with kernel polynomial \(f'/g\), where \(f(V)=\prod_j(V-b_j)\).
Indeed the removed column is uniform and the average of its deleted products is \(f'/g\).
The symmetric multiaffine expression in the remaining arguments is determined by this diagonal polynomial, since the elementary symmetric polynomials specialize to distinct powers with nonzero binomial coefficients.
By Rolle's theorem the new kernel roots remain in the allowed interval.
The bound just proved in size \(g-1\) now gives \(m(G)\le\log a<0\) at this specialization, including the empty product.
There is some \(|z_i|<1\) because \(\mu>0\).
The strong maximum principle in this coordinate gives \(m(G)<0\) at the prescribed tuple.
Since \(G=(\prod_i z_i)H^\sharp\), this proves strict contraction.

<a id="scale"></a>
## Concentrating the total measure on one trace

For \(t_i\ge0\), maximize \(m(H^\sharp)\) over \(x_i=2\cosh(t_i+\mathrm i\theta_i)\) with independent real \(\theta_i\), and denote the maximum by \(L(t)\).
Keep \(b\) real in this first comparison.
The function \(L\) is convex.
Indeed between vectors \(t,s\), replace \(t_i\) by \(t_i+w(s_i-t_i)\) with \(0\le\Re w\le1\).
For fixed phases the logarithmic measure is bounded and subharmonic in this strip by the same argument as for \(G\).
Its boundary values are bounded by \(L(t),L(s)\), since the imaginary shifts change only the phases.
Subtract the affine interpolation in \(\Re w\) and then \(\epsilon(1-\Re(w^2))\).
The maximum principle on sufficiently tall rectangles and \(\epsilon\downarrow0\) give the convexity assertion after taking the maximum over phases.
When \(\sum_i t_i=\mu\), the vector is a convex combination of the \(\mu e_i\).
It therefore suffices to bound \(L(\mu e_i)\).

Fix all other \(x_j\in[-2,2]\), and let \(x=x_i\) vary.
For real \(x>2\), compare with \(x=2\).
By one-entry interlacing at most one root can exceed two.
The extremal bounds put every root between \(-2\) and \(2+a(x-2)\).
The reflected argument applies for \(x<-2\).
Since \(2\cosh t\ge 2+t^2\), for all real \(x\) we obtain
\[
 m(H^\sharp)\le\sqrt a\big(\Re\sqrt{x-2}+\Re\sqrt{-x-2}\big)
\]
using square roots with nonnegative real parts.
The inequality holds for complex \(x\) as well.
The right side is harmonic in each open half-plane and continuous to its boundary.
On large semicircles it grows at least as a positive constant times \(\sqrt{a|x|}\), since one of \(\Re x,-\Re x\) is nonnegative and \((\Re\sqrt w)^2=(|w|+\Re w)/2\).
The left side is subharmonic and \(O(1+\log|x|)\) for these fixed data by the affine dependence of the coefficients.
Apply the maximum principle on large half-disks.
For \(x=2\cosh(\mu+\mathrm i\theta)\) the two real parts are \(2\sinh(\mu/2)|\cos(\theta/2)|\) and \(2\sinh(\mu/2)|\sin(\theta/2)|\).
This gives the second bound in (1).

<a id="loss"></a>
## A uniform loss for two lists

In the same one-entry comparison put \(x=w+w^{-1}\) and write \(D(w)=m(wH^\sharp)\).
This is subharmonic on the disk, with the value at zero given by polynomial continuation.
The other traces are real in \([-2,2]\), so \(D(0)\le\log a\) by the deleted-column calculation.
On the unit circle \(D=0\).
For \(w\) real and \(0<|w|=e^{-r}<1\), the real extremal bound and interlacing just proved give
\[
 \begin{split}
 D(w)&\le 2\operatorname{arsinh}(\sqrt a\sinh(r/2))-r\\
     &\le -\delta\tanh(r/2)
      \le -\tfrac12\delta\tanh r .
 \end{split}
\]
Indeed the derivative of \(2\operatorname{arsinh}(\sqrt u\sinh(r/2))\) for \(0<u\le1\) is at least its value \(\tanh(r/2)\) at \(u=1\).

On the closed upper half-disk consider the harmonic function
\[
 C(w)=\Re\frac{1+\mathrm iw}{1-\mathrm iw}
     =\frac{1-|w|^2}{|1-\mathrm iw|^2}.
\]
It vanishes on the semicircle and equals \(\tanh r\) on the real diameter at \(|w|=e^{-r}\).
At zero, \(D(0)\le\log a\le-\delta\).
The maximum principle gives \(D(w)\le-\delta C(w)/2\).
Use \(C(\bar w)\) for the lower half-disk.
Both comparisons give \(D(w)\le-\delta(1-|w|)/(2(1+|w|))\).
Taking \(|w|=e^{-\mu}\) proves the first bound of (1) by concentration.

Finally maximize over independent phases in both lists, with the \(2g\) individual costs \(\rho(x_i),\rho(y_j)\) prescribed.
The same strip argument gives joint convexity of this maximum in the costs.
A vector of total cost \(s\) is a convex combination of the \(2g\) vectors having cost \(s\) in a single position.
If that position is in the first list, (1) gives a loss of at least \(\delta\tanh(s/2)/2\).
If it is in the second, interchange the lists to get a loss of at least \(a\tanh(s/2)/2\).
The respective total weights are \(\mu/s\) and \(\nu/s\), proving (1a).

<a id="angles"></a>
## Arithmetic tests of a single integral factor

We first record two estimates for \(U^\sharp\) squarefree monic integral of degree \(D=2n\) with no torsion root and \(m(U^\sharp)\le1\).
Write its roots as \(e^{t_j+\mathrm i\theta_j}\), so \(\sum_j|t_j|=2m(U^\sharp)\le2\).
Use the [reflected discriminant inequality of C147 v45, (2)](Yin_C_G0147_v45.md#energy) at \(r=e^{-2/D}\) and \(|\operatorname{disc} U^\sharp|\ge1\).
With \(S_k=\sum_j e^{-k|t_j|+\mathrm ik\theta_j}\) it gives
\[
             \sum_{1\le k\le D}\frac{|S_k|^2}{k}\ll D\log(2D).
\]
Using conjugate phases in this sum has no effect on the estimate.
Replacing the reflected roots by their phases changes \(S_k\) by at most \(2k\), and replacing them by the actual roots changes it by \(O_k(1)\) for fixed \(k\).
Define \(T_0=2,\ T_1(T)=T,\ T_{k+1}=T T_k-T_{k-1}\), so \(T_k(Z+Z^{-1})=Z^k+Z^{-k}\).
For every fixed \(k\ge1\),
\[
             \left|\sum_{U(y)=0}T_k(y)\right|\ll_k\sqrt{n\log(2n)}.      \tag{4}
\]
It follows by polynomial expansion that fixed moments of the trace roots converge to those of \(2\cos\theta\) for uniform angle.
The same is true of the real parts, since the total absolute difference of the traces from the values at their phases is bounded by \(O(\sum_j|t_j|)\).
The real parts lie in a fixed compact interval, so polynomial approximation also gives weak convergence there.

For each of the angles zero and \(\pi\), there is a phase at distance \(O(\sqrt{\log(2D)/D})\).
To see this, suppose an open arc of radius \(0<u\le1\) around the angle contains no phase.
The periodic triangular function \((1-|\theta|/u)_+\) on \([-\pi,\pi]\), translated to the angle, has mean \(u/(2\pi)\) and Fourier coefficients \(c_k\) with \(|c_k|\ll\min(u,1/(u k^2))\) for \(k\ne0\), by direct integration.
Thus \(\sum_{k\ge1} k|c_k|^2\ll1\) by splitting at \(1/u\).
Summing the function over the phases gives zero.
The terms through \(D\) with \(S_k\) cost \(O(\sqrt{D\log(2D)})\) by Cauchy–Schwarz.
The change back to phases costs \(O(\log(2D)/u)\), and the remaining Fourier tail costs \(O(1/u)\).
Consequently
\[
                  Du\ll \sqrt{D\log(2D)}+\frac{\log(2D)}{u}.
\]
This proves the assertion, taking \(u\) up to the nearest phase distance or one.
Since \(\Re(Z+Z^{-1})=2\cosh(t)\cos\theta\), for each \(\sigma\in\{1,-1\}\) and all large \(n\),
\[
                     \max_{U(y)=0}\sigma\Re y
                           \ge 2-O(\log(2n)/n).                        \tag{5}
\]

<a id="edge"></a>
## An endpoint missed by the convolution

First, for complex \(u\) and real \(b\),
\[
          \max_{A(y;u,b)=0}\Re y
                         \le \max\{y:A(y;\Re u,b)=0\}.                 \tag{6}
\]
Here is a direct proof using the monotonicity above.
Write \(u=U+\mathrm iV\) with \(U,V\) real and let \(t\) exceed the right side.
For a real \(\eta\) consider the polynomial in \(w\)
\[
                 A(tw+\eta;wU+V,wb).
\]
Its degree is \(g\) with leading coefficient \(A(t;U,b)\ne0\).
For real \(w\), each of the \(g\) ordered roots of \(A(T;wU+V,wb)\) varies Lipschitz continuously in \(w\).
It differs by at most \(\|V\|_\infty\) from the corresponding ordered root for \(V=0\).
For zero perturbation the roots form the list \(w\) times the roots of \(A(T;U,b)\), with order reversed for \(w<0\).
Thus the line \(tw+\eta\) lies below every root for large negative \(w\) and above every root for large positive \(w\).
Every ordered root crosses the line at least once.
If \(k\) meet it at one point \(w_0\), the product defining the monic polynomial by its ordered roots is \(O(|w-w_0|^k)\) there by the Lipschitz bound.
This counts at least \(k\) zeros with multiplicity.
Hence all \(g\) zeros in \(w\) are real.
At \(w=-\mathrm i\) the polynomial equals \((-\mathrm i)^g A(t+\mathrm i\eta;u,b)\), proving (6).

Next take two lists consisting of zeros and ones, with \(l\le g/4\) and \(r\le g/2\) ones respectively.
For these lists the largest root of \(A\) is at most \(2-c_0\) for an absolute \(c_0>0\).
Indeed if \(k\) pairs have both entries one, the corresponding product is \(T^{g-l-r+k}(T-1)^{l+r-2k}(T-2)^k\).
Counting the intersections gives
\[
 A(T)=\frac{T^{g-l-r}(T-1)^{l+r}}{\binom gl}\,
 A_l(s),\qquad s=\frac{T(T-2)}{(T-1)^2},\qquad
 A_j(s)=[W^j](1+sW)^r(1+W)^{g-r}.
\]
For \(|s|\le1/32\) none of \(A_0,\ldots,A_l\) vanishes.
Differentiating the generating polynomial gives
\[
 (j+1)A_{j+1}=[g-r-j+(r-j)s]A_j+(g-j+1)sA_{j-1}.
\]
Starting from \(A_0=1,\ A_{-1}=0\), this yields \(|A_{j+1}|\ge g|A_j|/(8(j+1))\) for \(0\le j<l\).
In fact \(g-r-j\ge g/4\), \(|r-j|\le g\), and for \(j\ge1\) the preceding bound gives \(|A_{j-1}|\le 2|A_j|\).
For \(2-1/128\le T\le 2\) we have \(|s|\le(2/128)/(1-1/128)^2<1/32\).
This proves the asserted gap with \(c_0=1/128\), since all roots are real and at most two.

Return to the input \(P\) of small positive measure.
For either sign \(\sigma\), at most \(g/4\) entries of \(\sigma\Re x\) are greater than \(7/4\) for all sufficiently large \(g\), by the weak convergence after (4).
Indeed the limiting proportion is \(\arccos(7/8)/\pi<1/4\).
Choose the sign so that at most \(g/2\) entries of \(\sigma b\) are strictly positive.
Put \(m_0=\min(a/4,2\delta)\).
Increase the first list \(a\sigma\Re x\) entrywise to \(2a\cosh v\) at the exceptional entries and to \(2a\cosh v-m_0\) elsewhere.
Increase the second list \(\sigma b\) to \(2\delta\) at the positive entries and to \(2\delta-m_0\) elsewhere.
Both increases follow from the cutoffs and \(|\Re x_i|\le2\cosh v\).
The resulting lists are translates of \(m_0\) times the two binary lists just considered.
By (6), monotonicity and scaling,
\[
                 \max_{H(y)=0}\sigma\Re y
                   \le 2+2a(\cosh v-1)-c_0m_0.                        \tag{7}
\]

<a id="factor"></a>
## Consequences for the factor and the discarded roots

For \(K\) as in (2), its lift has no torsion root.
A torsion root would make one trace a sum of reciprocal roots of unity and hence put every conjugate of that trace in \([-2,2]\).
The lift is squarefree, since \(K\) is irreducible in characteristic zero and neither endpoint is a root.
Its measure is positive and less than \(\mu\), so \(h\to\infty\) by the [bounded degree finiteness argument](Yin_C_G0933_v35.md#records).
Comparing (5) for \(U=K\) with (7) gives
\[
                      \min(a,\delta)\ll av^2+\log(2h)/h.               \tag{8}
\]
For a root of \(K^\sharp\) the algebraic degree lies between \(h\) and \(2h\), since its trace has degree \(h\).
Its minimal polynomial divides \(K^\sharp\), and the [Voutier bound, arXiv:1211.3110v1, p. 3](../audits/literature/JT26/Yin_U001.md#external-inputs) therefore gives
\[
             (\log(2h))^{-3}\ll m(K^\sharp)\ll\sqrt a\,\mu
\]
using (1) for the upper estimate.
The cited inspection accepts the statement and height convention without a complete proof audit.
If \(a\le1/2\), (8) and \(v\le\mu=o(1)\) would give \(a\ll\log(2h)/h\), impossible.
Thus \(a>1/2\) eventually and (8) gives the first bound of (2).
The lower bound also gives \(\log(2h)/h=o(\mu^2)\), completing (2).

<a id="moments"></a>
## Moment changes at all small displacements

Write \(b_j=\delta c_j\) with \(|c_j|\le2\), set \(\bar c=g^{-1}\sum_j c_j\), and hold this list fixed while varying \(s\) in
\[
                        H_s(T)=A(T;(1-s)x,sc).
\]
For a fixed polynomial \(F\) of degree \(n\), the sum \(B_F(s)=\sum_{H_s(y)=0}F(y)\) is a polynomial in \(s\) of degree at most \(n\).
Indeed the coefficient at index \(j\) in descending order has degree at most \(j\), and Newton's identities preserve this bound for the \(j\)-th power sum.
By (1), including the endpoints by continuity, every \(y\) has \(|y|\le2\cosh\mu\) for \(0\le s\le1\).
Thus \(\sup_{[0,1]}|B_F|\ll_F g\) for \(\mu\le1\), and interpolation at \(n+1\) fixed distinct points gives \(\sup_{[0,1]}|B_F''|\ll_F g\).
At \(s=0\) the roots of \(Q\) are simple.
Differentiating the permutation average at \(T=x_i\) gives \(\partial_s H_s(x_i)|_{s=0}=(x_i-\bar c)Q'(x_i)\), so the root velocity there is \(\bar c-x_i\).
Consequently
\[
             B_F(\delta)-B_F(0)
                =\delta\sum_i F'(x_i)(\bar c-x_i)+O_F(g\delta^2).
\]
Define \(\Delta_j=B_{T_j}(\delta)-B_{T_j}(0)\).
The averages of \(T_{2k}'(x)\) and \(xT_{2k}'(x)\) at \(x=2\cos\theta\) for uniform angle are zero and \(4k\), respectively.
Indeed \(T_{2k}'(2\cos\theta)=2k\sin(2k\theta)/\sin\theta=4k\sum_{j=1}^k\cos((2j-1)\theta)\).
By (4) applied to \(Q\), for each fixed \(k\ge1\)
\[
 \Delta_{2k}=-4kg\delta+O_k\big(\delta\sqrt{g\log(2g)}+g\delta^2\big).
                                                                          \tag{9}
\]
This test needs no integrality of \(H\).

In the factor test (2) gives \(\delta\to0\).
If \(g\delta/\sqrt{g\log(2g)}\to\infty\), (4) for \(K,Q\) and (9) show that the sum of \(T_{2k}\) over the roots of \(H/K\) is \((-4k+o(1))g\delta\).
Each summand has modulus at most \(2\cosh(2k\mu)=2+o(1)\) by (1).
Hence \(\liminf(g-h)/(g\delta)\ge2k\) for every fixed \(k\), proving (3).

<a id="whole"></a>
## Obstruction to integrality of the whole convolution

Suppose \(0<g\delta\le C\) and \(H\) is integral.
Then every \(\Delta_j\) is an integer.
Choose a fixed prime \(p>4C+2\).
By (9), \(\Delta_{2p}-p\Delta_2=o(1)\), hence \(\Delta_{2p}=p\Delta_2\) eventually.
On the other hand \(\Delta_{2p}\equiv\Delta_2\pmod p\) by [the power congruence of C911 v1](Yin_C_G0911_v1.md#digits) applied to \(H^\sharp,P\) at exponent two and their first coefficients.
This remains valid for repeated roots of \(H^\sharp\).
Thus \(p\mid\Delta_2\) and \(|\Delta_2|\le4C+o(1)<p\), giving \(\Delta_2=0\).
This contradicts \(\Delta_2=(-4+o(1))g\delta<0\), even if \(g\delta\to0\).
Integrality of a proper factor alone leaves the power sums of \(H/K\) uncontrolled, so the congruence for the whole difference is unavailable.

<a id="limits"></a>
## Remaining construction

The [binomial controls](Yin_C_G0345_v1017.md#sharp) lack the reciprocal unit trace representation.
For an individual Salem input the contraction remains valid, but the availability of an integral factor must be shown on a shrinking sequence.
The [reciprocal controls of C948 v6](Yin_C_G0948_v6.md#limits) have bounded positive limiting measure and small \(v\).
The whole-polynomial test still applies there because (4) and (9) only need bounded measure for their fixed moments.
The argument forcing the degree of an exterior integral factor to diverge uses vanishing total measure.
The final contradiction from a competitor of smaller measure uses strict minimality.

It remains to choose the real kernel and find an integral factor retaining an exterior trace in the range (2).
At bounded \(g\delta\), no argument here excludes a cofactor carrying the nonintegral moments.
In the range of (3) the required number of discarded roots is compatible with a factor of degree \(h\) proportional to \(g\) when the proportion is strictly below one.
The current comparison supplies no construction of the required factor and no shrinking sequence of integer polynomials.

<a id="attribution"></a>
## Attribution of the real-root argument

The nonvanishing property in [the one-entry comparison](#real) is the upper half-plane case of the Grace–Walsh–Szegő theorem applied to a polarization.
See [BBL09, arXiv v2](../audits/literature/BBL09/readme.md#edition), Definition 2.9 on p. 9, Theorem 4.6 and Corollary 4.7 on p. 23.
For real roots and the bound on the largest root see [MSS15, arXiv v2](../audits/literature/MSS15/readme.md#yin-arxiv-v2), Theorem 1.3 on p. 3.
[R2427](../audits/reviews/Yin_R_G2427_v1.md#finding) supplied these locators.
The argument above proves the needed properties directly.

## Assessment history

### Decision contraction-and-integral-factors

| Field | Value |
| --- | --- |
| date | 2026-12-28T04:48 |
| status | proved |
| reason | I accept (1), (1a), (2), (3) and the whole-output obstruction after checking R2427 and the fixed argument. The real-root comparison, the loss on both lists and the endpoint and congruence tests apply at the stated scopes. The argument for a proper integral factor gives necessary conditions and leaves its existence open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Descent](#test) | Bounds (1), (1a), (2), (3), the whole-output obstruction and the conditional contradiction. |
| argument | [Root motion](#real) | Real roots, extremal bounds, interlacing and Lipschitz dependence. |
| argument | [Strict contraction](#strict) | Polynomial continuation and the deleted column. |
| argument | [Concentration](#scale) | Convexity, one varying trace and the second upper bound. |
| argument | [Loss](#loss) | Harmonic comparison and simultaneous costs on the two lists. |
| argument | [Angles](#angles) | Fixed moments and approach to both endpoints. |
| argument | [Missed endpoint](#edge) | Complex inputs, binary lists and (7). |
| argument | [Factor](#factor) | Excluding strong contraction and deriving (2). |
| argument | [Moment changes](#moments) | Polynomial interpolation, uniform errors and (3). |
| argument | [Whole output](#whole) | Fixed prime obstruction at bounded total displacement. |
| argument | [Limitations](#limits) | Comparisons and the remaining construction. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C948 v6](Yin_C_G0948_v6.md#traces) | The identity for a trace and its two roots. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Symmetric additive convolution in Definition 1.1. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records, bounded degree and the conditional descent. |
| dependency | [C345 v1010](Yin_C_G0345_v1010.md#images) | The reciprocal form on the tail of a shrinking sequence. |
| dependency | [C904 v28](Yin_C_G0904_v28.md#contraction) | Continuity, subharmonicity and the maximum principle. |
| dependency | [C147 v45](Yin_C_G0147_v45.md#energy) | Reflected power sums and the discriminant. |
| dependency | [Voutier](../audits/literature/JT26/Yin_U001.md#external-inputs) | Lower bound at the degree of one lifted root. |
| dependency | [C911](Yin_C_G0911_v1.md#digits) | The power congruence with multiplicities. |
| support | [BBL09](../audits/literature/BBL09/readme.md#edition) | Attribution for polarization on a half-plane in the local proof. |
| support | [MSS15 edition](../audits/literature/MSS15/readme.md#yin-arxiv-v2) | Attribution for real roots and the extremal bound. |
| support | [MSS15 example](../audits/literature/MSS15/Yin_U001.md#degree-two-integer-counterexamples) | The issue of integral closure. |
| support | [L460](../ledger/Yin_L_G0460_v1.md#binomial-coefficient-classes) | The binomial coefficient restriction. |
| support | [C872](Yin_C_G0872_v1.md#statement) | Comparison with coefficient multipliers. |
| support | [C904 v28](Yin_C_G0904_v28.md#statement) | Comparison with differentiation. |
| support | [C345 v1017](Yin_C_G0345_v1017.md#sharp) | Binomial controls. |
| support | [C948 v6](Yin_C_G0948_v6.md#limits) | Reciprocal controls of positive limiting measure. |
| review | [R2427](../audits/reviews/Yin_R_G2427_v1.md#finding) | Independent review of the full intermediate argument and its arithmetic limits. |

## Current assessment

[Selected decision](#decision-contraction-and-integral-factors)
