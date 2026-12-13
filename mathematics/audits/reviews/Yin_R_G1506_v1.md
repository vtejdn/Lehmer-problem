---
author: Yin
---

# Independent review of the zeros of balanced collision polynomials

<a id="finding"></a>
## Whole-proof finding

**The proof supports (1)–(8) and the accompanying conclusions within the ranges below.**
The two-sided estimate following (6) retains the hypothesis \(0<\sigma<1/8\) of that paragraph.
I found no unresolved mathematical premise in this reading.
The equivalence leaves the uniform bound open, and the separation for growing \(k\) is conditional on having such small positive measures.
This finding makes no Claim or Task decision.

At 2026-12-12T19:18 UTC, a separate Codex reviewer for Sheng Yin checked [the full candidate](../../claims/Yin_C_G0927_v1.md#statement), working-file SHA-256 `1CCCE3744C2B1461CE66CDC46135FE5B2CD11C0F60093EC7C418802380C9DE9F`.
I had no part in developing the proof and received no proposer discussion or defense.
I checked the statement against the two contracts and worked through all sections and the required mathematical inputs, including the original Gaussian comparison.
I formed my findings before consulting the corresponding source qualifications and prior project reviews.
The earlier findings below serve as comparisons at their fixed scopes.
This is an independent mathematical review of version 1 only.

### Simultaneous equations, measure and counting

Full degree makes each powered list of embeddings complete without repetition, so \(m(P_a)=a\mu\) in nats.
These distinct positive measures exclude a common irreducible factor and also exclude \(X-1\).
Thus \(H_A\) is squarefree with unit constant term and measure \(\sigma\).
Each separate divisibility follows from vanishing at the corresponding point, including balance at one.
Coprimality over \(\mathbb Q\) and monic division give divisibility by the product over \(\mathbb Z\), without any integral Chinese remainder assumption.

After removing zero roots, both endpoint coefficients of a polynomial with \(0<m<\log 2\) have absolute value one, since each is bounded by the multiplicative measure.
Multiplicativity then supplies a positive-measure irreducible unit factor.
At a degree drop to \(L=\mathbb Q(\xi^n)\), all \(e>1\) extensions of each embedding give a common modulus \(r\) for \(\xi\).
The relative norm \(\gamma\) satisfies \(\gamma^n=(\xi^n)^e\), has modulus \(r^e\) there and is a unit since both it and its inverse are integral.
Consequently \(m(\xi)=[L:\mathbb Q(\gamma)]m(\gamma)\), with a strict degree decrease.
This verifies [the existence descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) directly.
If the unrestricted gap fails, descent supplies degree-preserving units of positive measure tending to zero, and (1) forces unbounded limsups for \(A=\{1\}\).
A gap bounds the logarithm on that window, and the boundedness condition holds vacuously if the window contains no eligible units.
Neither direction needs to preserve a specified original orbit.

For \(X_Q\), the two unit endpoints give a continuous group parametrization by the first \(D\) coordinates.
The remainder basis is free over \(\mathbb Z\), and \(X\) is invertible modulo \(Q\).
Thus a nonzero remainder produces a nontrivial character, also for the individual powers \(X^j\).
Haar integration selects precisely the signed words, with phases \(\omega_j^{\epsilon_j}\).
Balance gives evenness, negation gives real coefficients, and constant sequences in \(X_H\) rotate the sum to its positive real direction.
The maximum exists by compactness.

In (3), \(t/(1+2t)\) ranges from zero to \(1/4\).
The digit difference has law \((t,1,t)/(1+2t)\), including both endpoints.
A collision means that two independent words agree on one joint outcome consisting of cardinality and all evaluations, with probability \(Z_{A,N}(t)/(1+2t)^N\).
At radius \(R=N\max(1,|\beta|)^N\), each real component needs at most \(4R+2\le8R\) intervals.
The complex difference within a box has modulus below \(\sqrt2/2\), so a nonzero integral norm is impossible.
Counting complex pairs twice and multiplying the marginal bounds gives \((N+1)(8N)^{d|A|}e^{N\sigma}\) as an upper bound even for dependent evaluations.
The collision probability lies between the reciprocal of this bound and one.
This uses the separation in [the jet count](../../claims/Yin_C_G0345_v560.md#count) with jet order zero and allows every weight.

### Gaussian comparison and dissociation

The contracting roots form a nonempty conjugation-stable list with product of moduli \(e^{-\sigma}\) by the unit norm.
In the real quotient by their polynomial, powers of \(T\) decay exponentially and the leading coefficient of a nonzero representative of degree \(j\) is seen before reduction at step \(s-1-j\).
The quadratic form is positive definite.
Subtracting its shift gives a rank-one defect \(I-B^tB=L^tL\), so the determinant fixes the last singular value at \(e^{-\sigma}\), also when \(s=1\).
In particular \(BB^t\le I\) without normality.

I checked [BV20, arXiv:1510.04043v4](https://arxiv.org/pdf/1510.04043v4#page=8), p. 3, pp. 7–13 including Lemma 9(ii)–(iv) and (2.8)–(2.10), and the proof of Proposition 13 on pp. 14–16.
Multiplying the entropies in bits by \(\log 2\) preserves the inequalities.
The cited [source findings F1–F2](../literature/BV20/Yin_U001.md#bv20-u001-findings) matter because joint norm truncation can destroy independence and the printed smoothing majorant need not hold up to scale one.
I verified the needed inequalities directly at their Gaussian scope.

For independent \(U,W,V\), with \(U\) bounded, \(W\) a bounded vector plus independent nonsingular Gaussian noise, and \(V\) bounded or Gaussian, one has
\[
 h(U+W+V)-h(W+V)\le h(U+W)-h(W).
\]
Indeed the right side is the average over \(u\) of the relative entropy of the density of \(W+u\) against that of \(W+U\).
The left side convolves both densities with the law of \(V\).
For densities \(p,q\), the new likelihood ratio at \(x\) averages \(p(x-v)/q(x-v)\) with weights proportional to \(q(x-v)\,dP_V(v)\).
Convexity of \(a\log a\) and integration give the inequality.
All involved densities have Gaussian tails and finite entropy, even for singular additional noise.
Taking \(W=CG\) and \(V\) a second bounded summand gives subadditivity.
Taking \(V\) to be an independent Gaussian with the incremental covariance gives decrease with noise.
With this increment and \(W=X+CG\) for an independent bounded \(X\), the inequality says the gain from adding \(U\) is at least as large at the finer scale, precisely Lemma 9(iv).
This checks the accepted input without relying on the two problematic approximation steps.

For the digit series, \(J(B^MV',B^M)=J(V,I)\) by change of variables.
Subadditivity for the independent prefix and tail therefore gives \(J(V,B^M)-J(V,I)\le J(V_M,B^M)\).
For a finite mixture, its density dominates each component density times its mass, so the entropy gain is at most the discrete entropy of the mixing variable.
In the \(i\)-th difference the covariance increment is \(B^{i-1}(I-BB^t)(B^{i-1})^t\).
Keeping digit \(i-1\) and applying \(B^{1-i}\) leaves the scales \(B,I\).
Choosing the left singular direction for \(e^{-\sigma}\) cancels the other Gaussian coordinates and leaves noise standard deviations \(e^{-\sigma},1\).
For \(V_M\) built from a single common digit string, this yields
\[
 \log\#\{\text{binary residues mod }F_A\}
 \ \ge\ \mathcal H(V_M)
 \ \ge\ M\big(f(e^\sigma t)-f(t)\big).
\]
The first inequality needs only \(F_A(B)=0\), since a residue determines the vector and different residues may merge.
The second follows by summing the \(M\) lower bounds on the increments.
There is no sum of marginal entropies.

Here \(f(t)-h(G_1)=J(\xi_0,1/t)\) is nondecreasing for \(t>0\) by the noise comparison.
Strict concavity for the two distinct translates gives strict positivity.
The matching Gaussian has variance \(1+t^2/4\), yielding the stated upper bound by nonnegative relative entropy and hence the limit zero for the difference at zero.
If every doubling gain vanished, repeated halving would contradict strict positivity.
Thus one fixed \(t\) gives \(\gamma>0\), enough for all \(\sigma\ge1\) since \(e^\sigma>2\).
No numerical entropy constant or single-orbit conclusion of Proposition 13 is assumed for the product.

A collision on a shattered set contradicts lexicographic minimality by replacing the larger restriction while fixing the complement.
Union and intersection of the last-bit sections contribute disjoint collections of shattered sets and their family sizes sum to the original size, giving the induction even for the empty family.
Each word of weight at most \(\delta M\) has Bernoulli-\(\delta\) probability at least \(\exp(-M h_2(\delta))\), where \(h_2\) is binary entropy in nats.
Choosing \(h_2(\delta)<\gamma\) forces a shattered set larger than \(\delta M\).
Subadditivity by interval restriction gives the density limit and its infimum formula.
For \(0<\sigma<1\), the first dyadic crossing gives \(1\le q\sigma<2\).
A collision on the dilated indices would give a single \(R\) divisible by all the distinct \(P_{qa}\), hence by \(F_{qA}\).
Passing along lengths \(qM\) gives \(D(F_A)\ge\delta/q>\delta\sigma/2\).
Every set dissociated modulo \(F_A\) remains so modulo \(H_A\).
This gives \(c_0=\delta/2\) and covers \(P_b\) by the singleton choice.

### Exponential moments and reciprocal roots

The convex upper factors are positive even for negative \(s\).
Dissociation kills every term involving a nonempty selection of distinct characters with either sign, leaving \((\cosh s)^{|I|}\le e^{s^2|I|/2}\).
For \(K=M+N-1\) translated intersections \(I_a\), each position has exactly \(l\) preimages, so \(\sum_a |I_a|=Nl\).
Translation through negative indices is legitimate by invertibility of \(X\).
Hölder uses parameter \(Ks/l\) on each intersection and divides the sum of log bounds by \(K\), giving \(s^2KN/(2l)\).
Since \(l\ge\eta M\) for each \(M\), the fixed-\(N\) limit gives the bound \(s^2N/(2\eta)\).
Putting \(s=2t\) gives (4) through \(t=1/2\), with the coefficient lower bound reserved for the untwisted polynomial.

For reciprocal roots \(u,-u\), the substitution \(s=1/t\) combines the two logarithms on a symmetric interval.
Translating the first logarithm by \(\operatorname{Re}u\) cancels the two boundary strips to \(O_u(R^{-1})\).
For \(v=|\operatorname{Im}u|>0\), integration by parts leaves \(2v^2\int_0^\infty (s^2+v^2)^{-1}ds=\pi v\), with zero boundary terms.
For \(v=0\) the translated difference vanishes.
Evenness gives \(O(t^2)\) for the log near zero, finite zeros give integrable logarithms and \(\log|Z(t)|=O_Z(1+\log t)\) at infinity.
This verifies the factor \(2/(\pi N)\) on counting both roots and the exchange of axes under \(u\mapsto iu\), including multiplicities and the empty product.
The imaginary-axis majorant gives \(J_N\le2\) since \(\int_0^\infty t^{-2}\log(1+4t^2)\,dt=2\pi\).
The excess of the mean reciprocal modulus over \(I_N\) lies in \([0,J_N]\).

For \(0<\sigma<1/8\), writing \(L_N=\pi I_N(Z_{A,N})/2\), I obtain
\[
 -2\log 2-2-E_N/\sigma
 \le L_N-2\log(1/\sigma)
 \le 2/c_0+2\log 2.
\]
Use (4) below \(\sigma\), integrate \(2t-2t^2-\sigma-E_N\) and \(2t\) against \(dt/t^2\) up to \(1/2\) from \(\sigma\), and bound the last integral between zero and \(4\log 2\).
Thus the absolute coefficient in (1) is \(4/\pi\), with \(E_N/\sigma\to0\) only required at fixed input.

For (5), the circle mean of each linear factor is \(\log^+(2s/|\zeta|)\), also for a boundary zero by [centered Jensen, Hay59, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001), checked on printed pp. 3–4.
Thus \(n(s)\le K_0Ns\) with \(K_0=4/\log 2\).
Since \(2r^2\le r/2\) and \(\sigma+E_N\le r/2\), the lower bound is \(Nr\).
Pairing gives the upper half-sum in the candidate.
For example, take \(\epsilon=2^{-9}\) and \(B=64\).
Inside \(\epsilon r\), shell \(j\) contributes at most \(K_0Nr\epsilon 2^{-j}(j+10+1/2)\log 2\) to the half-sum, totaling at most \(92Nr/512\).
Outside \(Br\), the corresponding bound is \(K_0Nr\,2^{-j}/B\), totaling at most \(2K_0Nr/B\).
Together these are below \(Nr/2\).
Each middle summand is at most \(\tfrac12\log(1+2^{18})\), so \(c=1/512\) works both in the count and in the inner radius.
The radius interval is empty when \(\sigma>1/16\).

### Uniform phase estimates

The upper integral in (6) costs at most \(2/c_0\) below \(\sigma\), \(2c_N\log(1/(2\sigma))\) up to \(1/2\), and \(4\log 2\) thereafter, before multiplication by \(2/\pi\).
This uses nonnegative products on the middle interval and absolute values on the tail.

For squarefree \(Q\), the real companion shift is conjugate to the stated real blocks.
The fixed change of basis costs only a constant in the radii, since block powers through \(N-1\) times the specified scale have norm at most one before the common radius factor.
Taking the initial cube injectively into the torus gives volume at least \(c_Q\epsilon^D e^{-Nm(Q)}\), with both dimensions of every complex block counted and no loss at modulus one.
For \(N<D\) the observation distance is only a pseudometric.
Choosing centers at pairwise distances strictly greater than \(\epsilon\) makes their half-radius balls disjoint, and maximality gives the closed cover even in this case.

The ball of radius \(\sigma\) at a maximizer loses at most \(2\pi\sigma\) in the real average.
Using \(\log(1+x)\ge x-x^2\) for \(|x|\le1/2\), the normalized logarithm on \([\sigma,1/4]\) is bounded below by
\[
 2t(c_N-2\pi\sigma)-4t^2-\sigma-
 O_H\big((1+|\log\sigma|)/N\big).
\]
Below \(\sigma\) the log of the integral is bounded below after normalization by \(-4t^2\) by concavity and the zero means.
For a root of modulus \(u\), the negative tail from \(1/4\) below \(u/2\) costs at most \(2\log(2u)/u\le4/e\) when present.
On \([u/2,2u]\) it costs at most \(3\log 2/u\) by integrating \(-\log|1-x|/x^2\) from \(1/2\) to \(2\), and requires \(u\ge1/8\).
The remaining negative part vanishes.
There are at most \(N\) roots.
After integration the losses are absolute, including \(\sigma\log(1/\sigma)\), apart from \(O_H((1+|\log\sigma|)/(N\sigma))\) independent of the phases.
This permits the displayed supremum before the limsup.
An unrestricted reading of “at each fixed input” after (6) would be false.
For all-one phases \(c_N=1\) and \(I_N\ge0\), so taking \(A=\{a\}\) with \(a\to\infty\) for the cubic unit tested below would force an error at least \((4/\pi)\log(a\mu)\) when \(a\mu>1\).

### Averaging, separation and analytic reweighting

For \(b\notin A\), averaging over one \(y\in X_{P_b}\) retains exactly the words divisible also by \(P_b\), proving (7).
For (8), the cover at \(t/(4\pi)\) loses at most \(t/2\) by the Lipschitz bound for \(e\).
At a fixed center the phases are deterministic and the exponential estimate on \(X_{P_b}\) applies with \(\eta=c_0\min(1,\nu)\).
The exponent per position is \(-st/2+s^2/(2\eta)=-\eta t^2/8\) at \(s=\eta t/2\).
The cover adds \(\sigma\) to this rate.
Since \(\mathbb E c_N\le t+\Pr(c_N\ge t)\), approaching the threshold strictly from above gives \(C=\sqrt{8/c_0}\) in (8), using the trivial bound one when the threshold is at least one.
Neither the centers nor the fixed prefactor need uniformity in the unit.

For \(0<\mu\le1/16\), the dyadic choice gives \(k\ge2\), \(b>k\) and \((2k)^{-4}<\mu\le k^{-4}\).
Hence \(1/(16k)<\nu\le1/k\) and \(\sigma/\nu=(k+1)/(2k^2)\).
For example \(k\ge16\) suffices for \(\sigma+\nu<1/8\).
Thus the extra term in the first limsup is \(O(k^{-1/2}\log k)\) while \(\log(1/(\sigma+\nu))=\log k+O(1)\) for the mean polynomial.
Continuity of \(c_N\) follows from the uniform bound on the change of the sums when phases vary.
The monic reverse \(w^NZ^\omega_{A,N}(1/w)\) has continuous coefficients and bounded roots at fixed \(N\).
Every convergent subsequence of root lists along converging phases has the limiting polynomial's multiset by factorization, giving continuity of the statistic including when the degree drops.
Independent uniform phases instead retain only the zero word in the mean and equal words in the squared modulus, giving \(1\) and \(Z_{A,N}(|z|^2)\).
If a nonzero balanced word had \(l\le k\) terms on each side, the first \(l\) power sums would agree.
The formal log and exponential through degree \(l\) then give equal products, impossible for disjoint supports of distinct nonzero powers.
This is the Newton identity calculation in characteristic zero, consistent with [Mas12, Problem 7(a), p. 2](../literature/Mas12/readme.md#newton-identity-selected-attribution).

As a finite check, take the real root greater than one of \(X^3-X-1\).
The cubic has no rational root and every positive power still has degree three, since a rational unit would be \(\pm1\).
For \(A=\{1\},N=5\), degree and monicity leave only zero and \(\pm(1-X^2-X^3+X^4)\).
Thus \(Z^\omega=1+2\cos(\phi)z^4\) where \(e^{i\phi}=\omega_0\omega_4/(\omega_2\omega_3)\).
At \(\phi=\pi\) the two real and two imaginary roots give \(I_5=J_5=2\cdot 2^{1/4}/5\), while at \(\phi=\pi/2\) the polynomial is constant.
For \(b=2\) the mean polynomial is one by degree.
Coprimality with \(P_2\) makes the phase character nontrivial, hence uniform on the circle under Haar measure on the connected torus.
Thus the mean statistic is positive.
The real root exceeds \(5/4\), so this checks the identities outside the small-measure asymptotic window.

For the obstruction, \(E_N\) must use \(|A|+1\) powers and the radius interval requires \(\tau\le1/16\).
Then \(r=R/(2B)\in[4\tau,1/4]\).
Finiteness of the inverse moment gives \(G_y(z)\ne0\) almost surely for almost every angle.
Cauchy–Schwarz on the product \((G_yZ^\omega)G_y^{-1}\) and (7) bound the product of the two moments below by the squared modulus of the joint polynomial.
Its circle log mean counts at least \(cNR/(2B)\) zeros of modulus at most \(R/2\), each with weight at least \(\log 2\).
Squaring doubles the log, giving exactly \((c\log 2/B)NR\) as the lower bound for the sum.
At \(G=1\) the first log is bounded below by the integrable joint log times two and above by \(2N\log(1+2R)\le4NR\), and the second is zero.
Thus the minimum possible order of the combined cost is \(NR\) throughout the admissible range.
The coefficient \((\log 2)/32768\) follows from the above choices, without claiming optimality.
A first integral of order \(o(NR)\) forces the stated lower cost in the second.
Only the boundary moments enter this comparison.
It needs no independence of the factor, analytic inverse inside the disk or interchange of log and expectation.
It supplies neither an exclusion of reweightings with large reciprocal moments nor a lower count for each twisted polynomial.

### Source scope and prior evidence

[SGG11, pp. 851, 856–857, (1.3) and (3.9)](https://match.pmf.kg.ac.rs/electronic_versions/Match66/n3/match66_849-861.pdf#page=8) identifies real energy with the sum of absolute real parts for a monic polynomial and uses the log of the squared modulus of its reverse at \(-ix\).
For the monic reverse of \(Z\) this gives \(NJ_N\), and using \(Z(iz)\) gives \(NI_N\).
Evenness removes the principal value issue at zero.
[BHLLR25, arXiv:2507.15616v2, §§2.1–2.3, pp. 7–10](https://arxiv.org/pdf/2507.15616v2#page=7) supplies the comparison with Jensen and second moments in Theorem 2.1 and Lemma 2.2.
Its (9) is heuristic motivation for a reweighting.
Neither paper supplies the arithmetic bounds, and no spin glass estimate or complex energy formula enters the proof.

The finite shattering inequality agrees with [van Handel, Probability in High Dimension, December 2016, Theorem 7.19, p. 215](https://web.math.princeton.edu/~rvan/APC550.pdf#page=221), attributed there to Pajor.
The single dissociated set estimate is the exponential step in [Sanders, Applications of Commutative Harmonic Analysis, proof of Theorem 5.13, p. 57, after (5.6)](https://people.maths.ox.ac.uk/~sanders/acha/notes.pdf#page=57), with coefficients \(s\omega_j\).
The finite character expansion works on the present tori by the checked Haar orthogonality.
The translated covering argument for all \(N\) is a separate step.
These are attribution locators for locally proved ingredients.
The candidate points indirectly to the shattering attribution and omits the Rudin and Newton identifications.
The two lecture note references need bibliographic registration outside this review's write scope.
I checked the cited passages for applicability, without auditing the entire publications or investigating priority.

After direct inspection I compared the [norm descent](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) and [single-orbit volume and convexity estimates](Yin_R_G0534_v1.md#current-moment-poisson-finding) at their self-reviewed scopes, and the independent [jet count](Yin_R_G0562_v697.md#finding) and [polynomial-power density proof](Yin_R_G0562_v707.md#finding).
None already certifies the product-of-minima estimates.
The present argument establishes those extensions directly without invoking powered jet splitting, a uniform house bound, a joint independence hypothesis or a computational certificate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0927_v1.md#statement) | All hypotheses, simultaneous words, (1) and (2), reciprocal moduli, order of limits and both directions of the gap equivalence including descent. |
| [Finding](#finding) | [Recurrence tori](../../claims/Yin_C_G0927_v1.md#torus) | Two-sided recurrence, quotient characters, Haar expansion, reality, parity and phase maximization. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0927_v1.md#count) | Joint Bernoulli collision identity and (3), including endpoints, embedding counts and finite error. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0927_v1.md#density) | Entire contracting product construction, Gaussian comparison, entropy gain, residue map, shattering, dyadic dilation and singleton bound. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0927_v1.md#moment) | Arbitrary fixed phases, exact translated multiplicities, Hölder limit and (4) including its twisted upper bound. |
| [Finding](#finding) | [Axis formulas](../../claims/Yin_C_G0927_v1.md#zeros) | Even complex polynomials, convergence, rotation, exact factors and integration proving (1) and (2). |
| [Finding](#finding) | [Annuli](../../claims/Yin_C_G0927_v1.md#annuli) | Jensen with boundary zeros, coefficient bound, both shell sums and simultaneous constants in (5). |
| [Finding](#finding) | [Phase dependence](../../claims/Yin_C_G0927_v1.md#weights) | (6) and its two-sided refinement for the same small-measure window, squarefree observation volumes and covers, uniform lower integral and tail. |
| [Finding](#finding) | [Higher power](../../claims/Yin_C_G0927_v1.md#coherence) | Exact (7), fixed-center concentration, covering cost and capped threshold in (8) for every additional positive exponent. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0927_v1.md#separation) | Dyadic schedule, both limsups, measurability, full-torus first and second moments and support bound. |
| [Finding](#finding) | [Reweighting](../../claims/Yin_C_G0927_v1.md#reweighting) | Joint error, radius range, moment hypotheses, pointwise comparison, coefficient, unweighted case and reciprocal cost implication. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Definition with leading coefficient and multiplicities only. |
| [Finding](#finding) | [Unrestricted gap](../../tasks/Yin_T_G0001_v1.md#contract) | Exact polynomial domain and gap quantifier for the equivalence only. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit preservation, embedding multiplicities and termination for existence only. |
| [Finding](#finding) | [Integral jets](../../claims/Yin_C_G0345_v560.md#count) | Zeroth-coordinate box count used separately at each power. |
| [Finding](#finding) | [Contracting metric](../../claims/Yin_C_G0345_v570.md#matrix) | Cyclic form, rank-one defect and finite Gaussian telescoping method as adapted to distinct minima. |
| [Finding](#finding) | [Shattering](../../claims/Yin_C_G0345_v570.md#shattering) | Minimal representatives, shattered sets and entropy threshold with logarithm conversion. |
| [Finding](#finding) | [Orbit body](../../claims/Yin_C_G0277_v1.md#argument) | Real block volume in (3) and its use as a model for the squarefree recurrence. |
| [Finding](#finding) | [Convex products](../../claims/Yin_C_G0277_v1.md#elementary-house-moment-bound) | Comparison with (11)–(12) only, separating the new translated cover. |
| [Finding](#finding) | [BV20 source](../literature/BV20/Yin_U001.md#bv20-u001) | ArXiv v4, Lemma 9(ii)–(iv), finite entropy bounds, Proposition 13 method and the F1–F2 qualifications at the used scope. |
| [Finding](#finding) | [Gaussian scales](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Bounded independent vectors, invertible scales, covariance ordering with semidefinite increments and all three comparison directions. |
| [Finding](#finding) | [Analytic qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings) | F1 and F2 checked against the approximation steps on pp. 12–13, with independent verification of the Gaussian case. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula for polynomials nonzero at zero, including boundary zeros. |
