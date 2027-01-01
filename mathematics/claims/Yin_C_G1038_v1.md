---
author: Yin
---

# Single and paired cyclotomic norm inequalities of all orders on one real reciprocal list

<a id="origin"></a>
## Separate orders as well as complete products

I developed this comparison on 1 January 2027 UTC for Sheng Yin in [S103](../strategies/Yin_S_G0103.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The [earlier cluster construction](Yin_C_G0983_v3.md#statement) imposes many numerical product inequalities in expectation.
The [construction for complete mixed resultants](Yin_C_G1036_v10.md#statement) gives a single list but fails the integer test at one.
I now impose the separate inequalities at every cyclotomic order, both on individual roots and on ratios at two powers.
This requires control of the changes of the discriminant under all powers as well.
I use pairs of large prime indices to prescribe quadratic averages with no linear contribution at fixed harmonics.
The opposing signs within such pairs make room for a separate choice of the linear averages.

<a id="statement"></a>
## Simultaneous inequalities on the same polynomial

Use natural logarithms, the [circle integral and one variable root formula](Yin_C_G1036_v9.md#statement), and the [absolute discriminants and resultants](Yin_C_G1036_v10.md#statement) given by products of distances for monic polynomials.
Use the [cyclotomic conventions of Bel17, pp. 3, 6–7](../audits/literature/Bel17/Yin_U001.md#bel17-u001).
For positive integers \(j\) write
\[
  \Phi_j(X,Y)=\prod_{\operatorname{ord}(\zeta)=j}(X-\zeta Y),
          \qquad \Phi_j(X)=\Phi_j(X,1).
\]
In particular \(\prod_{j\mid k}\Phi_j(X,Y)=X^k-Y^k\).

There is a sequence of real monic reciprocal polynomials \(P\) of even degrees \(d\to\infty\), with one exterior root \(e^\mu\), its inverse and all other roots on the circle, with
\[
                       0<m(P)=\mu\longrightarrow0 .
\]
Each root is nontorsion.
Representatives from distinct inverse pairs are multiplicatively independent, even modulo torsion.
All roots are distinct.
For the root set \(\Omega\), take
\[
 \begin{aligned}
 P_{[r]}(X)&=\prod_{x\in\Omega}(X-x^r),\\
 W_j(r)&=\sum_{x\in\Omega}\log|\Phi_j(x^r)|,\\
 B_j(r,s)&=\frac1d
   \sum_{\substack{x,y\in\Omega\\ y\notin\{x,x^{-1}\}}}
                        \log|\Phi_j(x^r,y^s)|.
 \end{aligned}
\]
The following hold simultaneously for **every** \(j,r,s\ge1\),
\[
 \boxed{\quad
           W_j(r)>0,\qquad B_j(r,s)>0,\qquad
           B_1(r,s)\ge\log\max(r,s)\quad(r\ne s).
       \quad}                                                        \tag{1}
\]
In particular the powered lists are simple and satisfy
\[
 \begin{aligned}
         |\operatorname{disc}P_{[r]}|&>1,\\
         \log|\operatorname{Res}(P_{[r]},P_{[s]})|
                      &\ge d\log\max(r,s) \qquad(r\ne s).
 \end{aligned}                                                       \tag{2}
\]
The mixed bounds include the usual numerical lower bounds for [powers of the same prime](Yin_C_G0147_v225.md#proof).
For \(j>1\) even the complete primitive increments of the discriminants are positive,
\[
              \sum_{l\mid j}\mu_{\rm M}(j/l)
                         \log|\operatorname{disc}P_{[rl]}|>0,        \tag{3}
\]
where \(\mu_{\rm M}\) denotes the Möbius function.
The corresponding inequality for \(\log|\operatorname{Res}(P_{[rl]},P_{[sl]})|\), \(r\ne s\), holds for all \(j\ge1\).
In particular these logarithms increase strictly under a further nontrivial common power.

We may require the trace of the roots of \(P\) to be nonintegral.
The numerical comparisons in (1) apply to the complete indicated sets, without specifying the prime factors, exact values or congruences of any of the products.
They do not give examples of integer polynomials.
There is no assertion of a large empty arc or a signed saving in this construction.

<a id="plan"></a>
## Choosing the scale of the errors

Fix \(0<\mu<1/10\).
We will take \(n\) arbitrarily large, \(d=2n+2\), with all the inequalities at this fixed \(\mu\), and then choose a diagonal sequence as \(\mu\) tends to zero.
Write \(\tau(j)\) and \(\varphi(j)\) for the number of positive divisors and the totient.
We use
\[
                    \tau(j)\ll j^{1/100},\qquad
                    \varphi(j)\ge j/\tau(j).
\]
For the first bound each prime power \(p^a\) with \(p\ge2^{100}\) has \(a+1\le 2^a\le p^{a/100}\).
For each of the finitely many smaller primes the ratios \((a+1)/p^{a/100}\) are bounded.
Multiply the estimates, using the product of the finitely many extra constants.
The second inequality follows by multiplying \(p/(p-1)\le2\) over the distinct primes dividing \(j\).
In particular we can fix an absolute \(C_1\ge1\) so that
\[
       \tau(j)j^{3/4}+\tau(j)j^{17/20}
             +\log^2(2j)\le C_1\varphi(j) \quad(j\ge1).             \tag{4}
\]
We use the elementary divisor identities \(\sum_{l\mid j}\mu_{\rm M}(j/l)=\mathbf1_{j=1}\) and \(\sum_{l\mid j}\mu_{\rm M}(j/l)l=\varphi(j)\), obtained by expanding the prime products.

Define \(W(k)=\sum_{x\in\Omega}\log|1-x^k|\).
Let \(Z_{rs}\) be the logarithm in (2) divided by \(d\), taking the discriminant when \(r=s\) and the resultant otherwise.
For \(r\ne s\), write \(l=(r,s)\) for the gcd and \(u=\min(r,s)/l,\ v=\max(r,s)/l\).
Set \(M=\max(r,s)\).
Put \(g_d(r,s)=r+s-2\min(r,s)/d\).
The proof constructs lists with the following simultaneous estimates.

* For some \(C_\mu<\infty\) independent of \(n\),
  \[
        W_j(1)>0\quad(j\ge1),\qquad
            |W(k)-k\mu|\le C_\mu k^{9/10}\tau(k)\quad(k\ge1).         \tag{5}
  \]
* Choose \(Q\ge2\) so large that \(\mu M/2\ge\log M\) for \(M>Q\), and set \(B=10\log(2Q)\).
  We may choose \(Q\) integral.
  Let \(0<\eta<1\) be sufficiently small in terms of these data and set \(A=8/\eta\).
  For an arbitrarily small \(\delta>0\) fixed before construction, one can achieve
  \[
   \begin{aligned}
     Z_{kk}
       &=g_d(k,k)\mu+\log n-\log k+c_*-A k^{-\eta}
                                     +O_{\le}(\delta k^{3/4}),\\
     Z_{rs}
       &=g_d(r,s)\mu+B\mathbf1_{v\le Q}\, l^{-\eta}
                                     +O_{\le}(\delta M^{3/4})
                                           \qquad(r\ne s).
   \end{aligned}                                                      \tag{6}
  \]
  Here \(c_*=3/2-\log\pi\) and \(O_{\le}(t)\) denotes an error of absolute value at most \(t\).

The constants in (5) may depend on the fixed choices made for (6).
In (6) the diagonal main term with \(\log n-\log k\) is used even for \(k>n\).
The error allowed there can absorb \(\log(k/n)\).
We first derive the consequences of these estimates.

<a id="inversion"></a>
## Passing to primitive orders

For any array \(Z\) write
\[
           \mathcal D_j Z(r,s)=
                   \sum_{a\mid j}\mu_{\rm M}(j/a)Z_{ar,as}.
\]
The term \(\log a\) in such a sum gives \(\log p\) if \(j=p^b\) for a prime \(p\) and \(b\ge1\), and zero otherwise.
Indeed summing these proposed values over divisors gives \(\log j\).
For \(a^{-\eta}\) the same sum is
\[
             L_\eta(j)=j^{-\eta}\prod_{p\mid j}(1-p^\eta).
\]
Its absolute value for \(j>1\) is at most \(\eta\log j\), by isolating one factor \(1-p^{-\eta}\) after canceling the other powers.
When \(j\) has at least two distinct prime factors the same argument gives the upper bound \(\eta^2\log^2 j\).

Take \(\delta\) so small that \(C_1\delta<\mu/16\) and take \(\eta\) so small that \(C_1(B+8)\eta<\mu/16\).
We have \(g_d(ar,as)=a g_d(r,s)\) and \(g_d(r,s)\ge (15/16)(r+s)\) for \(d\ge16\).
Then for \(r\ne s,\ j>1\), equations (4) and (6) imply
\[
                \mathcal D_j Z(r,s)\ge
                             \tfrac34(r+s)\mu\varphi(j).            \tag{7}
\]
Indeed the coprime ratio stays the same and the gcd is multiplied by \(a\).
For \(j=1\) the extra term in (6) is nonnegative, giving the same inequality.
In fact
\[
                 \mathcal D_1 Z(r,s)\ge\log M+\mu M/4
                                                     \quad(r\ne s). \tag{8}
\]
For \(M>Q\) use the choice of \(Q\).
Otherwise take \(\eta\) small enough that \(Q^{-\eta}\ge1/2\) and use the choice of \(B\).

For equal powers, \(j>1\), the two terms in question are
\(-\sum_{a\mid j}\mu_{\rm M}(j/a)\log a\) and \(-A k^{-\eta}L_\eta(j)\).
When at least two primes divide \(j\), the first term vanishes and the absolute value of the second is at most \(8\eta\log^2 j\).
For \(j=p^b\), the sum of those two terms is
\[
                 -\log p+\frac8\eta (k p^{b-1})^{-\eta}
                                              (1-p^{-\eta}).
\]
If \(\log p\le\mu k\varphi(j)/2\), the possible loss is already small.
There are only finitely many other pairs \(k,j=p^b\) at fixed \(\mu\), since \(\varphi(j)\ge j/\tau(j)\).
For every such pair the display tends to \(7\log p>0\) as \(\eta\downarrow0\).
Choose \(\eta\) small enough for all of them.
Together with the error bound in (4) this proves
\[
                    \mathcal D_j Z(k,k)\ge k\mu\varphi(j)
                                      \qquad(j>1).
\]
For \(j=1\) use \(\log n+c_* - A\to\infty\) together with the fact that \(\log k-(\mu/2)k\) is bounded above at fixed \(\mu\).
This gives the same estimate uniformly in \(k\) for large \(n\).

By the roots of the polynomials, \(\Phi_j(X^r)\) is the product of \(\Phi_l(X)\) over the positive \(l\) with \(l/\gcd(l,r)=j\).
There are no repetitions since taking \(r\)th powers is unramified at each nonzero root in characteristic zero.
Thus (5) gives \(W_j(r)>0\).
Let \(W(0)=0\) for bookkeeping only.
The pairs removed in defining \(B_j\) give exactly
\[
   B_j(r,s)=\mathcal D_j Z(r,s)
         -\frac1d\sum_{a\mid j}\mu_{\rm M}(j/a)
                         \big(W(a(r+s))+W(a|r-s|)\big).              \tag{9}
\]
Indeed the product over \(y=x^{-1}\) at powers \(ar,as\) gives the first term \(W(a(r+s))\) in logarithms, since the total product of moduli is one.
Over \(y=x\) the same calculation gives \(W(a|r-s|)\) when \(r\ne s\).
When \(r=s\) these identical indices were omitted in the discriminant from the start.
Now apply the cyclotomic factorization to the remaining pairs.
By (5) the absolute value of the subtracted expression, including division by \(d\), is at most
\[
        \frac{2M\mu\varphi(j)+
             O_\mu\big(\tau(j)(2Mj)^{91/100}\big)}{d}
                                     \ll_\mu M\varphi(j)/d .
\]
This follows from the divisor and totient estimates and is uniform in \(r,s,j\).
Equations (7)–(9) and the equal power estimates prove (1)–(3).
Summing the primitive increments over divisors shows strict increase from a common exponent to each of its proper multiples.

<a id="profiles"></a>
## Constructing the desired quadratic terms

We now prove (5) and (6).
The parameters \(\mu,Q,B,\delta,\eta,A\) are fixed as above, and \(\eta\) may be made still smaller at this stage.
Put \(Z_\eta=\sum_{t\ge1}t^{-1-\eta}\).
We describe a finite list of instructions for Fourier coefficients.
An instruction specifies either one frequency index \(i\) or two distinct indices \(i,i'\), together with a positive mass \(\lambda\).
The actual frequencies will be the indices multiplied by extra primes.
At a fixed \(k\) the desired diagonal contribution of an index \(i\) of mass \(\lambda\) is \(k\lambda/i\) if \(k\mid i\) and zero otherwise.
An instruction with two indices gives both diagonal contributions.
For \(r\ne s\) it gives \(-\lambda/j\) if \((i,i')=(rj,sj)\) up to order, with \(j\) integral, and zero otherwise.
These rules will follow from the frequency calculation below.

Choose a large integer \(T\ge Q\).
For each coprime \(1\le u<v\le Q\) and \(1\le t\le T/Q\) include the instruction
\[
                        (tu,tv),\qquad \lambda=\frac{B}{Z_\eta t^\eta}.
                                                                    \tag{10}
\]
For every \(1\le i\le T\) fill out the total mass at index \(i\), counting all its occurrences, to \(A/(Z_\eta i^\eta)\) by a single-index instruction.
This is possible since each coprime pair uses \(i\) at most twice and each such mass is at most \(B Q^\eta/(Z_\eta i^\eta)\).
Choose \(\eta\) so that \(A>2Q^2 B Q^\eta\).
This does not require changing \(Q\) or \(B\).

Write \(D_{rs}\) for the sum of the indicated contributions.
By the rules just specified,
\[
 \begin{aligned}
           D_{kk}&=\frac{A k^{-\eta}}{Z_\eta}
                           \sum_{j\le T/k}j^{-1-\eta},\\
           D_{rs}&=-\frac{B l^{-\eta}\mathbf1_{v\le Q}}{Z_\eta}
                           \sum_{j\le T/(Ql)}j^{-1-\eta}
                                        \qquad(r\ne s).
 \end{aligned}                                                       \tag{11}
\]
For the second formula only the reduced coprime ratio can contribute and \(t=lj\).
Choose \(T\) so large that these quantities differ from \(A k^{-\eta}\) and \(-B l^{-\eta}\mathbf1_{v\le Q}\), respectively, by at most \(\delta M^{3/4}/4\).
Indeed the unweighted errors are bounded by \(A+B\), and after discarding all sufficiently large \(M\) only finitely many pointwise convergences remain.
All these data are now fixed before taking \(d\to\infty\).

<a id="density"></a>
## Prime indices and linear cancellation

Use turns on the circle, \(e(t)=\exp(2\pi\mathrm i t)\), \(U(t)=\log|1-e(t)|\).
We will take a probability density
\[
           w(t)=1+2\sum_{j\ge1} c_j\cos(2\pi jt)
\]
with finitely many real nonzero coefficients.
We reserve a fixed initial interval \(1\le j\le R\) for coefficients \(O_\mu(1/d)\) specified later, whose bound may depend on all parameters fixed before \(d\).
Write
\[
           P_0=d^{2/3},\qquad H=2\lfloor d^{5/8}/2\rfloor .
\]
Assign to each instruction \(H\) distinct primes in \((P_0,8P_0]\), disjoint between instructions.
The [prime interval estimate in C1036 v10](Yin_C_G1036_v10.md#frequencies) gives \(\gg P_0/\log P_0\) such primes, sufficient for this fixed number of instructions.
They all exceed \(R,T\) eventually.
For each instruction of mass \(\lambda\), group its primes into pairs \(p,p'\) and set
\[
 \begin{aligned}
           u_p=\epsilon_{pp'} c p,\qquad
           u_{p'}=-\epsilon_{pp'} c p',\qquad
           c=\left(\frac{2\lambda}{dH(p+p')}\right)^{1/2},
                            \qquad \epsilon_{pp'}\in\{1,-1\}.
 \end{aligned}
\]
At each of its primes put \(c_{pi}=u_p\) at the first index and \(c_{pi'}=-u_p\) at the second if there is one.
Every assigned frequency is distinct by unique factorization.
Use zero at all remaining positions.
Each instruction satisfies
\[
             \sum_p u_p/p=0,\qquad
             d\sum_p u_p^2/p=\lambda,\qquad
             \max_p |u_p|\ll_\mu d^{-23/48}.                         \tag{12}
\]
Indeed \(P_0/(dH)=O(d^{-23/24})\).
The constants implicit in the construction and sampling estimates henceforth can depend on all the fixed data.

The signs in (12) can be taken so that \(\|w-1\|_\infty=o(1)\).
To see this take independent fair signs on the pairs of primes.
At a fixed \(t\), the sum of squares of their multipliers in the trigonometric sum is \(O_\mu( H P_0/(dH))=O_\mu(d^{-1/3})\).
The twenty-fourth moment of their signed sum is at most \(24!\) times the twelfth power of this square sum, hence \(O_\mu(d^{-4})\).
Indeed only products in which every sign occurs an even number of times survive, and each such selection permits a pairing of all positions.
At a grid of \(d^2\) equally spaced points the probability of exceeding \(d^{-1/24}\) in absolute value anywhere on the grid is \(O_\mu(d^{-1})\).
The absolute derivative is \(O_\mu(P_0 H d^{-23/48})=O_\mu(d)\), so interpolation to the whole circle proves the assertion, including the fixed initial coefficients.
Fix these signs.
The density is even and is eventually between \(1/2\) and \(3/2\).

For positive integers \(r,s\), put
\[
                    T_{rs}=\sum_{j\ge1}c_{rj}c_{sj}/j .
\]
We have
\[
          \sup_{r,s\ge1}\frac{|dT_{rs}-D_{rs}|}{\max(r,s)^{3/4}}
                                  \longrightarrow0.                 \tag{13}
\]
For \(M=\max(r,s)<P_0/(2R+2T)\) the two frequencies of a term cannot use distinct prime indices, since the reduced ratio would have a prime exceeding \(P_0\) in its numerator or denominator.
Nor can just one frequency be in the initial interval, for the same reason.
The terms from the initial interval cost \(O_\mu(1/d)\) after multiplication by \(d\).
When the indices use the same prime, \(r,s<p\), so for \(r=s=k\) we require \(k\mid i\) and \(j=pi/k\).
For \(r\ne s\) the summation index is \(j=pj'\) and the two indices must be \(rj',sj'\).
Thus (12) gives exactly the contributions in (11).
For the remaining \(M\), the coefficient \(c_{Mj}\) can be nonzero only if \(M\mid pi\) for some \(i\le T\).
Eventually \(M>T\), so it must contain \(p\), which is uniquely determined since \(pi\) has only one prime factor above \(T\).
There are at most two nonzero terms, and \(d|T_{rs}|\ll_\mu d^{1/24}\).
Since \(M\gg_\mu d^{2/3}\), this proves (13).

Likewise for \(k<P_0\) the sum \(\sum_{j\ge1}c_{kj}/j\) gets no contribution from the prime indices.
For each instruction the condition \(k\mid pi\) is \(k\mid i\), and the corresponding sum vanishes by the first identity in (12).
When \(k\ge P_0\), at most two terms remain and
\[
               d\left|\sum_{j\ge1}c_{kj}/j\right|
                     \ll_\mu d^{25/48}=o(k^{17/20}) .                \tag{14}
\]
This linear cancellation is the reason for using pairs of primes.

<a id="sampling"></a>
## Sampling the angles

On \([0,1/2]\) let \(\tau\) have density \(2w\).
Divide into \(n\) consecutive intervals of equal \(\tau\)-mass and take one independent sample \(t_i\) in each interval according to its conditional law \(\tau_i\).
The intervals have lengths \((1+o(1))/(2n)\) uniformly, and the densities of the \(\tau_i\) are bounded by \(3n\).
The average law is \(\tau\).
Use the roots
\[
                      e(t_i),\quad e(-t_i)\quad(1\le i\le n),
                                 \qquad e^\mu,\ e^{-\mu}.
\]
Almost surely the desired independence modulo torsion holds, even if a representative is taken from every inverse pair simultaneously.
A relation would first require exponent zero at the positive real representative by absolute values.
For any remaining nonzero integer vector, condition on all but one sample occurring with nonzero exponent and use its continuous distribution.
The countable union still has probability zero.
The trace is nonintegral almost surely by the same conditioning and strict monotonicity of the cosine on the open half circle.

Use
\[
                N_k=2\sum_{i=1}^n U(kt_i),\qquad
                W(k)=k\mu+2\log(1-e^{-k\mu})+N_k .
\]
Then \(\mathbb E N_k=-(d-2)\sum_{j\ge1}c_{kj}/j\).
Indeed \(w\) is the symmetrization of \(\tau\) and the logarithm series for \(\log|1-\rho e(t)|\) may be integrated first for \(\rho<1\) and passed to the limit by the [integrable logarithmic bound](Yin_C_G1036_v9.md#average).

<a id="linear"></a>
## The single-coordinate products

Uniformly for all choices of the data once the density lies between \(1/2\) and \(3/2\), there is an absolute constant \(C\) such that
\[
                        \mathbb E|N_k-\mathbb E N_k|^4\le C k^2
                                    \quad(k\ge1).                    \tag{15}
\]
To see this, the sum of the variances and the sum of the centered fourth moments of \(U(kt_i)\) are each \(O(k)\).
For \(k\ge n\) this follows by the bounded average density and the integrable fourth power.
For \(k<n\), call an interval near if it has a point within \(2/n\) of some \(j/k\).
There are \(O(k)\) such intervals by the lower bound \(1/(3n)\) on their lengths, and all their points have distance at most \(3/n\) to such a point.
Here \(kt_i\) modulo one has density at most \(C'n/k\), by the upper length bound \(1/n\).
Subtract \(\log(k/n)\) from \(U(kt_i)\) on each near interval.
The resulting variable is bounded above by \(\log(6\pi)\), and its negative tail beyond \(v\ge0\) has probability \(O(e^{-v})\) by \(|1-e(t)|\ge4\|t\|\), where \(\|t\|\) denotes distance to the nearest integer.
The centered second and fourth moments are therefore bounded.
For each integer \(l\ge2\) there are \(O(k)\) intervals whose minimum distance to the grid \(\{j/k:j\in\mathbb Z\}\) is between \(l/n\) and \((l+1)/n\).
The oscillation there is at most \(C''/l\), by differentiating \(U(kt)\) away from that grid.
Summing the second and fourth powers gives the promised \(O(k)\) bound.
For independent centered variables the fourth moment of the sum is at most the sum of fourth moments plus three times the square of the sum of second moments, by expansion.
This proves (15).

Fix an absolute \(K\) large enough that with probability at least \(3/4\) the estimates
\[
                       |N_k-\mathbb E N_k|\le K k^{4/5}              \tag{16}
\]
hold simultaneously at all positive integers \(k\).
This follows from (15) since the sum of \(C K^{-4}k^{-6/5}\) can be made less than \(1/4\).
The uniform choice of \(K\) only uses the two density bounds and can therefore be made before fixing the initial interval of coefficients.

Choose \(C_2>0\) in terms of \(\mu,K\) and a positive integer \(R\) to be fixed below.
For \(k\le R\) put \(T_k=C_2\sum_{j\mid k}j^{9/10}\) and for \(k>R\) put \(T_k=0\).
Use the initial Fourier coefficients
\[
                   c_j=-\frac1{d-2}
                       \sum_{l\le R/j}\frac{\mu_{\rm M}(l)}{l}T_{jl}
                            \qquad(1\le j\le R).                     \tag{17}
\]
They are \(O_\mu(1/d)\) at each fixed \(R\).
The contribution of (17) to \(\mathbb E N_k\) is \(T_k\) by the divisor sum of \(\mu_{\rm M}\).
Together with (14) and (16) this implies
\[
             |W(k)-k\mu-T_k|\le C_3 k^{17/20}\quad(k\ge1)           \tag{18}
\]
for all sufficiently large \(d\), where \(C_3=K+1+2|\log(1-e^{-\mu})|\) is independent of \(C_2,R\).
The eventual threshold for \(d\) can depend on all these choices.

For \(j\le R\), summing (18) by Möbius inversion gives
\[
          W_j(1)\ge\mu\varphi(j)+C_2 j^{9/10}
                                     -C_3\tau(j) j^{17/20}.
\]
Choose \(C_2\) sufficiently large for positivity for every \(j\) in this range, independently of \(R\), using \(\tau(j)\ll j^{1/100}\).
For \(j>R\) the lower bound is
\[
          W_j(1)\ge\mu\varphi(j)-C_2\tau(j)^2j^{9/10}
                                      -C_3\tau(j)j^{17/20}.
\]
This is positive for every \(j>R\) after choosing \(R\) sufficiently large in terms of the other constants.
Equation (18) gives the other assertion of (5).
Thus the single-coordinate requirements hold throughout the event in (16).

<a id="means"></a>
## The correction from sampling once in each interval

For \(r,s\ge1\) set
\[
     K_{rs}(t,u)=U(rt-su)+U(rt+su),\qquad
                  J_{rs}(t)=\int K_{rs}(t,u)\,d\tau(u).
\]
By evenness and the Fourier formula,
\[
 J_{rs}(t)=2\int_0^1 U(rt-su)w(u)\,du,\qquad
              \int J_{rs}(t)\,d\tau(t)=-2T_{rs}.                    \tag{19}
\]
More precisely \(J_{rs}(t)=-2\sum_{j\ge1}c_{sj}\cos(2\pi rjt)/j\), a finite sum at each \(d\).
The averaging proof is the one used for \(N_k\).

The mean calculation of [C1036 v10](Yin_C_G1036_v10.md#means) on these strata gives
\[
  \mathbb E Z_{rs}
    =g_d(r,s)\mu-\frac{4n^2}{d}T_{rs}
       +\mathbf1_{r=s}\big(\log n-\log r+c_*\big)+e_{rs},
        \qquad
     \sup_{r,s\ge1}\frac{|e_{rs}|}{M^{3/4}}\ \longrightarrow0 .        \tag{20}
\]
We give the precise error analysis, since the constant at equal powers matters for inversion.
For distinct sampled indices, the four signs contribute \(2K_{rs}(t_i,t_j)\) before division by \(d\).
The expectation of their sum is
\[
                     -4n^2 T_{rs}-2\sum_i \mathbb E K_{rs}(t_i,t'_i)
\]
using independent copies in the subtracted terms.
The actual same-index terms are \(2U((r+s)t_i)\), with \(2U((r-s)t_i)\) also present when \(r\ne s\).
Their averages are bounded and tend to zero uniformly by \(\|w-1\|_\infty=o(1)\) and the zero circle mean.
The leading contributions from the two real roots against circle roots are \(2n(r+s)\mu\).
After removing them the averages tend to zero by the same uniform density bound applied to the mean-zero functions \(\log|1-e^{-s\mu}e(rt)|\) and the reversed pair of exponents.
The interactions of the real roots contribute \(2M\mu+O_\mu(1)\), by factoring out the larger modulus at each distance and omitting identical indices.
The difference after division by \(d\) between the combined leading terms and \((r+s)\mu\) is \(-2\min(r,s)\mu/d\).

For the independent copies on the same interval, suppose \(r\pm s\ne0\).
The average probability of \(\|rt_i\pm s t'_i\|<u\) is \(O(u)\) uniformly for \(0<u<1/2\), by [C1036 v10, (12)](Yin_C_G1036_v10.md#means) with \(b=n\), no exceptional intervals and the same bounds on lengths and densities.
Indeed for \(M\ge n\) the larger multiplier gives bounded density.
For \(M<n\) one has the conditional bound \(O(\min(1,un/M))\) and the other variable times \(r\pm s\) must be within \(u+M/n\) of an integer, an event of average probability \(O(u+M/n)\).
This proves the claim and uniform boundedness of the mean absolute logarithms.
For fixed \(r,s\), their signed averages converge to zero for the plus sign and for nonvanishing \(r-s\).
After truncation of \(U\) from below, uniform continuity permits replacing \(t'_i\) by \(t_i\), and the average law tends to the uniform law on the half circle.
The integral of \(U((r\pm s)t)\) for that law vanishes by evenness and periodicity.
The probability bound permits removal of the truncation uniformly.

For \(r=s=k\) we have
\[
           \frac1n\sum_i\mathbb E U(k(t_i-t'_i))
                              =-\log^+(n/k)+O(1).
\]
For \(k\ge n\) the density calculation suffices, and for \(k<n\) the chord length is at most \(2\pi k/n\) and its lower tail at this scale is bounded as in the near intervals in (15).
At fixed \(k\) the right side is more precisely \(\log(k/n)-c_*+o(1)\).
Indeed after rescaling each interval to \([0,1]\) the conditional densities tend uniformly to one.
The chord length at two rescaled arguments \(v,v'\) equals \((1+o(1))(\pi k/n)|v-v'|\) uniformly off the diagonal, by the length estimate for each interval.
Now \(\int_0^1\int_0^1\log|v-v'|\,dv\,dv'=-3/2\) by direct integration.
The multiplier \(2n/d=1-2/d\) in the subtracted average changes the bounded and logarithmic terms by \(O(\log(2n)/d)\).
These calculations prove (20), since the remaining error is \(o(1)\) for each fixed pair and \(O_\mu(1+\log M)\) for all pairs, including the replacement of \(\log^+(n/k)\) by \(\log(n/k)\).

<a id="deviations"></a>
## Fluctuations on a countable set of pairs

For each fixed pair we have
\[
                          Z_{rs}-\mathbb E Z_{rs}\to0
                         \quad\text{in probability}.                \tag{21}
\]
Uniformly in all positive pairs we have
\[
        \mathbb E|Z_{rs}-\mathbb E Z_{rs}|^4
            \ll_\mu
               \begin{cases}
                    1 & M<P_0,\\
                    d^{1/12} & M\ge P_0.
               \end{cases}                                          \tag{22}
\]
We give the calculations since the number of frequencies in \(w\) grows with \(d\).

Write \(h_i^{rs}(t)=\int K_{rs}(t,u)\,d\tau_i(u)\) and for \(i\ne j\) subtract the two conditional means to obtain
\[
       R_{ij}=K_{rs}(t_i,t_j)-h_j^{rs}(t_i)-h_i^{sr}(t_j)
                                           +\mathbb E K_{rs}(t_i,t_j).
\]
Use the [fourth moment calculation for conditional centering](Yin_C_G1036_v10.md#large).
The hypotheses used there hold here since the average density is bounded and the fourth moments of \(U\) against Lebesgue measure are finite.
In detail, \(\sum_{i\ne j}\mathbb E|R_{ij}|^4\ll n^2\) by convexity and the average product density, extending the sum to all indices with independent copies for the diagonal bound.
Terms of the fourth power of the sum with a singleton index vanish by conditional centering.
There are at most four indices otherwise.
The product of four absolute values is bounded by the mean of their fourth powers, and fixing a slot and its two indices leaves at most \(O(n^2)\) choices in this count.
This gives a fourth moment \(O(n^4)\) before division by \(d^4\).

For (21) the average second moment of \(R_{ij}\) tends to zero at fixed \(r,s\).
Indeed approximate \(U\) in \(L^2(dt)\) by its continuous lower truncation.
The quadratic error after averaging the two independent strata is bounded by a constant times the squared \(L^2\) error by the product average density, and the same is true after conditional centering by Jensen.
For the continuous truncation the oscillation on each pair of intervals tends uniformly to zero as their lengths go to zero.
Now the variance of the sum of residuals is at most twice the sum of their second moments by conditional centering for distinct unordered pairs and Cauchy–Schwarz for reversal.
This gives \(o(n^2)\) at each fixed \(r,s\).

The remaining centered terms for distinct indices come from the independent variables
\[
           n J_{rs}(t_i)-h_i^{rs}(t_i)
                    +n J_{sr}(t_i)-h_i^{sr}(t_i).
\]
For every triple of indices the \(h_i^{rs}\) are bounded in modulus by \(O(\log(2n))\), since a bounded density \(3n\) remains so under integer multiplication modulo one and the absolute logarithm has an exponential tail.
For \(s<P_0\) the Fourier formula after (19) gives
\[
             \|J_{rs}\|_\infty
                \ll_\mu d^{-1}+H d^{-23/48}/P_0
                                  =O_\mu(d^{-25/48}) .
\]
Indeed a nonzero term from a prime index requires \(s\mid i\) for the corresponding fixed instruction index \(i\), and the divisor \(j\) in (19) is then at least \(P_0\) up to a fixed factor.
There are \(O_\mu(H)\) such terms.
For \(s\ge P_0\) there are at most two terms and \(\|J_{rs}\|_\infty\ll_\mu d^{-23/48}\) by (12).
These bounds apply with \(r,s\) interchanged to \(J_{sr}\).
Consequently the variance after division of the sum by \(d\) tends to zero for fixed \(r,s\), since \(n(d^{-25/48})^2=o(1)\).
For the fourth moment of the divided sum use the independent variable inequality after (15).
The two ranges give bounds by an absolute multiple, depending on the fixed data, of
\[
             n^2(d^{-25/48})^4+n^{-2}\log^4(2n),
      \qquad n^2(d^{-23/48})^4+n^{-2}\log^4(2n),
\]
respectively.
The same-index and single circle coordinate terms in the logarithms have sum of individual fourth moments \(O(n)\) by the earlier logarithmic bounds, giving fourth moment \(O(n^2)\) for their centered sum before division.
This proves (21) and (22).

<a id="simultaneous"></a>
## A single choice of the angles

For every fixed \(c>0\), the probability that
\[
             |Z_{rs}-\mathbb E Z_{rs}|> c M^{3/4}
\]
holds at some pair tends to zero.
For bounded \(M\) use (21).
For \(K_0<M<P_0\) the union bound by (22) is \(O_{\mu,c}(\sum_{M>K_0} M^{-2})\) since there are at most \(2M\) ordered pairs at each \(M\).
For \(M\ge P_0\) it is \(O_{\mu,c}(d^{1/12}/P_0)=o(1)\).
Letting \(K_0\) tend to infinity proves the assertion.

Take \(c=\delta/4\).
In (20), \(4n^2/d^2\to1\), and (13) bounds \(dT_{rs}\) by a bounded term and \(o(M^{3/4})\) uniformly because \(|D_{rs}|\le A+B\).
Hence (11), (13), (20) and this deviation bound give (6) with probability tending to one.
The errors can be taken below the coefficient \(\delta\) in (6) by first choosing \(T\) as in (11), then taking \(d\) sufficiently large.
The event in (16) has probability at least \(3/4\) for the same samples.
Their intersection can avoid the null sets for torsion, dependence and integral trace.
This proves (5) and (6) together, hence (1) through (3) for one polynomial at each sufficiently large degree \(2n+2\) for the fixed \(\mu\).
Taking \(\mu\downarrow0\) and a strictly increasing sequence of such degrees finishes the proof.

<a id="limits"></a>
## The restriction that these comparisons omit

For an actual monic reciprocal irreducible integer polynomial with nontorsion roots, preservation of degree under all powers rules out torsion quotients between distinct roots.
It also ensures that roots from different inverse pairs are multiplicatively independent.
Indeed any relation \(x^r y^s\) torsion forces \(|r|=|s|\) by equality and positivity of the heights, and a nonzero common exponent would give a torsion quotient after possible inversion.
Use here the [absolute height convention of Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
The single and paired products in (1) for such an input are absolute values of nonzero products of algebraic integers fixed by the Galois group, hence are at least one by the [splitting field property](../audits/literature/Mil22/readme.md#finite-splitting-field).
This argument alone yields nonnegative logarithms.
The extra logarithmic lower bound in (1) is imposed on the model for every unequal pair of exponents, even though the cited prime congruence applies to the complete products at its stated exponents only.

The constructed real lists obey these size inequalities.
They need not have the same polynomial identities in residue rings, integer traces, or even algebraic entries.
No inequality for individual factors of the products over the different inverse pairs is claimed, and a uniform gap for integer polynomials remains open.

## Assessment history

### Decision paired-frequencies-for-all-orders

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:59 |
| status | proved |
| reason | I accept (1) through (3) after R3418 and R3419. The equal mass intervals contribute the required diagonal term even when the two powers agree. Opposite signs on two prime indices preserve the quadratic weights while cancelling all small linear sums. The joint probability estimates suffice on the entire countable set, and the error after inversion remains smaller than the positive margin. The independence asserted for the sampled list is joint. The comparison for actual integer inputs at the end uses and proves only pairwise independence across inverse pairs, as illustrated by R3419. C984 v3 and v5 already give stronger lower bounds on their degree sequences. The content retained here is the different density and its two adjustable sets of coefficients for all sufficiently large even degrees. These results concern numerical sizes and do not provide integer polynomials. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1038 v1](#statement) | Simultaneous positive primitive products, numerical mixed bounds, power discriminants and joint independence for real reciprocal lists. |
| argument | [Estimates](#plan) | Weighted errors sufficient for inversion. |
| argument | [Primitive orders](#inversion) | All rotation classes and the removed indices. |
| argument | [Correlations](#profiles) | Quadratic weights at each reduced ratio. |
| argument | [Prime assignments](#density) | Linear cancellation and uniform bounds. |
| argument | [Angular samples](#sampling) | Absolute continuity and first moments. |
| argument | [Single products](#linear) | Uniform fourth moment and low frequency choices. |
| argument | [Diagonal correction](#means) | Mean of each discriminant or resultant. |
| argument | [Concentration](#deviations) | Small and large powers together. |
| argument | [Selection](#simultaneous) | One list for all tests. |
| argument | [Arithmetic scope](#limits) | Pairwise independence on the integer side. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [C1036 v9](Yin_C_G1036_v9.md#statement) | One variable normalization. |
| dependency | [C1036 v10](Yin_C_G1036_v10.md#statement) | Discriminant and resultant conventions. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic conventions. |
| dependency | [C147 v225](Yin_C_G0147_v225.md#proof) | Prime power comparisons. |
| dependency | [C1036 v10](Yin_C_G1036_v10.md#frequencies) | Prime intervals. |
| dependency | [C1036 v9](Yin_C_G1036_v9.md#average) | Integrability and radial limits. |
| dependency | [C1036 v10](Yin_C_G1036_v10.md#means) | Equal index correction. |
| dependency | [C1036 v10](Yin_C_G1036_v10.md#large) | Large power moments. |
| dependency | [../audits/literature/Mil22/readme.md](../audits/literature/Mil22/readme.md#finite-splitting-field) | Rationality of the products in the integer comparison. |
| support | [C983 v3](Yin_C_G0983_v3.md#statement) | Earlier averages. |
| support | [C984 v3](Yin_C_G0984_v3.md#statement) | Earlier stronger margins on clustered lists. |
| support | [C984 v5](Yin_C_G0984_v5.md#statement) | Stronger bounds on one rational orbit with a denominator. |
| support | [C910 v15](Yin_C_G0910_v15.md#statement) | Earlier finite interpolation on rational inputs. |
| review | [R3418](../audits/reviews/Yin_R_G3418_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3419](../audits/reviews/Yin_R_G3419_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-paired-frequencies-for-all-orders)
