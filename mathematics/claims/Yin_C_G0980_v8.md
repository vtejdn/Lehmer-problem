---
author: Yin
---

# Nonpositive partial sums and a prescribed zero in the disk

In draft D202 I studied the [integer construction](Yin_C_G0980_v5.md#recurrence) as a research delegate for Sheng Yin on 29 December 2026 UTC under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether an unbounded nonnegative integer list can give [a single pair of off-circle roots](Yin_C_G0980_v5.md#circle) with positive logarithmic measure tending to zero.
The construction below shows why uniqueness of a disk zero alone cannot settle this through a limiting power series.
It preserves integrality and the sign of every digit after a delay.
The finite reciprocal polynomials have a shrinking annulus of uncertainty around the unit circle.
I have no bound tending to zero for the sum of the radial errors in that annulus.
For a genuine Salem polynomial the [weighted logarithmic coefficients](#weighted) satisfy a lower bound without any sign hypothesis.
The bound is sharp when cyclotomic multiples are allowed.
The [local conclusion](#local) near the transition needs more control, as the [cyclotomic construction](#prescription) shows.

<a id="rounding"></a>
## Choosing the sign during integer rounding

Let \(m>0\) be sufficiently small and put
\[
 \beta=e^m,\qquad L=\log(1/m),\qquad
 J=\left\lceil\frac{L+\log L+\log 32}{m}\right\rceil .
\]
There is a power series \(H(z)=1-\sum_{j\ge1}a_jz^j\) with nonnegative integers \(a_j\) that vanish for \(j<J\) and are strictly positive for \(j\ge J\), such that
\[
 a_j\le \exp(C\sqrt j),\qquad
 H(z)=(1-\beta z)\exp W(z),\qquad
 W(z)=\sum_{j\ge1} e_jz^j,\qquad 0<e_j\le C .                         \tag{1}
\]
Here \(C\) is absolute and the identities hold throughout the open unit disk.
The unique zero of \(H\) there is the simple root \(\beta^{-1}\).

Use the [successive rounding procedure](Yin_C_G0980_v7.md#rounding) with a different choice of corrections.
For \(j<J\) set \(e_j=\beta^j/j\).
These terms cancel the logarithm of \(1-\beta z\) through degree \(J-1\).
They are uniformly bounded since the maximum of \(e^{mx}/x\) on \([1,J]\) is at an endpoint and \(\beta^J/J\to32\).
For \(j\ge J\) choose \(e_j\in[1,2]\) to make \(h_j=[z^j]H\) integral.
This is possible since \(h_j\) is \(e_j\) plus an expression in earlier choices.

To prove the sign write \(Q=\exp W\) and \(Q_k=[z^k]Q\).
I claim that \(\beta Q_{j-1}>2j\) for \(j\ge J\).
All coefficients of \(W\) are positive.
For \(J\le j\le 2J\) we may drop the terms of \(W\) from \(J\) onwards, giving
\[
 Q_{j-1}\ge \beta^{j-1}\left(1-\sum_{i=J}^{j-1}\frac1i\right)
              \ge \tfrac14\beta^{j-1}.
\]
Indeed the initial exponential equals \((1-\beta z)^{-1}\exp(-\sum_{i\ge J}\beta^iz^i/i)\) as a formal series, and only the constant and linear terms in the last exponential can contribute.
The harmonic sum is at most \(\log 2+1/J\).
For \(j\ge2J\), taking the coefficient of degree \(J-1\) from the initial exponential gives
\[
 Q_{j-1}\ge\beta^{J-1}[z^{j-J}]\exp\left(\sum_{i\ge J}z^i\right).
\]
The last coefficient is at least one, and for \(j\ge4J\) its quadratic contribution alone is \((j-3J+1)/2\ge j/8\).
These bounds and \(\beta^J/J\to32\) prove the claim.

Now \(H'=-\beta Q+HW'\), so induction using \(h_0=1\) and all preceding \(h_i\le0\) for \(i>0\) gives
\[
                 j h_j\le-\beta Q_{j-1}+j e_j<0
                     \qquad (j\ge J).
\]
This proves the asserted signs.
On \(|z|=\exp(-1/\sqrt j)\) we have \(|W(z)|\le C\sqrt j\) by a geometric sum, proving the digit bound by Cauchy's estimate.

<a id="growth"></a>
## Growth at radii outside the prescribed zero

For each fixed \(0<a<1\) we have
\[
   \log\sum_{j\ge1} a_j e^{-amj}
     \asymp_a \frac{m^{a-1}}{L^a}
     =o(1/m).                                                        \tag{2}
\]
At \(\rho=e^{-am}\), the tail of \(W(\rho)\) from \(J\) onwards lies between \(\rho^J/(1-\rho)\) and twice this quantity.
Both have the displayed order.
The earlier terms with \(j\le J/2\) sum to \(O((1+\log J)e^{(1-a)mJ/2})\), of smaller order.
For \(J/2<j<J\) the sum is \(O_a(e^{(1-a)mJ}/(mJ))\) by geometric summation.
Equation (2) follows from \(\sum a_j\rho^j=1+(\beta\rho-1)\exp W(\rho)\) since \(\log(\beta\rho-1)=-L+O_a(1)\).
In particular no fixed polynomial bound on \(j\) suffices for the digits in this family, since such a bound would make (2) at most \(O_a(L)\).

<a id="annulus"></a>
## Finite reciprocal polynomials

Let \(m\to0\) and take any integers \(n\) with \(m\sqrt n\to\infty\).
Use \(d_0=1\), \(d_j=-a_j\) through \(n\), and set
\[
 N=2n+1,\qquad F(z)=(1-z)\sum_{j=0}^n d_j(z^j-z^{N-j})-z^{n+1}.
\]
Then \(F(1)=-1\) and the [middle equation](Yin_C_G0980_v5.md#recurrence) gives a unique positive \(q\) with \(1+N/q\to1\).
Indeed, for each fixed \(D>0\) the bound there at \(q=DN\) still tends to zero after replacing the constant digit bound by \(\exp(C\sqrt j)\).
For the first half use convergence of \(\sum_{j\ge J}\exp(C\sqrt j)\rho_D^j\) to zero for \(\rho_D<1\), and for the second half use \(n\exp(C\sqrt n)\rho_D^{\lfloor n/2\rfloor}\to0\).

There is an absolute \(K\) such that, with \(R=\exp(-K/\sqrt n)\), \(F\) has just one root in \(|z|\le R\).
It is positive and simple, and equals \(\beta^{-1}+O(e^{-\sqrt n})\).
By reciprocity the only root in \(|z|\ge1/R\) is its inverse.

Indeed, for \(|z|\le R\) the omitted terms of \(H\) cost at most
\[
 \sum_{j>n}\exp(C\sqrt j-Kj/\sqrt n)
 \le\sum_{j>n}\exp(-(K-C)j/\sqrt n).
\]
The reflected terms cost at most \((n+1)\exp((C-K)\sqrt n)\), and \(z^{n+1}/(1-z)\) costs \(O(\sqrt n\exp(-K\sqrt n))\).
Since \(|W(z)|\le C\sqrt n/K\), large enough \(K\) gives
\[
 \left|\frac{F(z)}{(1-z)\exp W(z)}-(1-\beta z)\right|\le e^{-2\sqrt n}.
\]
On \(|z|=R\), \(|1-\beta z|\ge\beta R-1\sim m\).
Apply [Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) and the preceding error bound at the unique zero.
Reality and proximity to \(\beta^{-1}\) give positivity.
The same tail bounds show that (2) holds for the sum truncated at \(n\) and for \(\log |F(\rho)/(1-\rho)|\).
Reciprocity limits the other exterior roots to at most \(n\), leaving an upper bound \(K\sqrt n\) for their contribution to the logarithmic measure.
In particular the power series does not supply the exact circle condition for a Salem polynomial.

<a id="weighted"></a>
## The least weighted cost of a logarithm with integer input

Keep \(\beta=e^m\) and let \(T>1/m\) solve \(\beta^T=T\), so \(mT=L+\log L+o(1)\).
For \(B\in1+z\mathbb Z[[z]]\) define
\[
 v_j=[z^j]\log\frac{B(z)}{1-\beta z},\qquad
 \mathcal N_{a,p}(B)=\left\|\left(e^{-amj}v_j\right)_{j\ge1}\right\|_{\ell^p}.
\]
Allow the value infinity.
For every fixed \(0<a<1\) and \(1\le p<\infty\),
\[
 \inf_B \mathcal N_{a,p}(B)
   \sim m^{-1/p}T^{-a}
   \left(\int_{\mathbb R}
       e^{-apx}\operatorname{dist}(e^x,\mathbb Z)^p\,dx\right)^{1/p}.
                                                                    \tag{3}
\]
The integral is finite and positive by the bounds \(e^x\) on the left and \(1/2\) on the right for the distance.
The upper bound holds even if \(B\) must be analytic in the disk with just one zero there, simple at \(\beta^{-1}\).
The lower bound also holds when one sums only up to \(2T\).

For a monic reciprocal integer polynomial \(F\) with one simple exterior root \(\beta\), its inverse and all other roots \(\xi\) on the circle, take \(B=F\).
Then
\[
             v_j=-\frac{\beta^{-j}+\sum_\xi \xi^j}{j}.              \tag{4}
\]
This includes Salem minimal polynomials.
For \(B=F/(1-z)\) the numerator in (4) changes by subtracting one.
In particular \(p=2\) gives a lower bound for the root mean square of the analytic logarithm of \(B(z)/(1-\beta z)\) at radius \(e^{-am}\) by Parseval.
This diverges for \(a<1/2\).
It gives no comparable lower bound for the maximum of the real part from the norm alone.
For \(p=1\) the order in (3) is exactly that of [the positive corrections in (2)](#growth).

The [earlier angular energy estimate](Yin_C_G0917_v13.md#bands) sums over many unweighted levels of \(\beta^j/j\).
For the exponential weight here, only a bounded range of levels is needed before passing to the limit.
Let
\[
 (Kv)_j=\sum_{k\mid j}\frac{\mu_{\rm M}(k)}k v_{j/k},
 \qquad f_j=\frac{\beta^j-1}{j},
\]
where \(\mu_{\rm M}\) is the Möbius function.
By the [integer Euler expansion](Yin_C_G0147_v180.md#last) applied formally to \(B/(1-z)\), \((K(v-f))_j\in\mathbb Z\).
The expansion uses only successive elimination of integer coefficients.
It is the formal part of the [rounding argument for exterior data](Yin_C_G0909_v8.md#arithmetic).

Fix \(A>0\) and put \(x_j=m(j-T)\), \(I_A=\{j\ge1:|x_j|\le A\}\).
Uniformly on \(I_A\), \(f_j=e^{x_j}+o(1)\) and
\[
 |(Kf)_j-f_j|\le m e^{mj/2}(1+\log j)=o(1)
\]
by \(f_i\le m e^{mi}\).
For \(k\ge2\) dividing \(j\in I_A\), the weight ratio \(e^{-am(j-j/k)}\) is at most \(e^{aA/2}T^{-a/2}\).
The triangle inequality over \(k\) and injectivity of \(j\mapsto j/k\) for each fixed \(k\) therefore give
\[
 \left\|\left(e^{-amj}((Kv)_j-v_j)\right)_{j\in I_A}\right\|_p
 \le e^{aA/2}T^{-a/2}(1+\log(2T))
           \left\|\left(e^{-amj}v_j\right)_{j\le 2T}\right\|_p .    \tag{5}
\]
The multiplier tends to zero.
Since \(|(Kv)_j|\ge\operatorname{dist}((Kf)_j,\mathbb Z)\), the triangle inequality and the Riemann sum with mesh \(m\) give the lower bound in (3) first over \([-A,A]\) and then on the line as \(A\to\infty\).

For the upper bound set
\[
            B(z)=(1-\beta z)\exp\left(\sum_{j\ge1}v_jz^j\right).
\]
Choose \(v_j=f_j-\lfloor f_j+1/2\rfloor\) up to \(3T/2\).
Here \(f_j\) is increasing and \(f_j=o(1)\) through \(3T/4\).
Writing \(b_j=\lfloor f_j+1/2\rfloor\), we have \(B=(1-z)\exp(-\sum b_jz^j)\) through the specified order.
The exponential there reduces to \(1-\sum b_jz^j\), since the first positive \(b_j\) occurs above \(3T/4\).
Thus the coefficients of \(B\) through \(3T/2\) are integers, in fact nonpositive in positive degree by monotonicity of the \(b_j\).
Thereafter choose \(v_j\in[-1/2,1/2]\) to preserve integrality as in [the rounding step](#rounding).
The exponent converges throughout the disk.

On \(I_A\) the normalized cost converges to the truncated integral as before.
For \(x_j>A\), \(T^a e^{-amj}|v_j|\le e^{-ax_j}/2\).
For \(j\ge T/2\) with \(x_j<-A\), the analogous bound is \(2e^{(1-a)x_j}\) by \(|v_j|\le f_j\).
Both tails are negligible in the normalized sum as \(A\to\infty\).
For \(j<T/2\), the upper bound \(mT^{(1+a)/2}\) follows from \(f_j\le m e^{mj}\), so even after taking the \(p\)-th power and multiplying by \(mT\) this contribution tends to zero.
This proves (3).

<a id="local"></a>
## A local trace constraint from the signs of the partial sums

Suppose \(F\) has the roots in (4), degree \(D\), and
\[
                 d_i=[z^i]\bigl(F(z)/(1-z)\bigr)\le0
                   \qquad (1\le i\le\lfloor(D-1)/2\rfloor).
\]
There is no bound on these integers.
For \(m\to0\) and every fixed \(A>0\), all but \(o(1/m)\) indices \(j\in I_A\) satisfy
\[
    \operatorname{dist}\left(\frac{\sum_\xi \xi^j}{j}+e^{x_j},
                          \mathbb Z\right)=o(1)                       \tag{6}
\]
with a uniform error off the exceptional set.
In particular, on \(-2\le x_j\le-1\) all but \(o(1/m)\) indices satisfy \(|\sum_\xi\xi^j|\ge j/10\).
This time the conclusion concerns individual indices in the indicated interval.

Indeed \(D/T\to\infty\) by [Voutier's Corollary 2](../audits/literature/Vou96/Yin_U001.md#height) applied to \(\beta\), of degree between two and \(D\) and logarithmic measure \(m\).
Let \(r=\beta^{-1}\) and \(b=\lfloor T+A/m\rfloor\).
Reciprocity and the root locations give \(d_i+d_{D-1-i}=F(1)\le0\) for \(0\le i<D\), and \(d_i=F(1)\) thereafter.
Pairing these terms in \(F(r)/(1-r)=0\) gives
\[
              \sum_{i=1}^{b}(-d_i) r^i(1-r^{D-1-2i})\le1 .
\]
Indeed each pair contributes \(d_i(r^i-r^{D-1-i})+F(1)r^{D-1-i}\) for \(i<(D-1)/2\), and any middle term is nonpositive.
Consequently \(U(z)=\sum_{i=1}^{b}(-d_i)z^i\) satisfies \(U(r)\le1+o(1/b)\).

Put \(t_i=i[z^i](-\log(F/(1-z)))\).
Through \(b\) these coefficients are nonnegative by the expansion of \(-\log(1-U)\).
At \(y=r e^{-1/b}\) we have \(U(y)\le e^{-1/b}U(r)\le1-1/(2b)\).
It follows that
\[
       \sum_{i\le b}\frac{t_i}{i}\,r^i
             \le e\log(2b).
\]
Thus the total absolute contribution of all proper divisors in the [integer Euler identity](Yin_C_G0904_v176.md#integrality) is bounded by
\[
 \sum_{j\in I_A}\frac1j\sum_{\substack{i\mid j\\i<j}} t_i
       \le (1+\log b)\sum_{i\le b/2}\frac{t_i}{i}
       \ll_A \sqrt{T}\log^2 T=o(1/m).
\]
Hence \(t_j/j\) is within \(o(1)\) of an integer outside \(o(1/m)\) exceptions, by taking a threshold equal to the square root of the mean bound.
Since \(t_j=\beta^j+\beta^{-j}+\sum_\xi\xi^j-1\), this proves (6).
No individual sign assumption on the Euler exponents is needed.

There is a second sufficient condition for (6) with no signs imposed.
It is enough that for one fixed \(0<a<1\) and \(1\le p<\infty\),
\[
        \left\|\left(e^{-amj}v_j\right)_{j\le 2T}\right\|_p
                  =o\left(\frac{m^{-1/p}T^{-a/2}}{\log T}\right),
                  \qquad B=F .                                       \tag{7}
\]
Indeed (5) then gives \(m\sum_{j\in I_A}|(Kv)_j-v_j|^p=o(1)\), since \(e^{-amj}\asymp_A T^{-a}\).
The integer difference between \(Kv\) and \(Kf\) now gives (6) by (4).
In particular (7) holds at any bounded multiple of the optimal order in (3).

<a id="prescription"></a>
## What interval tests lose without the sign condition

Take any \(F\) with the roots in (4) and any nonempty finite set \(S\) of positive integers in which no two members have ratio a positive power of a prime.
This includes every interval of positive indices with largest member less than twice the smallest.
For each \(j\in S\) prescribe any integer \(w_j\).
There exists a squarefree reciprocal cyclotomic product \(C\), coprime to \(F\), with \(C(1)=1\) such that the sum of the \(j\)-th powers of all roots of \(FC\) equals \(w_j\) for \(j\in S\).
In particular one may take \(w_j\) to be a nearest integer to \(\beta^j+\beta^{-j}\), leaving the sums over the unit roots at most \(1/2\) in absolute value throughout the interval.
The multiplication preserves \(F(1)\) and the off-circle pair.
It does not preserve irreducibility.
The condition on \(S\) is necessary for completely free prescription, since power sums at indices \(j\) and \(p^u j\) agree modulo \(p\) by the integer Euler identity.

To prove the assertion put \(b=\max S\) and extend the \(w_j\) to all \(1\le j\le b\).
For each prime \(p\le b\), the chains \(u,pu,p^2u,\ldots\) with \(p\nmid u\) contain at most one prescribed index.
Require all members through \(b\) to have the same residue modulo \(p^{\lfloor\log_p b\rfloor}\), taken from the prescribed value if present and otherwise zero.
The Chinese remainder theorem supplies each unprescribed integer separately.
For every \(j\le b\),
\[
              \frac1j\sum_{k\mid j}\mu_{\rm M}(k) w_{j/k}
                          \in\mathbb Z .
\]
Indeed, for \(p\mid j\) pair the terms \(k\) and \(pk\) with \(p\nmid k\), giving divisibility by the full power of \(p\) in \(j\).

Subtract the corresponding Euler exponents of \(F\).
To realize a difference of \(+1\) at index \(d\le b\), use \(\Phi_{pq}(z^d)\), and for \(-1\) use \(\Phi_{pqs}(z^d)\), choosing fresh distinct primes greater than \(b\) and greater than all orders of roots of unity of \(F\).
This varies the [construction with distinct prime divisors](Yin_C_G0345_v148.md#labels) to keep the value at one.
For \(u\) a product of two or three distinct primes the formula
\[
        \Phi_u(X)=\prod_{v\mid u}(1-X^v)^{\mu_{\rm M}(u/v)}
\]
gives value one at \(X=1\) by cancellation of the powers of \(1-X\) and of each prime in the leading ratios.
It gives just \((1-z^d)^{\mu_{\rm M}(u)}\) through degree \(b\) at \(X=z^d\).
The factors are squarefree and pairwise coprime since their root orders are \(ut\) with \(t\mid d\) and each choice uses new primes.
Taking as many copies with fresh primes as needed realizes the differences, and inversion gives the prescribed traces.

<a id="sparse"></a>
### Concentrating the large power sums on a small set

For each fixed \(F\) and each \(b\ge1\) one product \(C\) as above can make the power sums \(s_j\) over the circle roots of \(FC\) satisfy
\[
        |s_j|\le \frac12\prod_{p\le b/j}p^{1+v_p(j)}
                       \qquad(1\le j\le b),
\]
where \(p\) runs through primes and \(v_p(j)\) is its exponent in \(j\).
In particular for every \(H\to\infty\) the proportion of indices with \(|s_j|>H\) tends to zero uniformly in \(b\) and \(F\).
The product \(C\) may depend on \(b\) and \(F\), but need not depend on \(H\).

Indeed work downwards from \(j=b\) to \(1\).
For the primes \(p\le b/j\) require \(w_j\equiv w_{pj}\pmod{p^{1+v_p(j)}}\).
These congruences give a single residue class modulo the product in the bound.
Take \(w_j\) in that class nearest to \(\beta^j+\beta^{-j}\).
The same pairing of terms in the Möbius sum gives integer Euler exponents, so the construction of \(C\) applies.

For any fixed \(K\ge2\) discard the indices \(j<b/K\), losing at most a proportion \(1/K\).
On the remaining indices the sum of the logarithms of the products is at most
\[
       b\sum_{p\le K} \left(1+\frac1{p-1}\right)\log p
\]
by counting multiples of each power of \(p\).
Thus at most a proportion \(O_K(1/\log(2H))\) of all indices can remain above the threshold.
Letting \(H\) and then \(K\) tend to infinity proves the assertion.
Consequently the weighted lower bound alone cannot ensure that large circle power sums are frequent in an unweighted count.

<a id="threshold"></a>
### A fixed threshold cannot capture almost all the power sums

For \(F\) as in (4) put \(s_i=\sum_\xi \xi^i\), with no sign condition.
Fix \(0<2c<d<1\) and \(0<\gamma<d\).
As \(m\to0\), uniformly for \(1\le H\le T^\gamma\) we have
\[
       \#\{i\in[cT,dT]:|s_i|>H\}\gg_{c,d,\gamma} T/H .                \tag{8}
\]
The same estimate holds after any cyclotomic multiplication since the proof uses only the integer Euler exponents of the reversed monic polynomial and the unchanged off-circle pair.
Thus for any fixed threshold a positive fraction must exceed it, whereas [the construction above](#sparse) works for every diverging threshold.
Also the factor two in the interval width matters, since [free prescription](#prescription) applies when \(d<2c\).

Choose fixed \(\max(2c,\gamma)<u<v<d\) and a power of two \(q\) with \(8H<q\le16H\).
Write \(t_i=\beta^i+\beta^{-i}+s_i\) for the full power sums.
The [integer Euler expansion](Yin_C_G0147_v180.md#last) gives \(t_{qj}-t_{qj/2}\in q\mathbb Z\) for every \(j\ge1\).
Indeed each divisor of \(qj\) missing from \(qj/2\) is a multiple of \(q\).
For real \(y\in[uT/q,vT/q]\) put
\[
       g(y)=\frac{\beta^{qy}+\beta^{-qy}-\beta^{qy/2}-\beta^{-qy/2}}q .
\]
Uniformly on this interval \(g(y)\sim\beta^{qy}/q\to\infty\), \(g'(y)\sim m\beta^{qy}=o(1)\) and \(g'(y)/g(y)\sim mq\).
These follow from \(T^u\le \beta^{qy}\le T^v\), \(q\le16T^\gamma\) and \(mT=\log T\).

Discard preimages of the at most two incomplete unit intervals at the ends of the range of \(g\).
Each costs \(O(1/(mT^u))=o(T/q)\) in length by the derivative lower bound.
On the preimage of every complete unit interval with integer endpoints, the ratio of the maximum to the minimum derivative is bounded by an absolute constant because \(g'/g\sim mq\) and \(g\to\infty\) uniformly.
Hence the preimages of the middle thirds have total length \(\gg T/q\).
Counting integers in them loses at most \(O(1+T^v/q)=o(T/q)\).
For each retained integer \(j\), \(\operatorname{dist}(g(j),\mathbb Z)\ge1/3\), forcing
\[
                   |s_{qj}-s_{qj/2}|\ge q/3>2H.
\]
The two index ranges lie in \([cT,dT]\), and a given index can occur in at most two pairs.
This proves (8).
Integration in \(H\) gives \(\sum_{cT\le i\le dT}|s_i|\gg_{c,d}T\log T\) by choosing \(\gamma=d/2\).

When \(2c<d<3c\), the order in (8) is sharp after cyclotomic multiplication.
Apply [the descending construction](#sparse) with \(b=\lfloor dT\rfloor\).
For \(i\ge cT\) the only possible prime in the product is two, so \(|s_i|\le2^{v_2(i)}\).
For each \(H\ge1\) every exceptional index is divisible by the least power of two greater than \(H\), giving at most \(dT/H\) such indices.
This same product makes \(\sum_{cT\le i\le dT}|s_i|=O(T\log T)\), by summing separately over the possible values of \(v_2(i)\).
At \(d=2c\) removing at most one endpoint allows [free prescription](#prescription) on the rest.

<a id="closure"></a>
## The weighted infimum with a fixed exterior root

Fix \(F\) as in (4), \(0<a<1\) and \(1\le p<\infty\).
In this paragraph \(m>0\) is fixed.
Then
\[
                \inf_C\mathcal N_{a,p}(FC)
                   =\inf_{B\in1+z\mathbb Z[[z]]}\mathcal N_{a,p}(B),  \tag{9}
\]
where \(C\) runs through the squarefree reciprocal cyclotomic products coprime to \(F\) with \(C(1)=1\).
One may also replace \(FC\) by \(FC/(1-z)\) on the left.
This concerns exponential weights inside the disk and integral multiplicities.
The [closure for normalized cyclotomic logarithms](Yin_C_G0912_v5.md#closure) instead treats the boundary with an allowed scalar normalization.

For either choice set \(F_0=F\) or \(F/(1-z)\), and let \(B\) have finite cost on the right.
Put \(\rho=e^{-am}<1\) and \(w_j=[z^j]\log(B/F_0)\), so \((\rho^j w_j)\in\ell^p\) by (4).
Write \(M=\|(\rho^j w_j)\|_p\).
The integer Euler exponents \(k_d=-(Kw)_d\) satisfy
\[
            |k_d|\le M\rho^{-d}(1+\log d).
\]
Realize them through \(d\le b\) by the [prime choices above](#prescription) to obtain \(C_b\).
Then \([z^j]\log C_b=w_j\) through \(b\).
For \(j>b\) a single factor attached to \(d\le b\) contributes only when \(d\mid j\), hence \(d\le j/2\), and its contribution to \([z^j]\log C_b\) has absolute value at most eight by the displayed cyclotomic formula.
It follows that
\[
      \rho^j|[z^j]\log C_b|
              \le 8 M j(1+\log j)\rho^{j/2}\qquad(j>b).
\]
This bound has vanishing \(\ell^p\) tail as \(b\to\infty\), as does \((\rho^jw_j)\).
Thus the weighted coefficient norm of \(\log(F_0 C_b/B)\) tends to zero.
This proves (9) since \(F_0 C_b\) itself has integral Taylor coefficients and constant term one.
In particular, conditional on any sequence of Salem inputs with \(m\to0\), the asymptotic in (3) is attainable after multiplication by such products.
The construction controls no uniform fraction of the full degree on which the signs of \(B\) are preserved.

## Assessment history

### Decision threshold

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:31 |
| status | proved |
| reason | I accept the sign-preserving construction, the weighted infimum and the finite trace results through (9). The pairing uses nonpositivity even when one is a root, as corrected following the first review. The examples establishing sharpness allow cyclotomic multiples. The annular estimate alone does not bound the full measure by a quantity tending to zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rounding](#rounding) | The results from (1) through (9), beginning with all sufficiently small positive \(m\), integer induction, strict signs, growth and simple zero in (1). |
| argument | [Growth](#growth) | Fixed \(0<a<1\), both estimates in (2) and exclusion of a common polynomial digit bound. |
| argument | [Annulus](#annulus) | Every \(m\sqrt n\to\infty\), unique coupling, disk and exterior counts, approximation, finite sums and remaining radial cost. |
| argument | [Weighted infimum](#weighted) | Formal and analytic classes, (3)–(5), cutoff, constants, weighted tails and circle norm consequences. |
| argument | [Local traces](#local) | Corrected nonpositive pairing, nonpositive partial sums without a size bound, (6), the threshold and the separate sufficient condition (7). |
| argument | [Prescription](#prescription) | Necessity and sufficiency of excluding prime-power ratios on nonempty finite sets, squarefree products, coprimality, value at one and trace control. |
| argument | [Sparse traces](#sparse) | Downward congruences and one product per \(b,F\) for all thresholds with uniform limiting proportions. |
| argument | [Threshold](#threshold) | Uniform (8), cyclotomic multiplication, integrated estimate, sharp range and interval endpoints. |
| argument | [Closure](#closure) | Fixed \(m\), both versions of (9), norm convergence and conditional asymptotic sharpness with multiples. |
| dependency | [Middle equation](Yin_C_G0980_v5.md#recurrence) | Reciprocal coefficients, weight ratios, strict increase and decay for delayed negative entries. |
| support | [Circle criterion](Yin_C_G0980_v5.md#circle) | Comparison with the sufficient hypothesis of simple unit roots and its single-pair conclusion. |
| dependency | [Earlier rounding](Yin_C_G0980_v7.md#rounding) | Formal prefix cancellation and affine change of the next coefficient. |
| support | [Angular energy](Yin_C_G0917_v13.md#bands) | Comparison of scales, weights and exterior levels only. |
| support | [Multiple levels](Yin_C_G0917_v13.md#rows) | Summation over integer bands in that comparison. |
| dependency | [Euler expansion](Yin_C_G0147_v180.md#last) | Successive elimination and both formal divisor identities through any finite order. |
| support | [Exterior rounding](Yin_C_G0909_v8.md#arithmetic) | Comparison with formal Euler rounding only. |
| dependency | [Reciprocal traces](Yin_C_G0904_v176.md#integrality) | Integral exponents, signs and unnormalized trace inversion. |
| support | [Distinct primes](Yin_C_G0345_v148.md#labels) | Comparison of initial factors for both signs and root orders with disjoint prime choices. |
| support | [Boundary closure](Yin_C_G0912_v5.md#closure) | Comparison with normalized boundary logarithms in real even mean-zero \(L^2\). |
| dependency | [Disk count](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, strict boundary comparison and multiplicities. |
| dependency | [Height](../audits/literature/Vou96/Yin_U001.md#height) | Corollary 2 for the exterior root of degree at least two. |
| dependency | [Logarithmic measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Monic root sum with multiplicities and circle roots. |
| review | [R2689](../audits/reviews/Yin_R_G2689_v1.md#finding) | Independent review of the corrected signs, the constructions, every limit and the ranges of the trace estimates. |

## Current assessment

[Selected decision](#decision-threshold)
