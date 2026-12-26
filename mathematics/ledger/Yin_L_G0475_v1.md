---
author: Yin
---

# Partial prediction and sparse sums on periodic solution groups

<a id="question"></a>
## Can different sparse summands preserve a common cosine bias?

One way to seek a contradiction to the pressure estimate is to generate many distinct periodic solutions while keeping a positive average cosine.
The summands could have different laws and different regions of small coordinates.
Another possibility is to predict only some output coordinates and let the positions of the successful predictions depend on the sample.
The difficulty in both proposals is to retain enough entropy in the same output.

At every period the fraction of successful predictions from short lists limits the entropy of the output.
At primes chosen sufficiently large for each fixed polynomial, even **two** successful predictions have a stronger consequence.
They restrict the output to a set of negligible logarithmic size once the prediction data are given.
For a sum of \(O(n)\) independent Bernoulli multiples, a fixed gain at the scale below requires many nonzero increments in expectation and a bounded expected sum of squared distances on the **same** positive fraction of coordinates.
The calculation below identifies which sparse laws this excludes and where it stops.

I developed this comparison as agent-S for Sheng Yin on 26 December 2026 UTC and wrote it up in a separate assignment under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and the [current allocation](../strategies/Yin_S_G0001.md#adaptive-allocation).
The coordinating researcher proposed testing convolution of different laws and partial coding beyond the [reflection comparison](../claims/Yin_C_G0933_v138.md#limit).
I checked the calculations below in developing the argument.
This exploration has no independent review.

<a id="scale"></a>
## The gain at the original normalization

Let \(P\in\mathbb Z[T]\) be monic irreducible of degree \(d\), with \(P(0)\ne0\) and
\[
  \mu=m(P)=\sum_{P(\beta)=0}\log^+|\beta|>0.
\]
Use natural logarithms and the [total measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), counting every occurrence of a root.
For \(n\ge1\) take indices modulo \(n\) and put
\[
 \mathbb T=\mathbb R/\mathbb Z,\qquad e(t)=\exp(2\pi\mathrm i t),\qquad
 (Sx)_j=x_{j+1},\qquad K=K_n(P)=\ker(P(S):\mathbb T^n\to\mathbb T^n).
\]
Irreducibility and positive measure exclude roots of unity.
By the [periodic determinant formula](../claims/Yin_C_G0933_v113.md#order),
\[
 \lambda=n\mu,\qquad N=|K|=\prod_{P(\beta)=0}|1-\beta^n|\le 2^d e^\lambda .
 \tag{1}
\]
For a random \(X\) supported on \(K\), write
\[
 F(x)=\frac1n\sum_j e(x_j),\qquad
 \phi_j=\mathbb E e(X_j),\qquad
 \mathcal G(X)=\frac{H(X)}{\lambda}+\mathbb E\Re F(X)-1 .
 \tag{2}
\]
Use [Shannon entropy in nats](../audits/literature/Li26/Yin_U001.md#li26-positive-order-comparison), with \(0\log0=0\).
For finite side information \(U\), \(H(X\mid U)\) averages the entropies of the conditional laws and \(I(X;U)=H(X)-H(X\mid U)\).
The [finite entropy rules](../claims/Yin_C_G0933_v76.md#masked) give the support bound, chain rule and decrease under conditioning.
See also [Madiman and Tetali, Lemma IV and the entropy specialization](../audits/literature/MT10/readme.md#edition).
If a finite random tuple \(A\) determines \(X\), then \(H(X)=H(A)-H(A\mid X)\).
This subtraction accounts for all coincidences.

The target is a fixed \(\mathcal G(X)\ge\delta>0\) with
\[
                   0<\mu\longrightarrow0,\qquad d\log(2n)=o(\lambda).
 \tag{3}
\]
Indeed [C933 v138, (2)](../claims/Yin_C_G0933_v138.md#pressure) gives
\[
 \mathcal G(X)\le \frac{p_P(\mu)}{\mu}
 +\frac{d\mu+\tfrac d2\log(n+d)+d\log(8\sqrt d)+\pi^2\mu/128}{\lambda}.
\]
The pressure here uses the original cosine at the powers of \(T\bmod P\), with the length limit taken at fixed \(P\).
Under (3) we have \(d=o(\lambda)\), \(\log n=o(\lambda)\) and eventually \(d\le n\), so the second term tends to zero.
The first tends to zero by [C933 v136, (1)](../claims/Yin_C_G0933_v136.md#statement), accepted after [R2152](../audits/reviews/Yin_R_G2152_v1.md#finding) and [R2153](../audits/reviews/Yin_R_G2153_v1.md#finding).
Thus the pressure premise retained in [v138 and its review](../audits/reviews/Yin_R_G2155_v1.md#finding) is available for all the shrinking inputs here.
The coding and fixed-summand tests below do not require a pressure bound.
I specify separately where a comparison for random shifts uses one.

<a id="lists"></a>
## What can be predicted at any period?

By the [monic recurrence](../claims/Yin_C_G0933_v113.md#volume), any \(d\) successive coordinates determine the whole point.
For \(0\le i\le d\), let \(\Pi_i\) be the image of \(K\) on the first \(i\) coordinates, using the periodic extension and \(\Pi_0=\{0\}\).
For \(0\le i<d\), let \(m_i\) be the kernel size of the projection \(\Pi_{i+1}\to \Pi_i\).
Every prefix in \(\Pi_i\) has exactly \(m_i\) next values in the whole group, since each fiber is a translate of the kernel.
Consequently \(\prod_{i<d}m_i=N\).
This also works for \(n<d\), when repetitions give no further choices.

The group is invariant under the cyclic shift, so the same \(m_i\) apply starting at any \(r\).
The chain rule gives
\[
 H(X\mid U)=\sum_{i<d}H(X_{r+i}\mid U,X_r,\ldots,X_{r+i-1})
 \le\sum_{i<d}\min\{\log m_i,H(X_{r+i}\mid U)\}.
\]
No stationarity of the law is needed.
Average over \(r\) and bound each sum of minima by the smaller of the two sums to obtain
\[
 \boxed{\displaystyle
 H(X)\le I(X;U)+\frac1n\sum_j\min\{\log N,dH(X_j\mid U)\}.}
 \tag{4}
\]

Let \(\mathcal L_j(U)\subset\mathbb T\) be lists of size at most \(L\ge1\).
Put \(E_j=\{X_j\in\mathcal L_j(U)\}\), \(q_j=\Pr(E_j)\), \(q=n^{-1}\sum_j q_j\) and \(h(t)=-t\log t-(1-t)\log(1-t)\).
In the chain rule at \(j=r+i\), first disclose the indicator of \(E_j\).
This costs at most \(h(q_j)\).
Given the prefix and \(U\), the coordinate then has at most \(L\) choices on success and at most \(m_i\) on failure.
Averaging as before and using concavity of \(h\) gives
\[
 H(X)\le I(X;U)+(1-q)\log N+d\big(h(q)+q\log L\big).
 \tag{5}
\]
The argument permits any events \(E_j\) implying the indicated memberships, even if they depend on auxiliary random choices.
The positions of the successes need not be known in advance.

If \(d=o(\lambda)\), \(d\log L=o(\lambda)\) and \(I(X;U)=o(\lambda)\), then (1) and (5) imply
\[
 \mathcal G(X)\le
 \frac1n\sum_j\left(
 \mathbb E[\mathbf 1_{E_j^c}\cos(2\pi X_j)]
 -\mathbb E[\mathbf 1_{E_j}(1-\cos(2\pi X_j))]
 \right)+o(1).
 \tag{6}
\]
In particular a negligible average cosine contribution from the failures precludes a fixed gain.
The first hypothesis pays for the indicators even for singleton lists.
Condition (3) allows \(L\) polynomial in \(n\).
Predictions of an interval would require a bound on the number of possible exact values inside it.

For example, let \(X=\sum_i Y_i\) be a finite sum of independent, possibly different, \(K\)-valued variables.
For each \(i,j\) select a set of values of \(Y_{i,j}\) so that the sum of the selected sets at \(j\) has at most \(L\) elements.
Take \(E_j\) to be the event that all summands at \(j\) lie in their selected sets.
Suppose the modulus of the conditional first moment of \(e(Y_{i,j})\) outside each selected set is at most \(\eta_j\) whenever the complement has positive probability.
Condition on the individual membership indicators at \(j\).
Independence remains because each indicator tests a separate variable.
On a failure the product of the conditional first moments has modulus at most \(\eta_j\).
Hence (6) with constant \(U\) gives \(\mathcal G(X)\le n^{-1}\sum_j(1-q_j)\eta_j+o(1)\).
This calculation allows an arbitrary number of summands but requires the bound on the actual sum of the lists.
It leaves open the case of appreciable bias outside the lists.

<a id="prime"></a>
## Two observations at a prime chosen after the polynomial

Now assume \(P\) is reciprocal and take \(n=p\) an odd prime.
Use the [two-coordinate construction of C933 v76, (3)](../claims/Yin_C_G0933_v76.md#statement).
For a root \(\alpha\) of \(P\), let \(T_0\) be the minimal polynomial of \(\alpha+\alpha^{-1}\) and write \(\Phi_p(Z)=Z^{(p-1)/2}S_p(Z+Z^{-1})\).
Take
\[
 M=M_p=\max_{a\in\mathbb Z}\gcd(T_0(a),S_p(a)),\qquad
 R=\mathbb Z/M\mathbb Z,\qquad B=R[z]/(z^2-az+1)
\]
with a maximizing \(a\).
For each fixed \(P\), [v76, (13)](../claims/Yin_C_G0933_v76.md#modulus) from [C899 v5, (1)](../claims/Yin_C_G0899_v5.md#statement) gives
\[
                      2\log M=(p-1)\mu+o_P(p).
 \tag{7}
\]
For all sufficiently large \(p\), \(M>1\), and at every prime divisor \(\ell\) of \(M\) the quadratic has [two distinct roots of order \(p\)](../claims/Yin_C_G0933_v76.md#family) over \(\overline{\mathbb F}_\ell\).
Write \(v_j\) for the coefficient column of \(z^j\) in the basis \(1,z\) of \(B\).
Then \(z^p=1\) and
\[
     b\in R^2\longmapsto x(b),\qquad x_j(b)=b^{\mathsf T}v_j/M\bmod 1
\]
is an additive injection with image \(D\le K_p(P)\) of size \(M^2\).
Division by \(M\) here sends a residue to the class of an integral representative divided by \(M\).
These are the fixed-input facts used from [v76 and R2020](../audits/reviews/Yin_R_G2020_v1.md#finding).

Given a sequence of such reciprocal polynomials \(P_s\) of degrees \(d_s\) with \(\mu_s=m(P_s)\to0^+\), fix \(P_s\) before choosing the prime for index \(s\).
Choose \(p_s\) beyond the preceding thresholds, exceeding the previous prime, with
\[
 |2\log M_{p_s}-(p_s-1)\mu_s|\le p_s\mu_s/s,\qquad
 d_s\log(2p_s)\le p_s\mu_s/s .
 \tag{8}
\]
This is possible by (7) for each fixed input since \(\mu_s>0\).
With the sequence index suppressed, (1) and (8) give
\[
  2\log M\sim\lambda,\qquad
  \log J=\log[K_p(P):D]=\log N-2\log M=o(\lambda).
 \tag{9}
\]
The fixed-input estimate (7) does not supply a uniform error under (3) alone.
The choice in (8) can also accommodate any further lower threshold on \(p\) at each fixed input.

For **any** two distinct indices \(j,k\), let \(h\) represent \(k-j\bmod p\) in \(\{1,\ldots,p-1\}\).
Multiplication by \(z\) has matrix \(\left(\begin{smallmatrix}0&-1\\1&a\end{smallmatrix}\right)\) of determinant one.
Thus \(\det(v_j,v_k)=\det(v_0,v_h)\), the coefficient \(b_h\) of \(z\) in \(z^h\).
Substitution of \(z^{-1}=a-z\) gives
\[
                   z^h-z^{-h}=b_h(z-z^{-1}).
\]
At either root modulo each \(\ell\mid M\), both differences are nonzero since \(p\) is odd and \(p\nmid h\).
It follows that \(b_h\) is a unit modulo \(M\), including all prime powers dividing \(M\).
The two observations therefore determine \(b\) on \(D\).
Each fiber on \(K\) meets each coset of \(D\) in at most one element, whence
\[
 H(X\mid U)\le H(X_j\mid U)+H(X_k\mid U)+\log J .
 \tag{10}
\]

Let \(A\) be the event of at least two successes in the list experiment and \(r=\Pr(A)\).
For each \(U=u\), the possible outputs on \(A\) number at most \(\binom p2 L^2 J\), by taking the union over all pairs and all values in their lists.
Consequently
\[
 H(X)\le I(X;U)+h(r)+r\log\!\left(\binom p2 L^2 J\right)+(1-r)\log N.
 \tag{11}
\]
Here and below zero-probability branches contribute zero.
If \(\log J=o(\lambda)\), \(\log p=o(\lambda)\), \(\log L=o(\lambda)\), \(d=o(\lambda)\) and \(I(X;U)=o(\lambda)\), the entire contribution to the conditional entropy from \(A\) is \(o(\lambda)\).
In particular
\[
 \mathcal G(X)\le\mathbb E[\mathbf 1_{A^c}\Re F(X)]+o(1),
\]
since \(\Re F\le1\) on \(A\).
Under (8) the required bounds on \(d,\log p,\log J\) all hold.
A deterministic code that always succeeds at two positions with these bounds on the list size and side information leaves only \(o(\lambda)\) output entropy, even if the pair varies with the sample.

<a id="composite"></a>
## A composite period with a large fiber

Keep (8) for \(P,p\) and change the observation period to \(n=2p\).
Repeating a \(p\)-periodic solution twice embeds \(K_p(P)\) in \(K_{2p}(P)\), because repetition commutes with the shift.
On \(D\), imposing \(x_0(b)=0\) merely sets the first entry of \(b\) to zero.
Thus the observations at \(0,p\) in the longer period vanish together on a subgroup of size \(M\).
For the uniform law on this subgroup the two marginal entropies vanish, while
\[
           H(X)=\log M\sim\frac{2p\mu}{4}=\frac{\lambda}{4}
           \qquad(\lambda=2p\mu).
\]
For each fixed reciprocal input, (7) already gives this ratio as \(p\to\infty\), disproving a general extension of (10) with \(o(\lambda)\) loss to every distinct pair at composite periods.
For instance \(P(T)=T^2-3T+1\) is irreducible by its discriminant \(5\) and has a root larger than one.
Along any hypothetical shrinking sequence with (8), the same failure occurs at \(2p\) while (3) still holds.
The all-period inequality (4) remains applicable.

<a id="sparse"></a>
## Independent sparse summands on the same group

Consider the concrete experiment
\[
 X=x_*+\sum_{i=1}^{m}\xi_i w_i,\qquad
 x_*,w_i\in K,\qquad \Pr(\xi_i=1)=p_i,\qquad 0\le p_i\le\tfrac12,
 \tag{12}
\]
where the \(\xi_i\) are independent Bernoulli variables.
The \(w_i\) are fixed and can all be different.
If (12) is initially specified in \(\mathbb T^n\) and its law is supported on \(K\), the all-zero outcome and each positive-probability singleton outcome already force \(x_*\in K\) and \(w_i\in K\) for \(p_i>0\).
For \(n>d\), a nonzero vector supported at just one coordinate has \(d\) successive zeros, so it cannot be used.
A coordinatewise truncation of a solution must satisfy the recurrence again to be admissible.

Write \(\|t\|_{\mathbb T}=\operatorname{dist}(t,\mathbb Z)\) and set
\[
  I_j=\{i:w_{i,j}\ne0\text{ in }\mathbb T\},\qquad
  a_j=\sum_{i\in I_j}p_i,\qquad
  E_j^*=\sum_i p_i\|w_{i,j}\|_{\mathbb T}^2 .
\]
Thus \(a_j\) counts expected nonzero contributions before addition, even if they later cancel.
For \(m\ge1\),
\[
 \begin{split}
 H(X_j)&\le\sum_{i\in I_j} h(p_i)
          \le m h(a_j/m)\le a_j\log(\mathrm e m/a_j),\\
 |\phi_j|&\le \exp(-4 E_j^*).
 \end{split}
 \tag{13}
\]
Use zero for the first bound at \(a_j=0\).
The indicated bits determine \(X_j\), giving the first entropy bound.
Pad their probabilities with zeros to length \(m\) and use concavity of \(h\), followed by \(-(1-t)\log(1-t)\le t\).
For the second estimate, independence gives
\[
 |\phi_j|^2=\prod_i\left(1-4p_i(1-p_i)\sin^2(\pi w_{i,j})\right).
\]
Use \(1-u\le\exp(-u)\), \(1-p_i\ge1/2\) and \(|\sin(\pi t)|\ge2\|t\|_{\mathbb T}\), then take square roots.
Even perfect alignment of the phases cannot exceed this modulus.
With no summands the output is deterministic and has nonpositive gain.

<a id="overlap"></a>
### Locating entropy and cosine bias together

Suppose \(0<\mu\to0\), \(d=o(\lambda)\) and \(\mathcal G(X)\ge\delta\) for fixed \(0<\delta<1\).
In particular \(H(X)\ge\delta\lambda\) because \(\Re F\le1\).
To infer positive mean cosine from the gain we also need an upper bound on the entropy.
Here (1) gives \(H(X)\le\log N\le(1+\varepsilon)\lambda\) with \(\varepsilon=d\log2/\lambda=o(1)\), so \(\mathbb E\Re F(X)\ge\delta-\varepsilon\).
Without such a bound a large entropy term could account for the gain by itself.

For arbitrary periods use (4) with constant \(U\).
Put \(y_j=\min\{\log N,dH(X_j)\}/\lambda\).
Then
\[
 \delta\le\frac1n\sum_j(y_j+\Re\phi_j-1).
\]
Outside the set where both \(y_j\ge\delta/4\) and \(\Re\phi_j\ge\delta/4\), each summand is at most \(\delta/4+\varepsilon\).
Every summand is at most \(1+\varepsilon\).
Hence at least \(\delta n/2\) coordinates eventually satisfy
\[
     H(X_j)\ge\frac{\delta\lambda}{4d},
     \qquad \Re\phi_j\ge\frac{\delta}{4}.
 \tag{14}
\]
Separate positive averages of the two statistics would not by themselves establish this overlap.

At the primes in (8), (10) with constant \(U\) shows that at most one coordinate can have \(H(X_j)<\delta\lambda/3\).
Two such coordinates would give \(H(X)<2\delta\lambda/3+o(\lambda)\).
Also the fraction with \(\Re\phi_j\ge\delta/4\) is at least \(3\delta/4-\varepsilon\), by the mean bound and \(\Re\phi_j\le1\).
After deleting the possible exceptional coordinate we retain at least \(\delta n/2\) positions eventually, now with the first bound in (14) strengthened to \(\delta\lambda/3\).

<a id="threshold"></a>
### How much activity is necessary?

Assume in addition \(1\le m\le Cn\) for a fixed \(C\ge1\).
Use \(\kappa=d\) for the all-period calculation and \(\kappa=1\) for the primes in (8).
Let \(D_{\kappa}=\log(\kappa/\mu)\) and \(c_\delta=\delta/16\).
On the positions just found we have
\[
 \boxed{\displaystyle
   a_j\ge c_\delta\frac{\lambda}{\kappa D_{\kappa}},
   \qquad E_j^*\le \frac14\log(4/\delta).}
 \tag{15}
\]
Indeed the second bound follows from (13) and \(|\phi_j|\ge\delta/4\).
The function \(t\log(\mathrm e Cn/t)\) is increasing for \(0<t\le Cn\).
At \(t=c_\delta\lambda/(\kappa D_{\kappa})\), eventually below \(Cn\), it equals
\[
 \frac{c_\delta\lambda}{\kappa}
 \left(1+\frac{\log(\mathrm e C D_{\kappa}/c_\delta)}{D_{\kappa}}\right)
 < \frac{\delta\lambda}{4\kappa}
\]
for late inputs since \(D_{\kappa}\to\infty\).
Thus the first inequality in (13) forces the stated activity.

Under (3), \(\lambda/(\kappa D_{\kappa})\to\infty\) in both cases.
In fact \(\lambda/d\to\infty\) gives \(\kappa/\mu\le d/\mu=nd/\lambda\le n\) eventually, and (3) pays for \(d\log n\).
At each position in (15) the mean squared distance of a nonzero increment with weights proportional to its activation probability is therefore
\[
                 \frac{E_j^*}{a_j}
                 \le \frac{\log(4/\delta)}{4c_\delta}
                        \frac{\kappa D_{\kappa}}{\lambda}=o(1).
 \tag{16}
\]
This concerns the original torus distances of the summands, before cancellation.

For example, (12) under (3) and \(m\le Cn\) has \(\limsup\mathcal G(X)\le0\) if for every fixed \(c,A>0\),
\[
 \#\{j:a_j\ge c\lambda/(\kappa D_{\kappa}),\ E_j^*\le A\}=o(n).
 \tag{17}
\]
Indeed a subsequence with a fixed gain would contradict (17) by (15), with \(c=c_\delta\) and \(A=\tfrac14\log(4/\delta)\).
A sufficient instance of (17) is that outside \(o(n)\) positions, wherever \(a_j>0\), at least a fixed fraction \(\eta>0\) of the weight \(a_j\) comes from values with \(\|w_{i,j}\|_{\mathbb T}\ge\tau\) for a fixed \(\tau>0\).
There \(E_j^*\ge\eta\tau^2 a_j\), which diverges at the activity threshold.
Another instance is \(a_j=o(\lambda/(\kappa D_{\kappa}))\) uniformly outside \(o(n)\) positions.
Independence supplies the product in (13).
Checking (17) still requires information about the actual increments.
A lower bound on the sum of the energies over all positions would have to rule out concentration of that cost outside the positions in (15).

<a id="shifts"></a>
### Independent random shifts

A separate test makes precise what happens if the supports are moved independently.
Replace \(w_i\) in (12) by \(S^{R_i}w_i\), with the \(R_i\) independent uniform indices, independent also of all the bits.
The active value is random now, so the bit entropy estimate in (13) need not hold.
Write \(E(w)=\sum_j\|w_j\|_{\mathbb T}^2\).
At every coordinate the factor in the characteristic function is \(1-p_i+p_i F(w_i)\).
For \(|z|\le1\),
\[
 |1-p_i+p_i z|^2
 =1-2p_i(1-p_i)(1-\Re z)-p_i^2(1-|z|^2).
\]
Since \(1-\Re F(w_i)\ge8E(w_i)/n\), the modulus of the product is at most
\[
           \exp\!\left(-\frac4n\sum_i p_i E(w_i)\right).
 \tag{18}
\]
Thus \(d=o(\lambda)\) and \(n^{-1}\sum_i p_i E(w_i)\to\infty\) exclude a fixed gain by (1) and (2), even with different summands and no upper bound on their number.

For comparison, take shrinking strict records and primes with \(\mu\log n/(d\log(2d))\to\infty\).
By [C933 v116, (2)](../claims/Yin_C_G0933_v116.md#statement) with the pressure premise supplied by [v136](../claims/Yin_C_G0933_v136.md#scope), \(\mu\min_{0\ne w\in K}E(w)\to\infty\).
If \(\sum_{i:w_i\ne0}p_i\ge c\lambda\) for fixed \(c>0\), the quantity in (18) multiplying \(-4\) is at least \(c\mu\min_{0\ne w\in K}E(w)\).
The prime condition implies (3), since \(d,\mu^{-1}=O(\log n)\).
Only this application of (18) invokes the pressure consequence for individual points.
This test supplies no such divergence for a vanishing ratio of expected nonzero activations to \(\lambda\), or for shifts chosen jointly to preserve a common region.

<a id="boundary"></a>
## A boundary check with distinct nonuniform laws

The coefficient of \(1-q\) in (5) is attained to first order even by convolutions with rare activations.
Use (8), so \(\log N\sim\lambda\) and \(\log n=o(\lambda)\).
For late inputs \(N>2n+1\).
Each coordinate character on \(K\) is nontrivial, since otherwise shift invariance would force \(K=0\).
Its sum over \(K\) is zero by translation.

Choose a nonzero real function \(g\) on \(K\) with \(|g|\le1\), \(\sum_x g(x)=0\) and \(\sum_x g(x)e(x_j)=0\) for all \(j\).
There are at most \(2n+1\) real homogeneous constraints on \(N\) values, and one may rescale any nonzero solution.
Take \(m=\lceil1/\mu\rceil\) independent \(V_i\) with respective probabilities
\[
                 \Pr(V_i=x)=\frac{1+t_i g(x)}{N}
\]
for distinct \(0<t_i<1/2\).
The laws are positive, distinct and nonuniform, with all coordinate first moments zero.
Take independent Bernoulli bits \(\xi_i\) of parameter \(\mu\), independent of the \(V_i\), and set \(X=\sum_i \xi_i V_i\).

The probability of no activation is \(q=(1-\mu)^m\to\exp(-1)\).
Take this event as \(E_j\) for every \(j\) in (5), using constant \(U\) and the singleton lists \(\{0\}\).
On every other bit pattern the sum has zero first moments and largest atom at most \(3/(2N)\), by conditioning on all but one active variable.
For the moment assertion the remaining variable has zero first moments, and translating its law preserves the atom bound.
Both conclusions persist after mixing the nonempty patterns.
Even the probability of actual membership in \(\{0\}\) at each coordinate is \(q+o(1)\).
Indeed the coordinate image of \(D\) has size \(M\) by the invertibility of any pair of evaluations on \(R^2\), so at most \(N/M\) members of \(K\) vanish at the coordinate.
The atom bound gives conditional probability at most \(3/(2M)\) on nonempty patterns.
Consequently
\[
 \mathbb E\Re F(X)=q,\qquad
 (1-q)\log(2N/3)\le H(X)\le h(q)+(1-q)\log N.
\]
The lower estimate follows by conditioning on whether any activation occurred and using the upper bound on the conditional atom masses.
Thus \(\mathcal G(X)\to0\).
This example also explains the restriction to fixed \(w_i\) in (13).
Here a single activation can carry almost \(\log N\) nats, although the expected number of activations stays bounded.

<a id="scope"></a>
## Remaining arithmetic question

The [small additive growth test](../claims/Yin_C_G0933_v76.md#entropy) concerns a different action and takes its length limit at fixed input.
The [reflection test](../claims/Yin_C_G0933_v138.md#bound) charges the entropy of an exceptional conditional law after mixing.
The present comparison uses exact partial predictions and simultaneous restrictions on the marginal entropy and bias, without assuming small additive growth, reflection marginals or conditional uniformity.
The prime argument reuses the actual subgroup in v76, including the cost of its index in the whole solution group.

Can the arithmetic of a hypothetical shrinking record supply distinct admissible increments with the common small coordinates required in (15) and enough entropy **after addition** to give (2) a fixed positive excess?
The estimates in (15) leave both the collisions and the arguments of the complex first moments uncontrolled.
Correlated activations also require a new calculation in place of the product in (13).
The [single integral representative test](../claims/Yin_C_G0933_v127.md#pressure) retains its separate index and cost requirements.

By the [strict record reduction](../claims/Yin_C_G0933_v35.md#records), failure of the unrestricted gap supplies shrinking monic irreducible unit minima, eventually reciprocal.
A construction giving the gain under (3) on a subsequence of every such sequence would contradict the pressure comparison.
The entropy calculations allow the Salem signature and arbitrary additional expanding directions.
They give no such construction and no family with shrinking positive total measure.
