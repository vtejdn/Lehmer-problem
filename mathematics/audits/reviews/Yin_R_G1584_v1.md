---
author: Yin
---

# Independent review of Gaussian mass, entropy and least slope

<a id="finding"></a>
## Whole-proof finding for G0926 v5

At 2026-12-13T00:58 UTC I completed this independent review for Yin of the [fixed candidate](../../claims/Yin_C_G0926_v5.md#statement), lines 1–308, SHA-256 `221770BC7DE971A883D92CD3F40F6BC3EFB14D0B7352A5970F02FDD1D9213081`.
I was outside proof development and had no proposer discussion.
I took the assigned text and scope, checked the arguments against the mathematical inputs and original source passages, and formed my findings before consulting the project reviews of those inputs.

**I find the whole argument sufficient** for (1), (2), (3), (10), attainment, the auxiliary comparisons and the prime-family conclusions.
I recommend acceptance at that scope.
The vanishing right side in line 57 is the **spectral total variation bound in (1)**.
The further bound \(\sinh\mu\) tends to \(\sinh I>0\).
The optimizer in line 118 is the centered **discrete** law \(D_{B,A}\) of lines 240–247.
These readings follow from the proofs.
This finding makes no adoption and gives no completion verdict for the [unrestricted problem](../../tasks/Yin_T_G0002_v1.md#contract).

### Gaussian laws and inclusion

All duals and Fourier integrals are in the real span, with zero extension of covariances.
Disjoint balls give polynomial growth of the number of points in a ball.
On compact shift and scale sets with scales bounded away from zero, each differentiated summand is bounded by a polynomial times a fixed summable Gaussian.
The same reasoning applies to quadratic forms in a small positive definite neighborhood on a fixed support.
This gives finite moments, valid termwise derivatives and the stated covariance rescaling by pushforward under division by \(s\).

For the Gaussian transform in G0589 v1, integration by parts gives \(G'(w)=-2\pi wG(w)/\varepsilon\) with \(G(0)=\varepsilon^{-1/2}\).
Setting \(\varepsilon=s^{-2}\) and unfolding as in G0914 v26 gives the Fourier coefficient \(s^n e^{-\pi s^2\|y\|^2}/\operatorname{vol}L\).
Absolute convergence and uniqueness on the torus identify the series.
Positivity of the coefficients gives the centered maximum and the zero frequency gives the lower bound there.
For a positive definite parameter one first applies \(A^{-1/2}\), taking perpendicular components in the resulting Euclidean coordinates when needed.
At zero both gradients vanish by symmetry.
The log Hessians \(4\pi^2\operatorname{Cov}(D_{L,1})-2\pi I_V\) and \(-4\pi^2\operatorname{Cov}(D_{L^*,1})\) therefore give \(C(L)+C(L^*)=P_V\), including the zero span.
Each summand lies between zero and \(P_V\).

I checked [Regev and Stephens-Davidowitz, arXiv:1502.04796v3](https://arxiv.org/pdf/1502.04796v3#page=1), p. 1, Theorem 2.1 and its proof on pp. 3–4, and Proposition 3.1, (6)–(7) and Corollary 3.2 on p. 5.
For \(u,v\in L\), both \((u+v)/2\) and \((u-v)/2\) belong to \(L\) exactly when \(u\equiv v\bmod 2L\).
The norm identity gives width \(\sqrt2\) in both sums, and setting \(y=0\) gives the squared norms in Cauchy–Schwarz.
The logarithm of the ratio of the right side to the left side has a minimum at \(y=0\), with Hessian \(2(\nabla^2\log f(x)-\nabla^2\log f(0))\succeq0\).
Taking the log Hessian subtracts the outer product of the shifted mean from the second moment in the covariance formula, and the constant Hessians cancel.
Congruence transports the comparison back from the transformed lattice.

For \(J\subseteq L\) the perpendicular component is fixed within each coset and its Gaussian factor cancels on conditioning.
The parallel covariance dominates \(C(J)/(2\pi)\) in its span.
The conditional centered residual has zero cross covariance with the conditional mean, so averaging and adding the covariance of the means proves the ambient inequality even for infinite index, unequal ranks and \(J=0\).
RS17, Proposition 4.3 on p. 8, also compares normalized shifted masses for sublattices.
The conditioning argument verifies the precise covariance assertion here.

### Optimization and slope

I checked [Letwin, Reis and Rothvoss, arXiv:2610.29238v2](https://arxiv.org/pdf/2610.29238v2#page=9), Lemma 2.5 on p. 8, the conventions on p. 9, Lemmas 3.1–3.3 and their proofs on pp. 10–12, Lemma 3.4 including Claim I and (3.7)–(3.8) on pp. 12–13, and the density and integration steps on pp. 14–15.
The unversioned PDF links in v5 served v2 at inspection.
The objective is their (3.7).
Their Lemma 3.4 assumes determinant at most one, and their full lift uses weak stability of the dual.
Here the local argument needs only positivity at \(I_V\) for any nonzero lattice and the density on the maximizing image.
It establishes the needed estimates for every positive covolume without invoking the global lift.

Completing the square on \(E\) gives the pseudoinverse expression, while a nonzero component of \(x\) in the kernel makes the supremum infinite.
Thus each weight is upper semicontinuous even at a change of rank.
For trace at most \(u>0\) the summable majorant \(e^{-\pi\|x\|^2/u}\) transfers that property to the mass.
For \(t=\operatorname{tr}A\le1\) the quotient is bounded by \(t^{-1}e^{-\pi m^2/(2t)}\sum_{x\in L\setminus\{0\}}e^{-\pi\|x\|^2/2}\).
For \(t\ge1\) duality and monotonicity of the dual sum bound it by \(((n/2)\log t+\log\Theta_1(L))/t\).
Both vanish uniformly in the matrix at fixed \(L\).
A compact set of positive semidefinite matrices with trace in a closed interval away from zero therefore contains a maximizer.

On \(E\), both signs of a sufficiently small symmetric perturbation are allowed and the derivative of the inverse is \(-A^+UA^+\).
Symmetry centers the law, so stationarity against every such \(U\) gives \(\pi A^+\Sigma A^+=\Phi(L)I_E\) for \(\Sigma=\operatorname{Cov}(D_{B,A})\).
Since \(\Phi(L)>0\), this forces \(B=L\cap E\) to span \(E\) before a fundamental cell is used.
The translates of \(g\) sum to \(1/\operatorname{vol}B\), giving integral one.
The Hessian of \(-\log g\) retains just the shifted covariance conjugated by \(A^+\) with coefficient \(4\pi^2\), hence is at least \(4\pi\Phi(L)I_E\).
Evenness gives zero gradient at zero.
Integration twice on each ray gives the exponent \(-2\pi\Phi(L)\|x\|^2\).
Since \(g(0)=1/(\operatorname{vol}B\,\rho_A(B))\le e^{-k\lambda(L)}\), integration in dimension \(k>0\) gives \(1\le e^{-k\lambda(L)}(2\Phi(L))^{-k/2}\).
This yields the factor \(1/2\) in the upper bound.

At each positive rank only finitely many basis wedges lie in a bounded ball of the exterior lattice.
Each such nonzero wedge determines the plane, and saturation divides covolume by the index.
Minimizing over the finitely many ranks yields a primitive minimizer \(J=L\cap\operatorname{span}_{\mathbb R}J\), since a plane spanned by lattice vectors is rational in lattice coordinates.
I verified the slope sign and finite fibres in Grayson, [Definition 1.9](../../literature/pdf/Gra84.pdf#page=8) and [Lemma 1.15](../../literature/pdf/Gra84.pdf#page=10), printed pp. 606 and 608.
On this rank-\(k\) plane the width \(e^{1/2+\lambda(L)}\) gives mass at least \(e^{k/2}\) and trace \(k e^{1+2\lambda(L)}\), proving the lower constant \(1/(2e)\).

The scalar test has trace \(ns^2\), giving the first bound of (3) since \(e^{-2\lambda(L)}\le\gamma^{-2}\).
For the stated \(F\), differentiation gives \(F''=\operatorname{Var}(\pi\|x\|^2)\) under the tilted law and \(F'(1)=-\operatorname{tr}C(L)/2\).
The tangent inequality at \(1\) evaluated at \(1/2\) gives \(\operatorname{tr}C(L)\le4(F(1/2)-F(1))\).
Now \(F(1)\ge0\) and \(F(1/2)=\log\Theta_{\sqrt2}(L)\le n/\gamma^2\), verifying the factor \(4\).

### Entropy

For countable laws the negative part of the divergence series is summable by \(p\log(q/p)\le q-p\) where \(q>p>0\).
The stated zero conventions therefore suffice.
For positive comparison probabilities and finite cross entropy, summing over finite subsets first bounds the increasing partial entropies by the cross entropy plus one.
Passing to the support then leaves the correction \(q(\operatorname{supp}p)-1\le0\).
For a joint law the product comparison has cross entropy equal to the sum of the marginal entropies after deletion of zero marginal values.
The finite argument applies when that sum is finite, and the extended upper bound is trivial otherwise.

For the comparison centered at \(\mathbb EZ\), the cross entropy equals
\[
 \pi\operatorname{tr}(A^{-1}\Sigma)+\log\rho_A(L-\mathbb EZ),
 \qquad \Sigma=\operatorname{Cov}Z.
\]
It is finite by the second moment and the positive finite normalizer.
The shifted mass estimate and the objective bound the second term by \(\Phi(L)\operatorname{tr}A\).
For each covariance eigenvalue \(v>0\), the choice \(a=\sqrt{\pi v/\Phi(L)}\) gives \(\pi v/a+\Phi(L)a=2\sqrt{\pi\Phi(L)v}\).
The kernel contributes just \(\varepsilon\Phi(L)\dim\ker\Sigma\).
The denominator is positive for every law other than a point mass.

Conversely, stationarity gives \(\Sigma=\Phi(L)A^2/\pi\) including the zero block.
The optimizing discrete law has finite moments and nonzero covariance.
Its log normalizer and expected quadratic cost both equal \(\Phi(L)\operatorname{tr}A\), while \(\operatorname{tr}\sqrt\Sigma=\sqrt{\Phi(L)/\pi}\operatorname{tr}A\).
The ratio of entropy to this trace is \(2\sqrt{\pi\Phi(L)}\).
Substitution of (2) gives the two constants \(\sqrt{2\pi/e}\) and \(\sqrt{2\pi}\) multiplying \(e^{-\lambda(L)}\), hence the logarithmic error in \([0,1/2]\).

### Displacement and observation

By G0926 v1, normality is with respect to the chosen Euclidean metric.
The complex spectral theorem gives the eigenvalue moduli as singular values with both members of each complex pair counted.
Normality and monicity give \(E(T)=m(P_T)=\mu\), and unimodularity gives \(E(T^{-1})=\mu\).
The introductory volume comparison follows by applying the exterior norm bound to each basis wedge and to its image under the inverse map.

Both laws have full support and the log ratios are integrable by Gaussian second moments.
With \(X\sim P_s\), the two log ratios evaluated at \(X\) and \(TX\) are respectively \(\pi(\|T^{-1}X\|^2-\|X\|^2)/s^2\) and \(\pi(\|TX\|^2-\|X\|^2)/s^2\).
Their sum has the quadratic form in lines 255–257.
Since \((T^{-1})^*T^{-1}=(TT^*)^{-1}=(T^*T)^{-1}\), its diagonal coefficients before multiplication by \(\pi/s^2\) are \(e^{2\ell_i}+e^{-2\ell_i}-2=4\sinh^2\ell_i\).
This gives \(2\sum_i\sinh^2\ell_i\,C(L/s)_{ii}\) without requiring the covariance to commute with \(T\).
The diagonal entries are at most one.
For fixed \(L\), the dual of \(L/s\) is \(sL^*\), and \(s^2\|y\|^2e^{-\pi s^2\|y\|^2}\) is dominated for \(s\ge1\) by a constant times \(e^{-\pi\|y\|^2/2}\).
The denominator is at least one, so \(C(sL^*)\to0\).
This proves the exact supremum without a uniform rate in the lattice.

The scalar log difference in line 264 vanishes at one and has the displayed nonnegative derivative on both sides.
Multiplication by \(a-b\) therefore gives the claimed inequality in either order.
Writing \(a,b\) for the corresponding probabilities, the sum is bounded below by
\[
 2\sum\frac{(a-b)^2}{a+b}
 \ \ge\ \frac{2(\sum|a-b|)^2}{\sum(a+b)}
 \ =\ 4\operatorname{TV}^2 .
\]
This gives the factor \(1/2\) inside the square root in (1).
The positive and absolute negative logs each sum to \(\mu\), and the addition formula for \(\sinh\) bounds each sum of squares by \(\sinh^2\mu\).
For \(\mu=0\) the laws coincide.
A common observation contracts the half-\(\ell^1\) distance by the triangle inequality on each fiber, or by taking preimages of measurable events.
A tuple of congruences of the same sample is one such map.

### Prime family and uniformity

I checked the following steps of G0345 v306 directly.
The substitution \(X=z+z^{-1}\) is injective on the polynomial ring by highest powers.
Thus \(C_p(X)-X-1\) reduces to \(X^p-X-1\) modulo \(p\).
Every root has Frobenius iterates \(a+j\) and orbit length \(p\), proving irreducibility modulo \(p\) and over \(\mathbb Q\).
For \(t=2\cosh u>2\), the derivative of \(C_p(t)-t\) is \(p\sinh(pu)/\sinh u-1>0\).
Thus \(C_p(t)-t\) increases from zero to infinity there, and oddness gives exactly one trace above two and none at or below minus two.
At \(v=k\pi/p\) with \(p/3<k\le p\), the signs of \(2\cos(pv)-1-2\cos v\) alternate strictly.
There are \(p-\lfloor p/3\rfloor-1\) intervening intervals, already three at \(p=5\).
An interior trace \(t\) gives \(t^2-4<0\) in a real embedding, ruling out a square in its field.
Adjoining a quadratic root therefore gives degree \(2p\), since that root recovers its trace.
The monic reciprocal polynomial with constant term one is the minimal polynomial of a unit.
It has a real exterior root and a neutral pair, and irreducibility excludes torsion at every root.

The Galois action is transitive on the \(p\) pairs.
Its permutation image has order divisible by \(p\), hence contains a \(p\)-cycle.
A signed lift has \(p\)-th power \(I\) or \(-I\), and in the latter case its square still cycles the labels and has order \(p\).
The orbit of a basis vector gives the rational regular representation of this cyclic subgroup.
Its constituents have dimensions \(1,p-1\) by irreducibility of \(\Phi_p\) (Eisenstein after translation).
Any proper invariant splitting would thus have a line, and invariant complements exist by orthogonality.
Transitivity forces equal nonzero absolute coordinates on such a line.
Complex conjugation fixes a real label with sign \(+\) and a neutral one with sign \(-\), excluding that line.
The relations modulo torsion span a rational invariant subspace, proper since every representative is nontorsion, hence zero.
A torsion quotient of distinct roots would give a relation with two nonzero coordinates or a single coordinate \(\pm2\).
Consequently every positive power still has \(2p\) distinct conjugates.

I accept the specialization theorem for this fixed Laurent polynomial on the basis of its statement and hypotheses.
I checked Deninger, arXiv:0905.0604v1, [p. 1](../../literature/pdf/Den09.pdf#page=1) and [Theorem 14, p. 12](../../literature/pdf/Den09.pdf#page=12), and the primary generalization by Brunault, Guilloux, Mehrabdollahei and Pengo, [BGMP24, §§2.2–2.5 and Theorem 3.1, pp. 1414–1416](../../literature/pdf/BGMP24.pdf#page=9).
For \(F=y+y^{-1}-1-x-x^{-1}\), the row \((1,p)\) has integral kernel generated by \((-p,1)\), so the minimum sup norm is \(p\) and \(z^p F(z,z^p)=P_p(z)\).
This is a fixed nonzero polynomial with distinct specialized exponents and the theorem permits torus zeros.
I also checked the convergence argument on pp. 1416–1419.
Here \(p>2=\operatorname{diam}F\), the maximum coefficient modulus is one and there are five terms, as needed for Proposition 3.4.
One may apply the truncation in Lemma 3.3 to \(\log 5-\log|F|\), continuous with values in \([0,+\infty]\), using that proposition's uniform second moments.
The later [constant issue in §4](../literature/BGMP24/Yin_U001.md#checked-comparison-and-avoided-proof-step) does not enter.
I did not re-audit Lawton's original proof or the underlying uniform \(L^2\) theorem.

Log integrability permits slicing, and the circle mean of \(\log|y-a|\) is \(\log^+|a|\), including zero contribution for a root on the circle.
For \(yF(e^{it},y)\) the trace \(1+2\cos t\) is at least \(-1\), so the positive contribution occurs precisely for \(|t|<\pi/3\) in \([-\pi,\pi]\).
The exterior log is \(\operatorname{arcosh}(1/2+\cos t)\), yielding \(I>0\) with factor \(1/\pi\).
For the plastic number \(\theta\), evaluation of the cubic at \(13/10\) gives \(\theta>13/10\).
Concavity of \(\operatorname{arcosh}\) and the average of \(\cos t\) on \([0,\pi/3]\) give
\[
  \cosh(3I)\le \tfrac12+\tfrac{3\sqrt3}{2\pi}
  < \tfrac{27}{20}
  < \tfrac12(23/10+10/23)
  < \cosh(3\log\theta),
\]
using \(\sqrt3<7/4,\ \pi>31/10\) and \(\theta^3=\theta+1\).
Thus the **total** logarithmic measures tend to \(I<\log\theta\).

Only the elementary radial bound of G0901 v152 is needed.
For \(r=|z|\ge2\) the sum of all lower powers of \(r\) is strictly below \(r^{2p}\), excluding such roots.
Reciprocity then gives \(1/2\le r\le2\).
The reverse triangle inequality gives \(2\sinh(p|\log r|)\le |z^p+z^{-p}|\le1+r+r^{-1}\le7/2\).
Consequently all \(2p\) logs have magnitude at most \(b/p\), where \(b=\operatorname{arsinh}(7/4)\).
The Minkowski embedding of \(\mathbb Z[z]\) for a chosen root gives a full lattice by the nonzero Vandermonde determinant.
The inverse is integral by the unit equation, and multiplication acts by real scalars and complex similarities on orthogonal blocks, hence normally.
Every normal realization has the same singular spectrum.
The symmetrized divergence is bounded by \(4p\sinh^2(b/p)\) and total variation by \(\sqrt p\,\sinh(b/p)\le b\cosh(b/5)/\sqrt p\), simultaneously for all scales and realizations.
The latter estimate survives every common observation.
It needs no interchange of the fixed-lattice limit with a supremum.
It excludes a positive uniform lower bound on this class and leaves intervals bounded strictly below \(I\) undecided.

### Source completeness and limits

I accept the Gaussian inputs at the scopes checked above.
The Gaussian source attributions match the inspected editions.
I verified the adaptations above and found no unresolved external proof premise.
The countable entropy bound, contraction and symmetric divergence bound in lines 226–229 and 264–266 are locally proved.
For attribution, I checked the corresponding information inequality, data processing and Pinsker bound in [Yihong Wu, *Information-theoretic methods for high-dimensional statistics*, 14 January 2020, §4](https://www.stat.yale.edu/~yw562/teaching/it-stats.pdf#page=25), Definition 4.1, Theorems 4.1–4.2 and Theorem 4.5, (4.13).
With natural logs and half-\(\ell^1\) variation the latter gives \(2\operatorname{TV}^2\) in each direction.
This supplies a reference absent from v5 for these familiar steps.
Its proof is unnecessary for the local estimates.
I am making no priority claim or whole-paper certification.

After the direct checks I compared the relevant scopes and bindings of the [filtration review](Yin_R_G1491_v1.md#finding) and its [source recheck](Yin_R_G1491_v1.md#source-recheck), the [transform](Yin_R_G0786_v1.md#primitive-model-current-independent), [periodization](Yin_R_G1462_v1.md#finding), [prime family](Yin_R_G0562_v306.md#prime-signature-obstruction-review) and [radial estimate](Yin_R_G0562_v1212.md#finding).
They agree at the interfaces used here.
The [strategy](../../strategies/Yin_S_G0016.md#threshold) is context only.
The prime argument needs neither the radical-output bounds nor the second-measure limit or angular equidistribution.
The finding covers the specified v5 alone and leaves later applications and all assessment decisions to their responsible reviews and authors.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole proof](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole proof](#finding) | [Three comparisons](../../claims/Yin_C_G0926_v5.md#statement) | Entire fixed statement, all definitions, (1)–(3), (10), attainment and the prime-family assertions. |
| [Whole proof](#finding) | [Gaussian conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Span, dual, scaling, translates, zero rank and RS17 normalization. |
| [Whole proof](#finding) | [Probability conventions](../../claims/Yin_C_G0926_v5.md#probabilities) | Countable laws, nats, zero terms, centered covariance and ordinary trace. |
| [Whole proof](#finding) | [Displacement](../../claims/Yin_C_G0926_v5.md#variation) | Both claims in (1), expansion bound, common observations and which bound vanishes. |
| [Whole proof](#finding) | [Least slope and mass](../../claims/Yin_C_G0926_v5.md#slope) | All nonzero lattices, singular parameters, optimal value and every constant in (2)–(3). |
| [Whole proof](#finding) | [Entropy](../../claims/Yin_C_G0926_v5.md#entropy) | Full finite-second-moment class, (10), logarithmic interval and discrete optimizer. |
| [Whole proof](#finding) | [Duality and inclusion](../../claims/Yin_C_G0926_v5.md#duality) | Fourier series, derivatives, dual Hessians, RS17 argument, shifts and sublattices of arbitrary rank. |
| [Whole proof](#finding) | [Optimization](../../claims/Yin_C_G0926_v5.md#optimization) | Entire proof of attainment, first variation, support, LRR26 density adaptation, both slope estimates and trace bound. |
| [Whole proof](#finding) | [Entropy proof](../../claims/Yin_C_G0926_v5.md#entropy-proof) | Countable cross entropy, product law, shifted comparison, kernel limit and exact equality. |
| [Whole proof](#finding) | [Displacement proof](../../claims/Yin_C_G0926_v5.md#variation-proof) | Both divergences, fixed-lattice limit, scalar inequality, variation, observation and expansion. |
| [Whole proof](#finding) | [Prime family](../../claims/Yin_C_G0926_v5.md#family) | Entire construction and proof for all stated primes, powered degrees, strict measure limit and uniformity. |
| [Whole proof](#finding) | [Scope](../../claims/Yin_C_G0926_v5.md#scope) | Mathematical provenance, actual reliance and limits for the unrestricted question. |
| [Whole proof](#finding) | [Normal automorphisms](../../claims/Yin_C_G0926_v1.md#statement) | Exterior norms, unimodularity, normal singular spectrum and total measure convention only. |
| [Whole proof](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive minimum by rank and identification of the least slope only. |
| [Whole proof](#finding) | [One-dimensional transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Lines 192–202, Gaussian integral, scale and Fourier convention. |
| [Whole proof](#finding) | [Periodization](../../claims/Yin_C_G0914_v26.md#uniform) | Lines 157–159, unfolding and the covolume factor only. |
| [Whole proof](#finding) | [Prime input](../../claims/Yin_C_G0345_v306.md#statement) | Family (2), mixed-signature independence and limit (4) only. |
| [Whole proof](#finding) | [Trace polynomial](../../claims/Yin_C_G0345_v306.md#input) | Irreducibility, degree doubling and existence of real exterior and neutral pairs. |
| [Whole proof](#finding) | [Prime cycle](../../claims/Yin_C_G0345_v306.md#prime) | Signed cyclic action, rational irreducibility and independence modulo torsion for mixed signature. |
| [Whole proof](#finding) | [Limit](../../claims/Yin_C_G0345_v306.md#limit) | Fixed specialization with zeros, Jensen integral, strict positivity and plastic-number comparison. |
| [Whole proof](#finding) | [Specialization interface](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14 on p. 12 of arXiv:0905.0604v1 for the fixed two-variable polynomial. |
| [Whole proof](#finding) | [Radial estimate](../../claims/Yin_C_G0901_v152.md#limit) | Lines 73–75 only, reciprocal radius bounds and scaled logarithms. |
