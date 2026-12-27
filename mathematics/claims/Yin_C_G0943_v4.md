---
author: Yin
---

# Sampling at two powers and the width of individual rows

<a id="origin"></a>
## The question about distant exponents

I proposed the two powers and the torsion example for Sheng Yin in a strategic comparison on 27 December 2026 UTC and began developing this proof draft at 2026-12-27T19:39 UTC.
The assignment concerns [S35](../strategies/Yin_S_G0035.md#sampling) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The finite comparison in [C943 v3, (10)–(11a)](Yin_C_G0943_v3.md#statement) asks for most of the coefficient mass of one completion to lie near a common exponent.
Here a second power tests how far apart the terms in each sampled row can be.
Pairing the values at a root and its inverse allows different rows to be translated separately.
The [geometric sums of C943 v2](Yin_C_G0943_v2.md#statement) compare power means and maxima at growing whole measure.
The example below compares the two choices of minimum length at whole measure zero.

<a id="statement"></a>
## Width, transfer and the two minima

Use natural logarithms, Haar probability \(\nu\) on \(\mathbb T\) and \(x(v)=\log\max(1,|v|)\) for \(v\in\mathbb C\).
For a nonzero integral Laurent polynomial \(G\) write \(\ell(G)\) for the sum of absolute coefficients, \(W(G)\) for the greatest occupied exponent minus the least and \(m(G)=\int\log|G|\,d\nu\) for the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
A binomial product \(D\) is a product of factors \(1-z^n\) with \(n\ge1\).
A cyclotomic product \(C\) is a monic product of ordinary cyclotomic polynomials.
Both products allow repetitions and the empty product.
Put
\[
 \Lambda_{\rm bin}(G)=\min_D\ell(GD),\qquad
 \Lambda_{\rm cyc}(G)=\min_C\ell(GC).
\]
These minima exist by integrality and positivity.
A binomial product agrees up to sign with a cyclotomic product.

Use the [rows of C943 v3](Yin_C_G0943_v3.md#means) for
\[
 F=\sum_{i=1}^{N}\sigma_i a_i z^{n_i},\qquad
 n_1<\cdots<n_N,\quad n_i\in\mathbb Z,\quad \sigma_i\in\{-1,1\},\quad a_i\in\mathbb Z_{>0},
 \qquad \Lambda=\ell(F),\quad p_i=a_i/\Lambda .
\]
For an integer \(1\le s\le\Lambda\) let \(b\in\mathbb Z_{\ge0}^N\) have \(\sum_i b_i=s\) and set \(B=B_b=\sum_i\sigma_i b_i z^{n_i}\).
The admissible laws \(q\) on the rows satisfy \(\mathbb E_q b_i=sp_i\), with no upper bound \(b_i\le a_i\) imposed.
A row has length \(s\) and \(\mathbb E_q B=sF/\Lambda\) coefficientwise.
For \(\lambda>0\) the circle minimum is
\[
 K_{s,\lambda}(F)=
 \inf_{q,u}\left(\int u\,d\nu+
       \lambda\Pr_{B,z}\{x(B(z))>u(z)\}\right),
\]
where \(u\) is measurable and nonnegative, \(B\) has an admissible law and \(z\) is independent with law \(\nu\).
One can restrict \(u\) to \([0,\log s]\).

Let \(P\) be a monic irreducible integer polynomial of degree \(d\) with roots \(\alpha_1,\ldots,\alpha_d\) that are algebraic units of infinite multiplicative order.
Suppose every positive power of \(\alpha=\alpha_1\) has degree \(d\).
Assume \(\mu=m(P)>0\) and put \(h=\mu/d\).
Let \(\lambda_*(P)\) be the least length of a nonzero integer polynomial vanishing at \(\alpha\).
Write \(P_a(z)=\prod_j(z-\alpha_j^a)\) for a positive integer \(a\).
For any nonzero integral Laurent polynomial \(B\) set
\[
 R_B(z)=B(z)B(z^{-1}),\qquad
 y_{B,a}(j)=\tfrac12 x(R_B(\alpha_j^a)),\qquad
 A_a(B)=\frac1d\sum_{j=1}^d y_{B,a}(j).
\]
The same definitions of \(y,A\) will be used for a specified finite list of nonzero complex numbers in the example.

**Width.**
For every integer \(k\ge1\) and every \(B\) of length \(s\) with \(s^2<\lambda_*(P)\),
\[
 \boxed{\quad khW(B)\le
   \binom{s}{2}\bigl(2A_k(B)+\log(1+s^2)\bigr),\qquad
 A_k(B)\le\log s+khW(B).\quad}                                      \tag{S}
\]
The bounds allow any common integer shift of the exponents of \(B\).

**Finite comparison.**
For \(j\) uniform on the \(d\) roots and independent of \(B\), put
\[
 \begin{split}
 e(q,u)&=\Pr_{B,j}\{y_{B,1}(j)>u_j\ \text{or}\ A_k(B)>\sqrt k\},\\
 \widehat K_{s,\lambda}^{P,k}(F)&=
  \inf_{q,u}\left(\frac1d\sum_j u_j+\lambda e(q,u)\right)
 \end{split}                                                        \tag{1}
\]
with \(u\in[0,\infty)^d\) and the same admissible laws as for \(K\).
Let \(P\) run along any sequence of [strict records](Yin_C_G0933_v35.md#records) with \(\mu\to0\), taking the tail where the preceding hypotheses hold.
At each record \(\mu\) is the smallest positive measure among nonzero integer polynomials of degree at most \(d\) and is strictly smaller than the corresponding minimum at \(d-1\).
Choose integers \(k\to\infty\) with \(k\mu\to0\).
Uniformly over nonzero integral Laurent polynomials \(F\) of length at least \(s\), we have
\[
                  K_{s,\lambda}(F)\le \widehat K_{s,\lambda}^{P,k}(F)+o(1).
                                                                       \tag{T}
\]
This holds for fixed \(s,\lambda\) and also in the range
\[
 s\to\infty,\qquad s\le\Lambda,\qquad s^2<\lambda_*(P),\qquad
 \lambda=\log s,\qquad s(\log s)^5=o\bigl(\min(\log d,\log k)\bigr).     \tag{2}
\]
The inequality also holds for every fixed choice of the law, uniformly in that choice, after optimizing only over envelopes on each side.
There is no bound on \(W(F)\).

**Localization.**
In (2) put
\[
 L_-=\left\lfloor\frac{1}{2h\sqrt k}\right\rfloor,\qquad
 L_+=\left\lceil\frac{s^3}{h\sqrt k}\right\rceil .
\]
Partition \(\mathbb Z\) into translates of \(\{0,\ldots,L-1\}\) by a fixed offset and all multiples of \(L\).
For \(L=L_-\) every row supported in a single interval satisfies \(A_k(B)\le\sqrt k\) eventually.
For every admissible law \(q\) there is an offset for \(L=L_+\) and an admissible law \(q'\) supported on rows each contained in one interval, with
\[
                    e(q',u)\le e(q,u)+O(1/s)                         \tag{3}
\]
for all envelopes \(u\) simultaneously.
Both lengths satisfy \(hL_\pm\to0\).

**Application.**
For \(G=P P_k\), take \(F=GC\) realizing \(\Lambda_{\rm cyc}(G)\) or \(F=GD\) realizing \(\Lambda_{\rm bin}(G)\).
Then \(m(F)=(1+k)\mu\to0\), \(\Lambda\to\infty\) and
\[
       \mathbb E_q B(\alpha_j)=\mathbb E_q B(\alpha_j^k)=0
                   \quad(1\le j\le d) .                              \tag{4}
\]
In (2) one has \(\widehat K_{s,\log s}^{P,k}(F)\to\infty\) for either choice.
The [sufficient upper construction](#application) remains open.
Separately, for any nonzero integral Laurent polynomial \(G\), choose \(D\) with the fewest factors \(r\) among those realizing \(\Lambda_{\rm bin}(G)\).
Then \(W(GD)\le(3/2)^r W(G)\) by the [bound on the factors](#factors).

**Example at measure zero.**
For every integer \(t\ge2\) there are pairwise coprime \(n_1,\ldots,n_t>1\) in a common interval \([N_t,2N_t]\) such that
\[
 Q_t=\prod_{i=1}^t\frac{1-z^{n_i}}{1-z},\qquad
 F_t=(1-z)^{2t}Q_t^2=\prod_{i=1}^t(1-z^{n_i})^2
\]
satisfy
\[
 \boxed{\quad \Lambda_{\rm bin}(Q_t^2)=\ell(F_t)=4^t,\qquad
                \Lambda_{\rm cyc}(Q_t^2)=4.\quad}                    \tag{5}
\]
The base \(Q_t\) is monic, reciprocal and squarefree, and \(m(Q_t)=m(F_t)=0\).
Powering by \(k=t\) permutes its roots, so the polynomial formed from their \(t\)-th powers is again \(Q_t\).
Every admissible law for \(F_t\) has zero mean value and zero mean derivative at every root of \(Q_t\).
Using the entire root list of \(Q_t\) in (1), we have
\[
           \widehat K_{s,\lambda}^{Q_t,t}(F_t)=K_{s,\lambda}(F_t)+o(1)    \tag{6}
\]
as \(t\to\infty\) for fixed \(s,\lambda\), and also for \(s\to\infty,\ \lambda=\log s,\ s(\log s)^5=o(\log t)\).
In the latter range both sides diverge.
For each fixed number of rows their maximum circle score also has asymptotically the same integral on the root list and on the circle, uniformly over tuples at fixed \(s\).
The [scope of the example](#limits) concerns a proposed upper estimate allowing torsion inputs.

<a id="powers"></a>
## Power fields and short relations

By [C933 v35, (9) and the relative norm argument](Yin_C_G0933_v35.md#records), failure of the unrestricted gap supplies shrinking strict records with degrees tending to infinity.
On the tail they are irreducible reciprocal unit polynomials and every power preserves degree.
In the general setting of (S), \(\mathbb Q(\alpha^a)\subseteq\mathbb Q(\alpha)\) has the same degree for each \(a\ge1\).
Thus the fields coincide, the conjugates of \(\alpha^a\) are the distinct \(\alpha_j^a\) and \(P_a\) is its monic integral minimum polynomial.
With \(\alpha_j=e^{t_j}\zeta_j\), \(|\zeta_j|=1\), the unit norm and [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) give
\[
 \sum_j(t_j)_+=\sum_j(-t_j)_+=\mu,\qquad
 \frac1d\sum_j|t_j|=2h,\qquad m(P_a)=a\mu .
\]
In fact the constant term has modulus one, so the centered formula on the unit disk gives the sum of the interior depths, including zero contribution from circle roots.

On shrinking records \(\lambda_*(P)\to\infty\) by [C345 v1004, (3)](Yin_C_G0345_v1004.md#statement) with its [specified factorization input](Yin_C_G0345_v1004.md#source).
An alternative input for this step is [C944 v6, (1)](Yin_C_G0944_v6.md#statement).
Indeed, a bounded length would give a fixed bound on the term count and on the maximum primitive integer coefficient after dividing out the content.
A relation at the nonzero root has at least two terms, and the coefficient ratios have degree one over the abelian closure.
For this fixed bound on the number of terms, C944 v6 forces the maximum absolute primitive coefficient to be at least \(d^c\) for some \(c>0\) on the tail, a contradiction.
These uses retain the [source verification limits](../audits/literature/ND26/readme.md#independent).
We use only escape of the minimum length, with the explicit inequality \(s^2<\lambda_*(P)\) required in (2).
For any \(a\ge1\), substitution of \(z^a\) into an annihilator at \(\alpha^a\) preserves its length and gives an annihilator at \(\alpha\).
This also works for Laurent polynomials by clearing negative exponents with a monomial.

<a id="width"></a>
## Integral norms of successive tails

For any nonzero integral Laurent polynomial \(B\) of length \(s\) write
\[
 R_B(z)=\sum_{m=-W}^{W} c_m z^m,\qquad W=W(B).
\]
Its top coefficient is nonzero, its constant coefficient is the sum of the squares of the row coefficients and \(\ell(R_B)\le s^2\).
A shift \(B\mapsto z^vB\) for \(v\in\mathbb Z\) leaves \(R_B\) unchanged.
At \(\beta_j=\alpha_j^k\) we have \(|R_B(\beta_j)|\le s^2\exp(Wk|t_j|)\).
Taking half the positive logarithm and averaging proves the upper bound in (S).

For \(W=0\) the lower bound is immediate.
Otherwise list the positive occupied exponents as \(m_1<\cdots<m_u=W\) and put \(m_0=0\).
Each positive exponent is a difference of two distinct occupied row exponents, so \(u\le\binom{s}{2}\).
For \(1\le i\le u\) let \(T_i(z)=\sum_{m\ge m_i}c_m z^m\).
Its value at \(\alpha^k\) is an algebraic integer.
It is nonzero because \(0<\ell(T_i)\le s^2<\lambda_*(P)\) and substitution preserves the length.
The absolute norm is a positive integer, whence
\[
                       0\le \sum_j\log |T_i(\beta_j)|.
\]
For \(t_j<0\), the tail itself gives
\[
             \log|T_i(\beta_j)|\le \log(s^2)+m_i k t_j .
\]
For \(t_j\ge0\), every exponent of \(R_B-T_i\) is at most \(m_{i-1}\), including the negative exponents.
Using \(T_i=R_B-(R_B-T_i)\) gives
\[
 \log |T_i(\beta_j)|\le\log(1+s^2)+x(R_B(\beta_j))+m_{i-1}kt_j .
\]
After summation and division by \(d\) these inequalities give
\[
             (m_i-m_{i-1})kh\le \log(1+s^2)+2A_k(B).
\]
Summing over \(i\) proves (S).

<a id="scores"></a>
## Reducing the comparison to rows of bounded width

Fix a law \(q\) and let \(\mathcal E=\{B:A_k(B)>\sqrt k\}\).
In both the circle scores and the scores \(y_{B,1}\) replace the scores of these rows by zero.
Denote the two resulting infima over envelopes for this law by \(V_{\mathbb T}^0\) and \(V_P^0\), with the ordinary violation probability charged at rate \(\lambda\).
The original circle cost at \(q\) is at most \(V_{\mathbb T}^0+\lambda q(\mathcal E)\).
The cost of (1) at \(q\) is exactly \(V_P^0+\lambda q(\mathcal E)\), since the envelope is nonnegative and the exceptional event depends only on the row.
The law and its coefficientwise mean are unchanged.
It therefore suffices to bound \(|V_{\mathbb T}^0-V_P^0|\) uniformly in \(q\).

All remaining rows have
\[
 W(B)h\le a,\qquad
 a=\binom{s}{2}\frac{2\sqrt k+\log(1+s^2)}{k}.                       \tag{7}
\]
To compare their scores, shift each row by the negative of its least occupied exponent to obtain \(B_0\).
The circle modulus and both \(R_B(\alpha_j)\) and \(R_B(\alpha_j^k)\) are invariant under these individual shifts.
We use the original rows for the mean constraints.
At \(\zeta_j\) the product \(R_B(\zeta_j)\) equals \(|B_0(\zeta_j)|^2\) by reality of the coefficients.
Set \(v=W(B)|t_j|\).
For \(v\le1\) the evaluations of \(B_0\) at \(\alpha_j\) and \(\alpha_j^{-1}\) each differ from the respective evaluations at \(\zeta_j\) and \(\zeta_j^{-1}\) by at most \(s(e^v-1)\).
Expanding the product difference bounds it by \(s^2(e^{2v}-1)\le(e^2-1)s^2v\).
The function \(x\) is 1-Lipschitz by the reverse triangle inequality and the scalar bound on \(\log\max(1,r)\).
For \(v>1\) both nonnegative scores are at most \(\log s+v/2\).
Consequently for every remaining row
\[
       |y_{B,1}(j)-x(B(\zeta_j))|\le 4s^2 W(B)|t_j|.                 \tag{8}
\]
For rows in \(\mathcal E\) both modified scores are zero.
For any tuple, the mean over \(j\) of the maximum absolute difference of the modified scores is therefore at most \(8s^2a\).
This estimate uses the same bound \(a/h\) for the widths throughout the tuple.

<a id="comparison"></a>
## Uniform comparison of the envelope costs

For a finite row law and scores \(X_B\) depending measurably on a point of a probability space, the optimized cost is the integral of
\[
                  \inf_{v\ge0}\bigl(v+\lambda\Pr_q(X_B>v)\bigr).
\]
Indeed zero and the finitely many scores suffice pointwise, with measurable tie breaking as in [C943 v3, (13)](Yin_C_G0943_v3.md#duality).
In (1) this applies after the replacement above.
On the finite root list one can enumerate the envelope candidates independently at each root and solve a finite linear program over \(q\) for each resulting vector.
For integers \(R,m\ge1\) set
\[
 \Phi_R(x_1,\ldots,x_R)=
     \inf_{v\ge0}\left(v+\frac{\lambda}{R}\#\{l:x_l>v\}\right),\qquad
 \epsilon_{R,m}=\lambda\left(\frac1m+\sqrt{\frac{m+1}{4R}}\right).
\]
By [C943 v3, (28)](Yin_C_G0943_v3.md#finite), the expectation of \(\Phi_R\) for \(R\) independent draws from \(q\) approximates the pointwise infimum within \(\epsilon_{R,m}\).
This bound is uniform over the score law, including scores above \(\log s\).
The function takes values in \([0,\lambda]\) and is 1-Lipschitz for the maximum norm, so (8) bounds the passage from roots to phases for its integral.

For the comparison of phases with the circle, put \(J=Rs\), and write each translated row as \(s\) signed monomials with repetitions.
For rows in \(\mathcal E\) take the constant score zero and use dummy variables with exponent zero.
For a fixed tuple, composing \(\Phi_R\) with the resulting scores on \(\mathbb T^J\) gives a function bounded by \(\lambda\).
Moving a single unit summand through \(w\) turns with \(|w|\le1/2\) changes that function by at most \(2\pi |w|\).
The [product kernel calculation of C943 v3, (28a)](Yin_C_G0943_v3.md#rate) thus applies before substituting the exponents.
For \(M\ge2\) integral it gives a trigonometric polynomial with coordinate frequencies of absolute value below \(M\), coefficients of modulus at most \(\lambda\) and uniform error at most \(2\pi J(1+\log M)/M\).
Each substituted frequency \(n\) satisfies \(|n|h\le aJM\).
All terms with \(n=0\) give identical contributions to the two averages, including those from exact relations between different rows.
For \(n\ne0\) the [discriminant estimate of C943 v3, (26)](Yin_C_G0943_v3.md#records) bounds the discrepancy by \(E_d(aJM)\), where
\[
 E_d(v)=e^{1/d}\sqrt{2v+(1+\log(d+1))/d}+2v .
\]
This uses preservation of degree at every positive power, with conjugation for negative frequencies.
Combining the two empirical approximations, (8) and the two kernel errors yields
\[
 |V_{\mathbb T}^0-V_P^0|\le
  2\epsilon_{R,m}+8s^2a+
  \frac{4\pi J(1+\log M)}{M}+\lambda(2M)^J E_d(aJM).                 \tag{9}
\]
The bound does not depend on the law, the number of exponents of \(F\) or the shifts.

For fixed \(s,\lambda\), first let \(\mu\to0\) along the records at fixed \(R,m,M\).
Then \(a\to0\) and \(d\to\infty\).
Let \(M\to\infty\), then take \(R\to\infty\) with \(m=\lceil R^{1/3}\rceil\).
In (2) put \(L=\min(\log d,\log k)\) and take
\[
 R=\lceil(\log s)^4\rceil,\qquad m=\lceil R^{1/3}\rceil,\qquad M=J^2 .
\]
Now \(2\epsilon_{R,m}=O((\log s)^{-1/3})\) and the kernel term is \(O(\log J/J)\).
Also \(a=O(s^2/\sqrt k)\), \(s^2a\to0\) and \(J\log(2M)=O(s(\log s)^5)=o(L)\).
It follows that \(aJM\le\exp(-L/2+o(L))\) and \((1+\log(d+1))/d\le\exp(-L+o(L))\), the latter by monotonicity for large \(d\ge e^L\).
Thus \(E_d(aJM)\le\exp(-L/4+o(L))\) and \(\lambda(2M)^J=\exp(o(L))\).
This proves (T) at fixed law and hence after taking infima.

<a id="intervals"></a>
## Preserving the prescribed means in intervals

Under (2), \(h\sqrt k\to0\) and \(s^3/\sqrt k\to0\), so both interval lengths are positive eventually and \(hL_\pm\to0\).
For a row contained in \(L_-\) consecutive positions, (S) gives
\[
             A_k(B)\le\log s+khL_-\le\log s+\sqrt k/2\le\sqrt k
\]
on the tail.
For the construction at the larger length take a uniform integer offset modulo \(L_+\).
A given row meets more than one interval with probability at most \(W(B)/L_+\), by counting the possible boundaries between its extreme positions.
Outside \(\mathcal E\) this probability is at most \(a/(hL_+)=O(1/s)\) by (7).
After averaging over \(q\), choose an offset for which the \(q\)-mass of rows outside \(\mathcal E\) meeting several intervals is \(O(1/s)\).

Replace every row in \(\mathcal E\) and every row meeting several intervals by the following random row.
Given \(b\), choose \(i\) with probability \(b_i/s\) and return \(s e_i\), where \(e_i\) is the corresponding coordinate vector.
The conditional mean of the replacement count vector is \(\sum_i(b_i/s)s e_i=b\), so the new law \(q'\) is admissible.
All retained and replacement rows lie individually in one interval.
Every row from \(\mathcal E\) already contributed one to the conditional violation probability in (1), so only the other replaced rows can increase it.
This proves (3), including the choice of a single offset independent of \(u\).
At \(\lambda=\log s\) the cost increases by at most \(O((\log s)/s)\).

For either partition let \(p(I)=\sum_{n_i\in I}p_i\).
In a law supported on such rows the probability of choosing interval \(I\) must be \(p(I)\), by summing the expected counts in that interval.
For \(p(I)>0\) the conditional means there must be \(sp_i/p(I)\), and these means suffice by mixing with weights \(p(I)\).
For a fixed envelope the optimization over the conditional laws therefore separates into finite linear programs, with the violation costs of (1) on the rows in each interval.
The envelope is shared by all intervals.
The conditional laws need only satisfy the count constraints, even if the total original coefficient mass in an interval before normalization is below \(s\).
The zero means in (4) concern the mixture.
The two constructions use different lengths and give no assertion that a law can be localized at \(L_-\) at the cost in (3).

<a id="application"></a>
## The simultaneous upper estimate still needed

For \(k>1\), \(P_k\) has strictly larger measure than \(P\), so the two irreducibles are distinct.
For either minimizing completion of \(G=P P_k\), additivity gives \(m(F)=(1+k)\mu\) and divisibility gives \(\ell(F)\ge\lambda_*(P)\).
Both choices satisfy
\[
                       \ell(D F)\ge\ell(F)
                     \quad\text{for every binomial product }D,        \tag{10}
\]
since every further multiplication is allowed up to sign in the corresponding minimum.
The same is true with the selected completion allowed to vary with the parameters.
Equation (4) follows by evaluating \(\mathbb E_q B=sF/\Lambda\) at the two lists of roots.
The inverse roots also belong to the respective lists by reciprocity.
These linear identities give no vanishing assertion for \(\mathbb E_q R_B\).

The [sampling obstruction of C943 v1, (4)–(5)](Yin_C_G0943_v1.md#statement) uses precisely (10).
Its [growing consequence in C943 v3, (9a)](Yin_C_G0943_v3.md#tails) gives \(K_{s,\log s}(F)\to\infty\) uniformly as \(s\to\infty,\ s\le\ell(F)\).
Now (T) proves the asserted divergence of (1).
The choices in (2) are available on every hypothetical shrinking record sequence.
For example one may take \(k=\lfloor\mu^{-1/2}\rfloor\) and, on the tail, the integer part of \(\min(\lambda_*(P)^{1/3},\sqrt{\min(\log d,\log k)})\) for \(s\).

It would suffice on an infinite subsequence of every such sequence to choose \(k,s,F\) as in the application and (2), one law \(q\) and one envelope \(u\) satisfying simultaneously
\[
 \frac1d\sum_j u_j=O(1),\qquad
 \Pr_{B,j}\{y_{B,1}(j)>u_j\}=O(1/\log s),\qquad
 q\{A_k(B)>\sqrt k\}=O(1/\log s).                                   \tag{11}
\]
Indeed the union bound would contradict the divergence just proved.
The construction at \(L_-\) supplies the last inequality for every mixture of the stated conditional laws.
The first two inequalities for a common envelope are unresolved.

<a id="factors"></a>
## A separate bound when the number of binomials is small

Let \(G\) be any nonzero integral Laurent polynomial of width \(T_0\).
Among products attaining \(\Lambda_{\rm bin}(G)\) choose one with the fewest factors and order their exponents \(1\le n_1\le\cdots\le n_r\).
Write \(G_j=G\prod_{i\le j}(1-z^{n_i})\) and \(T_j=T_0+\sum_{i\le j}n_i\).
Then
\[
                     2n_j\le T_{j-1},\qquad T_r\le(3/2)^r T_0.        \tag{12}
\]
Shift \(G\) to start at zero, so \(G_j\) has degree \(T_j\).
The product of factors from \(j\) through \(r\) has constant term one and leading coefficient of modulus one, with all other terms at distance at least \(n_j\) from each respective end.
Thus the first and last \(b=\min(n_j,T_{j-1}+1)\) coefficient positions of \(G_r\) copy the corresponding ends of \(G_{j-1}\) up to sign.
The two portions in \(G_r\) are disjoint since \(T_r+1\ge T_{j-1}+1+n_j\ge2b\).
If \(2n_j>T_{j-1}\), those portions cover the whole earlier coefficient list, giving \(\ell(G_r)\ge\ell(G_{j-1})\) despite the strict inequality required by the choice of \(r\).
This proves (12) by iteration.
For \(G=P\) or \(P P_k\) the condition \(\mu(3/2)^r\to0\) would therefore suffice for [C943 v3, (10)](Yin_C_G0943_v3.md#statement) at this minimum by taking the left endpoint as center.
We have no such bound on \(r\).

<a id="orders"></a>
## Choosing the orders of the roots of unity

Fix \(t\ge2\) and put
\[
             D_t=1+t+2\cdot4^t,\qquad H_t=(2tD_t)^{D_t+2}.
\]
We require that
\[
 b_0+\sum_{i=1}^t b_i n_i=0,\qquad b_i\in\mathbb Z,\quad
 \max_{0\le i\le t}|b_i|\le H_t
 \quad\Longrightarrow\quad b_0=\cdots=b_t=0 .                         \tag{13}
\]
Choose an integer \(R>2H_t+1\) and an integer \(L>(t+1)H_t\) divisible by \(t!\) and every \(R^j-R^i\) for \(1\le i<j\le t\).
Set
\[
                N_t=LR^{t+1},\qquad n_i=1+L(R^{t+1}+R^i).
\]
Then \(N_t\le n_i\le2N_t\).
A prime dividing two orders divides their difference \(L(R^j-R^i)\), hence divides \(L\), whereas each order is one modulo \(L\).
This proves pairwise coprimality.
Reducing the proposed relation modulo \(L\) gives \(b_0+\sum_i b_i=0\) by the size bound.
Subtraction and division by \(L\) give
\[
                R^{t+1}\sum_{i=1}^t b_i+\sum_{i=1}^t b_i R^i=0 .
\]
Divide by \(R\) and reduce modulo \(R\) to obtain \(b_1=0\).
Repeating gives \(b_2=\cdots=b_t=0\) and then \(b_0=0\).

Each displayed geometric sum in \(Q_t\) has as its simple roots the nonidentity \(n_i\)-th roots of unity.
These lists are pairwise disjoint, invariant under inversion and permuted by powering by \(t\), since \(n_i\equiv1\bmod t!\).
The geometric sums show monicity and reciprocity.
The root formula gives measure zero for \(Q_t,F_t\).
By (13) the exponents \(\sum_i a_i n_i\) for \(a_i\in\{0,1,2\}\) are distinct, so the length of \(F_t\) is the product \(4^t\) of the individual lengths.
Its double zeros imply the two mean identities for \(B\) and \(B'\) by evaluation and differentiation of the coefficientwise mean.

<a id="lifting"></a>
## Preserving the independent directions in a short product

Suppose \(G=Q_t^2\prod_{j=1}^r(1-z^{m_j})\), \(m_j\ge1\), has \(\ell(G)<4^t\).
Write \(G=\sum_{l=1}^w c_l z^{p_l}\) with distinct exponents and nonzero integer coefficients.
Then \(w<4^t\) and \(r<w\).
Indeed if \(r\ge w\), applying \((z\,d/dz)^i\) at one for \(0\le i<w\) gives \(\sum_l p_l^i c_l=0\) with the zeroth power interpreted as one.
The Vandermonde determinant is nonzero, a contradiction.

Use the identity
\[
        (1-z)^{2t}G=\prod_{i=1}^t(1-z^{n_i})^2
                         \prod_{j=1}^r(1-z^{m_j}).                   \tag{14}
\]
Take formal coordinate vectors \(e_0,e_1,\ldots,e_t,f_1,\ldots,f_r,g_1,\ldots,g_w\) in a rational space of dimension \(D=1+t+r+w\le D_t\).
The linear functional \(\pi\) takes the respective values \(1,n_i,m_j,p_l\).
Before collecting powers, the formal exponents on the left of (14) are \(a e_0+g_l\) for \(0\le a\le2t\).
On the right they are \(\sum_i a_i e_i+\sum_j b_j f_j\) with \(0\le a_i\le2,\ 0\le b_j\le1\) integral.
Let \(V\) be the rational span of all differences of these exponents with equal \(\pi\)-value, allowing differences on one side and across the identity.
Thus \(V\subseteq\ker\pi\), and its generating rows have integer entries of modulus at most \(2t\).

We claim
\[
                 V\cap\operatorname{span}_{\mathbb Q}(e_0,\ldots,e_t)=0.
                                                                        \tag{15}
\]
Otherwise select a basis of \(V\) from the generating rows and project each basis row onto its last \(r+w\) coordinates.
Those projections are dependent.
Choose a minimal dependent subfamily of \(v\) projected rows, retaining each row's index.
For \(v=1\) use the coefficient one on the zero projection.
For \(v\ge2\) these rows have rank \(v-1\).
Select \(v-1\) columns of full rank and take the alternating maximal minors of the resulting \(v\)-by-\((v-1)\) matrix.
By expansion of a determinant with a repeated column, the signed minors form a vector in the left kernel of this matrix.
At least one minor is nonzero by the rank.
All remaining columns are rational linear combinations of the selected ones, so the vector gives a dependence among the \(v\) projected rows on all coordinates.
In either case each coefficient has modulus at most \((v-1)!(2t)^{v-1}\).
The same combination of the original basis rows is nonzero by independence, is supported on the first \(t+1\) coordinates and has entries of modulus at most \(v!(2t)^v\le H_t\).
Applying \(\pi\) contradicts (13), proving (15).

In the quotient by \(V\), (15) allows us to extend the images of \(e_0,\ldots,e_t\) in that order to a rational basis.
Write \([v]\) for the coordinates of the image of \(v\) in this basis.
Choose a positive integer \(q_0\) clearing the denominators of the coordinates of the images of all the original basis vectors.
The map \(u(v)=q_0[v]\) is integral on integral vectors, has kernel \(V\) and sends each \(e_i\) to \(q_0\) times the \(i\)-th coordinate vector, starting at index zero.
Map each integral formal exponent \(v\) to the Laurent monomial \(X^{u(v)}\).
Equal numerical powers in (14) have equal images by construction, so their coefficient cancellations give an identity in the new variables.
Distinct numerical powers cannot have equal images since \(V\subseteq\ker\pi\).
In particular
\[
 \begin{split}
 G^\sharp&=\sum_l c_l X^{u(g_l)},\qquad \ell(G^\sharp)=\ell(G),\\
 (1-X_0^{q_0})^{2t}G^\sharp
       &=\prod_{i=1}^t(1-X_i^{q_0})^2
                      \prod_{j=1}^r(1-X^{u(f_j)}).
 \end{split}                                                          \tag{16}
\]
Here length in several variables also sums absolute coefficients after collection.
Each \(u(f_j)\ne0\) since \(m_j>0\).
For \(1\le i\le t\), substitute \(X_i=1\) in (16) and in its \(X_i\)-derivative.
The right sides vanish because of the squared factor, so \(G^\sharp\) and \(\partial G^\sharp/\partial X_i\) vanish at \(X_i=1\).
Indeed \(1-X_0^{q_0}\) is independent of \(X_i\) and nonzero in the integral domain of Laurent polynomials in the remaining variables.

<a id="slices"></a>
## Length forced by the double zeros

A nonzero integral Laurent polynomial \(H\) with these two vanishing conditions in \(t\) separate variables, allowing any other variables, has length at least \(4^t\).
For \(t=0\) this follows from a nonzero integer coefficient.
Write \(H=\sum_a X_t^a H_a\) over its occupied exponents.
Every \(H_a\) satisfies the conditions in the first \(t-1\) variables by comparing coefficients of \(X_t\).
The last two conditions read \(\sum_a H_a=\sum_a aH_a=0\), so there are at least three slices.
Four or more give the bound by induction and additivity of length across slices.

With exactly three slices the matrix with first row all ones and second row their three exponents has a one-dimensional rational kernel.
Choose a primitive integer generator \(c\) of that kernel.
Every integer vector in the kernel is an integer multiple of \(c\) by coprimality of its coordinates.
Comparing the coefficient of each remaining monomial therefore gives \(H_a=c_a U\) for one nonzero integral Laurent polynomial \(U\).
No entry of \(c\) vanishes since any two columns are independent.
Its entries sum to zero, so their absolute sum is even and at least four.
The remaining vanishing conditions hold for \(U\) by division by any \(c_a\).
Induction gives \(\ell(H)\ge4\ell(U)\ge4^t\).
Applied to (16) this contradicts the assumed length of \(G\).
Since \(F_t\) itself is a binomial completion, the first minimum in (5) follows.

For \(M_t=\operatorname{lcm}(n_1,\ldots,n_t)\), the quotient \((1-z^{M_t})^2/Q_t^2\) is a cyclotomic product by the factorization of \(z^{M_t}-1\) and the disjoint simple root lists of \(Q_t\).
This gives length four.
For the reverse inequality a nonzero integral Laurent polynomial with a double zero at a unit circle point \(\xi\) cannot have length below four.
Expand its coefficients into signed unit terms with the same sign at repeated exponents.
A single term cannot vanish.
For two cancelling terms the exponents are distinct, so applying \(z\,d/dz\) to their sum gives a nonzero value at \(\xi\).
For three terms let \(v_i\) be their unit values and \(a_i\) their exponents.
If \(\sum_i v_i=0\), then \(v_1,v_2\) are linearly independent over \(\mathbb R\), since collinear unit values have sum of modulus zero or two.
The relation \(\sum_i a_i v_i=0\) now forces \(a_1=a_2=a_3\) by subtracting \(a_3\sum_i v_i\).
This contradicts cancellation with the prescribed signs.
Thus the second minimum in (5) is exact.

<a id="grids"></a>
## Sampling the full list of torsion roots

Write \(d_t=\deg Q_t=\sum_i(n_i-1)\) and denote its list of roots by \(\xi_1,\ldots,\xi_{d_t}\).
Since the roots have modulus one, \(y_{B,1}(j)=x(B(\xi_j))\) and \(A_t(B)\le\log s\).
In both ranges of (6), \(\log s\le\sqrt t\) eventually, so (1) reduces to the ordinary envelope minimum on these roots.

For a nonzero frequency \(m=\sum_i b_i n_i\) with \(b_i\in\mathbb Z\), \(|b_i|\le U\) and \((1+2t)U\le H_t\), at most one \(n_i\) divides \(m\).
Indeed if \(m=c n_i\) then \(|c|\le2tU\) by comparability of the orders.
Apply (13) after subtracting \(c n_i\) to see that only the \(i\)-th coefficient could be nonzero.
Summing the geometric series on each grid and omitting its identity point gives
\[
 \left|\frac{1}{d_t}\sum_j \xi_j^m\right|
   =\frac{\left|\sum_{i:\, n_i\mid m} n_i-t\right|}{d_t}
   \le \frac{2N_t+t}{t(N_t-1)}\le \frac{6}{t}.                       \tag{17}
\]
The bound uses \(N_t\ge t+2\).

Apply the [empirical and angular comparison](#comparison) to these two probability measures, with all rows kept and no change of radii.
Use the original row exponents without translating them and the parameters \(R,m,M,J\) of the empirical and kernel approximations.
Each of the \(J=Rs\) signed monomials of a tuple has exponent \(\sum_i a_i n_i\) with \(a_i\in\{0,1,2\}\).
Thus every frequency in the kernel approximation has the form in (17) with \(U=2JM\).
The zero frequencies contribute equally to both measures.
When \(2(1+2t)JM\le H_t\), the absolute difference in (6) at any fixed law, and hence after minimization, is at most
\[
       2\epsilon_{R,m}+\frac{4\pi J(1+\log M)}{M}
                        +\frac{6\lambda(2M)^J}{t}.                  \tag{18}
\]
Here \(m\) in \(\epsilon_{R,m}\) is the positive integer of the empirical estimate.
For fixed \(s,\lambda\) take the same successive limits as in (9), starting with \(t\to\infty\).
For growing \(s\) take the choices following (9).
Then \(J\log(2M)=o(\log t)\), so \(JM=t^{o(1)}\), the condition on \(H_t\) holds eventually and the last term tends to zero.
This proves (6).
For the additional assertion on any fixed \(r\)-tuple, use its maximum score in place of \(\Phi_R\), with \(J=rs\).
It has the same coordinate Lipschitz bound and takes values in \([0,\log s]\).
The kernel and frequency terms in (18) apply with \(\log s\) in place of \(\lambda\), and no empirical error is needed.
Take \(t\to\infty\) before \(M\to\infty\).
The first equality of (5) gives (10) for \(F_t\), so [C943 v3, (9a)](Yin_C_G0943_v3.md#tails) proves divergence in the growing range.

<a id="limits"></a>
## Limits of the comparison

The example has \(\deg F_t=2(d_t+t)\) and a full list of distinct base roots.
Its two lists agree up to permutation, and it has a double zero at every base root.
It shows that the two mean identities, exact binomial minimality, bounded relative degree and the finite comparison can coexist with divergence of the weighted minima when measure zero and reducible torsion bases are allowed.
In particular the example concerns (1) directly.
Every base root is annihilated by \(1-z^{M_t}\) of length two, so none satisfies the length inequality in (S) for \(s\ge2\).
The small cyclotomic minimum in (5) removes this example from the test with a shortest cyclotomic completion.
On genuine records the roots have infinite order and the two powers give distinct irreducible polynomials.
For the [unrestricted question](../tasks/Yin_T_G0002_v1.md#contract), this approach still needs a simultaneous upper construction such as (11) from the arithmetic of the shrinking inputs.

## Assessment history

### Decision sampling-on-two-powers

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:05 |
| status | proved |
| reason | I accept (S), (T), (1) through (6) and the stated application after R2372. Shifts of individual rows preserve the paired score, and the same law at both powers pays for all exceptional rows. I checked the growing range, the use of the two minima and the fact that the torsion example violates the needed length condition. The coefficient length input retains its source verification scope. The upper bound in (11) for a single law remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C943 v4](#statement) | Individual widths, comparison at two powers without global localization and an exact separation of the two minima at measure zero. |
| argument | [Root lists](#powers) | The two powers and the length bound for their equations. |
| argument | [Individual rows](#width) | Width from a height on the second power. |
| argument | [Paired scores](#scores) | Translation invariance and charge for the exceptional rows. |
| argument | [Envelopes](#comparison) | Uniform approximation at the same law. |
| argument | [Localization](#intervals) | One offset for all envelopes. |
| argument | [Two means](#application) | The remaining simultaneous construction. |
| argument | [Width of a product](#factors) | Bound by the number of binomials at a minimum. |
| argument | [Torsion orders](#orders) | The choice of close pairwise coprime orders. |
| argument | [Reduction of powers](#lifting) | Relations used in comparing the two minima. |
| argument | [Lengths](#slices) | The lower bound at every binomial product. |
| argument | [Angular comparison](#grids) | Convergence of scores in the measure zero example. |
| argument | [Scope](#limits) | Which assumptions hold on the example and which remain unsupported. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total measure convention. |
| dependency | [C943 v3](Yin_C_G0943_v3.md#statement) | The one-law cost and the earlier concentration assumption. |
| dependency | [C943 v3](Yin_C_G0943_v3.md#means) | The row law with prescribed coefficients in expectation. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree preservation on strict records. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula. |
| dependency | [C345 v1004](Yin_C_G0345_v1004.md#statement) | The least length tends to infinity. |
| dependency | [C345 v1004](Yin_C_G0345_v1004.md#source) | Scope of the factorization input. |
| dependency | [C944 v6](Yin_C_G0944_v6.md#statement) | Independent alternative using coefficient height over the abelian closure. |
| dependency | [C943 v3](Yin_C_G0943_v3.md#duality) | Choice of a measurable envelope. |
| dependency | [C943 v3](Yin_C_G0943_v3.md#finite) | Empirical approximation of the optimized score. |
| dependency | [C943 v3](Yin_C_G0943_v3.md#rate) | Quantitative angular comparison. |
| dependency | [C943 v3](Yin_C_G0943_v3.md#records) | Discrepancy via the discriminant. |
| dependency | [C943 v1](Yin_C_G0943_v1.md#statement) | The lower estimate for independent draws. |
| dependency | [C943 v3](Yin_C_G0943_v3.md#tails) | Divergence at growing sample size. |
| support | [C943 v2](Yin_C_G0943_v2.md#statement) | The earlier example with growing whole measure. |
| support | [ND26](../audits/literature/ND26/readme.md#independent) | Verification scope of the length inputs. |
| review | [R2372](../audits/reviews/Yin_R_G2372_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-sampling-on-two-powers)
