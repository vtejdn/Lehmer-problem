---
author: Yin
---

# Prediction from three noisy polynomial images and the information in integer carries

A research delegate for Yin developed this proof draft as a project deduction on 2026-12-15T05:50 UTC for [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) under the [joint Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether observing the common product of the two signed filters helps to predict the relative bits of the original power pair.
We extend [the experiment in C932 v1](Yin_C_G0932_v1.md#experiment) by giving the predictor a third noisy output on both parity classes.
We also compare this observation with disclosure of the actual clean integer carries.
The [decision on v1](Yin_C_G0932_v1.md#decision-dyadic-prediction) and [independent finding R1800](../audits/reviews/Yin_R_G1800_v1.md#finding) concern the two-output result.

On the cyclotomic inputs of v1, even the entire three-output process leaves the prediction advantage tending to zero at every allowed exponential precision.
The clean carry parities give almost perfect successive prediction there, but retain almost a full bit of conditional entropy per target.
For nontorsion inputs we isolate a different integral \(R\) required for success.
The [comparison of two power towers](#comparison) tests how much the powering identities themselves say about \(R\) when one denominator prime is allowed.

<a id="statement"></a>
## Three observations of one input

Let \(a=A\) and \(b=B\) satisfy the [pair hypotheses of v1](Yin_C_G0932_v1.md#statement).
Thus they are monic reciprocal integer polynomials of the same even degree \(d\ge2\), with constant terms one, coprime over \(\mathbb Q\) and congruent modulo two.
Put \(c(z)=b(-z)\) and assume
\[
                         a(z^2)=b(z)c(z).
\]
We distinguish the original pair \(a,b\) from the signed pair \(c,b\).
The [clean joining](#joining) also assumes \(\gcd(b,c)=1\) over \(\mathbb Q\).
Of these two coprimality hypotheses, the three-channel bound itself only needs \(\gcd(a,b)=1\).

Use natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Write \(e(t)=\exp(2\pi i t)\) and integrate with circle probability \(d\nu=dt\) at \(z=e(t)\).
Write \(x^+=\max(x,0)\), \(x^-=\max(-x,0)\) and use logarithms of moduli almost everywhere.
Represent \(\mathbb T=\mathbb R/\mathbb Z\) by \([0,1)\), denote fractional parts by braces and put \((f(S)x)_i=\sum_k f_k x_{i+k}\) for \(f(z)=\sum_k f_k z^k\).

<a id="experiment"></a>
**Definition.**
Take a two-sided sequence \(X\) of independent Haar variables on \(\mathbb T\) and three independent sequences \(G,G',G''\) of independent real standard Gaussians, independent of \(X\).
At scale \(\sigma\ge0\), use the outputs
\[
 Y=\{a(S)X+\sigma G\},\qquad Z=\{b(S)X+\sigma G'\},\qquad
 W=\{a(S^2)X+\sigma G''\}.
\]
Here \(W\) denotes the third output, replacing the symbol used for a weight in v1.
At each index define
\[
 U=\{2Y\},\qquad V=\{2Z\},\qquad
 D=\lfloor2Y\rfloor-\lfloor2Z\rfloor\pmod2 .
\]
The predictor observes \(W\) itself, including its half bit at each site.
The third output uses all consecutive sites, so its even and odd sites see the two subsequences of the same input that enters \(Y,Z\).

For \(N\ge1\) use the integer intervals \(I=[0,N+d)\), \(J_0=[0,N)\), \(I_0=[0,d)\) and \(I_1=[d,N+d)\).
Only \(X_{[0,N+2d)}\) is needed.
Set
\[
 \mathcal O_N=(U_I,V_I,W_{J_0},D_{I_0}).
\]
The first \(d\) bits here are the true bits at noise level \(\sigma\).
For \(i\in I_1\) let \(\alpha_i\) be the supremum of prediction success probability minus \(1/2\) for \(D_i\) from \(\mathcal O_N,D_{[d,i)}\), over measurable binary predictors.
Every preceding bit supplied is its true value, without propagation of any past guess.
Write \(\bar a^{(3)}_{\sigma,N}=N^{-1}\sum_{i\in I_1}\alpha_i\).
Let \(a^{(3)}_{\sigma,\infty}\) be the corresponding advantage for \(D_0\) from all \(U,V,W\) on \(\mathbb Z\) and all \(D_i\) with \(i<0\).

<a id="weights"></a>
**Definition.**
Put
\[
 w_1=1+|c|^2,\qquad
 w_2=|b|^2+\frac{|a|^2}{1+|c|^2},\qquad
 L_i=\tfrac12\int\log w_i\,d\nu\quad(i=1,2),
\]
\[
 \Theta(s)=\sum_{k\in\mathbb Z}e^{-4\pi^2s^2 k^2}\quad(s>0),\qquad
 \epsilon_\sigma=\log\Theta(\sigma e^{L_1})+\log\Theta(\sigma e^{L_2})
 \quad(\sigma>0).
\]
Both weights are continuous and strictly positive, since \(a,b\) have no common zero.
Use \(H\) for discrete entropy in nats, with conditional entropy averaged over the conditioning variables, and put \(h_2(p)=-p\log p-(1-p)\log(1-p)\) with \(0\log0=0\).

For every \(\sigma>0\) and every \(N\ge1\),
\[
 \boxed{\quad
 2(\bar a^{(3)}_{\sigma,N})^2
 \le \log2-\frac{H(D_{I_1}\mid\mathcal O_N)}N
 \le \min\{\epsilon_\sigma,\,2(\log2)\bar a^{(3)}_{\sigma,N}\}.
 \quad}                                                               \tag{13}
\]
Moreover \(\bar a^{(3)}_{\sigma,N}\to a^{(3)}_{\sigma,\infty}\) as \(N\to\infty\) for each fixed input pair and positive scale.
In particular \(2(a^{(3)}_{\sigma,\infty})^2\le\epsilon_\sigma\), so each single-site advantage using any finite subset of those observations and the true past is at most \(\sqrt{\epsilon_\sigma/2}\).
The optimal advantages in the finite and infinite experiments are nonincreasing in \(\sigma\).

For the [separated cyclotomic family](#collapse) of v1, with \(j\to\infty\) dyadic, every fixed \(C>0\) satisfies
\[
 \boxed{\quad
 \sup_{\sigma\ge e^{-Cj}}\ \sup_{N\in\mathbb N_{\ge1}\cup\{\infty\}}
 \bar a^{(3)}_{\sigma,N}\longrightarrow0,
 \qquad \bar a^{(3)}_{\sigma,\infty}:=a^{(3)}_{\sigma,\infty}.
 \quad}                                                               \tag{14}
\]

<a id="carries"></a>
**Definition.**
For the doubled clean input \(\Xi=\{2X\}\) put \(u_f=\{f(S)\Xi\}\) and \(k_f=\lfloor f(S)\Xi\rfloor\) for \(f=a,b,c\).
Define the integer difference and its parity on \(J_0\) by
\[
 \mathcal J_f=\lfloor b(S)u_f\rfloor-\lfloor f(S)u_b\rfloor,\qquad
 J_f=\mathcal J_f\bmod2\qquad(f=a,c).
\]
All floors use the actual real sums.
The two compositions giving \(\mathcal J_c\) have common polynomial \(a(z^2)\).
Those giving \(\mathcal J_a\) have common polynomial \(a(z)b(z)\).

For every \(\sigma\ge0\) put \(p_\sigma=\min(1/2,4\sigma\sqrt{2/\pi})\).
Then
\[
 \boxed{\begin{aligned}
 \big|H(J_a\mid\mathcal O_N)-H(D_{I_1}\mid\mathcal O_N)\big|
       &\le (N+d)h_2(p_\sigma),\\
 H(D_{I_1}\mid\mathcal O_N,J_a)&\le (N+d)h_2(p_\sigma).
 \end{aligned}}                                                       \tag{15}
\]
On the family in (14), \(a=c\).
At \(\sigma=e^{-Cj}\) and \(N=d\), the conditional entropy of \(J_c\) given \(\mathcal O_d\), divided by \(d\), tends to \(\log2\).
Disclosing \(J_c\) increases the optimal mean successive advantage to a quantity tending to \(1/2\).
For general inputs, [formula (19)](#transfer) identifies the additional parity needed to pass from the signed carries to the original pair.

<a id="joining"></a>
## Independent clean lifts over the common image

Suppose \(b,c\) are coprime.
Write \(L=\{b(S)X\}\), \(M=\{c(S)X\}\) and \(W_0=\{a(S^2)X\}\).
Integrality gives
\[
                 \{c(S)L\}=W_0=\{b(S)M\}.
\]
Conditionally on \((W_0)_{J_0}\), the two clean blocks \(L_I,M_I\) are independent and uniform on their respective solution sets.
In fact each can be generated by taking its initial \(d\) coordinates independently Haar and solving the recurrence with this common right hand side.

To prove this, first generate an independent Haar right hand side of length \(N\) and two independent Haar initial blocks, also independent of that right hand side.
The leading coefficients of \(c,b\) are one, so each recurrence determines the entire block.
For a character on the pair, write its integer frequency polynomials \(h,k\) of degrees less than \(N+d\) as
\(h=cp+h_0,\ k=bq+k_0\), where the remainders have degrees less than \(d\).
The terms with \(p,q\) pair with the right hand side, and the remainders pair with the initial coordinates.
Thus the character has expectation one precisely when \(h_0=k_0=0\) and \(p+q=0\), and zero otherwise.
For the actual input, the condition is \(bh+ck=0\) by independence of the input coordinates.
Coprimality and monic division give exactly \(h=cp,\ k=-bp\), with \(\deg p<N\), including the zero pair.
The two distributions agree by trigonometric approximation, and the right hand side is determined by the pair.
Uniformity on each solution set follows since the initial coordinates parametrize it by a translate of a group isomorphism from \(\mathbb T^d\).

The same description holds given the entire two-sided \(W_0\).
Generate an independent Haar sequence for \(W_0\) and extend both recurrences backwards as well, using their unit constant terms.
For each fixed right hand side, moving either initial block by one position is a translation followed by an invertible integral change of coordinates with integral inverse.
It preserves Haar probability, independently in the two blocks.
Thus the finite construction applies on every translated interval and proves equality of the process laws.
This conditional independence concerns the clean signed pair given its clean product.
Conditioning on a noisy image of that product is a different operation.

<a id="argument"></a>
## Character calculation for all three outputs

For the experiment in (13) use product Haar probability on the three output blocks as reference.
Represent a character by integer polynomials \(h,k,\ell\) of degrees less than \(N+d,N+d,N\), respectively.
Averaging over the common input kills its expectation unless
\[
                           ah+bk+bc\ell=0.
\]
Every coefficient of the left side pairs with an available input site, since its degree is less than \(N+2d\).
As \(a,b\) are coprime and \(b\) is monic, the solutions are exactly
\[
                  h=bp,\qquad k=-ap-c\ell,\qquad \deg p,\deg\ell<N .
\]
These frequencies obey all three length restrictions.
For each solution the expectation is
\(\exp(-2\pi^2\sigma^2 E(p,\ell))\), where Euclidean coefficient norms give
\[
 \begin{aligned}
 E(p,\ell)
 &=\|bp\|_2^2+\|ap+c\ell\|_2^2+\|\ell\|_2^2\\
 &=\int w_1\left|\ell+\frac{\bar c a}{1+|c|^2}p\right|^2d\nu
      +\int w_2|p|^2d\nu .
 \end{aligned}                                                        \tag{16}
\]
The cross term in the completed square is \(2\operatorname{Re}(ap\overline{c\ell})\).
This uses the actual joint noise in the three coordinates.

For any \(\sigma\ge0\), translate \(Y_I\) by \(v/2\) for \(v\in\mathbb F_2^{N+d}\) with \(b(S)v=0\) on \(J_0\) modulo two.
The character description shows that the joint law is invariant, because \(h=bp\) on its support in frequency space.
This translation fixes \(U_I,V_I,W_{J_0}\) and adds \(v\) to \(D_I\).
Every choice of the initial \(d\) bits of \(v\) extends uniquely by monicity.
Thus the true starting bits are uniform conditional on the three observations.
The same reasoning works for any \(d\) consecutive positions by the unit constant term.

<a id="gaussian"></a>
## Summing the two polynomials of frequencies

Assume \(\sigma>0\).
The joint law has a positive continuous density \(\rho\) by convolution with independent periodized Gaussians.
The Fourier series converges absolutely by the Gaussian bound on the original integer frequencies.
Jensen under \(\rho\) and Parseval give
\[
 \int\rho\log\rho\ \le\ \log\int\rho^2
       =\log\sum_{p,\ell}\exp(-4\pi^2\sigma^2 E(p,\ell)).
\]
For each \(w\in\{w_1,w_2\}\) put \(L_w=\tfrac12\int\log w\,d\nu\).
Use the real inner product with squared norm \(\|v\|_w^2=\int w|v|^2d\nu\).
For any shift \(r\) of finite weighted norm,
\[
 \sum_{v\in\mathbb Z[z],\,\deg v<N}
       e^{-4\pi^2\sigma^2\|v+r\|_w^2}
       \ \le\ \Theta(\sigma e^{L_w})^N .                              \tag{17}
\]
Indeed, project \(r\) orthogonally onto the real span of \(1,z,\ldots,z^{N-1}\).
Its perpendicular component only decreases the sum.
By [C926 v5, Gaussian duality](Yin_C_G0926_v5.md#duality) on that span the sum is maximal at zero shift, with scale \(1/(2\sqrt\pi\,\sigma)\) in its [lattice convention](Yin_C_G0926_v5.md#gaussians).
As in [the monic residual calculation of v1](Yin_C_G0932_v1.md#converse), Gram–Schmidt in increasing degree gives lengths \(\lambda_i\ge e^{L_w}\).
In fact the residual polynomial is monic, and every such \(P_*\) satisfies
\[
 \log\int w|P_*|^2d\nu\ \ge\ \int\log w\,d\nu+2m(P_*)\ \ge\ 2L_w
\]
by the monic root formula, including degree zero.
The squared norm of \(v\) is a sum of \(\lambda_i^2(v_i+\sum_{k>i}\gamma_{ik}v_k)^2\) with real coefficients \(\gamma_{ik}\).
Summing first over \(v_0\) and then in increasing order, the one-dimensional centered maximum at each step bounds that sum by \(\Theta(\sigma\lambda_i)\le\Theta(\sigma e^{L_w})\).
All summands are nonnegative, which proves (17).

Apply (17) first to \(\ell\) in (16) with \(p\) fixed.
The displayed shift is a bounded function for each such \(p\), so no polynomial or integrality assumption on the shift is needed.
Apply (17) next to \(p\) with \(w_2\) and zero shift.
We obtain
\[
                         \int\rho\log\rho\le N\epsilon_\sigma.        \tag{18}
\]
This estimate concerns the full three-output density relative to product Haar.
A bound on the dependence of just \(Y,Z\) would omit the frequencies with \(\ell\ne0\).

<a id="bits"></a>
## Entropy of the successive predictions

Under reference Haar measure the discarded half bits of \(Y,Z\) are independent fair bits independent of the doubled outputs and \(W\).
Hence \(D_{I_1}\) is uniform independent of \(\mathcal O_N\) there.
For the actual law the relative entropy after observing \((\mathcal O_N,D_{I_1})\) is at most (18), by conditional Jensen for \(s\log s\) applied to the reference conditional mean of \(\rho\).
Factoring that observed density into the density of \(\mathcal O_N\) and the conditional probabilities of \(D_{I_1}\) divided by \(2^{-N}\), the entropy is the sum of the nonnegative marginal relative entropy and
\(N\log2-H(D_{I_1}\mid\mathcal O_N)\).

Expanding the conditional word probabilities into successive conditional probabilities gives
\[
 N\log2-H(D_{I_1}\mid\mathcal O_N)
    =\sum_{i\in I_1}\mathbb E\big[\log2-h_2(1/2+\beta_i)\big],
\]
where \(\beta_i\) is the absolute deviation from \(1/2\) of the conditional probability of \(D_i=1\) given \(\mathcal O_N,D_{[d,i)}\).
Choosing the more likely bit gives \(\alpha_i=\mathbb E\beta_i\).
The [binary bounds in v1](Yin_C_G0932_v1.md#bits) give
\(2s^2\le\log2-h_2(1/2+s)\le2s\log2\) for \(0\le s\le1/2\).
Averaging and using the square of the mean for the lower bound proves (13).
No positive-density argument has been used at zero noise.

<a id="limit"></a>
## Passing to the full past and all output sites

Fix the pair and \(\sigma>0\).
For an integer \(m\ge1\), let \(a_m\) be the advantage for \(D_0\) from \(U,V,W\) on \([-m,m]\) and \(D\) on \([-m,0)\).
Then \(a_m\) increases to \(a^{(3)}_{\sigma,\infty}\).
Indeed the events approximable in probability by events from these increasing finite windows form a sigma algebra.
They are closed under complements and finite unions, and a countable union is approximated first by a finite subunion by continuity of probability from below.
They contain the generating events of the full observation sigma algebra.
Approximating the event on which a given predictor outputs one changes its success probability by at most the probability of the symmetric difference.

By stationarity each \(\alpha_i\le a^{(3)}_{\sigma,\infty}\).
For \(\max(d,m)\le i<N-m\) the translated observations for \(a_m\) are all available, including the preceding \(m\) true bits, so \(\alpha_i\ge a_m\).
For fixed \(m,d\) the fraction of these sites among the \(N\) targets tends to one.
Taking the lower limit in \(N\) and then increasing \(m\) proves the asserted convergence and the bound for all observations.
Only after this fixed-input argument do we vary the polynomials or the noise scale.

<a id="noise"></a>
## Increasing the noise while keeping the true past

For \(0\le\sigma_1\le\sigma_2\), add independent centered Gaussian increments of variance \(\sigma_2^2-\sigma_1^2\) at each site of each undoubled output.
The resulting law after reduction is the one at \(\sigma_2\).
This experiment can be simulated from the allowed data at \(\sigma_1\) even though \(Y,Z\) themselves are hidden.
For an increment \(s\) in \(Y_i\), the doubled observation becomes \(\{U_i+2s\}\), and its discarded bit changes by \(\lfloor U_i+2s\rfloor\bmod2\).
Indeed \(2Y_i=U_i+\lfloor2Y_i\rfloor\) and reducing \(Y_i+s\) modulo one changes its double by an even integer.
The corresponding change in \(Z_i\) is known from \(V_i\) and its own increment.
The change in the relative bit is therefore known at each site, including the target, and the observation of \(W\) is updated directly.
Transform all the supplied true past bits, apply a predictor for \(\sigma_2\) and undo the known change in its target.
Its success probability averaged over the increments equals that of the predictor at \(\sigma_2\).
For fixed increments the resulting predictor is measurable from the original permitted data, so its success is bounded by the optimum at \(\sigma_1\).
This proves monotonicity for each finite prediction and for the entire process.

<a id="transfer"></a>
## Which integer carries determine the bits

For \(f=a,c\), put \(\kappa_f=(k_f-k_b)\bmod2\) on \(I\).
Write \(2X=\Xi+\xi\) with \(\xi\) the vector of integer half bits of \(X\).
At zero noise the discarded bit of \(\{f(S)X\}\) is
\(\lfloor f(S)(2X)\rfloor\bmod2=(k_f+f(S)\xi)\bmod2\).
Both choices of \(f\) are congruent to \(b\) modulo two, so the clean relative bits for \(f,b\) are exactly \(\kappa_f\).
In particular \(D^0=\kappa_a\) for the original experiment.

The two real expressions \(b(S)u_f\) and \(f(S)u_b\) have identical fractional parts, since both reduce to \(\{(bf)(S)\Xi\}\).
Their floor difference equals their real difference.
Consequently
\[
 \mathcal J_f=f(S)k_b-b(S)k_f,\qquad
 J_f=b(S)\kappa_f\pmod2,\qquad
 J_a-J_c=b(S)(k_a-k_c)\pmod2 .                                        \tag{19}
\]
In the last formula \(k_a-k_c\) uses the floor of \(a(S)\Xi\) and that of \(c(S)\Xi\), before reduction.
The identity \(a(S^2)=b(S)c(S)\) identifies the two paths for \(J_c\).
It does not replace \(a(S)\) by \(c(S)\) in the target bits.

Put \(E=(D_I-\kappa_a)\bmod2\).
Either clean output at a single site is Haar, by the unit constant coefficient and independence of the input sites.
For a translation by a fixed \(s\) on the circle, a half bit can change only across one of the two boundaries, on a set of measure at most \(2|s|\).
Condition on each Gaussian noise and use the union bound to get
\(\Pr(E_i=1)\le4\sigma\mathbb E|G_0|=4\sigma\sqrt{2/\pi}\).
By monotonicity of binary entropy up to \(1/2\) and its global maximum there, \(H(E_i)\le h_2(p_\sigma)\).
The chain rule and concavity of entropy give
\(H(E)\le\sum_{i\in I}H(E_i)\le(N+d)h_2(p_\sigma)\).
No independence of the error bits is required.

Given the true noisy \(D_{I_0}\), the transformation from \(D_{I_1}\) to \(b(S)D_I\bmod2\) is bijective, by solving for \(D_{d+i}\) in order of \(i\in J_0\).
Its right hand side is \(J_a+b(S)E\bmod2\).
Thus given \(\mathcal O_N,E\), each of \(J_a,D_{I_1}\) determines the other.
Both conditional entropies of one given the other and \(\mathcal O_N\) are at most \(H(E)\).
Expanding their joint conditional entropy in the two orders proves (15).
In particular the error accounting includes all first \(d\) bits, even though their noisy values are disclosed.

<a id="collapse"></a>
## A common noisy product still fails on the cyclotomic inputs

Let \(j=2^k\to\infty\) and take an odd squarefree \(M_*\) from [C917 v147, (7) and the separated product estimate](Yin_C_G0917_v147.md#obstruction) with
\[
 t_{M_*}=\int\log^+|\Phi_{M_*}/\Phi_{2M_*}|\,d\nu\longrightarrow\infty .
\]
Use \(P=\Phi_{jM_*}\) and the [full power lists in C932 v1](Yin_C_G0932_v1.md#arithmetic), so \(F_n(z)=\prod_{P(\beta)=0}(1-\beta^n z)\) includes all multiplicities.
By [the cyclotomic calculation of v1](Yin_C_G0932_v1.md#torsion),
\[
 d=(j/2)\varphi(M_*),\qquad
 b=F_{j/2}=\Phi_{2M_*}^{\,j/2},\qquad
 a=F_j=\Phi_{M_*}^{\,j/2}=c .
\]
In particular the pair hypotheses hold, and negation exchanges these two primitive orbits.
Here we use the [primitive-root convention of Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001), pp. 3 and 6–7.
The common product is also the product of the original pair in this case.

Put \(x=\log|b|,\ y=\log|c|\) and \(T=\int x^+d\nu\).
The three functions \(x,y,x+y\) have the same distribution, since negation and squaring preserve probability arclength and \(bc=a(z^2)\) with \(a=c\).
Their means are zero.
Consequently
\[
 2T\ge\int(y-x)^+d\nu=(j/2)t_{M_*},\qquad L_1\ge T .
\]
As \(|c|/\sqrt{1+|c|^2}\ge\min(1,|c|)/\sqrt2\), we have
\[
 \begin{aligned}
 L_2
 &\ge\int\max(x,\min(y,0))\,d\nu-\tfrac12\log2\\
 &=T-\int\min(x^-,y^-)\,d\nu-\tfrac12\log2\\
 &\ge T/2-\tfrac12\log2 .
 \end{aligned}
\]
Indeed \(2\min(x^-,y^-)\le(x+y)^-\), and the last function has integral \(T\).
Thus \(L_i/j\to\infty\) for \(i=1,2\).
For every fixed \(C>0\), both arguments of \(\Theta\) tend uniformly to infinity on \(\sigma\ge e^{-Cj}\).
The Gaussian series decreases to one, proving (14) by (13) and its limit.

At \(N=d\) and \(\sigma=e^{-Cj}\), (13) gives \(H(D_{I_1}\mid\mathcal O_d)/d\to\log2\).
The first line of (15) transfers this to \(J_a=J_c\), since \(2h_2(p_\sigma)\to0\).
The second line gives \(H(D_{I_1}\mid\mathcal O_d,J_c)/d\to0\).
Expanding this entropy over the true past and using the upper chord bound for the binary deficit as in (13) gives mean optimal advantage tending to \(1/2\) with \(J_c\) supplied.
Any carry computed from the three available noisy observations and permitted past is already a measurable function of those data and is subject to (14).
This example is torsion and the powers lose degree as minima for \(j>2\).

<a id="tower"></a>
## The remaining integral at a nontorsion power pair

Use the [admissible sequences and parameter choice of v1](Yin_C_G0932_v1.md#criterion).
Fix \(0<M_0<(\log2)/8\).
Each \(P\) is a monic reciprocal minimum of a nontorsion algebraic unit preserving degree under every positive power, with \(\mu=m(P)\to0^+\).
For each sufficiently late term let \(j\) be the largest dyadic integer at least two with \(3j\mu/2\le M_0\).
Then \(M_0/3<j\mu\le2M_0/3\).
For \(a=F_j,\ b=F_{j/2}\), the [power congruence](Yin_C_G0911_v1.md#digits) gives \(a\equiv b\bmod j\).
Preservation of degree makes the two polynomials irreducible of degree \(d\), and their distinct measures \(j\mu\) and \(j\mu/2\) give coprimality.
The polynomials \(b,c\) are also coprime, since opposite roots of \(b\) would collide at the next power.
In particular \(a\ne c\) by their different measures.
These observations use the full \(d/2\) free coefficients at the original degree, as in [C910 v16](Yin_C_G0910_v16.md#observations).
In fact the complete coefficient identity in the character calculation uses the integral torus maps themselves.
The [denominator calculation in v1, (9)](Yin_C_G0932_v1.md#arithmetic) applies to the original pair retained here.

<a id="residual"></a>
**Definition.**
For \(h(t)=\log|b(e(t))|\) and \(g(t)=\log|a(e(t))|\), put
\[
 \begin{aligned}
 R
 &=\int_0^1\big(g(t)-h(t)-h(t+1/2)^+\big)^+\,dt\\
 &=\int_0^1\big(g(t)-g(2t)-h(t+1/2)^-\big)^+\,dt .
 \end{aligned}                                                        \tag{20}
\]
The second equality uses \(g(2t)=h(t)+h(t+1/2)\).
Set \(K=\exp(\tfrac12\int\log(|a|^2+|b|^2)d\nu)\) as in v1.

Writing \(v=|a|/\max(1,|c|)\), we have
\(\max(|b|,v)/\sqrt2\le\sqrt{w_2}\le\sqrt2\max(|b|,v)\).
Thus
\[
                |L_2-m(b)-R|\le\tfrac12\log2 .                       \tag{21}
\]
By the first limit of [C917 v111, (1)–(2)](Yin_C_G0917_v111.md#statement) at prime two, \(m(a-b)/j\to\infty\).
Indeed \(j\to\infty\) and \((j+j/2)\mu\le M_0\).
But
\[
 m(a-b)\le\log2+\int g^+dt+\int h^+dt
        \le\log2+3\int h^+dt\le\log2+3L_1
\]
by the same doubling identity and the distribution of \(c\).
Thus \(L_1/j\to\infty\) on any such sequence.
If the three-channel advantage is at least a fixed \(\delta>0\) at some \(\sigma\ge e^{-Cj}\) on a subsequence, for fixed \(C>0\) and even with varying window lengths or all observations, then (13) requires \(\log\Theta(\sigma e^{L_2})\ge\delta^2\) eventually there.
Hence \(L_2\le Cj+O_\delta(1)\) and \(R\le Cj+O_\delta(1)\).
Conversely \(R/j\to\infty\) forces the loss of advantage in (14) on that sequence.
A bound \(R=O(j)\) alone supplies no converse to (13).

<a id="upper"></a>
## An upper bound that propagates to odd multiples

For any monic reciprocal \(P\) of even degree with constant term one, write
\(g_n(t)=\log|F_n(e(t))|\) and \(\Delta_n=\tfrac12\|g_n(t)-g_n(2t)\|_1\) for \(n\ge1\).
For even \(n\) let \(R_n,K_n\) denote (20) and the pair height \(K\) at \(a=F_n,\ b=F_{n/2}\).
Here these real integrals may also be used for nonintegral lists.
They satisfy
\[
 R_n\le\Delta_n\quad(n\ \text{even}),\qquad
 \frac{\Delta_{mn}}{mn}
      \le (1+v_2(m))\frac{\Delta_n}{n}\quad(m,n\ge1),                \tag{22}
\]
where \(v_2(m)\) is the exponent of two in \(m\).
Thus an \(O(n)\) estimate for the variation would also control \(R\) at all even powers obtained by odd multiplication of that \(n\).

The first inequality follows by dropping the nonnegative subtraction in (20), since \(g_n-g_n(2\,\cdot)\) has mean zero.
For an integrable function \(f\) put
\[
 D_* f(t)=f(2t),\qquad
 P_m f(t)=\frac1m\sum_{s=0}^{m-1}f((t+s)/m),\qquad
 E_* f(t)=\tfrac12(f(t)+f(t+1/2)).
\]
The [power averaging argument of C917 v7](Yin_C_G0917_v7.md#transfer) at primes gives \(g_{mn}=mP_m g_n\) by iteration.
Indeed the \(m\) preimages of \(e(t)\) give the product \(1-\beta^{nm}e(t)\) for each factor with base \(\beta^n\).
The \(P_m\) are contractions on \(L^1\) by averaging and change of variables, and compose by multiplying indices.
For odd \(m\), \(P_mD_*=D_*P_m\) by permutation of the residues.
For even \(m\), \(P_mD_*=P_{m/2}\) and \(D_*P_m=E_*P_{m/2}\).
Therefore
\[
 (I-D_*)P_m f=P_m(I-D_*)f+(I-E_*)P_{m/2}f
 \qquad(m\ \text{even}).
\]
Since \(I-E_*\) is half a difference of translations, it is contractive, and \((I-E_*)D_*=0\).
The second term in this display has norm at most \(\|(I-D_*)P_{m/2}f\|_1\).
Iteration to the odd part proves (22).

<a id="comparison"></a>
## What complete power lists allow with one denominator prime

The transfer (22) leaves the starting estimate open.
We show that actual power identities and preservation of degree, even with arbitrarily many powers tested at once, allow two different behaviors if integrality at one prime is omitted.

Let \(j\to\infty\) through dyadic integers, let \(H_*\ge j\) be any prescribed finite integer at each stage and let \(q\) be any odd prime, which can vary with the stage.
For the same \(M_0\) as above there are two sequences of monic reciprocal polynomials in \(\mathbb Z[1/q][z]\) of the same degree at each stage, irreducible over \(\mathbb Q\), with nontrivial denominator a power of \(q\).
Each has one real root greater than one, its reciprocal and otherwise simple nonreal circle roots.
Every positive power preserves degree and
\[
                 M_0/3<j\,m(P)<2M_0/3.
\]
Thus the largest dyadic exponent selected by the real measure condition is exactly \(j\).
In both sequences
\[
 \inf_{\substack{2\le n\le H_*\\2\mid n}}\frac{\log K_n}{n}
       \longrightarrow\infty .
\]
In the first sequence and the second sequence, respectively,
\[
 \boxed{\quad
 \inf_{\substack{2\le n\le H_*\\2\mid n}}\frac{R_n}{n}\longrightarrow\infty,
 \qquad
 \sup_{\substack{2\le n\le H_*\\2\mid n}}\frac{\Delta_n}{n}=O(1).
 \quad}                                                               \tag{23}
\]
In particular the second sequence has \(R_n=O(n)\) throughout the range.
These are tests of the real integrals only.
They use no torus homomorphism for the rational filters.

<a id="centers"></a>
### Two finite lists before perturbation

Choose an integer \(r\to\infty\) and an even common multiple \(L_*\) of \(1,\ldots,H_*\).
Take the two circle polynomials
\[
 C_1(z)=(1-z^{L_*})^{2(2^r-1)},\qquad
 C_2(z)=\prod_{\ell=0}^{r-1}(1-z^{2^\ell L_*})^2 .
\]
Their degrees agree and both are monic reciprocal with constant term one.
Let \(f(t)=\log|1-e(t)|\) and \(S_r(t)=\sum_{\ell=0}^{r-1}f(2^\ell t)\).
In the two cases put \(F=(2^r-1)f\) and \(F=S_r\), respectively.
For even \(n\le H_*\), put \(s=L_*t/n\).
The contributions of \(C_i\) to \(g_n(t),g_{n/2}(t)\) are exactly
\[
                         2nF(s),\qquad nF(2s).
\]
Indeed, for \(n\mid k\), raising all the \(k\)-th roots of unity to the \(n\)-th power gives each \((k/n)\)-th root of unity \(n\) times.
The second contribution is unchanged by \(t\mapsto t+1/2\), and \(s\bmod1\) has Haar distribution.
Both functions have mean zero by the root formula.
For the circle list alone,
\[
 \frac{\log K_n}{n}
 \ge \int_0^1\max(2F(s),F(2s))\,ds
 =\tfrac12\|2F-D_*F\|_1\ge\tfrac12\|F\|_1.                          \tag{24}
\]
For \(C_1\) the exact value of \(R_n/n\) is
\[
 (2^r-1)\int_0^1\big(2f(s)-2f(2s)-f(2s)^-\big)^+\,ds.
\]
This finite integral is strictly positive on account of a punctured neighborhood of \(s=1/2\), where \(f(s)\) tends to \(\log2\) and \(f(2s)\) tends to \(-\infty\).
For \(C_2\), telescoping gives
\[
 \Delta_n/n=\|S_r-D_*S_r\|_1
             =\|f-f(2^r\,\cdot)\|_1\le 2\|f\|_1 .
\]

<a id="moments"></a>
### A first absolute moment for the second list

We verify the growth needed in (24).
Put \(u=f-f(\,\cdot+1/2)=2f-D_*f\) using \(1-z^2=(1-z)(1+z)\).
This is the function used in [C917 v147, (7)](Yin_C_G0917_v147.md#obstruction).
Here the dilations are successive powers of two, so we do not use the independent limit for separated odd divisors.
The function \(u\) changes sign under \(t\mapsto t+1/2\), is nonzero on an interval and has only logarithmic singularities.
Hence \(v=\int u^2>0\) and \(w=\int u^4<\infty\).
Write \(T_r=\sum_{\ell=0}^{r-1}u(2^\ell\,\cdot)\) and \(T_0=0\).
In \(T_r=u+D_*T_{r-1}\), translation by \(1/2\) fixes the second summand.
All terms odd in \(u\) integrate to zero in the second and fourth moment expansions.
Hence \(\int T_r^2=rv\) and, with \(M_r=\int T_r^4\), Cauchy–Schwarz gives
\[
 M_r\le M_{r-1}+6\sqrt{wM_{r-1}}+w
       \le(\sqrt{M_{r-1}}+3\sqrt w)^2 .
\]
Thus \(M_r\le9r^2w\).
Hölder yields \(\|T_r\|_1\ge(rv)^{3/2}/\sqrt{M_r}\gg\sqrt r\).
Since \(T_r=S_r+f-f(2^r\,\cdot)\), we obtain \(\|S_r\|_1\gg\sqrt r\) for all sufficiently large \(r\).

<a id="perturbation"></a>
### Positive measure and preservation of all power degrees

Multiply each \(C_i\) by \(z^2-2\cosh(\eta)z+1\), where \(\eta=M_0/(2j)\).
This adds a reciprocal real pair \(e^{\pm\eta}\) and gives total log measure \(\eta\).
Its contribution to \(g_n\) is
\[
                n\eta+2\log|1-e^{-n\eta}e(t)|.
\]
Its \(L^1\) norm is at most \(n\eta+4\log2\), since the second logarithm before multiplication by two has mean zero and positive part at most \(\log2\).
A change by \(u_1,u_2\) in \(g_n,g_{n/2}\) changes \(R_n\) by at most \(\|u_1\|_1+2\|u_2\|_1\) by the first line of (20).
It changes \(\Delta_n\) by at most \(\|u_1\|_1\) and \(\log K_n\) by at most \(\|u_1\|_1+\|u_2\|_1\), the last by bounding the change of the log Euclidean norm pointwise by the larger absolute log change.
After division by \(n\), the real pair thus costs \(O(1)\) uniformly over the entire range, including \(H_*\) much larger than \(j\).

We now approximate each resulting polynomial of degree \(2m\) by a rational one of that same degree.
First split all repeated circle roots into distinct inverse pairs of nonreal circle roots arbitrarily close to them.
At \(1\) and \(-1\) the multiplicities are even, so the same splitting works there.
Keep the exterior pair fixed.
The resulting real polynomial is \(z^m Q(z+z^{-1})\), where \(Q\) is monic of degree \(m\) with distinct real roots, one above two and all others in \((-2,2)\).

Choose a monic \(Q_0\) of degree \(m\) approximating \(Q\) by rounding its lower coefficients to multiples of \(q^{-b_0}\) for a sufficiently large integer \(b_0\).
Replace \(Q_0\) by \(Q_l=Q_0+q^{-l}\) with \(l>mb_0\) arbitrarily large and coprime to \(m\).
By choosing the approximations sufficiently close, disjoint small intervals around the trace roots retain opposite polynomial signs at their endpoints.
There is one root of \(Q_l\) in each interval, so the required signature persists.

For irreducibility use the [coefficient valuation argument in C910 v16](Yin_C_G0910_v16.md#irreducibility).
For \(U(Y)=\sum_i u_iY^{k-i}\) monic of degree \(k\) put
\[
               \gamma_U(x)=\min_i(v_q(u_i)+ix),\qquad v_q(q)=1,
               \qquad v_q(0)=+\infty .
\]
These functions add under products, because at the sum of the least minimizing indices the term of minimal weighted valuation is unique.
At \(x=l/m\) the leading and constant terms of \(Q_l\) have weight zero and all intermediate terms have strictly positive weight.
Thus \(\gamma_{Q_l}\) has a slope drop of \(m\) there.
For a rational monic factor, any positive drop at this point must be a multiple of \(m\), since the two meeting lines have integral intercepts and \(l/m\) is reduced.
A proper factorization cannot supply the drop, as the degrees of both factors would be less than \(m\).
Thus \(Q_l\) is irreducible.

As in [the trace lift in C917 v174](Yin_C_G0917_v174.md#roots), for a root \(y\) of \(Q_l\) the element \(y^2-4\) is negative under an embedding taking \(y\) into \((-2,2)\), so it is not a square in \(\mathbb Q(y)\).
Thus a root \(\alpha\) of \(z^2-yz+1\) has degree two over \(\mathbb Q(y)\).
Since \(y=\alpha+\alpha^{-1}\), this gives \([\mathbb Q(\alpha):\mathbb Q]=2m\), proving irreducibility of \(P=z^mQ_l(z+z^{-1})\).
Its coefficient of \(z^m\) has valuation \(-l\) and all others have valuation at least \(-b_0\), by the integral substitution of \(Q_0\).
Its least denominator is \(q^l\).
If two distinct roots had equal powers at the same positive exponent, send the first to the sole exterior root by an embedding of the splitting field.
The second would have to go to that same exterior root, contradicting injectivity.
Thus every positive power preserves degree.
Irreducibility and the exterior root exclude torsion.

At fixed \(j,r,H_*,L_*\) the approximations just made can be as accurate as desired in all the needed \(L^1\) logarithms.
For a root varying to a fixed value, the logarithm of \(|1-\beta^n e(t)|\) converges almost everywhere.
Its positive part converges uniformly by continuity of \(\log^+|z|\) extended by zero at the origin.
The integral of the logarithm converges by the root formula, so the integrals of the negative parts converge too.
Their minima with the limiting negative part converge in integral by domination by that integrable limit.
Subtracting twice these minima from the sums of the two negative parts proves \(L^1\) convergence.
Sum over the finite root lists and choose the splitting and rounding separately at each stage to keep all log errors below one in \(L^1\) for \(1\le n\le H_*\).
Also keep \(m(P)\) within \(M_0/(12j)\) of \(\eta\) by continuity of the exterior root.
The preceding bounds prove (23) and the two height divergences.

At every prime other than \(q\) the coefficients remain integral locally.
In particular the dyadic congruences in [C911 v1, (3)](Yin_C_G0911_v1.md#digits) still hold in \(\mathbb Z[1/q]\), by the same coefficient contraction starting with reduction into \(\mathbb F_2\), since \(q\) is odd.
At \(q\), the minimum coefficient valuation doubles at each squaring step by multiplication after rescaling to nonzero reductions, as in [C932 v1, (9)](Yin_C_G0932_v1.md#arithmetic).
Thus the rational filters in the selected dyadic pair do not induce the required torus maps.
Their original primitive integral polynomial \(q^lP\) has measure \(l\log q+m(P)\).
The real estimates above give no shrinking family in the [integer-polynomial contract](../tasks/Yin_T_G0002_v1.md#contract).

<a id="scope"></a>
## Consequences for recovery

The full power identities give the upper comparison (22).
The first control in (23) rules out a uniform upper estimate at the selected scale from the power identities, small positive monic measure, and preservation of all power degrees alone.
Even the additional divergence of the pair height throughout a prescribed finite range is compatible with either behavior in (23).
For actual integral nontorsion inputs we have no proof of \(R=O(j)\) on a subsequence and no deduction of prediction from such an upper bound.
Nor does prediction using an extra product output, if achieved, automatically give prediction from the original pair.
The latter requires either removing that observation or a separate implication for the total measure gap.

For clarity, fix \(C>0\) and a required advantage \(1/100\).
For an admissible sequence indexed by \(s\) let \(b_s(C)\) be the maximum of \(a^{(3)}_{\sigma,\infty}\) over \(\sigma\ge e^{-Cj_s}\).
By [noise monotonicity](#noise) this is the advantage at \(e^{-Cj_s}\).
The assertion that every admissible sequence has \(b_s(C)\ge1/100\) infinitely often has exact negation
\[
  \exists\ \text{an admissible sequence}\quad
  \exists s_0\quad \forall s\ge s_0,\qquad b_s(C)<1/100 .
\]
No uniform margin below the threshold is required.
If the assertion asks for some absolute \(C>0\), its negation requires this failure for every \(C>0\), with the sequence allowed to depend on \(C\).
The same quantifiers apply to the finite experiment with \(N=d\) using its own maximum.
Neither (14) nor (23) supplies an admissible sequence.
The original two-channel criterion and its link to the unrestricted gap remain at [v1, (12)](Yin_C_G0932_v1.md#criterion).

<a id="sources"></a>
## Proof inputs and comparisons

The linked project inputs supply the conventions, full power formulas, centered Gaussian maximum, binary entropy inequalities, separated cyclotomic products and prime-power divergence at the steps indicated.
The normalization of the root formula is that of [Den09, arXiv:0905.0604v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For the standard binary testing and lattice entropy comparisons see [the source passages in v1](Yin_C_G0932_v1.md#sources), in particular Gun11 v2, pp. 3–4, and MTB+22 v2, p. 12.
For the Newton polygon interpretation of the valuation argument see [the source check in R1668](../audits/reviews/Yin_R_G1668_v1.md#dependencies-and-source-completeness) on Rumely, Chapter 3, §11, printed pp. 94–95, PDF pp. 116–117.
The valuation calculation and the trace specialization above give the argument for the actual rational approximants.

The following passages were checked on 2026-12-15 UTC for comparison and attribution only.

- [JdlR08, Janvresse and de la Rue, *A Class of Pairwise-Independent Joinings*, arXiv:0704.3358v2, pp. 1–3](https://arxiv.org/pdf/0704.3358#page=1), Definitions 1.1, 1.2 and 1.6 and Theorem 2.1, concern a finite-alphabet stationary process with a pairwise-independent three-fold joining and a continuous determination rule.
  Their theorem gives positive entropy or periodicity under that hypothesis.
  The conditional independence over a common torus image in the [clean lift calculation](#joining) is a different hypothesis.
- [BW10, Baake and Ward, *Planar dynamical systems with pure Lebesgue diffraction spectrum*, arXiv:1003.1536v2, p. 2, (1)](https://arxiv.org/pdf/1003.1536#page=2) and [p. 8, Remark 2](https://arxiv.org/pdf/1003.1536#page=8) describe Ledrappier's shift and its dyadic three-point correlations.
  This motivates checking three outputs jointly even when a pair gives little information.
  The estimate (18) comes from the full characteristic-zero relation (16), without applying a mixing or joining theorem.
- [Aistleitner, Hofer and Larcher, *On evil Kronecker sequences and lacunary trigonometric products*, printed p. 641, PDF p. 6, Theorem 1.2, (1.6)–(1.7)](https://www.numdam.org/article/AIF_2017__67_2_637_0.pdf#page=6) study the same dyadic sine product whose logarithm is \(S_r\) with their \(L=r-1\).
  Their almost-everywhere estimates have different quantifiers from the first absolute moment used in (24).
  The [moment argument](#moments) proves the needed bound directly.

These comparisons supply no assumption on noisy conditional lifts and no estimate on the missing integral for degree-preserving algebraic units.

## Assessment history

### Decision third-channel

| Field | Value |
| --- | --- |
| date | 2026-12-15T06:05 |
| status | proved |
| reason | The full common-product observation still leaves an entropy obstruction on the integral torsion family. Clean carry information changes the prediction problem. For shrinking degree-preserving minima the estimate on the residual integral is necessary for sustained advantage, with no established converse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C0932 v2 statement](#statement) | Exact pair assumptions, two coprimality conditions, probability normalization, all assertions and qualifications in lines 18–126. |
| statement | [Observations](#experiment) | Both parity classes, block lengths, starting bits, true past, measurable predictors and full two-sided observations. |
| statement | [Weights and bounds](#weights) | Positive weights, scales, entropy in nats, (13)–(14), monotonicity and single-site interpretation. |
| statement | [Clean carries](#carries) | Integer representatives, both pairs, (15) including zero noise and both disclosure limits. |
| argument | [Clean conditional laws](#joining) | Finite and two-sided conditional independence, uniform parametrization and extra coprimality. |
| argument | [Three-output characters](#argument) | Complete lattice, degree constraints, joint Gaussian exponent, (16), half translations and conditional uniformity. |
| argument | [Gaussian sums](#gaussian) | Positive-noise density, projected shifts, monic residuals, triangular summation, constants and (17)–(18). |
| argument | [Bit entropy](#bits) | Reference word law, conditional Jensen, chain rule, posterior optima, endpoints and both bounds in (13). |
| argument | [Full past](#limit) | Event approximation, stationarity, shorter third block, order of limits and all finite subsets. |
| argument | [Monotonicity](#noise) | Variance coupling, updates of observations and true past, reversal at the target, infinite product and zero endpoint. |
| argument | [Parity transfer](#transfer) | Both compositions in (19), floor signs, error entropy, triangular bijection and (15). |
| argument | [Cyclotomic inputs](#collapse) | Power multiplicities, laws of three logarithms, both divergent scales, uniform (14) and disclosure at the specified scale and length. |
| argument | [Integral towers](#tower) | Admissibility, strict lower dyadic endpoint, degrees, congruences, coprimalities and use of all coefficients. |
| argument | [Residual integral](#residual) | Both formulas in (20), two-sided (21), first weight divergence and necessary estimate for sustained gain. |
| argument | [Power averaging](#upper) | Both inequalities in (22), all multiplicities, odd commutation, even recursion and uniformity. |
| argument | [Rational controls](#comparison) | Common degrees, arbitrary prescribed finite ranges and odd primes, height limits, (23) and arithmetic restrictions. |
| argument | [Circle centers](#centers) | Common multiple, shift invariance, powered lists, (24), positive first integral and telescoping. |
| argument | [First absolute moment](#moments) | Translation symmetry, logarithmic singularities, second and fourth moments and lower bound uniform in the number of terms. |
| argument | [Rational approximation](#perturbation) | Real pair, splitting, rounding, valuation argument, lift, all powers, simultaneous log errors, dyadic congruences and clearing cost. |
| argument | [Recovery scope](#scope) | Necessary versus sufficient estimates, fixed and existential constants, eventual strict failure for both experiments and absence of an admissible witness. |
| dependency | [C0932 v1 pair](Yin_C_G0932_v1.md#statement) | Original integer hypotheses, pair height and matrix normalization. |
| dependency | [Two-output data](Yin_C_G0932_v1.md#experiment) | Original noise and true-past convention at block length twice the degree and the scope of the comparison. |
| dependency | [Binary bounds](Yin_C_G0932_v1.md#bits) | Curvature and chord of the posterior entropy deficit through the fair and deterministic endpoints. |
| dependency | [Monic residuals](Yin_C_G0932_v1.md#converse) | Lower bound on Gram lengths and scalar summation order only. |
| dependency | [Full powers](Yin_C_G0932_v1.md#arithmetic) | Definitions, sign identity (8), minimum valuations in (9), matrix entries and torus restriction. |
| dependency | [Dyadic torsion pair](Yin_C_G0932_v1.md#torsion) | Primitive components and orbit multiplicities at both powers, coprimality and degree loss. |
| dependency | [Gaussian conventions](Yin_C_G0926_v5.md#gaussians) | Real Euclidean span, lattice, translated mass and scale. |
| dependency | [Centered maximum](Yin_C_G0926_v5.md#duality) | Convergence, Fourier coefficients by unfolding and maximum for shifts in and out of the span. |
| dependency | [Trigonometric approximation](Yin_C_G0147_v11.md#sampling) | Product Fejér kernels in fixed dimension only, without an orbit estimate. |
| dependency | [Ratio convention](Yin_C_G0917_v147.md#data) | Numerator, denominator, probability measure and positive logarithm. |
| dependency | [Separated divisors](Yin_C_G0917_v147.md#obstruction) | Equation (7), character separation, truncation, independent moments and order of choices only. |
| dependency | [Power congruence and descent](Yin_C_G0911_v1.md#digits) | Full lists in (3) at two, factor selection and passage to a reciprocal unit minimum preserving every power degree. |
| dependency | [Observation space](Yin_C_G0910_v16.md#observations) | All free coefficients and the scope of the rational affine rank obstruction. |
| dependency | [Valuation functions](Yin_C_G0910_v16.md#irreducibility) | Least minimizing indices, addition under products and divisibility of slope drops only. |
| dependency | [Local coefficient maximum](Yin_C_G0928_v2.md#denominator) | Multiplicativity after nonzero reduction and powering at the denominator prime only. |
| dependency | [Power operation](Yin_C_G0917_v7.md#transfer) | Factorization over preimages and the Haar averaging contraction only. |
| dependency | [Trace lift](Yin_C_G0917_v174.md#roots) | Interior real embedding, quadratic extension and exclusion of every power collision by the unique exterior root. |
| dependency | [Prime-power difference](Yin_C_G0917_v111.md#statement) | First limit of (2) under (1) at prime two without corrections. |
| dependency | [Total measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1 §1 pp. 1–2, natural logarithm, probability arclength, integrability and root formula. |
| dependency | [Cyclotomic conventions](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Bell 2017 pp. 3 and 6–7, primitive roots, degree, factorization, integrality and irreducibility at statement depth. |
| support | [Sources and comparisons](#sources) | All proof attributions and the comparison-only passages in JdlR08 v2 pp. 1–3, BW10 v2 pp. 2 and 8 and AHL17 p. 641. |
| support | [Original criterion](Yin_C_G0932_v1.md#criterion) | Admissible sequences, largest dyadic choice, (12), two-output implication and its limits. |
| support | [Earlier attributions](Yin_C_G0932_v1.md#sources) | Gun11 v2 pp. 3–4, MTB+22 v2 p. 12 and LYLW19 v7 p. 7 as comparisons. |
| support | [Congruence attribution](Yin_C_G0345_v206.md#congruence) | Mazur and Petrenko, Theorem 1.1(ii), printed p. 184, for the integral companion matrix. |
| support | [Original degree](Yin_C_G0910_v16.md#statement) | Monic reciprocal domain, all-power preservation and rank threshold for rational linear observations. |
| review | [R1804](../audits/reviews/Yin_R_G1804_v1.md#finding) | Independent whole proof of (13)–(24), the full-window limit, the true-past convention and both rational controls. No resolution of the necessary estimate for integral minima is asserted. |

## Current assessment

[Selected decision](#decision-third-channel)
