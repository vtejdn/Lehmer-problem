---
author: Yin
---

# Gaussian mass, entropy and the least slope of a Euclidean lattice

<a id="statement"></a>
## Three comparisons

The [lattice strategy](../strategies/Yin_S_G0016.md#threshold) bounds changes of subspace volumes by total logarithmic expansion.
Here we compare that geometry with two ways of using a discrete Gaussian.
The full probability law can change arbitrarily little at a positive limiting Mahler measure.
Optimizing the entropy of an arbitrary lattice-valued random vector against the sum of its principal standard deviations recovers the least slope to within an additive constant after taking logarithms.

<a id="gaussians"></a>
### Gaussian sums and probability laws

**Definition.**
Let \(L\) be a lattice in a finite-dimensional real Euclidean space and take its dual \(L^*\) in its real span \(V\), so \(\langle y,L\rangle\subseteq\mathbb Z\) for \(y\in L^*\).
For \(s>0\) and a translate \(B=x+L\) set
\[
 \Theta_s(B)=\sum_{y\in B}e^{-\pi\|y\|^2/s^2},\qquad
 D_{B,s}(y)=e^{-\pi\|y\|^2/s^2}/\Theta_s(B)\quad(y\in B).
\]
Put \(C(L)=2\pi\operatorname{Cov}(D_{L,1})\), extended by zero on \(V^\perp\).
Thus \(C(L/s)=2\pi s^{-2}\operatorname{Cov}(D_{L,s})\).
The rank-zero convention is \(\Theta_s(\{0\})=1\) and \(C(\{0\})=0\).
These choices use the Gaussian normalization of Oded Regev and Noah Stephens-Davidowitz, [RS17, *An Inequality for Gaussians on Lattices*, arXiv:1502.04796v3, p. 1](https://arxiv.org/pdf/1502.04796v3#page=1).

<a id="probabilities"></a>
**Definition.**
For countable probability laws write
\[
 H(P)=-\sum_xP(x)\log P(x),\qquad
 D(P\Vert Q)=\sum_{x:P(x)>0}P(x)\log\frac{P(x)}{Q(x)},\qquad
 \operatorname{TV}(P,Q)=\tfrac12\sum_x|P(x)-Q(x)|.
\]
All logarithms are natural, zero entropy summands are zero and positive mass over zero gives infinite relative entropy.
Use \(H(Z)\) for the entropy of the law of \(Z\).
Covariances are centered, traces are ordinary real matrix traces and square roots of positive semidefinite operators are positive semidefinite.

<a id="variation"></a>
### Displacement of the full law

Let \(T\) be a [normal lattice automorphism](Yin_C_G0926_v1.md#statement) of a nonzero \(L\), with logarithmic singular values \(\ell_i\), counted with real multiplicities.
For \(P_s=D_{L,s}\) and \(Q_s=T_*P_s\),
\[
 \begin{split}
 \sup_{s>0}\big(D(P_s\Vert Q_s)+D(Q_s\Vert P_s)\big)
       &=2\sum_i\sinh^2\ell_i,\\
 \operatorname{TV}(P_s,Q_s)&\le
                \left(\tfrac12\sum_i\sinh^2\ell_i\right)^{1/2}.
 \end{split}                                                       \tag{1}
\]
For total logarithmic expansion \(\mu=E(T)\) the right side is at most \(\sinh\mu\).
The total variation bound also holds after applying the same measurable observation to both laws.
On the [prime family below](#family) the spectral bound on total variation in (1) tends to zero uniformly over all normal realizations although the total logarithmic Mahler measures tend to a strictly positive limit.

<a id="slope"></a>
### Gaussian mass and least slope

**Definition.**
For a nonzero \(L\) of rank \(n\), use the [least slope](Yin_C_G0926_v1.md#filtration)
\[
 \lambda(L)=\inf_{0\ne J\subseteq L}
       \frac{\log\operatorname{vol}J}{\operatorname{rank}J},
\]
where the infimum is over sublattices with covolume taken in their own span.
For a nonzero positive semidefinite symmetric operator \(A\) on \(V\), put \(E=\operatorname{im}A\) and let \(A^+\) be its inverse on \(E\) extended by zero on \(E^\perp\).
Define
\[
 \rho_A(x)=
 \begin{cases}
 e^{-\pi\langle x,A^+x\rangle},&x\in E,\\
 0,&x\notin E,
 \end{cases}
 \quad
 \rho_A(B)=\sum_{x\in B}\rho_A(x),\qquad
 \Phi(L)=\sup_{A\succeq0,\ A\ne0}
               \frac{\log\rho_A(L)}{\operatorname{tr}A}.
\]
When \(\rho_A(B)>0\) for a lattice or coset \(B\), denote its normalized law by \(D_{B,A}\), with matrix parameter \(A\).
This is the optimization in Brayden Letwin, Victor Reis and Thomas Rothvoss, [LRR26, *Strongly log-concave measures and lattices*, arXiv:2610.29238v2, §3.2, proof of Lemma 3.4, (3.7), p. 12](https://arxiv.org/pdf/2610.29238#page=12).
We use \(\Phi(L)\) for their optimal value.

The supremum is attained and
\[
 \boxed{\displaystyle
 \frac{e^{-2\lambda(L)}}{2e}\le\Phi(L)\le
                      \frac{e^{-2\lambda(L)}}2 .}                 \tag{2}
\]
In particular, for a rank-\(n\) lattice with \(\lambda(L)\ge\log\gamma\), \(\gamma>0\),
\[
 \boxed{\displaystyle
 \log\Theta_s(L)\le\frac{ns^2}{2\gamma^2},\qquad
 \operatorname{tr}C(L)\le\frac{4n}{\gamma^2}.}                    \tag{3}
\]

<a id="entropy"></a>
### Entropy with a covariance constraint

**Definition.**
Put
\[
 \mathcal E(L)=\sup_Z\frac{H(Z)}
                          {\operatorname{tr}\sqrt{\operatorname{Cov}Z}},
\]
where \(Z\) ranges over all nonconstant \(L\)-valued random vectors of finite second moment.
The denominator is the sum of principal standard deviations, positive for each such \(Z\).
Then
\[
 \boxed{\displaystyle
 \mathcal E(L)=2\sqrt{\pi\Phi(L)},\qquad
 \sqrt{2\pi/e}\,e^{-\lambda(L)}
 \le\mathcal E(L)\le\sqrt{2\pi}\,e^{-\lambda(L)}.}                 \tag{10}
\]
In particular \(\tfrac12\log(2\pi)-\log\mathcal E(L)\) lies between \(\lambda(L)\) and \(\lambda(L)+1/2\).
A centered discrete Gaussian on a possibly proper lattice subspace attains the supremum.

<a id="duality"></a>
## Gaussian duality and covariance under inclusion

For rank \(n\) in \(V\) and \(x\in V\), periodization gives
\[
 \Theta_s(L+x)=\frac{s^n}{\operatorname{vol}L}
       \sum_{y\in L^*}e^{-\pi s^2\|y\|^2}e^{2\pi i\langle y,x\rangle}.
\]
Indeed integration over a fundamental cell unfolds each Fourier coefficient to the product of the [one-dimensional Gaussian transforms](Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) divided by the covolume, as in the [periodization argument](Yin_C_G0914_v26.md#uniform).
A lattice has polynomial counting growth by disjoint balls around its points.
Both sums and their derivatives of every fixed order converge uniformly on compact sets of shifts and positive scales, by Gaussian decay.
This also gives local domination by polynomial multiples of summable Gaussians when differentiating a positive definite quadratic form on a fixed support.
The Fourier series shows that the centered mass is maximal and \(\Theta_s(L)\ge s^n/\operatorname{vol}L\).
The centered maximum extends to positive definite matrix parameters by linear change of variables, and to shifts out of the span by the perpendicular Gaussian factor.

At \(s=1,x=0\), the logarithmic Hessian on the left is \(4\pi^2\operatorname{Cov}(D_{L,1})-2\pi I_V\).
On the right it is \(-4\pi^2\operatorname{Cov}(D_{L^*,1})\), since both centered first moments vanish.
With \(P_V\) the orthogonal projection onto \(V\), this gives
\[
             C(L)+C(L^*)=P_V,\qquad 0\preceq C(L)\preceq P_V.
\]

For use also on lower-dimensional sublattices, we recall the proof of the shifted-covariance comparison from [RS17, Theorem 2.1, pp. 3–4, Proposition 3.1 and Corollary 3.2, p. 5](https://arxiv.org/pdf/1502.04796v3#page=3).
Write \(f(x)=\Theta_1(L+x)\) and \(h_c(z)=\Theta_{\sqrt2}(2L+c+z)\) for \(c\in L/2L\).
The map \((u,v)\mapsto(u+v,u-v)\) bijects \(L^2\) onto the pairs congruent modulo \(2L\).
By the parallelogram identity,
\[
 f(x)f(y)=\sum_c h_c(x+y)h_c(x-y),\qquad
 \sum_c h_c(z)^2=f(z)f(0).
\]
Cauchy–Schwarz gives \(f(x)^2f(y)^2\le f(0)^2 f(x+y)f(x-y)\).
Taking logarithms and the Hessian in \(y\) at equality \(y=0\) gives
\(\nabla^2\log f(x)\succeq\nabla^2\log f(0)\).
The Hessian at \(x\) is \(4\pi^2\operatorname{Cov}(D_{L+x,1})-2\pi I_V\), so this covariance dominates that at zero.
Changing coordinates by \(A^{-1/2}\) on the span gives the comparison for each positive definite \(A\) there.

For any sublattice \(J\subseteq L\), condition \(D_{L,1}\) on the countably many cosets of \(J\) in \(L\).
In each coset the perpendicular coordinate to \(\operatorname{span}_{\mathbb R}J\) is constant and the parallel coordinate has a shifted Gaussian law on that span.
Thus its conditional covariance dominates \(C(J)/(2\pi)\) on the ambient space.
The covariance of the conditional means is positive semidefinite, so \(C(J)\preceq C(L)\), including when the ranks differ.

<a id="optimization"></a>
## Proof of the Gaussian mass bounds

We adapt the attainment and first variation in [LRR26, Lemma 3.4, Claim I and (3.8), pp. 12–13](https://arxiv.org/pdf/2610.29238#page=12).
The attainment argument works at every positive covolume.
For fixed \(x\), with \(-\log0=+\infty\), we have
\[
 -\pi^{-1}\log\rho_A(x)
   =\sup_{z\in V}\big(2\langle x,z\rangle-\langle z,Az\rangle\big).
\]
This follows by completing the square on \(E\) and taking arbitrarily large multiples of the kernel component when \(x\notin E\).
The supremum is lower semicontinuous in \(A\).
Consequently \(\rho_A(x)\) is upper semicontinuous, and so is the sum on sets of bounded trace, by domination with a fixed Gaussian.

For \(t=\operatorname{tr}A>0\), \(A\preceq tI\) gives \(\rho_A(L)\le\Theta_{\sqrt t}(L)\).
As \(t\downarrow0\), the nonzero terms sum to \(O_L(e^{-\pi m^2/(2t)})\), where \(m\) is the shortest nonzero length, by splitting each exponent in half and bounding the remaining sum at \(t=1\).
For \(t\ge1\) duality gives \(\Theta_{\sqrt t}(L)\le t^{n/2}\Theta_1(L)\).
Hence the quotient defining \(\Phi\) tends uniformly to zero at both ends.
It is positive at \(A=I\), so it attains its maximum on a compact trace interval away from zero.

Fix a maximizer \(A\) and write \(B=L\cap E\), \(k=\dim E\).
Vary \(A\) by a small multiple of an arbitrary symmetric operator supported on \(E\), keeping the support fixed.
Termwise differentiation of the logarithmic mass in direction \(U\) gives
\(\pi\operatorname{tr}(A^+\operatorname{Cov}(D_{B,A})A^+U)\), by symmetry of the law.
Stationarity of the quotient yields
\[
       \pi A^+\operatorname{Cov}(D_{B,A})A^+=\Phi(L)I_E
       \quad\text{on }E.
\]
The right side is positive definite, so \(B\) spans \(E\).

Use the density from [LRR26, Lemmas 3.2–3.3, p. 11, and proof of Theorem 1.1, pp. 14–15](https://arxiv.org/pdf/2610.29238#page=11) on this support,
\[
 g(x)=\frac{\rho_A(x)}{\operatorname{vol}(B)\rho_A(x+B)}
 \qquad(x\in E).
\]
Its integral is one by summing the translates over a fundamental cell of \(B\).
Differentiating the logarithm on \(E\) cancels the two constant quadratic Hessians and gives
\[
 \nabla^2(-\log g)(x)
 =4\pi^2 A^+\operatorname{Cov}(D_{x+B,A})A^+
 \succeq4\pi\Phi(L)I_E
\]
by the [shifted comparison](#duality).
As \(g\) is even, integration along line segments gives
\(g(x)\le g(0)e^{-2\pi\Phi(L)\|x\|^2}\).
Here \(g(0)\le e^{-k\lambda(L)}\), since \(\rho_A(B)\ge1\) and \(\operatorname{vol}B\ge e^{k\lambda(L)}\).
Integrating gives \(1\le e^{-k\lambda(L)}(2\Phi(L))^{-k/2}\), the upper bound in (2).

The [minimum-slope argument](Yin_C_G0926_v1.md#filtration) supplies a primitive sublattice \(J\) of some rank \(k\ge1\) attaining \(\lambda(L)\).
Take \(A=e^{1+2\lambda(L)}P_{\operatorname{span}J}\).
Then \(\rho_A(L)=\Theta_{\exp(1/2+\lambda(L))}(J)\ge e^{k/2}\) by duality.
Dividing its logarithm by \(\operatorname{tr}A=k e^{1+2\lambda(L)}\) proves the lower bound.

Taking \(A=s^2 I_V\) proves the first inequality of (3).
For \(F(t)=\log\Theta_1(\sqrt t L)\), \(t>0\), the second derivative is the variance of \(\pi\|x\|^2\) under weights proportional to \(e^{-\pi t\|x\|^2}\).
Thus \(F\) is convex and
\[
 \operatorname{tr}C(L)=-2F'(1)
 \le4(F(1/2)-F(1))\le4\log\Theta_{\sqrt2}(L)\le4n/\gamma^2 .
\]

<a id="entropy-proof"></a>
## Proof of the entropy identity

For probabilities \(p_x\) and positive \(q_x\) with finite cross entropy, the inequality
\(p_x\log(q_x/p_x)\le q_x-p_x\) on the support of \(p\) first bounds the partial entropy sums by the cross entropy plus one.
Passing to the limit then gives \(H(p)\le-\sum_xp_x\log q_x\), since the total \(q\)-mass on that support is at most one.
This argument also applies to a joint law and the product of its marginals after discarding zero marginal values.

For \(Z\) as in the [definition of \(\mathcal E\)](#entropy), use \(q_x\) proportional on \(L\) to \(\rho_A(x-\mathbb EZ)\) with \(A\) positive definite.
The cross entropy is finite by the second moment hypothesis.
The centered maximum in [Gaussian duality](#duality) yields, for \(\Sigma=\operatorname{Cov}Z\),
\[
 H(Z)\le\pi\operatorname{tr}(A^{-1}\Sigma)+\Phi(L)\operatorname{tr}A .
\]
On the positive eigenspaces of \(\Sigma\) take \(A=\sqrt{\pi/\Phi(L)}\,\sqrt\Sigma\), and on the kernel use \(\varepsilon I\) and let \(\varepsilon\downarrow0\).
This proves \(\mathcal E(L)\le2\sqrt{\pi\Phi(L)}\).

For equality take the maximizing \(A\) from the [first variation](#optimization) and \(Z\) with law \(D_{B,A}\).
Its covariance on the ambient space is \(\Phi(L)A^2/\pi\).
It is nonconstant, with finite moments, and
\[
 H(Z)=\log\rho_A(L)+\pi\operatorname{tr}(A^+\Sigma)
     =2\Phi(L)\operatorname{tr}A,\qquad
 \operatorname{tr}\sqrt\Sigma=\sqrt{\Phi(L)/\pi}\operatorname{tr}A .
\]
This proves (10) by (2).

<a id="variation-proof"></a>
## Proof of the full-law comparison

For \(X\sim P_s\), bijectivity of \(T\) on \(L\) and cancellation of the normalizers give
\[
 D(P_s\Vert Q_s)+D(Q_s\Vert P_s)
 =\frac{\pi}{s^2}\mathbb E
  \left(\|TX\|^2+\|T^{-1}X\|^2-2\|X\|^2\right).
\]
Normality makes \(T^*T\) and \((T^{-1})^*T^{-1}\) inverse to each other.
In their common orthonormal eigenbasis the right side equals
\(2\sum_i\sinh^2(\ell_i)C(L/s)_{ii}\).
By [duality](#duality) the diagonal factors are at most one and tend to one as \(s\to\infty\) for the fixed lattice.
Indeed \(C(sL^*)\to0\) by summable Gaussian domination on \(L^*\) for \(s\ge1\), absorbing the quadratic factors into half of the exponent.
For \(a,b>0\), \((a-b)\log(a/b)\ge2(a-b)^2/(a+b)\) since the derivative of \(\log u-2(u-1)/(u+1)\) is \((u-1)^2/(u(u+1)^2)\) for \(u>0\).
Summation and Cauchy–Schwarz give a lower bound of \(4\operatorname{TV}(P_s,Q_s)^2\) for the symmetrized relative entropy.
This proves (1), and grouping masses on fibers can only decrease total variation.
Since \(|\det T|=1\), the positive and negative parts of the logarithmic singular values each sum to \(\mu\).
On each part, superadditivity of \(\sinh\) on the nonnegative axis bounds the sum of squares by \(\sinh^2\mu\).

<a id="family"></a>
## A genuine family with vanishing full-law displacement

For odd primes \(p\ge5\), take
\[
 P_p(z)=z^{2p}-z^{p+1}-z^p-z^{p-1}+1.
\]
Use [C345 v306, irreducibility and signature](Yin_C_G0345_v306.md#input), [the prime-cycle argument](Yin_C_G0345_v306.md#prime) and [the limiting measure](Yin_C_G0345_v306.md#limit).
The polynomial is an irreducible reciprocal unit minimum, with a real exterior root and a neutral pair.
One representative per inverse pair is multiplicatively independent modulo torsion.
Thus no quotient of distinct roots is torsion, including within a single inverse pair, and every positive power preserves degree.
The total logarithmic measure tends to
\[
 I=\frac1\pi\int_0^{\pi/3}\operatorname{arcosh}(\tfrac12+\cos t)\,dt>0,
\]
strictly below the logarithm of the real root greater than one of \(X^3-X-1\).

Use the [radial estimate of C901 v152](Yin_C_G0901_v152.md#limit) in its elementary form.
The monic coefficient bound gives \(|z|\le2\) for a root by comparison with the geometric sum of all lower powers, and reciprocity gives \(|z|\ge1/2\).
Hence
\[
 2\sinh(p|\log|z||)\le |z^p+z^{-p}|
       =|1+z+z^{-1}|\le7/2 .
\]
With \(b=\operatorname{arsinh}(7/4)\), (1) gives at most \(\sqrt p\,\sinh(b/p)=O(p^{-1/2})\) for every scale and every normal lattice realization with characteristic polynomial \(P_p\).
Such realizations exist by multiplication on the monogenic order with its embedding metric.
The bound therefore holds after taking their supremum and after simultaneous congruence observations.
It excludes a uniform positive lower bound for full-law displacement on this class, leaving a possible lower bound on a smaller measure interval unresolved.

<a id="scope"></a>
## Provenance and scope

Yin's research delegate prepared this candidate argument at 2026-12-13T00:43 UTC for the [unrestricted Lehmer question](../tasks/Yin_T_G0002_v1.md#contract).
The provenance is mixed.
The delegate inspected the indicated RS17 and LRR26 passages and adapted their Gaussian arguments on the support of a maximizing matrix.
The proofs above give the needed steps, including the use of the least slope in both directions and the entropy optimization.
The prime family is an application of the linked project results.
The earlier [volume bounds](Yin_C_G0926_v1.md#statement) retain their original scope.
Neither the entropy comparison nor the small displacement of the full law decides the unrestricted gap.

## Assessment history

### Decision optimized-gaussian-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-13T01:01 |
| status | proved |
| reason | The variational argument gives both slope bounds and the equality for entropy, with its discrete optimizer. The spectral displacement bound vanishes on the prime family, even though its total measure does not. These two readings of the reviewed proof have been made explicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparisons](#statement) | (1)–(3), (10), attainment and the prime-family conclusions. |
| argument | [Conventions](#gaussians) | Dual, probability and scale, including the zero lattice. |
| argument | [Displacement](#variation) | Fixed normal realization and invariance under measurable observations. |
| argument | [Least slope](#slope) | Singular shape matrices and the mass bounds. |
| argument | [Entropy](#entropy) | Arbitrary nonconstant laws with finite second moments. |
| argument | [Duality](#duality) | Shifted covariance and passage to sublattices of lower rank. |
| argument | [Optimization](#optimization) | Attainment, support and the use of the LRR26 density. |
| argument | [Entropy proof](#entropy-proof) | Optimization and equality for the stated discrete law. |
| argument | [Variation proof](#variation-proof) | Divergences and spectral constants. |
| argument | [Family](#family) | Degree, powers, limiting measure and uniform bound. |
| argument | [Limits](#scope) | Actual dependence on the two external Gaussian comparisons. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#filtration) | Least slope and minimum over primitive sublattices. |
| dependency | [C345 v306](Yin_C_G0345_v306.md#statement) | Genuine family of prime indices. |
| review | [Independent finding](../audits/reviews/Yin_R_G1584_v1.md#finding) | Complete proof including the inspected RS17 and LRR26 passages. |

## Current assessment

[Selected decision](#decision-optimized-gaussian-comparison)
