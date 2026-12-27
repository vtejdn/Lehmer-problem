---
author: Yin
---

# Sampling signed monomials with one law on the circle

<a id="origin"></a>
## The question and the two kinds of dependence

I proposed the entropy and prediction tests for Sheng Yin in a strategic comparison on 27 December 2026 UTC and began developing this proof at 2026-12-27T18:31 UTC.
The assignment concerns [sampling in S35](../strategies/Yin_S_G0035.md#sampling) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The [sampling obstruction and pointwise construction in C943 v1, (4)–(6)](Yin_C_G0943_v1.md#statement) motivate the question.
We also use its simultaneous multiplier with entry one for an estimate as the row length grows.
The [finding in R2351](../audits/reviews/Yin_R_G2351_v1.md#finding) covers C943 v1 alone.

A choice of summands can depend on the angle used to evaluate them.
Even after averaging out that angle, the selected exponents can depend strongly on one another.
We quantify both effects.
The first can be made arbitrarily small at bounded logarithmic cost precisely under a uniform sampling bound, with the order of limits specified below.
When the coefficient mass is diffuse, success for sufficiently large fixed rows and samples forces large dependence among the labels.
For shrinking degree records we compare the optimization on the circle with a finite one at the conjugates, under an explicit condition on the distances between exponents.

<a id="statement"></a>
## Results for signed summands and shrinking records

Use natural logarithms, \(z(t)=e^{2\pi i t}\) and probability \(d\nu(t)=dt\) on \([0,1)\).
Write \(x(v)=\log\max(1,|v|)\) for \(v\in\mathbb C\).
For a nonzero Laurent polynomial \(R\) let \(\ell(R)\) be its sum of absolute coefficients and \(m(R)=\int\log|R(z(t))|\,d\nu(t)\) its [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure).
A cyclotomic product is a monic product of cyclotomic polynomials, with repetitions and the empty product allowed.
For a fixed nonzero integral polynomial \(P\), a minimizing completion is a polynomial \(F=PC\) with \(C\) a cyclotomic product and \(\ell(F)\) least among those products.
For a nonzero integral Laurent polynomial write
\[
 F=\sum_{i=1}^N \sigma_i a_i z^{n_i},\qquad
 n_1<\cdots<n_N,\qquad \sigma_i\in\{-1,1\},\qquad a_i\in\mathbb Z_{>0},
\]
\[
 \Lambda=\ell(F)=\sum_i a_i,\qquad f=F/\Lambda,\qquad
 p_i=a_i/\Lambda,\qquad \rho=\max_i p_i .
\]
For \(1\le s\le\Lambda\) integral, set
\[
 \mathcal B_s=\{b\in\mathbb Z_{\ge0}^N:\ \sum_i b_i=s\},\qquad
 B_b=\sum_i\sigma_i b_i z^{n_i},\qquad x_b(t)=x(B_b(z(t))).
\]
Let \(\mathcal P_s(F)\) consist of the probabilities \(q\) on \(\mathcal B_s\) with \(\mathbb E_q b=sp\).
We call these laws admissible.
These give exactly the laws of integral Laurent polynomials of length at most \(s\) with coefficientwise mean \(sf\).
The counts may exceed the original multiplicities.

For \(r\ge1\) integral and \(r\) independent draws from a single \(q\), put
\[
 Y_r=\int\max_{1\le j\le r}x_{b^{(j)}}(t)\,d\nu(t),\qquad
 M_{s,r}(F)=\inf\{H:\ \exists q\in\mathcal P_s(F),
                      \Pr_{q^{\otimes r}}(Y_r\le H)>1/2\}.
\]
All statements with fixed \(s,r\) along a sequence with \(\Lambda\to\infty\) use the tail where \(s\le\Lambda\).

**I. Two equivalent minima.**
For measurable \(0\le u\le\log s\) and a real \(\lambda>0\), define
\[
 c_u(b)=\nu\{t:x_b(t)>u(t)\},\qquad d_s(F,u)=\min_{q\in\mathcal P_s(F)}\mathbb E_q c_u(b),
 \qquad K_{s,\lambda}(F)=\inf_u\left(\int u\,d\nu+\lambda d_s(F,u)\right).
\]
There is a finite dual formula
\[
 d_s(F,u)=\max\left\{s\sum_i p_i w_i:
               \sum_i b_iw_i\le c_u(b)\ \text{for all }b\in\mathcal B_s\right\},
 \qquad -(s-1)/s\le w_i\le1/s
 \ \text{may be imposed}.                                           \tag{1}
\]
The envelope is chosen before the weights.
In particular \(d_s(F,u)\le\eta\) holds exactly when every \(w\) in the indicated coordinate bounds with \(s\,p\cdot w>\eta\) admits a row \(b\) with \(b\cdot w>c_u(b)\).

For a measurable family \(q_t\in\mathcal P_s(F)\) put
\[
 \bar q=\int q_t\,d\nu(t),\qquad
 I=\int D(q_t\Vert\bar q)\,d\nu(t),\qquad
 U(t)=\max_{b:\,q_t(b)>0}x_b(t),\qquad
 A_{s,\lambda}(F)=\inf_{(q_t)}\left(\int U\,d\nu+\lambda I\right).
\]
Here \(D(v\Vert w)=\sum_i v_i\log(v_i/w_i)\) omits terms with \(v_i=0\) and is infinite if \(v_i>0=w_i\) for any \(i\).
Thus \(I\) is the mutual information between the angle and the row.
The coefficientwise mean in this infimum is required at almost every angle.

For every sequence \(F_j\) with \(\ell(F_j)\to\infty\), in the extended reals,
\[
 \boxed{\quad
 \sup_{s,r}\limsup_j M_{s,r}(F_j)
 =\sup_{s,\lambda}\limsup_j K_{s,\lambda}(F_j)
 =\sup_{s,\lambda}\limsup_j A_{s,\lambda}(F_j).
 \quad}                                                             \tag{2}
\]
Finiteness forces \(\rho_j\to0\).
If each index \(j\) comes with a nonempty family \(\mathcal F_j\) of available choices whose minimum length tends to infinity, write \(M_*,K_*,A_*\) for the corresponding three sides with \(\inf_{F\in\mathcal F_j}\) just inside each limit superior.
These allow the completion to depend on the displayed sampling parameters.
Then
\[
                     M_*=K_*\le A_*\le K_*+\log 3 .                \tag{2a}
\]
The [comparison for varying completions](#choices) requires no uniform control of \(\rho_j\) among those choices.
The assertion about \(\rho_j\) uses a sequence fixed before the sampling parameters.
The [subsequence interpretation](#orders) allows an arbitrarily small increase in the common height threshold.

**II. Selection at a single angle.**
Let \(q^{\rm ord}\) order the \(s\) labels uniformly given their counts under \(q\), and set
\[
                     C(q)=D(q^{\rm ord}\Vert p^{\otimes s}).
\]
Each coordinate has law \(p\).
This relative entropy measures the dependence among the labels.

Suppose \(\rho\to0\) and \(s,r\) are fixed.
If \(q\in\mathcal P_s(F)\) varies with \(F\) and \(C(q)=o(\log(1/\rho))\), then
\[
 Y_r\ \longrightarrow\ c_{s,r}=\mathbb E\max_{1\le j\le r}x(S_{s,j})
 \quad\text{in probability},\qquad
             \lim_{r\to\infty}c_{s,r}=\log s .                     \tag{3}
\]
Here \(S_{s,j}\) are independent copies of \(S_s\), a sum of \(s\) independent uniform circle points.

Still assuming \(\rho\to0\), consider families \(q_t\in\mathcal P_s(F)\) supported almost everywhere on
\[
                 |B_b(z(t))-sf(z(t))|\le3.                          \tag{4}
\]
For fixed \(s>64\), even the weaker bound \(|B_b(z(t))|\le3+s|f(z(t))|\) requires
\[
 \liminf I\ge-\log\left(1-\frac1{1024\log(s/4)}\right)>0.           \tag{5}
\]
For fixed \(s\ge4\), if \(C(\bar q)=o(\log(1/\rho))\), then (4) requires
\[
                  \liminf I\ge-\log\Pr(|S_s|\le3).                  \tag{6}
\]
There are families satisfying (4) with equality in the limit in (6) and \(C(\bar q)\to0\).
The construction uses the full count model \(\mathcal B_s\).

**III. A common predictor.**
For any \(q\in\mathcal P_s(F)\) set
\[
 V(t)=\mathbb E_q |B_b(z(t))|^2,\qquad
 L=\tfrac12\int\log\max(1,V)\,d\nu.
\]
If \(\Pr(Y_r\le H)>1/2\), then for every \(0<\delta<1\) with \(2(1-\delta)^r<1\),
\[
 L\le \frac{H}{1-2(1-\delta)^r}+\tfrac12\log(1+\delta s^2).          \tag{7}
\]
For \(0<\epsilon<1\) there is one set \(\Delta\subset\mathbb Z_{>0}\) of size at most \(s^2 e^{2L}/\epsilon^2\) for the entire law.
The expected number of occupied exponents with no earlier occupied exponent differing by a member of \(\Delta\) is at most \(e^{2L}/(1-\epsilon)^2\).
Consequently
\[
 C(q)\ge
 \left(s-\frac{e^{2L}}{(1-\epsilon)^2}\right)\log(1/\rho)
                -s\log\big(1+s(1+|\Delta|)\big).                   \tag{8}
\]
A single linear predictor with nearest integer rounding reconstructs the signed coefficient sequence from corrections of expected total absolute value at most \(4e^{2L}\).
The [encoding of the corrections](#corrections) bounds the entropy of the unordered counts by the cost of the freely specified labels and an additional term independent of the degree.
The [independent group estimate](#groups) also excludes a preliminary random partition followed by separate vertex choices under its stated conditions.

**IV. Moment obstructions.**
Let \(D_0\) be a nonzero integral Laurent polynomial with \(a=\ell(D_0)\) and \(\ell(D_0F)\ge\Lambda\).
This includes every cyclotomic product when \(F\) attains the minimum length among cyclotomic completions.
Write \(J_n=\sum_{j=1}^n1/(j+1)\).
For every allowed \(u\),
\[
 \begin{aligned}
 \int |D_0|e^u\,d\nu + as\,d_s(F,u)&\ge J_{as}/(26a),\\
 \int |D_0|^2e^{2u}\,d\nu + a^2s^2d_s(F,u)&\ge s .
 \end{aligned}                                                      \tag{9}
\]
In particular a uniform bound on the first moment after such a multiplication of bounded length is incompatible with arbitrarily small violation at all fixed sizes.

Suppose further that \(\ell(DF)\ge\Lambda\) for every finite product \(D\) of factors \(1-z^n\) with \(n\ge1\).
As \(s\to\infty\) with \(s\le\Lambda\), uniformly over these \(F\),
\[
                K_{s,\log s}(F)\longrightarrow\infty .             \tag{9a}
\]
In fact for each fixed \(H\ge0\), the product \((\log s)\mathbb E_q c_u(b)\) tends uniformly to infinity when \(\int u\,d\nu\le H\).
Thus \(I\log s\to\infty\) for angle-dependent families with \(\int U\,d\nu\le H\).
If in addition \(I\to0\), a positive fraction depending only on \(H\) of the marginal rows must exceed any fixed individual height bound eventually, as quantified [below](#tails).

**V. A finite comparison on shrinking records.**
Let \(P\) range over a sequence of [strict records](Yin_C_G0933_v35.md#records) of degree \(d\) with positive total logarithmic measure \(\mu=m(P)\to0\).
Let \(F\ne0\) be an integral Laurent multiple of each \(P\), with \(\ell(F)\to\infty\).
For an integer \(c\) that may vary along the sequence, replace the circle by uniform counting measure on the \(d\) roots \(\alpha_j\) of \(P\) and the scores by
\[
                   x_b^P(j)=x(\alpha_j^{-c}B_b(\alpha_j)).
\]
Denote the corresponding weighted minimum by \(K^P_{s,\lambda}(F,c)\), using any nonnegative envelope on these \(d\) points.
In this definition the scores can exceed \(\log s\).
Every admissible law has mean zero at each root after this common shift.
Suppose
\[
             \sum_i p_i\min\left(1,\frac{\mu|n_i-c|}{d}\right)
                     \longrightarrow0 .                            \tag{10}
\]
Then for every fixed \(s,\lambda\),
\[
                  K^P_{s,\lambda}(F,c)-K_{s,\lambda}(F)\to0 .       \tag{11}
\]
The comparison holds uniformly in the law before minimization over laws.
The finite minimum needs only \(d\) lists of possible envelope values and a finite linear program for each choice.
There is also a [growing range](#rate) for (11).
Write \(\kappa\) for the left side of (10) and put \(\eta_d=\sqrt\kappa+(1+\log(d+1))/d\).
Under (10), (11) holds with
\[
           s\to\infty,\qquad s\le\Lambda,\qquad
           \lambda=\log s,\qquad s(\log s)^5=o(\log(1/\eta_d)).       \tag{11a}
\]

If \(T=n_N-n_1\) satisfies \(T\mu/d\to0\), take \(c=n_1\).
Then \(\rho\to0\), and for fixed \(s,r\) the untruncated averages of the maximum at the conjugates and on the circle differ by \(o(1)\) uniformly over all \(r\)-tuples of rows.
This applies to \(F=P\) itself.
The length minimality used in (9) is a separate hypothesis.

<a id="means"></a>
## Reduction to a finite set of rows

For a law as in [C943 v1, (5)](Yin_C_G0943_v1.md#statement) one has
\[
           s=\ell(\mathbb E B)\le\mathbb E\ell(B)\le s .
\]
Equality forces length \(s\) almost surely and equality in the triangle inequality at every coefficient.
A coefficient with zero mean must vanish almost surely, and all nonzero realizations at any other exponent must have the sign of its mean almost surely.
These conclusions hold simultaneously since the exponents are countable.
This proves the asserted description of the laws, including the converse.
Independent draws of \(s\) labels from \(p\) give one such law.
The possible values of \(Y_r\) form a finite set, so the infimum defining \(M_{s,r}\) is attained.

The event \(Y_r\le H\) implies \(\int x_b\,d\nu\le H\) for each row in the sample.
If \(\Pr(Y_r\le H)>1/2\), independence gives single-row probability greater than \(2^{-1/r}\) for the latter bound.
For \(s>1\), Fourier coefficient extraction and the chord bound for the exponential on \([0,\log s]\) give, for every such row,
\[
              b_i\le\int |B_b|\,d\nu
                 \le 1+\frac{s-1}{\log s}H .
\]
Using \(b_i\le s\) on the other rows gives
\[
                    \rho\le 1/s+H/\log s+1-2^{-1/r}.               \tag{12}
\]
If the left side of (2) is finite, choose a fixed \(H\) strictly above it.
For every fixed \(s,r\) the bound (12) then holds eventually.
Taking the limit superior along the sequence first and choosing \(s,r\) arbitrarily large proves \(\rho\to0\).

<a id="duality"></a>
## Weights on the exponents and the order of the minima

In the minimum defining \(d_s\), the equality \(\sum_b q(b)b=sp\) already forces \(\sum_b q(b)=1\) for nonnegative weights, by summing the coordinates.
The feasible set is compact and nonempty.
For any dual feasible \(w\), averaging its inequalities gives \(s p\cdot w\le d_s\).

For the reverse inequality consider the cone generated in \(\mathbb R^{N+1}\) by the vectors \((b,c_u(b))\) and \((0,1)\).
This cone is closed because the sum of the first \(N\) coordinates bounds the total weight of the row generators times \(s\), and the last coordinate bounds the weight of the last generator.
For \(y<d_s\), the point \((sp,y)\) lies outside the cone.
A linear functional nonnegative on the cone and strictly negative at that point is obtained by taking the nearest point of the cone minus \((sp,y)\) as the normal vector.
Indeed the distance is minimized on a bounded closed portion, and differentiation along segments to other cone points gives the separating inequality, with zero at the nearest point by scaling.
The last coefficient of the functional is nonnegative, and is positive since \((sp,d_s)\) belongs to the cone.
Scale it to one and write the other coefficients as \(-w\).
Then \(w\) satisfies (1) with \(sp\cdot w>y\).
The rows \(s e_i\) give \(w_i\le1/s\).
Raising entries below \(-(s-1)/s\) to this value preserves feasibility since every row using a raised entry then has scalar product at most zero.
Compactness gives the maximum in (1).

For fixed \(q,t\) the smallest value of
\[
             v+\lambda\Pr_q\{x_b(t)>v\},\qquad v\ge0,
\]
is attained at zero or at one of the scores.
These choices suffice by monotonicity between consecutive scores, including the left endpoints.
One can select a minimizer measurably by breaking ties in a fixed order.
The minimum is at most \(\lambda\) by using zero, so \(v\le\lambda\) also suffices.
Interchanging the two infima yields
\[
 K_{s,\lambda}(F)=\min_{q\in\mathcal P_s(F)}
            \int \min_{v\ge0}\big(v+\lambda\Pr_q\{x_b(t)>v\}\big)\,d\nu(t).       \tag{13}
\]
The inner minimum changes by at most \(\lambda\sum_b|q(b)-q'(b)|\) when the law changes.
This proves attainment and also applies to the finite conjugate version with its own scores.

<a id="orders"></a>
## From sample probabilities to the weighted minimum

For fixed \(u,q\) the excess of \(Y_r\) over \(\int u\,d\nu\), if positive, is bounded by \(\log s\) times the angular measure where some sampled row violates the envelope.
The expectation of this upper bound is at most \(r\log s\,\mathbb E_q c_u(b)\).
Markov's inequality, with zero violation handled directly, gives
\[
             M_{s,r}(F)\le K_{s,\lambda}(F)
                       \qquad(\lambda>2r\log s).                    \tag{14}
\]

In the other direction choose \(q\) giving success at height \(H\).
For \(0<\delta<1\) let \(u(t)\) be the smallest nonnegative value with \(\Pr_q(x_b(t)>u(t))\le\delta\).
This is a measurable quantile and \(\Pr_q(x_b(t)<u(t))\le1-\delta\).
Conditional on \(Y_r\le H\), the probability that the sample maximum reaches \(u(t)\) is at least \(1-2(1-\delta)^r\), since the unconditional probability of missing it is at most \((1-\delta)^r\).
Integrating the conditional expectation gives, for positive denominator,
\[
 \int u\,d\nu\le\frac{H}{1-2(1-\delta)^r},\qquad
 K_{s,\lambda}(F)\le\frac{H}{1-2(1-\delta)^r}+\lambda\delta .          \tag{15}
\]
Also \(V\le e^{2u}+\delta s^2\le e^{2u}(1+\delta s^2)\), proving (7).

Use (14) for each fixed \(s,r\).
For (15) take \(H=M_{s,r}(F)\), take the limit superior in the sequence first, let \(r\) increase at fixed \(s,\lambda,\delta\), then let \(\delta\) decrease to zero.
This proves the first equality in (2).
Both inequalities compare numbers for the same \(F\) with constants independent of \(F\).
Hence they also hold after taking infima on each side over the same nonempty set of choices of \(F\) at each index, even when the choices depend on the displayed parameters.

In particular, suppose every subsequence of a given sequence contains an infinite further subsequence with the required success probability for a given \(s,r,H\).
Then \(\limsup M_{s,r}\le H\).
Otherwise some subsequence would have \(M_{s,r}\ge H+\eta\) for a fixed \(\eta>0\), contradicting the hypothesis.
Conversely any \(H>\limsup M_{s,r}\) gives success eventually.
The same reasoning applies to the infimum over choices of completions, using the strict slack in the converse.
This explains the uniform boundedness interpretation of (2) in the [subsequence question](Yin_C_G0943_v1.md#limits).

<a id="entropy"></a>
## Relative entropy and the angle

We give the entropy calculations used below.
The inequality \(\log x\le x-1\) gives \(D(v\Vert w)\ge0\) for probabilities.
Grouping the terms of \(D\) by a finite partition and expanding the logarithm gives the entropy of the two group distributions relative to one another plus the first distribution's average of the conditional relative entropies.
In particular forgetting a coordinate cannot increase \(D\), and a mixture with the same weights in the two arguments costs at most the mixture of the costs.
For a family of finite laws and a fixed reference \(a\) positive on the necessary support, expansion also gives
\[
           \int D(q_t\Vert a)\,d\nu(t)=I+D(\bar q\Vert a).            \tag{16}
\]
The identity holds with infinite right side if \(a\) misses positive marginal mass.
Ordering the labels uniformly given their counts leaves \(I\) unchanged, by cancellation of the common conditional probabilities.
For the reference \(p^{\otimes s}\) the ordering conditional on counts is also uniform.

If a law \(v\) is supported on a set \(E\), then \(D(v\Vert w)\ge-\log w(E)\), by conditioning \(w\) on \(E\).
Consequently for a measurable family of such events \(E_t\) containing the support of \(q_t\),
\[
 I\ge\int-\log\bar q(E_t)\,d\nu(t)
       \ge-\log\int\bar q(E_t)\,d\nu(t)
       \ge\int\bar q(E_t^c)\,d\nu(t).                                \tag{17}
\]
Taking \(E_t=\{b:x_b(t)\le U(t)\}\) and using the admissible marginal \(\bar q\) gives \(K_{s,\lambda}\le A_{s,\lambda}\).

The latter infimum is attained as well.
By (16) one can minimize the integrated relative entropy over a common reference \(a\in\mathcal P_s(F)\) jointly with the family.
For each subset \(S\) of rows admitting an admissible law supported there, let \(J_S(a)\) be the minimum of \(D(v\Vert a)\) over those laws \(v\).
Relative entropy is lower semicontinuous in both variables, including at a pair of zero coordinates by the bound \(x\log(x/y)\ge-y/e\) for \(y>0\).
Compactness gives this minimum and lower semicontinuity in \(a\), by taking convergent subsequences of minimizers.
At fixed \(a\) the optimum at \(t\) equals
\[
           \min_S\left(\max_{b\in S}x_b(t)+\lambda J_S(a)\right).
\]
Indeed each admissible law gives a lower bound on its own cost by using its support in this expression, and a minimizing law for a chosen \(S\) has support contained in \(S\).
One can choose measurably by fixing one minimizer per set and breaking ties in a fixed order.
The full set gives a finite choice \(v=a\).
The integral is lower semicontinuous in \(a\) by the finite minimum and Fatou's inequality.
Minimizing on the compact set of references proves attainment.

<a id="phases"></a>
## Signed phases and quantile maps

Let \(\theta_i(t)\in[0,1)\) be the argument in turns of \(\sigma_i z(t)^{n_i}\).
For a probability \(v\) on the labels write
\[
 D_t(v)=\sup_{0\le x\le1}\left|\sum_{\theta_i(t)\le x}v_i-x\right|.
\]
To sample \(v\), sort the labels by \(\theta_i(t)\), breaking ties by index, and divide \([0,1)\) into successive half-open intervals of lengths \(v_i\).
Write \(j_{t,v}(y)\) for the label of the interval containing \(y\).
Comparison with the distribution function at a phase and its left limit gives
\[
 \left|\theta_{j_{t,v}(y)}(t)-y\right|\le D_t(v),\qquad
 |f(z(t))|\le2\pi D_t(p).                                            \tag{18}
\]
For the last inequality integrate the difference from \(z(y)\) over \(y\).
The sorting, intervals and discrepancy are measurable since there are finitely many labels and the supremum uses only the jumps and endpoints.

When \(\rho\to0\), \(D_t(p)\to0\) in \(\nu\)-probability.
Indeed, for each fixed nonzero integer \(k\),
\[
       \int\left|\sum_i p_i\sigma_i^k z(t)^{k n_i}\right|^2\,d\nu(t)
                    =\sum_i p_i^2\le\rho .
\]
It follows by finite linear combinations that integrals of trigonometric polynomials against the phase distributions converge in probability to their Haar integrals.
For clarity, continuous functions on a torus of any fixed dimension admit uniform approximation by such polynomials.
Convolve with the product of the kernels \(m^{-1}|\sum_{j=0}^{m-1}z(t)^j|^2\) in its coordinates.
Each factor has integral one and tends uniformly to zero off each fixed neighborhood of zero by the geometric sum formula.
Uniform continuity gives the approximation.
At each interior point of a fixed finite grid on \([0,1]\), sandwich the indicator of the corresponding initial arc between continuous functions differing in integral by arbitrarily little, using linear transitions at both ends.
The endpoint zero is controlled by the first positive grid point.
Monotonicity then bounds the discrepancy by the largest grid error plus the mesh.
This proves the convergence.

<a id="repair"></a>
## Restoring the coefficient mean at each angle

Assume the first two quantities in (2) have a common finite value \(H_*\).
Then \(\rho\to0\) by (12).
Fix \(s\ge2\) and \(\lambda>0\).
For a small constant \(0<\delta<1\) put \(\beta=\sqrt\delta\) and require \(\delta/\beta\le1/(32s)\).
Given any \(\eta>0\), use (15) with a sufficiently large fixed \(r\) and success height \(H_*+\eta\).
On the tail we obtain one \(q\) and an envelope with
\[
           \int u\,d\nu\le H_*+2\eta,\qquad
           q(G_t)\ge1-\delta,\qquad G_t=\{b:x_b(t)\le u(t)\}.
\]
Let \(q^g_t\) be \(q\) conditioned on \(G_t\) and \(p^g_t=\mathbb E_{q^g_t}b/s\).
Since \(p\ge q(G_t)p^g_t\) coordinatewise, the vector
\[
             v_t=\big(p-(1-\beta)p^g_t\big)/\beta
\]
is a probability, bounded above by \(p/\beta\).
The distance in total variation, defined as half the sum of absolute coordinate differences, between \(p^g_t\) and \(p\) is at most \(\delta\) by the mixture into good and bad rows.
Hence \(D_t(v_t)\le D_t(p)+\delta/\beta\).

At angles with \(D_t(p)\le1/(32s)\) divide \([0,1)\) into \(m=32s\) equal slots.
Choose a uniform slot \(J\), numbered from zero, and conditional on it draw independent uniform points \(y_j\) in the slots \(J+32j\) modulo \(m\), \(0\le j<s\).
Each point is marginally uniform.
The unit vectors at the left endpoints sum to zero.
By (18) the labels obtained from \(j_{t,v_t}(y_j)\) have expected counts \(sv_t\) and give a row of modulus at most
\[
              2\pi s\big(D_t(v_t)+1/m\big)\le6\pi/32<1 .
\]
Let \(R_t\) denote the count law.
For fixed \(J\), the probability of label \(i\) at any coordinate is at most \(m v_{t,i}\le m p_i/\beta\).
Thus the ordered density relative to \(p^{\otimes s}\) is at most \((m/\beta)^s\), also after mixing the slots.
If \(q^0\) is the independent count law, then \(D(R_t\Vert q^0)\le s\log(m/\beta)\).

Use \(q_t=(1-\beta)q^g_t+\beta R_t\) on these angles and \(q_t=q\) on the others.
Every \(q_t\) has the prescribed mean.
On the first set \(U\le u\), and the second set costs at most \(\log s\) times a probability tending to zero.
With reference \((1-\beta)q+\beta q^0\), the mixture bound and (16) give
\[
 I\le \max\left\{-\log(1-\delta)+\beta s\log(m/\beta),\ -\log(1-\beta)\right\}.
\]
For the second entry use that the reference dominates \((1-\beta)q\).
Take the limit superior along the sequence, then let \(\delta,\eta\) tend to zero.
This gives \(\limsup A_{s,\lambda}\le H_*\).
The case \(s=1\) uses the constant family with zero cost.
If the first two quantities in (2) are infinite, \(K\le A\) already gives equality.

<a id="multiplier"></a>
## An analytic multiplier for a continuous envelope

For a continuous nonnegative even function \(u\) on the circle, use
\[
 G(w)=\exp\left(-\int\frac{z(t)+w}{z(t)-w}u(t)\,d\nu(t)\right)
                =\sum_{k\ge0}g_k w^k,\qquad |w|<1 .
\]
The kernel expands as \(1+2\sum_{k\ge1}w^k z(t)^{-k}\) on compact subdisks.
Thus \(G\) is analytic with real coefficients and \(g_0=\exp(-\int u\,d\nu)\).
The real part of the kernel is \((1-|w|^2)/|z(t)-w|^2\).
It is nonnegative, integrates to one and tends uniformly to zero away from the argument of \(w\) as \(|w|\to1\).
Consequently \(|G|\le1\) and \(|G(r z(t))|\to e^{-u(t)}\) uniformly as \(r\uparrow1\).

For every polynomial \(B\), orthogonality at radius \(r<1\) and monotone convergence of the squared coefficient sum give
\[
        \sum_{k\ge0}|[w^k]GB|^2=\int e^{-2u}|B|^2\,d\nu .             \tag{19}
\]
In particular \(\sum_k g_k^2\le1\).
For a Laurent polynomial the same identity holds after a monomial shift to nonnegative exponents, which just shifts the output coefficients.

<a id="exceptions"></a>
## A lower bound on the measure of the exceptional angles

Let \(B\) be any integral Laurent polynomial with \(\ell(B)=s>4K^2\), \(K\ge1\).
We claim
\[
         \int\log\max(1,|B|/K)\,d\nu>1/(64K^2).                    \tag{20}
\]
Use the integrand as \(u\) in (19), shifting \(B\) to an ordinary polynomial.
The right side of (19) is at most \(K^2\).
If (20) fails then \(g_0\ge1-1/(64K^2)\) and \(1-g_0^2\le1/(32K^2)\).
The sum of squared integral coefficients of \(B\) is at least \(s\).
Stop at the first exponent for which the cumulative sum of squares exceeds \(4K^2\).
Up to and including this exponent the earlier coefficients have Euclidean norm at most \(2K\).
At an occupied position with coefficient \(b'\), the absolute value of the product coefficient is at least
\[
          g_0|b'|-2K\sqrt{1-g_0^2}>|b'|/2 ,
\]
using \(|b'|\ge1\).
Squaring and summing through the stopping position contradicts (19).

For \(s>64\), (20) with \(K=4\) and \(|B|\le s\) show that
\[
              \nu\{|B|>4\}\ge\frac{1}{1024\log(s/4)}.
\]
Also \(\nu\{s|f|>1\}\le s^2\sum_i p_i^2\le s^2\rho\).
For the product of \(\nu\) and any law on the rows, the failure probability of the weaker bound in II is therefore at least
\[
                    \frac{1}{1024\log(s/4)}-s^2\rho .
\]
Apply (17) to the allowed pairs and let \(\rho\to0\) to obtain (5).
In particular the bound cannot hold with vanishing failure probability for a row independent of the angle at these fixed sizes.
This argument permits arbitrary dependence among the labels in the row.

<a id="relations"></a>
## Small relative entropy and the distribution at a fresh angle

Let \(Q=(q^{\rm ord})^{\otimes r}\) and \(P_0=p^{\otimes rs}\).
Their relative entropy is \(rC(q)\) by expansion.
A word of \(rs\) labels \((i_l)\) determines the \(rs\) signed phases \(\sigma_{i_l} z(t)^{n_{i_l}}\).
For each fixed \(0\ne v\in\mathbb Z^{rs}\), the event \(E_v\) that \(\sum_l v_l n_{i_l}=0\) has \(P_0\)-probability at most \(\rho\).
Condition on every label except one with \(v_l\ne0\).
The remaining exponent is uniquely prescribed if possible, and all \(n_i\) are distinct.

Grouping the relative entropy by \(E_v\) and its complement gives
\[
                  Q(E_v)\log(1/\rho)\le rC(q)+\log 2               \tag{21}
\]
when \(\rho<1\).
Here the entropy of a binary probability is at most \(\log 2\) by comparison with the uniform distribution.
If the reference probability is zero, the event is impossible also under \(Q\).
Thus with probability tending to one every relation in any fixed finite list is absent under the hypothesis of (3).

For a fixed word the integral of a nonconstant character of the signed phases is zero unless the corresponding relation holds, since the signs supply only a constant factor.
Approximate any continuous function on the \(rs\)-torus uniformly by a trigonometric polynomial as in the [phase argument](#phases).
Outside the finite exceptional list for this polynomial its circle integral at the given word is its full torus integral.
The error for the continuous function is bounded by twice the approximation error.
This proves convergence in probability of the circle integral to the product Haar integral, also in expectation since the function is bounded.
Applying this to the logarithm of the maximum with anchor one proves (3).
For every \(0<a<s\), a sum of \(s\) independent circle points exceeds \(a\) in modulus with positive probability by taking all the points near one.
The maximum over \(r\) copies consequently tends to \(s\) in probability as \(r\to\infty\), and its anchored logarithm is bounded by \(\log s\).

For \(s\ge4\), the variable \(|S_s|\) has no atom at any prescribed radius.
A sum of \(s-1\) points is nonzero almost surely by conditioning on its last point.
Given a nonzero partial sum, at most two values of the last point solve the radius equation.
The probability \(a_s=\Pr(|S_s|\le3)\) is positive by neighborhoods of the regular \(s\)-gon and is less than one by neighborhoods of coincident points.
For \(r=1\) the preceding convergence in expectation applies to the indicator of the radius test at 3 by sandwiching it between continuous radial cutoffs.
In the product of the angle law and \(\bar q\), the term \(sf(z(t))\) tends to zero in probability by the bound on \(\int |f|^2\).
Squeezing with radii \(3\pm\eta\) and letting \(\eta\downarrow0\) therefore gives product probability tending to \(a_s\) for (4) under the hypothesis of (6).
Applying (17) proves (6).

<a id="attainment"></a>
## A balanced family attaining the angular information bound

Fix \(s\ge4\).
At angles with \(4\pi s D_t(p)\le1\), start with independent uniform coordinates \(y_1,\ldots,y_s\) in \([0,1)\) and condition their joint law on
\[
                 \left|\sum_l z(y_l)\right|\le 3-4\pi s D_t(p).
\]
Write \(a_s(t)\) for the probability of this event before conditioning.
It is at least \(\Pr(|S_s|\le2)>0\).
Every coordinate stays uniform by invariance under simultaneous rotation.
The labels \(j_{t,p}(y_l)\) therefore have the required expected counts.
By (18) the total error in the sum of phases is at most \(2\pi sD_t(p)\), and \(s|f(z(t))|\) is at most the same quantity.
Thus (4) holds.
The conditional ordered law gives every word probability at most its independent probability divided by \(a_s(t)\), by restricting the product of its quantile intervals to the event.
Its relative entropy against \(p^{\otimes s}\) is at most \(-\log a_s(t)\).
The construction is permutation invariant.
All probabilities are measurable functions of \(t\), by integration of bounded measurable indicators and division by a positive probability.

On the other angles we need a uniform entropy bound even for labels with very small mass.
Partition the phase circle into \(m>2\pi s\) equal half-open intervals with centers \(\xi_j\) on the unit circle.
Let \(v_j\) be their masses under the signed-phase distribution.
Begin with counts \(y_j=sv_j\) and keep each within its original floor and ceiling.
Preserve the total count and the real and imaginary parts of \(\sum_j y_j\xi_j\).
Whenever more than three counts are fractional, the three real constraints have a nonzero kernel direction on those coordinates.
Choose the two endpoints of the allowed segment in that direction with probabilities giving the present vector as their mean.
Each step fixes at least one further coordinate at an integer.
One can fix a kernel direction in advance for each eligible subset of the \(m\) intervals, so these operations are measurable.

The remaining fractional parts sum to zero, one or two.
For sum one, round up one coordinate with probabilities given by the fractional parts.
For sum two there must be three fractional coordinates, and one rounds down just one with probabilities given by their complements.
The zero case requires no further changes.
These last changes preserve expectations and have total absolute size at most two, by comparison of two probability vectors in the sum-one case and of their complements in the sum-two case.
They change the sum at the centers by at most two.

Order the resulting interval labels uniformly.
Within each occupied interval draw the actual labels independently with probabilities \(p_i/v_j\) for the labels there.
Empty intervals have count zero.
The expected label counts are \(sp_i\), and replacing actual phases by centers costs at most \(\pi s/m\) both in the original mean and in the output.
The total error is at most \(2+2\pi s/m<3\).
The relative entropy against \(p^{\otimes s}\) equals that of the interval word against \(v^{\otimes s}\) since the conditional distributions inside intervals agree.
Each interval coordinate has law \(v\).
The latter relative entropy equals \(s\) times the entropy of \(v\) minus the entropy of the interval word, so is at most \(s\log m\).

The exceptional angles have measure tending to zero.
On the first set, \(a_s(t)\) tends in probability to \(a_s\) by the absence of an atom at 3 and the convergence of \(D_t(p)\).
The cost there is uniformly bounded for fixed \(s\).
Applying (16) to the ordered laws gives
\[
                    I+C(\bar q)\le-\log a_s+o(1).
\]
In particular \(C(\bar q)\) is bounded, so (6) applies to these very laws.
It follows that \(I\to-\log a_s\) and \(C(\bar q)\to0\).
By (3), evaluating independent samples from their marginal at a fresh angle still gives the stated random walk limit.

<a id="choices"></a>
## Allowing a different minimizing completion for each test

It remains to prove the upper bound in (2a) when \(K_*<\infty\).
Fix \(s\ge2,\lambda>0\) and \(\eta>0\).
Use \(M_*=K_*\) and (15) as in the [restoration of the mean](#repair).
For each sufficiently large index we may select an available \(F\) and a law with success at \(K_*+\eta\) for the chosen \(s,r\).
Take the same \(\delta,\beta,q_t^g,p_t^g,v_t\) and \(u\) as in that proof, now with \(\int u\,d\nu\le K_*+2\eta\).
There is no uniform assumption on \(D_t(p)\) here.

At every angle draw a correction row by the [interval rounding procedure](#attainment) with label probabilities \(v_t\) in place of \(p\) and a fixed integer \(m>2\pi s\).
Its expected counts are \(sv_t\).
The mean value corresponding to \(sp_t^g\) has modulus at most \(e^{u(t)}\).
The total variation distance of \(v_t\) from \(p_t^g\) is at most \(\delta/\beta\), so the correction row has modulus at most
\[
                 e^{u(t)}+2s\delta/\beta+2+2\pi s/m.
\]
The ordered correction law has relative entropy at most \(s\log m\) against \(v_t^{\otimes s}\).
Changing the reference to \(p^{\otimes s}\) adds \(sD(v_t\Vert p)\le s\log(1/\beta)\), by the marginals and \(v_t\le p/\beta\).
Use the correction with probability \(\beta\) and \(q_t^g\) otherwise.
The resulting law has the prescribed mean, with
\[
 \int U\,d\nu\le K_*+2\eta+\log(3+2s\delta/\beta+2\pi s/m),\qquad
 I\le-\log(1-\delta)+\beta s\log(m/\beta)
\]
by the same reference mixture as before.
Taking the limit superior of the infima over available completions, then letting \(\eta,\delta\) decrease to zero and finally \(m\to\infty\), gives \(A_*\le K_*+\log 3\) since \(s,\lambda\) were arbitrary.
The other inequalities follow from (14)–(17).

<a id="prediction"></a>
## Predicting the coefficients with one multiplier

Apply (19) with \(u=\tfrac12\log\max(1,V)\).
This function is continuous and even because the rows have real coefficients.
Now \(g_0=e^{-L}\), and
\[
           \mathbb E_q\sum_k |[z^k]GB_b|^2
                 =\int \frac{V}{\max(1,V)}\,d\nu\le1 .              \tag{22}
\]
Put \(\Delta=\{j\ge1:|g_j|\ge\epsilon g_0/s\}\).
The squared coefficient bound on \(G\) proves the stated cardinality bound.
Call an occupied exponent free in this argument if it has no predecessor at a difference in \(\Delta\).
At that exponent the earlier coefficients of the row contribute at most \(\epsilon g_0\) in absolute value to the product coefficient, since their total absolute value is at most \(s\).
The current nonzero integer contributes at least \(g_0\) in absolute value.
Thus (22) bounds the expected number of free exponents by \(e^{2L}/(1-\epsilon)^2\).

For a finite distribution \(v\) write \(\mathsf H(v)=-\sum_i v_i\log v_i\).
The entropy of a pair is the entropy of its first coordinate plus the average conditional entropy of its second, by expanding the joint probabilities.
The entropy is at most the expected negative logarithm of any reference probability by nonnegativity of relative entropy.

Given an ordered word of \(s\) labels, take its first occurrence at each occupied exponent as representative.
Other occurrences point to their representative with difference zero.
The representative at each free exponent is marked as a root.
Each other representative points to a representative at a smaller exponent whose difference belongs to \(\Delta\), making all choices deterministic by taking the smallest possible predecessor.
The pointers form a forest since every path first goes to a representative if necessary and then strictly decreases in exponent.
There are at most \((1+s(1+|\Delta|))^s\) descriptions of the roots, pointers and differences.
Given this description and the root labels, one recovers each exponent by addition and each label by distinctness of the \(n_i\).

Conditionally on the description, bound the entropy of the root labels using independent reference probabilities \(p\) at the root positions.
This costs at most their expected sum of \(\log(1/p_i)\), with no independence assumption on the actual root labels.
Since the ordered coordinates have marginal \(p\),
\[
 C(q)=\mathbb E_{q^{\rm ord}}\sum_{l=1}^s\log(1/p_{i_l})
                                      -\mathsf H(q^{\rm ord}).
\]
Subtracting the description cost and the root costs leaves at least \(\log(1/\rho)\) for every nonroot occurrence.
Taking expectations proves (8).
For fixed \(s,H\) and any \(\eta>0\), first choose \(\epsilon,\delta\) sufficiently small and then \(r\) sufficiently large in (7).
Any successful law then has
\[
         C(q)\ge (s-e^{2H}-\eta)\log(1/\rho)-O_{s,H,\eta}(1).
\]
Thus \(e^{2H}+\eta\) is an upper bound on the expected number of freely specified exponents for these choices.

<a id="corrections"></a>
## Encoding errors at both occupied and empty positions

Write \(d_k=[z^k]B_b\) on the entire integer interval \([n_1,n_N]\), taking \(d_k=0\) below it.
Define
\[
 y_k=-g_0^{-1}\sum_{h\ge1}g_h d_{k-h},\qquad
 e_k=d_k-\lfloor y_k+1/2\rfloor .
\]
This recursion predicts in increasing order and fixes the convention at ties.
If \(e_k\ne0\), then \(|d_k-y_k|\ge |e_k|-1/2\ge |e_k|/2\), whence \(|e_k|\le4|d_k-y_k|^2\) by integrality.
Since \(g_0(d_k-y_k)=[z^k]GB_b\), (22) gives
\[
                      \mathbb E_q\sum_k |e_k|\le4e^{2L}.           \tag{23}
\]

Here is a precise entropy bound.
Take \(0<\epsilon<1/2\) and \(R=\lceil s^2e^{2L}/\epsilon^2\rceil\).
Let \(a_i'\) be the probability of a nonzero correction at \(n_i\) with \(|y_{n_i}|<\epsilon\).
At such a position \(d_{n_i}\ne0\) and \(|d_{n_i}-y_{n_i}|\ge1-\epsilon\).
Conversely all corrections with \(|y_k|<\epsilon\) occur at some \(n_i\), even though prediction runs through the whole interval.
Thus
\[
  0\le a_i'\le sp_i,\qquad
  \sum_i a_i'\le e^{2L}/(1-\epsilon)^2,\qquad
  \mathsf H(q)\le \sum_i a_i'\log(1/p_i)
         +(1+16e^{2L})\log 2+4e^{2L}\log R .                       \tag{24}
\]

To prove the last inequality, observe that every row has at most \(R\) positions where \(|y_k|\ge\epsilon\).
Indeed the Euclidean norm of the convolution with the nonconstant coefficient sequence of \(G\) is at most \(s\), by the triangle inequality applied to its translates and \(\sum_{h\ge1}g_h^2\le1\).
Divide by \(g_0\) and use the squared norm.
In increasing order list the nonzero corrections with their signs, magnitudes and a flag indicating which side of the threshold each predictor occupies.
A binary description uses a continuation bit, a sign bit, a flag bit and a unary magnitude of \(|e_k|-1\) ones and a zero for each entry, followed by a stop bit for the list.
Its length is at most \(1+4\sum_k|e_k|\).
No description is a proper prefix of another.
The weights \(2^{-\mathrm{length}}\) therefore sum to at most one by disjointness of the corresponding binary intervals.
Using their normalization as a reference probability bounds the entropy cost by the expected length times \(\log 2\).

For each flagged large predictor give its ordinal among all positions where \(|y_k|\ge\epsilon\), including those with zero correction.
For each remaining correction give its actual label \(i\).
The decoder runs the recursion, counting large predictors and applying the next listed correction at its prescribed ordinal or exponent.
The predictor at the current position is known before applying the correction there, so this recovers the row by induction.
The ordinal bound includes corrections at empty positions.
Given the first description, use reference probabilities \(1/R\) for ordinals and \(p_i\) for the other labels.
The chain rule, (23) and the definition of \(a_i'\) give (24).
For fixed \(L,\epsilon\) the cost beyond the freely specified labels is \(O_{L,\epsilon}(1+\log s)\).

<a id="groups"></a>
## An obstruction to independent preliminary choices

A direct consequence of (7) concerns an implementation of the [three real constraints in C943 v1](Yin_C_G0943_v1.md#pointwise).
Here the exponents may have arbitrary repetitions in the list of signed unit summands, with the same sign at equal exponents.
Assume \(\Lambda\ge\max(2,s^2)\).
Partition the \(\Lambda\) summands by a uniform permutation into \(s\) groups of size \(\lfloor\Lambda/s\rfloor\) and one group of leftovers if needed.
At a given angle, in each group separately preserve its mass and its complex value starting at inclusion weights \(s/\Lambda\).
Independently conditional on the angle and partition, choose a vertex in each group with the initial weights as its conditional means.
Afterwards one can refine globally and round as in the pointwise construction.
Allow any such final procedure preserving the conditional means of the individual weights given all first choices and producing an integral row of length \(s\).
Let \(q\) be the count law averaged over the uniform angle and all the choices.
Then
\[
           L\ge \tfrac12\log\frac{s^2}{s+1}-\log 4
                        -\tfrac12\log\left(1+\frac{s^2}{\Lambda-1}\right).        \tag{25}
\]
Thus this preliminary independence prevents the uniform sampling bound even if subsequent choices are dependent.

To verify (25), let \(X_j\) be the fractional polynomial at the first vertex in group \(j\), with total coefficient length \(u_j\).
The lengths are the prescribed group masses, each at most one, with \(\sum_j u_j=s\).
Each \(X_j\) has at most three nonzero terms by the constraint rank and the mass bound.
There is no sign cancellation on collecting coefficients.
For such a polynomial \(X\) the two endpoint coefficients have modulus at most \(\exp m(X)\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) after shifting and reversing.
If there is a third coefficient, it has modulus at most \(2\exp m(X)\) by [Dobrowolski and Smyth, Theorem 1](../audits/literature/DS17/Yin_U002.md#sparse-height-bound) for complex coefficients.
A monomial has length \(\exp m(X)\).
It follows that \(\exp m(X_j)\ge u_j/4\) for every nonempty group.

At a fresh evaluation point \(z\) put \(A(z)=\mathbb E\sum_j|X_j(z)|^2\) and \(U_2=\sum_j u_j^2\).
Averaging the logarithm with weights \(u_j^2/U_2\) and the laws of the vertices gives
\[
  \int\log A\,d\nu
    \ge\log U_2+\sum_j\frac{u_j^2}{U_2}\mathbb E\int\log(|X_j|^2/u_j^2)\,d\nu
    \ge\log(U_2/16).
\]
For a fixed partition the possible vertices as the angle varies may form an infinite set.
The integrands in the sum are nonpositive and their negative means are bounded by \(2\log 4\), justifying the averaging.

Conditional convexity gives \(V\ge\mathbb E|\sum_j X_j|^2\).
For different groups conditional independence replaces the cross terms by products of the initial weighted group sums.
Two distinct positions of the uniform permutation have expected product of one signed monomial with the conjugate of the other equal to \((|F(z)|^2-\Lambda)/(\Lambda(\Lambda-1))\).
Consequently
\[
 V\ge A+(s^2-U_2)\frac{\Lambda |f|^2-1}{\Lambda-1}
       \ge A-\frac{s^2}{\Lambda-1}.
\]
Use \(U_2\ge s^2/(s+1)\) and \(A\le\max(1,V)(1+s^2/(\Lambda-1))\) to obtain (25).
For a uniform \(H\), fix \(s\) large enough for the limiting right side to exceed \(H\), then choose \(\delta\) small and \(r\) large in (7) before letting \(\Lambda\) increase.

<a id="moments"></a>
## Coefficient weights from multiplication

For any nonzero integral Laurent polynomial \(R\) the [ordered inequality of Jaming, Kellay and Saba, Theorem 1.1(i)](../audits/literature/JKS24/Yin_U001.md#jks24-u001) gives
\[
              \int |R|\,d\nu\ge\frac1{26}\sum_{j=1}^{w}\frac{|r_j|}{j+1}
                             \ge J_{\ell(R)}/26 ,
\]
where \(r_1,\ldots,r_w\) are the nonzero coefficients in increasing order of their integer exponents and \(J_0=0\).
The first inequality uses the equality of the long average with the normalized period integral.
For the second, replace the \(j\)-th numerator by \(|r_j|\) unit contributions.
Their successive positions in the expanded list are all at least \(j\).
No repeated frequency is entered in the external theorem.

Apply this to \(R=D_0B_b\).
Since \(\ell(R)\le as\) and \(J_k/k\) decreases for \(k\ge1\),
\[
 \int |D_0|e^u\,d\nu+as\,c_u(b)
     \ge\int |D_0B_b|\,d\nu\ge \frac{J_{as}}{26as}\ell(D_0B_b).
\]
The first bound uses \(|D_0B_b|\le as\) on the exceptional angles.
For the squared moduli the same argument gives the lower bound \(\ell(D_0B_b)\) by orthogonality and integrality.
For every admissible law,
\[
      \mathbb E_q\ell(D_0B_b)\ge\ell(D_0\mathbb E_q B_b)
                 =s\ell(D_0F)/\Lambda\ge s .
\]
Averaging under a law attaining \(d_s(F,u)\) proves (9).

In fact these are explicit dual inequalities.
With \(\operatorname{sgn}(0)=0\), put
\[
 v_i=\sum_k \operatorname{sgn}([z^k]D_0F)\,[z^k]\big(D_0\sigma_i z^{n_i}\big).
\]
Then \(\sum_i p_i v_i=\ell(D_0F)/\Lambda\) and \(\sum_i b_i v_i\le\ell(D_0B_b)\).
For the first inequality in (9) take \(g=J_{as}/(26as)\), \(Z=\int|D_0|e^u\,d\nu\) and \(a'=as\).
For the second take \(g=1\), \(Z=\int|D_0|^2e^{2u}\,d\nu\) and \(a'=a^2s^2\).
In either case \(w_i=(g v_i-Z/s)/a'\) is feasible before the optional truncation in (1).
The moment test is uniform in the choice of multiplier at a given length.

<a id="records"></a>
## Power sums and coefficient mass at small whole measure

We use the [strict record argument of C933 v35, (9)](Yin_C_G0933_v35.md#records).
On a shrinking sequence the degrees tend to infinity, and eventually each \(P\) is monic irreducible with constant term of modulus one.
For every \(n\ge1\) the \(n\)-th powers of its roots are distinct conjugates of degree \(d\).
Indeed if a power generated a proper subfield, the relative norm of a root to that subfield would have positive total logarithmic measure at most \(\mu\) and smaller degree, as calculated there.
Write \(\alpha_j=e^{t_j}\zeta_j\) with \(|\zeta_j|=1\).
By the root formula for the [total logarithmic measure](../audits/literature/Den09/Yin_U001.md#mahler-measure),
\[
                \sum_j t_j^+=\sum_j(-t_j)^+=\mu.
\]

For \(n\ne0\) the following estimate is useful with \(h=|n|\mu/d\),
\[
 \left|d^{-1}\sum_j\zeta_j^n\right|\le
 E_d(h)=e^{1/d}\sqrt{2h+(1+\log(d+1))/d}+2h .                       \tag{26}
\]
We give the specialization of the [reflected discriminant estimate of C345 v108, (3)](Yin_C_G0345_v108.md#phases) to the powered list.
Conjugation reduces the assertion to \(n>0\).
Put \(w_j=e^{-n|t_j|}\zeta_j^n\) and \(a=e^{-1/d}\).
For \(i\ne j\),
\[
 |\alpha_i^n-\alpha_j^n|
 \le e^{n(t_i^++t_j^+)}|1-\bar w_i w_j|
 \le e^{n(t_i^++t_j^+)}a^{-1}|1-a^2\bar w_i w_j|.
\]
For two interior points the first inequality follows by squaring, with difference of squares \((1-|w_i|^2)(1-|w_j|^2)\).
For two exterior points invert and conjugate them before applying the same inequality.
For opposite sides there is equality in the first step, and points on the circle are allowed throughout.
The second inequality follows from \(|1-a^2 v|^2-a^2|1-v|^2=(1-a^2)(1-a^2|v|^2)\) for \(|v|\le1\).

The product of distances over ordered unequal pairs is the absolute discriminant of the monic integral polynomial of the powered root, hence at least one.
Summing logarithms, including the diagonal contribution at most \(d\log(1/(1-a^2))\), and expanding the convergent logarithmic series yields
\[
 \sum_{l\ge1}\frac{a^{2l}}{l}\left|\sum_j w_j^l\right|^2
  =-\sum_{i,j}\log|1-a^2\bar w_i w_j|
  \le2(d-1)n\mu+(d-1)+d\log(d+1).
\]
Here \(1/(1-e^{-2/d})\le1+d/2\).
Use \(l=1\) and \(\sum_j|w_j-\zeta_j^n|\le2n\mu\) to obtain (26).

For a short annihilator the [phase energy comparison of C92 v1](Yin_C_G0092_v1.md#angular-short-annihilator-effective-support) already gives a lower bound on effective support.
For the present probability vector one can test the vanishing relation against one phase at a time.
Normalize the exponents by subtracting \(n_1\) and put \(k_i=n_i-n_1\), \(T=n_N-n_1\).
At \(\alpha_j\) divide the vanishing relation by \(\Lambda\max(1,|\alpha_j|)^T\) after this shift.
For \(t_j\le0\) the radial multiplier of the \(i\)-th signed phase is \(e^{-k_i|t_j|}\).
For \(t_j>0\) it is \(e^{-(T-k_i)|t_j|}\).
The inequality \(1-e^{-v}\le v\) for \(v\ge0\) therefore gives
\[
 d^{-1}\sum_j\left|\sum_i p_i\sigma_i \zeta_j^{k_i}\right|
         \le d^{-1}\sum_i p_i\big(k_i\mu+(T-k_i)\mu\big)=T\mu/d .
\]
Multiply the inner sum by \(\overline{\zeta_j}^{\,k_l}\) and average.
The diagonal term is \(\sigma_l p_l\) and each off-diagonal phase mean is bounded by (26).
Consequently
\[
                  \rho\le T\mu/d+E_d(T\mu/d).                      \tag{27}
\]
This supplies the diffuse mass hypothesis used in II directly from the actual roots at the indicated span.

<a id="transfer"></a>
## Testing a fixed number of rows on the actual conjugates

Consider exponents with \(|n_i-c|\le W\), where \(W\mu/d\to0\).
For a fixed number \(R\) of rows supported on these exponents, take any fixed bounded continuous function of the \(R\) scores that is Lipschitz with constant one in the maximum norm.
We first compare its means on the circle and on the phases \(\zeta_j\).
After shifting by \(-c\), each row consists of \(s\) signed unit monomials, including repetitions, and its modulus on the circle is unchanged.
The composition on the \(Rs\)-torus of unit summands is continuous and independent of the particular exponents.
Approximate it uniformly by a fixed trigonometric polynomial as in the [quantile argument](#phases).
Each character with multi-index \(v\) becomes a constant of modulus one times a power of exponent \(m\) with \(|m|\le W\sum_l |v_l|\).
The constant case \(m=0\) contributes equally to both averages, including all exact relations.
For every other term the error is bounded by \(E_d(W\mu\sum_l|v_l|/d)\) times the absolute coefficient, by (26).
The approximating list is fixed before \(d\) varies.
Thus the difference of the means tends to zero uniformly in the chosen rows.

For the comparison from phases to actual roots put \(y=W|t_j|\).
The difference of the two evaluations of a shifted row is at most \(s(e^y-1)\).
For \(y\le1\), since \(x\) is 1-Lipschitz on \(\mathbb C\), the difference of its two scores is at most \(2sy\).
For \(y>1\), both scores are between zero and \(\log s+y\le2sy\).
These bounds hold simultaneously for all the rows, so the change of the mean of the test is at most \(4sW\mu/d\).
This also proves the comparison for the untruncated maximum of \(R\) scores.
For that test only the restriction to the compact torus of unit summands is needed in the approximation step, and the maximum is still 1-Lipschitz in the scores.
Taking \(W=T\), \(c=n_1\) proves the last assertion of V.
In particular, when \(T\mu/d\to0\), replacing the circle average in \(M_{s,r}\) by this average at the roots changes the threshold by \(o(1)\) for fixed \(s,r\).
Indeed the uniform error for all tuples permits shifting each successful threshold by that error in either direction.

<a id="finite"></a>
## The finite weighted minimum with small mass at distant exponents

For \(R\ge1\) and nonnegative scores \(x_1,\ldots,x_R\) define
\[
 \Phi_R(x_1,\ldots,x_R)
        =\inf_{v\ge0}\left(v+\frac{\lambda}{R}\#\{l:x_l>v\}\right).
\]
This function takes values in \([0,\lambda]\) by using \(v=0\).
It is 1-Lipschitz in the maximum norm because moving each score by at most \(a\) permits increasing the old threshold by \(a\), and the reverse comparison is the same.

For any finite law of a nonnegative score \(X\) and independent copies \(X_l\), we have the uniform approximation
\[
 \left|\mathbb E\Phi_R(X_1,\ldots,X_R)
            -\inf_{v\ge0}\big(v+\lambda\Pr(X>v)\big)\right|
 \le\lambda\left(\frac1m+\sqrt{\frac{m+1}{4R}}\right)                \tag{28}
\]
for every positive integer \(m\).
Represent the scores by the increasing quantile map applied to independent uniform points on \([0,1)\).
Every sublevel set pulls back to an initial interval, up to endpoints of probability zero.
For the empirical fraction in each initial interval \([0,k/m)\) the variance is at most \(1/(4R)\).
The expected maximum absolute deviation on this grid is at most the square root of the sum of the variances.
Monotonicity adds at most \(1/m\) between grid points.
Thus the two functions of the threshold inside the infima differ uniformly by at most \(\lambda\) times this empirical discrepancy, proving (28).

Let \(\kappa\) denote the left side of (10).
For \(\kappa>0\) sufficiently small choose \(W=\sqrt\kappa\,d/\mu\).
The \(p\)-mass of exponents with \(|n_i-c|>W\) is at most \(\sqrt\kappa\), since each contributes weight at least \(\sqrt\kappa\) in the truncated distance.
If \(\kappa=0\), take \(W=0\).
For any admissible law, the probability of using any distant exponent in \(R\) rows is at most \(Rs\sqrt\kappa\) by the exact expected counts.
On these tuples the difference of the two means of \(\Phi_R\) is at most \(\lambda\).
On all remaining tuples the [fixed tuple comparison](#transfer) gives a uniform \(o(1)\) at fixed \(R,s,\lambda\).
After averaging over the draws, the two costs in (13) for this same law therefore differ by at most
\[
         2\lambda\left(\frac1m+\sqrt{\frac{m+1}{4R}}\right)
                      +\lambda Rs\sqrt\kappa+o(1).
\]
First take the limit superior along the records, then let \(R\to\infty\) with \(m=\lceil R^{1/3}\rceil\).
The resulting error tends to zero uniformly in the law, proving (11) for fixed parameters upon minimization.
For the finite problem (13) permits only zero and the finitely many scores at each root as candidate minimizers of the inner expression.
Choosing one value at each root leaves the linear program (1) with counting probability.
The identity \(\mathbb E_q[\alpha_j^{-c}B_b(\alpha_j)]=s\alpha_j^{-c}F(\alpha_j)/\Lambda=0\) holds throughout that optimization.

<a id="rate"></a>
## Growing row sizes in the finite comparison

The preceding approximation can be quantified uniformly before minimizing over the laws.
Set \(a=\sqrt\kappa\), \(J=Rs\), \(W=ad/\mu\) and take integers \(R,m\ge1\) and \(M\ge2\).
Then
\[
 \begin{aligned}
 \big|K^P_{s,\lambda}(F,c)-K_{s,\lambda}(F)\big|
 &\le 2\lambda\left(\frac1m+\sqrt{\frac{m+1}{4R}}\right)
        +\lambda Ja+4sa\\
 &\quad +\frac{4\pi J(1+\log M)}{M}
        +\lambda(2M)^J E_d(aJM).
 \end{aligned}                                                      \tag{28a}
\]
The first term comes from applying (28) to both measures.
The next two terms bound the exceptional tuples and the change in radii as in the [fixed tuple comparison](#transfer).

For the remaining terms consider the composition of \(\Phi_R\) with the scores of the \(R\) rows on the \(J\)-torus of individual unit summands.
Moving one summand through \(y\) turns with \(|y|\le1/2\) changes the function by at most \(2\pi |y|\).
Use the product of the kernels \(M^{-1}|\sum_{j=0}^{M-1}z(y)^j|^2\) to approximate it.
Each factor is bounded by \(\min(M,1/(4My^2))\) for \(0<|y|\le1/2\) by the geometric sum and \(|\sin(\pi y)|\ge2|y|\).
Integrating \(|y|\) against this bound, splitting at \(1/M\), gives at most \((1+\log M)/M\).
The uniform error for each of the two angular averages is thus at most \(2\pi J(1+\log M)/M\).
The convolution is bounded by \(\lambda\), so every Fourier coefficient has modulus at most \(\lambda\).
Its fewer than \((2M)^J\) characters have individual coordinate frequencies of absolute value less than \(M\).
On substituting the signed monomials with shifted exponents in \([-W,W]\), each resulting frequency has absolute value at most \(WJM\).
Again the constant contributions cancel, and (26) bounds the discrepancy for every remaining term by \(E_d(aJM)\) times its coefficient modulus.
This proves (28a).

Under (11a) take \(R=\lceil(\log s)^4\rceil\), \(m=\lceil R^{1/3}\rceil\) and \(M=J^2\) on the tail.
The first term is \(O((\log s)^{-1/3})\) and the fourth is \(O(\log J/J)\).
Since \(\eta_d\to0\) and \(J\log(2M)=O(s(\log s)^5)=o(\log(1/\eta_d))\), we have
\[
      \lambda(2M)^J=\eta_d^{-o(1)},\qquad
      aJM\le\eta_d^{\,1-o(1)},\qquad E_d(aJM)\le\eta_d^{\,1/2-o(1)}.
\]
The last estimate follows from (26) and \((1+\log(d+1))/d\le\eta_d\).
Hence all remaining terms tend to zero.
This establishes (11) in the growing range.

<a id="tails"></a>
## Violation probability when the row length grows

We prove (9a) using two conclusions of [C943 v1, (1), (2) and (5)](Yin_C_G0943_v1.md#statement).
Put \(h_b=\int x_b\,d\nu\).
Fix \(H\ge0\), set \(r=r(H+1)\), \(\gamma=1-2^{-1/r}>0\), and take \(s\ge s_0(H+1)\).
Here \(F\) satisfies the binomial minimum condition in IV.
For any fixed \(K>0\) there is a number \(\delta=\delta(H,K)>0\) such that for every admissible law and every envelope with \(\int u\,d\nu\le H\),
\[
         q\{h_b>K\}+\frac{\mathbb E_q c_u(b)}{\delta}\ge\gamma .     \tag{29}
\]

Indeed, for \(h_b\le K\) apply the multiplier conclusion to the pair \(1,B_b\).
For an integer \(L_K\ge1\) depending only on \(K\), a product \(D_b\) of at most \(L_K\) binomials \(1-z^n\) with \(n\ge1\) satisfies \(\ell(D_b B_b)\le L_K\).
Thus almost everywhere
\[
 x_b\le \log L_K+\sum_{1-z^n\ {\rm in}\ D_b}\log\max(1,1/|1-z^n|),
\]
with multiplicities.
Each summand exceeds \(y\ge0\) on a set of measure at most \(e^{-y}\), since \(nt\) modulo one is uniform and \(|1-z(t)|\ge4\operatorname{dist}(t,\mathbb Z)\).
Integrating the tail bound over a set \(E\) of measure at most \(\delta\le1\) gives
\[
 \int_E x_b\,d\nu\le
 \omega_K(\delta)=\delta\log L_K+L_K\delta(1+\log(1/\delta)).
\]
Choose \(\delta>0\) with \(r\omega_K(\delta)\le1\).
If all sampled rows have \(h_b\le K\) and \(c_u(b)\le\delta\), their maximum is bounded by \(u\) plus the sum of their individual scores on their own violation sets.
Consequently \(Y_r\le H+1\).
The [sampling obstruction](Yin_C_G0943_v1.md#sampling) bounds the probability of this event by \(1/2\).
By independence the probability of failing at least one of the two single-row tests is at least \(\gamma\).
Markov's inequality for \(c_u\) proves (29).

Write \(e=\mathbb E_q c_u(b)\).
We have \(K q\{h_b>K\}\le\mathbb E_q h_b\le H+e\log s\).
Together with (29) this gives
\[
                  (\log s+K/\delta)e\ge K\gamma-H .               \tag{30}
\]
First let \(s\to\infty\) with \(H,K\) fixed.
The uniform lower limit for \(e\log s\) is at least \(K\gamma-H\).
Since \(\gamma\) depends only on \(H\), letting \(K\) increase proves uniform divergence.
For (9a), any bounded subsequence of minima would give bounded \(\int u\,d\nu\) and bounded \(e\log s\) simultaneously.
For an angle-dependent family use \(u=U\) and \(q=\bar q\).
By (17) one has \(e\le I\), so \(I\log s\to\infty\).
If \(I\to0\), (29) also gives \(\liminf\bar q\{h_b>K\}\ge\gamma\) for each fixed \(K\).

<a id="limits"></a>
## Application to the sampling question and remaining scope

Failure of the [unrestricted gap](../tasks/Yin_T_G0001_v1.md#contract) would supply the shrinking strict records used above.
For \(F=PC\) with \(C\) a cyclotomic product, \(m(F)=m(P)\) by additivity and the root formula.
Its length tends to infinity by [the fixed-support gap of Dobrowolski and Smyth](../audits/literature/DS17/Yin_U001.md#ds17-u001), applied to the entire completion as in [L19](../ledger/Yin_L_G0019_v1.md#cyclotomic-support-escape).
Choosing \(C\) to minimize length gives \(\ell(D_0F)\ge\Lambda\) for every further cyclotomic product \(D_0\), including products of binomials up to sign.

The [sampling bound of C943 v1, (5)](Yin_C_G0943_v1.md#statement) then gives \(M_{s,r(H)}(F)\ge H\) for \(s_0(H)\le s\le\Lambda\).
Thus (14) gives \(K_{s,\lambda}(F)\ge H\) for \(\lambda>2r(H)\log s\).
If (10) holds, the finite minimum on the same minimizing completions has the lower bound \(H-o(1)\) at these fixed parameters, despite the exact zero means at the roots.
The [growing length estimate](#tails) also gives, under (10) for a sequence \(F_j=P_jC_j\) of minimizing completions and shifts \(c_j\),
\[
          \lim_{s\to\infty}\liminf_{j\to\infty}
                  K^{P_j}_{s,\log s}(F_j,c_j)=+\infty .
\]
Here \(s\ge2\) is fixed when (11) is applied.
In the range (11a) we also have \(K^{P_j}_{s_j,\log s_j}(F_j,c_j)\to\infty\) directly by (9a) and (28a).
The use of C943 for these consequences is separate from the proofs of (1)–(9) and the transfer (11).
The proof of (2) also allows one to test the [missing upper implication](Yin_C_G0943_v1.md#limits) directly through (1), with a single envelope for all coefficient weights.

The strict record itself satisfies the full span condition because its span is \(d\).
In particular, for \(F=P\) and \(c=0\) we have \(\kappa\le\mu\) in (10).
Its coefficient length can exceed the minimum over completions.
We have no proof of (10) for a choice of length minimizers on every shrinking sequence.
The transfer of untruncated heights used the stronger span condition because exceptional rows can have large values off the circle.
Even with that condition the finite comparison provides no uniform upper construction.
The fixed-size information estimates use the pointwise constraint, with small dependence among labels also required for the sharp bound.
The estimate (9a) for growing sizes uses the binomial minimum condition and permits arbitrary dependence among labels.

A sufficient upper construction would work on an infinite subsequence of every shrinking sequence of strict records.
It would choose minimizing completions \(F_j\), sizes \(s_j\le\Lambda_j\) tending to infinity and envelopes \(0\le u_j\le\log s_j\) with
\[
          \int u_j\,d\nu=O(1),\qquad
          d_{s_j}(F_j,u_j)=O(1/\log s_j).
\]
The two bounds together would contradict (9a).
The weights in (1) test the second requirement after the envelope has been fixed.
The same sufficient test can use bounded finite minima at the roots if (10) and the growth condition (11a) are also established for the chosen completions and sizes.
The implication from small whole measure to such an upper construction remains open.

## Assessment history

### Decision common-law-and-finite-test

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:07 |
| status | proved |
| reason | I accept I through V and the conditional implications after R2362. The comparison of the three minima distinguishes one preselected sequence from a choice varying with the parameters. The growing lower bound uses the binomial minimum and all admissible laws. The finite transfer requires separate control of the coefficient mass at distant exponents and the indicated growth condition in the simultaneous limit. Small positive whole measure has not supplied the upper construction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C943 v3](#statement) | A common sampling law, mutual information, prediction, weighted minima and conditional finite tests. |
| argument | [Rows](#means) | All laws of the prescribed length and mean. |
| argument | [Weights](#duality) | The finite dual and the order of the choices. |
| argument | [Thresholds](#orders) | Comparison with the median of independent samples. |
| argument | [Information](#entropy) | Relative entropy for an angle-dependent family. |
| argument | [Quantiles](#phases) | Signed phase distributions and their approximation by uniform angles. |
| argument | [Marginals](#repair) | Restoring the mean at each angle. |
| argument | [Analytic multiplier](#multiplier) | The normalized predictor and its energy. |
| argument | [Exceptional angles](#exceptions) | The lower bound for the uniform angular error. |
| argument | [Dependence](#relations) | Low relative entropy forces the independent phase limit. |
| argument | [Construction](#attainment) | Attainment of the limiting angular information cost. |
| argument | [Variable inputs](#choices) | The bounds when the completion may depend on the parameters. |
| argument | [Prediction](#prediction) | One set of differences and the total correlation bound. |
| argument | [Corrections](#corrections) | Encoding the errors of the rounded predictor. |
| argument | [Independent choices](#groups) | The preliminary partition bound. |
| argument | [Moments](#moments) | The inequalities after multiplication. |
| argument | [Records](#records) | Phase averages and the coefficient distribution. |
| argument | [Fixed rows](#transfer) | The angular and radial transfer for a bounded sample. |
| argument | [Finite scores](#finite) | The weighted minimum at the conjugates. |
| argument | [Growing rows](#rate) | Quantitative comparison for the joint range. |
| argument | [Violation](#tails) | Uniform divergence under the binomial minimum. |
| argument | [Scope](#limits) | The remaining upper construction on minimizing completions. |
| dependency | [C943 v1](Yin_C_G0943_v1.md#statement) | The common multiplier and lower bound for independent draws. |
| dependency | [C943 v1](Yin_C_G0943_v1.md#pointwise) | The construction at one angle. |
| dependency | [C943 v1](Yin_C_G0943_v1.md#sampling) | Lower bound under the binomial minimum. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The total measure convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's centered formula. |
| dependency | [DS17 U002](../audits/literature/DS17/Yin_U002.md#sparse-height-bound) | The height bound on a sparse sum with complex coefficients. |
| dependency | [JKS24](../audits/literature/JKS24/Yin_U001.md#jks24-u001) | The ordered Littlewood weights. |
| dependency | [C345 v108](Yin_C_G0345_v108.md#phases) | The discriminant bound for individual modes. |
| dependency | [C92 v1](Yin_C_G0092_v1.md#angular-short-annihilator-effective-support) | The angular comparison and effective support. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The record reduction. |
| dependency | [DS17](../audits/literature/DS17/Yin_U001.md#ds17-u001) | The whole measure bound at fixed support. |
| support | [R2351](../audits/reviews/Yin_R_G2351_v1.md#finding) | Scope of the common multiplier and sampling input. |
| support | [L19 v1](../ledger/Yin_L_G0019_v1.md#cyclotomic-support-escape) | The earlier support test for completions. |
| review | [R2362](../audits/reviews/Yin_R_G2362_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-common-law-and-finite-test)
