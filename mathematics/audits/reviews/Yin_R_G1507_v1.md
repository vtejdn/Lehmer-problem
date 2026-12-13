---
author: Yin
---

# Independent review of rounded recurrence orbits and phase correction

<a id="finding"></a>
## Whole-proof finding for G0927 v2

**The fixed proof supports (9), (10), (11), the controls, the exact minimization, the conditional gap test and the affine exclusion at the scopes below.**
I found no blocking mathematical defect.
The hyperplanes in the spanning proof are linear, and the affine families are prescribed before observing the point.
The result gives neither a construction with the required saving nor a decision of the unrestricted gap.

At 2026-12-12T19:25 UTC I reviewed the [candidate](../../claims/Yin_C_G0927_v2.md#statement) for Sheng Yin as a separate Codex agent with no role in proof development and no proposer discussion or defense.
The working-file SHA-256 was `F7BEB7F3889DEF5E33E7B5DF384FAF470B27CDF5D0555C3D0A3C18AC5145783D`.
I checked the full statement and argument against the contracts and first worked through the required premises, including the derivation of (8) in [version 1](../../claims/Yin_C_G0927_v1.md#coherence), SHA-256 `1CCCE3744C2B1461CE66CDC46135FE5B2CD11C0F60093EC7C418802380C9DE9F`.
I compared prior project findings only after forming my own conclusions.
The [independent v1 review](Yin_R_G1506_v1.md#finding) binds those initial v1 bytes and agrees on the interfaces below.
I also checked the [subsequent v1 selection](../../claims/Yin_C_G0927_v1.md#decision-simultaneous-collision-zeros), file SHA-256 `775DFD7822D14181F17B138C385AC29C16A77982DB96ABE153063E579943F482`.
Omitting the appended assessment, three attribution lines and the explicit repetition of \(0<\sigma<1/8\) after (6) in an in-memory comparison recovers the first digest.
The v1 premises used here are unchanged.
My scope for v1 is confined to what v2 uses.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

**Separate record issue.**
In the v1 file with digest `775DFD78…`, the decision has four `statement` rows for the main statement, annuli, weights and reweighting.
The [decision format](../../../framework/material-format.md#claim-and-task-decisions) requires one per Claim decision.
Consolidate the statement relation and preserve the scope of all four conclusions, with separate argument locators including the observation cover in `#weights`.
The mathematical finding here rests on the inspected proofs themselves.

### Powers, congruences and the minimum

Every embedding of the original field contributes once to each powered minimum by degree preservation.
Thus \(m(P_a)=a\mu\) with the total logarithmic normalization, including multiplicity before the distinctness check.
Separability and the different measures give pairwise disjoint simple factors, including \(X-1\) of measure zero.
All end coefficients are units, \(D=1+kd\), \(b>k\), and the dyadic choice gives
\[
 (2k)^{-4}<\mu\le k^{-4},\qquad
 \frac1{16k}<\nu\le\frac1k,\qquad
 \frac{\sigma}{\nu}=\frac{k+1}{2k^2}.
\]
This covers \(k=2\), including \(\mu=1/16\), and gives the two asserted orders.

In \((-1)^d P(X)P(-X)\) the off-diagonal contributions to even degrees come in pairs.
The diagonal terms reduce to the corresponding squares modulo two.
For coefficient vectors equal modulo \(2^l\), \(l\ge1\), the difference of two corresponding squares has the extra factor two from the sum, and the paired terms also gain that factor.
Starting modulo two and iterating proves the [dyadic specialization](../../claims/Yin_C_G0911_v1.md#digits).
The steps from \(k\) to \(k^3\) all have modulus divisible by \(2k\), and the next step has modulus \(2b\).

For (10) the polynomial of \(T^tv\) is \(R=P_b F\) with \(0\ne F\in\mathbb Z[X]\) of degree \(<h\).
Even at \(h=d\), \(P_{2b}\) cannot divide \(F\) or \(P_b\).
Consequently \(R(\alpha^{2b})\) is nonzero and divisible by \(2b\) in the order of the powered unit.
The norm in the degree-\(d\) field has modulus at least \((2b)^d\), while its upper bound is
\(\ell(R)^d\exp(2\nu\deg R)\le\ell(R)^d e^{4d\nu}\).
Thus \(\|T^tv\|_2^2\ge\ell(R)\ge 2b e^{-4\nu}\) by integrality of all coefficients.
At \(h=d+1\) one could take \(F=P_{2b}\), so this argument respects the length cutoff.

### Haar probability, rounding and sections

For a degree-\(d\) recurrence with the stated end coefficients, any \(d\) consecutive coordinates parametrize the bilateral solutions continuously and bijectively over the circle.
The shift is a group automorphism, and Haar probability becomes product uniform measure on each such block.
Over \(\mathbb Z/q\mathbb Z\) the same two recursions give unique extensions, even for composite \(q\).
Dividing these sequences by \(q\) identifies the full \(q\)-torsion.
In particular the two congruent minima have exactly the same torsion at this modulus.

The \(q\) half-open rounding cells at each free coordinate give a uniform digit independent of a uniform centered remainder, with the tie assigned to remainder \(-1/2\).
Every initial digit vector has probability \(q^{-d}\).
The point \(qY\) on the torus is Haar by surjectivity on the initial coordinates.
All its centered representatives are functions of the initial remainders alone, hence independent of the initial digits.
On any window the real lift satisfies \(TK+TU\in q\mathbb Z^h\).
Thus \(TK=w\bmod q\) requires \(TU\equiv-w\bmod q\).

For \(T=[C\ B]\), column \(d+i\) has entry zero in row \(j<i\) and one in row \(i\), with indices starting at zero.
Thus \(B\) is unimodular for every \(h\), including \(h>d\).
For fixed initial remainders \(v\), \(B^{-1}s\) runs through the entire integer lattice exactly once.
There is exactly one \(s\) for which \(B^{-1}(s-Cv)\) is in the half-open cube, and it gives the actual centered continuation.
Integration over \(v\) gives the point masses \(g(s)\) even conditionally on the initial digits.
For independent cube variables the substitution in the last coordinates has determinant one, giving the same function as a density.

The graph parametrization of the fiber has volume factor
\[
 \sqrt{\det(I+C^tB^{-t}B^{-1}C)}
   =\sqrt{\det(BB^t+CC^t)}=\sqrt{\det G},
\]
using \(|\det B|=1\).
Thus the chosen \(f\) equals the actual orthogonal section volume pointwise, which matters at lattice points.
Every coordinate can vary along the kernel since it belongs to a free consecutive block.
Each face cuts a null subset of the fiber, so closing the cube preserves every value.
The central section has positive volume and symmetry gives evenness.
Weighted inclusion of the translated sections gives log-concavity by [Klartag, Lecture 2, p. 1, inequality preceding Corollary 1](https://www.weizmann.ac.il/math/klartag/sites/math.klartag/files/uploads/minerva_lecture2.pdf#page=1).
I checked the arbitrary-subspace statement and applied the inequality in the common \(d\)-dimensional kernel for all weights.
The [existing note](../literature/Kla22/readme.md#edition) accepts the line case only.
Here the cube has volume one and the argument verifies the higher-dimensional application directly.
I accept the stated Brunn–Minkowski inequality without auditing an original proof.

### Covering constant and the uniform error

For weights \(a_i\) of any unit projection of \(W\), \(\sum a_i^2=1\) and
\[
 \mathbb E Z^4=\frac3{144}+
   \left(\frac1{80}-\frac3{144}\right)\sum_i a_i^4\le\frac1{48}.
\]
The event \(Z^2\ge1/24\) carries at least \(1/12-1/24\) of the second moment, giving probability at least \((1/24)^2/(1/48)=1/12\).
Off \(\mathcal K\), \(f(x/2)\ge\sqrt{f(0)f(x)}\) gives the claimed factor \(e^{-6h}\).
The mass bound \((2e^{-6})^h<1/12\) leaves a point of \(\mathcal K\) in the two-sided tail in each direction.
Symmetry gives support at least \(1/\sqrt{24}\) on both sides.
Convexity and the strict slack \(1/6<1/\sqrt{24}\) justify the ball used in the proof.

I checked the [Ban95 specialization](../literature/Ban95/Yin_U001.md#cube-covering) against the [published text, pp. 218–222 and 224–226](https://link.springer.com/content/pdf/10.1007/BF02574039.pdf#page=6).
For the shifted Gaussian sum normalized by the unshifted mass, the coordinate tail in Lemma 2.4 integrates to \(2\int_0^\infty e^{-\pi t^2}\,dt=1\) as an upper bound for the first absolute moment, agreeing with Lemma 2.6 at \(p=1\).
Thus the unshifted tail outside \(4hB_1\) is at most \(1/4\).
The shifted tail outside \(rB_\infty\), \(r=\sqrt{\log(8h)/\pi}\), is at most \(2h e^{-\pi r^2}=1/4\) by the coordinate union bound, as in Corollary 2.5 and Lemma 2.10.
The test in Lemma 1.5 costs at most \(1/4+2/4<1\).
Rescaling the two gauges yields the upper bound \(4hr\) for the product of the cube covering radius and the dual sum-norm minimum, also for \(h=1\).
I accept these source bounds at statement and substitution depth.
I used extracted text, checking the constants through the coordinate estimates where mathematical symbols were poorly extracted, without a visual or complete proof audit of Ban95.

The dual of \(qG^{-1/2}\mathbb Z^h\) uses the integer pairing, so its Euclidean minimum is \(\lambda/q\) because \(v^tGv=\|T^tv\|_2^2\).
The sum norm dominates the Euclidean norm, and conversion of the covering radius costs \(\sqrt h\), giving exactly the displayed \(\rho\).
For \(z\) in a cell at \(t\), the two auxiliary points in the convex combinations have norms at most \((1-\delta)r_0\) and \(r_0\).
For either argument \(u=t\) or \(u=z/(1-\delta)\), the bound \(f(u)^{1-\delta} f(0)^\delta\ge f(u)\) also holds when \(f(u)=0\).
Thus the two log-concavity estimates incur only \(e^{-12h\delta}\) as a lower factor.
Integrating \(f((1-\delta)z)\) and \(f(z/(1-\delta))\) gives \((1-\delta)^{-h}\) and \((1-\delta)^h\), respectively.
Each cell has volume \(q^h/\sqrt{\det G}\), so
\[
 (1-\delta)^h e^{-12h\delta}
 \le \operatorname{vol}(L)\sum_{t\in L-G^{-1/2}w} f(t)
 = q^h \sum_{s\equiv-w\bmod q}g(s)
 \le (1-\delta)^{-h} e^{12h\delta}.
\]
The middle quantity is \(q^h\) times the conditional probability.
The same identity holds for any representative of \(w\) and after averaging over the initial digits.

For \(\delta=6\rho\le1/2\) the absolute log-relative error is at most \(h(12\delta-\log(1-\delta))\le84h\rho\).
By (10),
\[
 h\rho\le 4\sqrt{2/\pi}\, e^{2\nu} h^{5/2}
                 \sqrt{\log(8h)}\,k^{-1/2}.
\]
Here \(2\nu\le1\) and \(5/12-1/2=-1/12\).
The small-radius condition thus holds eventually throughout the stated range, uniformly in \(d,u,w,h\), and exponentiation gives (9).
Given \(u\), the defect vector and the next \(h\) digits determine one another by the triangular block.
The zero vector singles out the common torsion continuation.

As an exact check outside the small-measure window, take the golden ratio, \(k=2,b=8,q=4\) and \(h=1\).
The first two relevant minima are \(P_2=X^2-3X+1\) and \(P_8=X^2-47X+1\), congruent modulo four.
Conditional on any initial digits, \(TU\) is the nearest integer to \(U_0-47U_1\) almost surely.
The density of that difference is \(1/47\) up to absolute value 23 and \((24-|x|)/47\) from 23 to 24.
The masses at integers of absolute value 23 and 24 are respectively \(7/(8\cdot47)\) and \(1/(8\cdot47)\) each.
The resulting defect probabilities in residue order are \((90,95,96,95)/376\).
This tests the exact law and illustrates why congruence alone gives no exact uniformity.

### Entropy and the two arithmetic controls

For squarefree integral monic \(Q\) of positive degree \(d\) with unit constant coefficient, diagonalize the real shift into scalar and rotation-dilation blocks.
Scaling each real interval and complex disk by \(c'_Q\epsilon\max(1,|\beta|)^{-N}\) keeps all observed coordinates within \(\epsilon\) and gives an injective initial box for sufficiently small \(c'_Q\).
Each disk contributes twice the logarithmic expansion of its root to the volume exponent.
The resulting Haar volume is at least \(c_Q\epsilon^d e^{-Nm(Q)}\).
Packing disjoint half-radius neighborhoods at separated centers and taking a maximal set gives the [v1 cover](../../claims/Yin_C_G0927_v1.md#weights), even if the observation distance is only a pseudometric for \(N<d\).
The constants may depend on \(Q\).

The first qualifying center is a measurable finite choice.
A mismatch at coordinate \(j\) requires a phase in one of \(q\) boundary strips of total length \(2q\epsilon<1/2\).
The chain rule bounds the extra entropy by the sum of indicator entropies and \(\log q\) times the expected mismatch count.
Monotonicity of binary entropy on that range gives the claimed cost without independence of mismatches.
Stationary block entropies are subadditive, so division by length gives a limit by splitting into fixed blocks and a bounded remainder.
Taking \(N\to\infty\) before \(\epsilon\downarrow0\) gives the upper rate \(m(Q)\) in nats.
The bijection with initial digits and defects, together with independence, gives the exact difference \(d\log q\) between the two block entropies at lengths \(d+h,h\).
The extra \(d\) positions have vanishing relative length at fixed input.
For \(P_b\) the defect rate is therefore at most \(\nu\).

For the Salem control, any common prime of two orders would divide \(i-j\) but avoid \(h!\), impossible.
For \(h=1\) no pair is needed.
The added roots are simple nontrivial roots of unity in disjoint sets, and none is a root of the Salem minimum.
The product is an integral monic unit polynomial of unchanged positive measure.
If \(F\) vanishes to order \(l<h\) at one, its first nonzero Taylor coefficient there has modulus at least one.
Multiplication by \(Q\) multiplies that coefficient by \(P_0(1)\prod n_i\ne0\).
On the other side the Taylor coefficient of \(R\) is bounded by \(\ell(R)\binom{\deg Q+h}{l}\).
The numerator grows as \(M^h\), the binomial is \(O_{P_0,h}(M^l)\), and integrality gives \(\lambda^2\gg_{P_0,h}M\) uniformly over \(F\).
The section bound thus applies for fixed \(h,q\) as \(M\) increases.
The starting position may shift by stationarity, with conditioning on the corresponding initial block.
Each desired length and accuracy may require a new product.
Even omitting \(P_0\) in this check leaves the derivative estimate valid and gives rate zero by the entropy bound.
Thus the finite-window estimate alone cannot force positive entropy rate.
The positive-measure control in the candidate retains \(P_0\) and does not provide irreducible powered minima.

For [G0910 v6](../../claims/Yin_C_G0910_v6.md#range) write \(p\) for the denominator prime, distinct in notation from the grid size.
A monic rational minimum with a genuine denominator excludes integrality.
The same is true of every power by substitution into a monic integer equation.
A nonzero signed word would give such an equation with unit constant after removing its initial power of \(X\) and adjusting the leading sign.
The companion in the power basis has a nonintegral column, and primitive clearing of a reciprocal minimum multiplies both end coefficients by the denominator.
Modular continuation at a coprime modulus can still hold.

One can test the norm issue directly on the [trace perturbation](../../claims/Yin_C_G0910_v5.md#arithmetic) used in [the amplification](../../claims/Yin_C_G0910_v6.md#amplification).
For trace degree \(g\) and constant valuation \(-J\), the strict inequalities on the intervening coefficients force every trace root to have valuation \(-J/g\) by dominance of one endpoint otherwise.
The coprimality of \(J,g\) forces any monic rational factor to have degree divisible by \(g\), and a trace embedding in \((-2,2)\) excludes a square discriminant for the quadratic lift.
The lifted conjugates have valuations \(J/g,-J/g\) in pairs.
The unique largest archimedean root ensures degree preservation by transporting any collision to that root.
In the monic powered minimum \(P_b\) the middle coefficient has valuation \(-bJ\) from the unique product of all \(g\) negative-valuation roots, and no coefficient has smaller valuation.
Thus \(R=p^{bJ}P_b\) is primitive integral.
At a \(2b\)-th powered conjugate of negative valuation the product formula for \(R\) gives valuation \(bJ-4bJ=-3bJ\), and at one of positive valuation it gives \(bJ\).
The norm has valuation \(-2gbJ\).
This illustrates the failure of the integral norm step even after clearing, while the leading coefficient itself costs \(bJ\log p\) in total logarithmic measure.
No large-resultant estimate from that construction enters (9)–(11).

### Independent check of the coherence bound in v1

The needed case of [v1 density](../../claims/Yin_C_G0927_v1.md#density) is the singleton \(P_b\) and its further powers.
For a powered minimum of measure \(\tau>0\), the contracting roots have modulus product \(e^{-\tau}\) by the unit norm.
There is at least one such root.
In their real quotient the coefficient functional \(L\) detects every nonzero representative of degree \(j\) after shifting it to top degree.
The convergent sum of squares in v1 therefore defines an inner product.
In orthonormal coordinates \(I-B^tB=L^tL\) has rank one, so the exceptional singular value is \(e^{-\tau}\) by the determinant.
The stable invertible matrix gives bounded digit series at each fixed input.

I checked [BV20, arXiv:1510.04043v4](https://arxiv.org/pdf/1510.04043v4#page=8), p. 3 and pp. 7–16, for the log base, Lemma 9(ii)–(iv), the mixture bound and the method of Proposition 13.
Multiplication by \(\log 2\) converts bits to nats.
All noise scales used are invertible, though a covariance increment may be singular.
The [source qualifications F1 and F2](../literature/BV20/Yin_U001.md#bv20-u001-findings) concern independence under joint truncation and the range of a Gaussian majorant.
For the present applications the needed comparison also follows directly.
For independent \(A,W,Z\) with \(A\) bounded, \(W\) a bounded signal smoothed by independent nonsingular Gaussian noise and \(Z\) bounded or Gaussian,
\[
 h(W+A+Z)-h(W+Z)\le h(W+A)-h(W).
\]
The right side averages the relative entropy of the density of \(W+a\) against that of \(W+A\) over \(a\).
Convolving both densities by the law of \(Z\) averages their ratio with conditional weights proportional to the translated denominator density.
Convexity of \(u\log u\) and integration give the inequality, with finite entropies by Gaussian tails and bounded densities.
Using pure noise for \(W\) gives convolution subadditivity for bounded \(Z\) and decrease with scale for incremental Gaussian \(Z\).
Including the other independent signal in \(W\) gives increase of the scale difference under convolution.
This checks the required inequalities without the questionable truncation or a numerical constant.

In the notation of v1, the independent tail \(B^M V'\) at scale \(B^M\) has information \(J(V,I)\) by the invertible change of variables.
Subadditivity leaves at most \(J(V_M,B^M)\le\mathcal H(V_M)\) for the telescoped gain, since each component density times its mass is bounded by the mixture density.
In increment \(i\) the covariance difference is \(B^{i-1}(I-BB^t)(B^{i-1})^t\succeq0\).
Keeping digit \(i-1\) and applying \(B^{1-i}\) leaves the one-digit scales \(B,I\).
In the exceptional left singular direction the gain is \(f(e^\tau t)-f(t)\) with the one-dimensional entropy function of v1.
This function is nondecreasing by noise comparison.
Its excess over Gaussian noise entropy is strictly positive for \(t>0\) by strict concavity and at most \(\tfrac12\log(1+t^2/4)\) by comparison with the matching Gaussian.
Repeated halving therefore gives a fixed positive doubling gain \(\gamma\) at some \(t\).
For \(\tau\ge1\) each increment is at least \(\gamma\).
The powered minimum annihilates \(B\), so a single binary residue determines \(V_M\), giving at least \(e^{\gamma M}\) distinct sums.

For any finite list, a shattered set of the lexicographically first binary representatives must be dissociated.
Replacing a larger colliding pattern by a smaller one would preserve its sum and all outside coordinates.
The union and intersection of the last-bit sections supply disjoint groups of shattered sets without and with that index, proving the cardinality bound by induction.
The binomial estimate follows by giving each set of size at most \(\delta M\) Bernoulli-\(\delta\) mass at least \(e^{-M\mathcal H_2(\delta)}\), for \(0<\delta<1/2\).
Thus \(\mathcal H_2(\delta)<\gamma\) gives density at least \(\delta\) at measure at least one.
For \(\nu<1\) choose a dyadic \(a\) with \(1\le a\nu<2\).
Dilation by \(a\) transfers a dissociated set for \(P_{ab}\) to one for \(P_b\), since a relation after dilation evaluates at \(\alpha^{ab}\).
Restriction to adjacent intervals is subadditive for the maximum size by invertibility of the shift.
Taking the limit along lengths \(aM\) gives \(D(P_b)\ge\eta=c_0\min(1,\nu)\), with \(c_0=\delta/2\) absolute.

On a dissociated set of characters the real exponential is bounded factorwise by the chord \(\cosh s+u\sinh s\) for \(-1\le u\le1\).
Haar orthogonality kills all nonconstant products, giving log moment at most \(s^2/2\) per character for either sign of \(s\) and arbitrary fixed phases.
The \(K=M+N-1\) translated intersections in [v1](../../claims/Yin_C_G0927_v1.md#moment) cover each position exactly \(l\ge\eta M\) times, counting even the shifts from negative indices.
Hölder at parameter \(Ks/l\) gives \(s^2 NK/(2l)\) for the log moment, hence \(s^2N/(2\eta)\) as \(M\to\infty\) at fixed \(N\).

The constant sequences in \(X_H\) allow the maximum modulus to be taken as a maximum real part.
A cover at \(t/(4\pi)\) loses at most \(t/2\) by the Lipschitz bound for \(e\).
At \(s=\eta t/2\) the preceding estimate and a union bound give exponent \(N(\sigma-\eta t^2/8)\) up to a fixed prefactor.
Using \(0\le c_N\le1\) and approaching the threshold from above gives
\[
 \limsup_N\mathbb E c_N\le\min(1,\sqrt{8\sigma/\eta}).
\]
Equation (8) thus needs no restriction \(\sigma<1/8\), which could fail when \(k=2\).
The small-measure estimates for reciprocal zeros play no role.

### Distortion, exact integer lattice and the conditional test

The observed correction set is compact and the cost is jointly continuous, so the minimum exists and depends continuously on the observation.
Separate minimization on adjacent intervals and stationarity give superadditivity of \(N\Delta_N\).
For \(N=an+r\), \(N\Delta_N\ge an\Delta_n\) by nonnegativity, giving \(\Delta=\sup_n\Delta_n\).
The zero correction gives the upper bound \(1/12\) by uniformity of each coordinate.

The mean of \(t^2\) on the centered unit interval is \(1/12\), and two integrations by parts give cosine coefficients \((-1)^l/(\pi^2l^2)\).
The series converges absolutely and uniformly.
The continuous difference has vanishing Fourier coefficients and hence zero convolution with every Fejér kernel.
These kernels have mass one and supremum at most \(1/(n\sin^2(\pi a))\) outside distance \(0<a<1/2\) of zero by the finite geometric sum.
Uniform continuity proves equality everywhere, including at the endpoints.
For each observation, the average cost of every correction is bounded below by the constant term minus the sum of the absolute coefficients times \(c_N(e(lY))\), since \(lx\in X_H\).
This holds before minimizing, with no simultaneous optimizer hypothesis.
Each \(lY\) is Haar on the same recurrence torus.
The absolute values of the nonconstant cosine coefficients sum to \(1/6\) by evaluation at \(1/2\).
Consequently
\[
 0\le \frac1{12}-\Delta
 \le \frac16\min\left(1,\sqrt{\frac{8}{c_0}\frac{k+1}{2k^2}}\right),
\]
since \(\nu\le1/2\).
This gives (11) with an absolute constant after the fixed-input limit.

For \(r=N-D>0\), set \(T=T_H\), \(G_H=TT^t\).
The last \(r\) columns have determinant one, so \(T\mathbb Z^N=\mathbb Z^r\) and \(G_H\) is positive definite.
The conditions \(T(z-y)\in\mathbb Z^r\) are necessary and sufficient for the difference modulo one to extend to \(X_H\), using both end coefficients.
For right side \(u=Ty+n\), the solution \(T^tG_H^{-1}u\) is orthogonal to \(\ker T\) and has squared norm \(u^tG_H^{-1}u\).
Integer coordinate shifts preserve feasibility as \(n\) varies, so minimizing the real norm also minimizes the circle cost.
The answer is \(N^{-1}\operatorname{dist}(G_H^{-1/2}Ty,G_H^{-1/2}\mathbb Z^r)^2\), independent of the representatives.
The lattice is discrete, giving attainment, and for \(N\le D\) the free initial block cancels the observation.

For \(y=v/a\) with \(v\) integral and \(a>0\) an integer this becomes
\[
 \frac{\min_{n\in\mathbb Z^r}
   (Tv+an)^t\operatorname{adj}(G_H)(Tv+an)}
      {Na^2\det G_H}.
\]
Unimodularity of the last block does not remove the Gram denominator.
For example with the unit recurrence \(X-1\), \(N=2\), \(y=(0,1/a)\), \(a\ge2\), the value is \(1/(4a^2)\) by the midpoint correction, also at the tie \(a=2\).
For the rounded observation one must keep \(T(K+U)/q\) modulo one.
Discarding \(U\) changes the target in general.

On the dual order the endomorphism is multiplication by \(H(\alpha^b)\ne0\) since \(P_b\) is coprime to \(H\).
Its matrix has nonzero determinant and gives a surjective torus map by real inversion, even though it kills all \(q\)-torsion by the congruence with \(P_k\mid H\).
Thus the target is Haar on the projected recurrence, with independent uniform coordinates for \(r\le d\) and a deterministic continuation for \(r>d\).

If the full gap fails, take polynomials with positive logarithmic measures tending to zero, restrict to \(m<\log 2\) and remove zero roots.
Both remaining endpoint coefficients have modulus one since each is bounded by the multiplicative measure.
Multiplicativity supplies an irreducible unit factor of no larger positive measure.
For a degree drop at \(n\), each embedding of \(L=\mathbb Q(\xi^n)\) has \(e=[\mathbb Q(\xi):L]\) extensions with common modulus \(r\) on \(\xi\).
The relative norm \(\gamma\) is a unit with modulus \(r^e\) there, so \(m(\xi)=[L:\mathbb Q(\gamma)]m(\gamma)\).
Iteration strictly lowers degree and preserves positivity.
This checks the [existence reduction](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) for arbitrary shrinking families.
The reduced sequence has \(k\to\infty\), while (11) keeps \(\sqrt{k}(1/12-\Delta)\) bounded.
Divergence along a subsequence of every such family would contradict that bound.
A fixed positive saving would do this.
Vanishing cost on the first \(D\) positions says nothing about the limit at that input.
The sufficient construction remains hypothetical.

### Affine maps and the uniformity of the exclusion

For \(Q=HP_b\) of degree \(m\), every positive power still separates all its roots.
Within a factor this follows from degree preservation and across factors from distinct powered measures, including zero for the root one.
The companion \(C\) is invertible modulo three, so a period \(r\) exists without any simplicity assumption on its reduction.
Evaluation at all the roots takes the columns of the matrix defining \(s_a\) to a Vandermonde matrix on their \(r\)-th powers multiplied by nonzero row factors.
Thus every \(s_a\) is finite.

The \(i\)-th summand of the interpolation has coefficients of valuation at least \(i-\sum_{j\ge1}\lfloor i/3^j\rfloor\ge i/2\).
This permits collecting coefficients on the closed disk and gives the degree-\(l\) bound \(l/2\).
At a nonnegative integer \(n\) the binomial sum terminates and the interpolated scalar equals \(wC^a(C^r)^n v_0=wv_{a+rn}\).
If the first \(m\) sampled values were all divisible by \(3^{s_a+1}\), multiplication by the adjugate would make the primitive row divisible by three.
Hence some coefficient has valuation at most \(s_a\), placing the last maximum at index at most \(2s_a\).
At a root \(u\) the displayed quotient coefficients tend to zero and recover the series on multiplication by \(x-u\), including the constant term by the root identity.
If the last maximum occurs at \(j>0\), its term dominates the tail in quotient coefficient \(j-1\), and all subsequent coefficients are strictly smaller.
At \(j=0\) the constant dominates everywhere.
This proves the claimed bound on distinct zeros, uniformly in the normal row.

The phrase “any rational hyperplane” in v2 line 341 has the linear meaning used in [G0924](../../claims/Yin_C_G0924_v1.md#congruences).
An affine interpretation would be false because evaluation at one takes every column to one.
Only a homogeneous annihilator is required when the columns fail to span.
Summing the zero counts gives \(K_Q=\sum_{a<r}2s_a\), exactly sufficient for that conclusion.
I checked the attribution in [PS91, pp. 215–218](https://doi.org/10.1017/S0004972700029646).
Theorem 1 applies to the nonzero recurrence with nontorsion root ratios and fixed splitting field.
After division by a maximal coefficient the series meets [Lemma 1](../literature/PS91/Yin_U001.md#ps91-u001).
The matrix argument proves the needed count locally without importing the large-prime assumptions of the source's later construction.

Continuous characters on the initial torus are integral rows by local lifting on each coordinate and periodicity.
The free power basis identifies these rows with \(\mathbb Z[\beta]\), \(\beta=\alpha^b\).
For any continuous homomorphism to \(X_H\), composing the coordinate projections gives characters \(g_j\) with \(H(S)g=0\) in this additive group.
No commutation with the shift is required.
The residual characters have frequencies \(w_j=\beta^j+g_j\), with translations contributing fixed phases.

For \(|J|\ge\epsilon N\), the discarded remainder and sparse blocks cost at most \(M+K_Q N/M\le\epsilon N/2\) for \(N\ge4M/\epsilon\) and the specified \(M\).
Pigeonholing first by pattern and then by starting residue gives
\[
 l\ge\frac{\epsilon N}{2M\,2^M s}
\]
starts with identical dense offsets \(I\) and separation at least \(s\), the positive integer chosen so that \(|\iota(\beta)|^s\ge2\).
Spanning over \(\mathbb Q\) suffices because clearing denominators gives \(R\equiv tH\bmod Q\) with integral \(t\ne0\).
Monic division gives an integral quotient, so \(R(S)g=0\) and \(R(\beta)=tH(\beta)\ne0\).
The resulting sums of frequencies are \(R(\beta)\beta^j\).
There is an exterior embedding since \(\nu>0\).
Even at a modulus ratio of exactly two the finite sum of smaller moduli is strictly below the largest one.
Thus the \(2^l\) binary sums of these combinations are distinct.

Each subset of starts gives one sum in \(\Sigma_J\) per offset before scalar multiplication, so \(2^l\le|\Sigma_J|^{|I|}\), regardless of zero or negative multipliers.
In particular \(\log|\Sigma_J|\ge \kappa N\) for \(\kappa=\epsilon\log 2/(2M^2 2^M s)\).
The earlier shattering proof with \(\mathcal H_2(\delta)<\kappa\) yields more than \(\delta |J|\ge\delta\epsilon N\) dissociated positions.
It applies to the indexed list even with repeated or zero characters.
All choices determining this positive fraction are independent of the affine map and \(N\).
The positions used for a given map can be fixed before sampling \(Y\).

Successive removal leaves fewer than \(\epsilon N\) positions after at most \(L=\lceil1/c_{Q,\epsilon}\rceil\) steps.
Every positive harmonic preserves dissociation by additive torsion-freeness.
At real parameter \(u\) the chord estimate at \(Lu\) on each subset, followed by Hölder with empty subsets allowed, gives log moment at most \(u^2LN/2\) on their union.
For \(t>0\) and \(0<\epsilon<\min(1,t/2)\), absolute value at least \(tN\) for the full cosine sum requires at least \(tN/2\) on this union.
Using \(u=\pm t/(2L)\) gives the two-sided bound \(2\exp(-t^2N/(8L))\).
The union over a prescribed family costs \(\exp(o(N))\) for fixed input and threshold.
Boundedness by one gives convergence of the expected maximum for each harmonic, and the summable Fourier tail bounds the error uniformly even after taking the maximum.
This proves the displayed absolute-deviation limit and hence the conclusion for every measurable selection.
It gives no uniform rate as the input varies and no exclusion of unrestricted nonlinear corrections.
If the family itself could depend on the observation, a singleton constant map chosen to be an optimizing point would evade the union bound.

### Source completeness and reliance

The external mathematical inputs are the section inequality, the lattice estimates and the Gaussian comparisons checked above.
For attribution, the updated v1 references match [van Handel, Theorem 7.19, p. 215](https://web.math.princeton.edu/~rvan/APC550.pdf#page=221) for Pajor's inequality on finite families and the exponential estimate after (5.6) in [Sanders, proof of Theorem 5.13, p. 57](https://people.maths.ox.ac.uk/~sanders/acha/notes.pdf#page=57) with coefficients \(s\omega_j\).
I checked these passages, including the indexed Oxford page text for the latter.
The translated and disjoint covers still require their separate arguments.
For the elementary limit and Fourier calculations, the subadditive argument is Fekete's as in [DGB16, proof of Lemma 2.2(b), p. 620](../literature/DGB16/Yin_U001.md#entropy-trajectory), and the approximate identity is twice the kernel displayed before (10) in [Smy08, p. 325](../literature/Smy08/Yin_U001.md#smy08-u001), with \(K=n-1\) and angle \(2\pi t\).
These identifications add no unverified proof premise.
I found no outstanding substantive source issue at the inspected scope.

After checking the premises I compared the earlier [coefficient calculation](Yin_R_G1126_v1.md#finding), [cyclotomic example](Yin_R_G1378_v1.md#finding), [rational construction](Yin_R_G1241_v1.md#finding), [one-minimum interpolation](Yin_R_G1475_v1.md#finding) and [dissociation proof](Yin_R_G0562_v707.md#finding).
The [norm](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) and [volume](Yin_R_G0534_v1.md#current-moment-poisson-finding) findings have self-review scope.
The cited examples and earlier methods do not supply the new grid law or the reducible spanning and affine arguments.
The bindings below distinguish their actual uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0927_v2.md#statement) | All assumptions, power schedule, common torsion, (9) with both laws and continuation, entropy rate, distortion and affine conclusions with their orders of limits. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0927_v2.md#minimum) | Dyadic congruences, nonvanishing, divisibility, field norm and exact constant in (10) through h equal to d. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0927_v2.md#sections) | General recurrence, arbitrary block length and grid, conditional masses, sign, Jacobians, faces and log-concavity pointwise. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_G0927_v2.md#covering) | Fourth moment, inradius, dual norms, covering and cell constants, shifted sums and uniform relative error in (9). |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0927_v2.md#controls) | Entropy coding, exact block identity and rates, squarefree Salem products, derivative bound and denominator obstruction for every power. |
| [Finding](#finding) | [Distortion](../../claims/Yin_C_G0927_v2.md#distortion) | Attainment, continuity, superadditivity, harmonic bounds and (11) at fixed input before varying k. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0927_v2.md#lifting) | Both directions of the lattice minimization, denominators, short lengths, Haar image, dependent long targets and conditional sufficient gap test. |
| [Finding](#finding) | [Affine conclusion](../../claims/Yin_C_G0927_v2.md#affine) | Prescribed nonempty subexponential families of continuous affine choices varying with length and arbitrary measurable selection. |
| [Finding](#finding) | [Spanning](../../claims/Yin_C_G0927_v2.md#span) | Reducible product, all powered roots, interpolation, adjugate, last maximum and fixed-input bound for linear hyperplanes. |
| [Finding](#finding) | [Dense subsets](../../claims/Yin_C_G0927_v2.md#subsets) | Character identification, spanning on offsets, annihilation, exterior spacing, subset sums and uniform positive fraction. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0927_v2.md#concentration) | Removal, all harmonics, moment and two-sided tail constants, union bound, expectation and Fourier limit. |
| [Finding](#finding) | [v1 statement](../../claims/Yin_C_G0927_v1.md#statement) | Powered minima, signed words and relative norm descent only. |
| [Finding](#finding) | [v1 tori](../../claims/Yin_C_G0927_v1.md#torus) | Bilateral parametrization, Haar, characters, maximum and constant rotations. |
| [Finding](#finding) | [v1 density](../../claims/Yin_C_G0927_v1.md#density) | Singleton and further powers for (8), absolute constant, binary shattering for arbitrary indexed lists. |
| [Finding](#finding) | [v1 moments](../../claims/Yin_C_G0927_v1.md#moment) | Chord estimate with phases and translated intersections including endpoints for (8). |
| [Finding](#finding) | [v1 observation cover](../../claims/Yin_C_G0927_v1.md#weights) | Real block volume and covering for any squarefree monic integral unit polynomial of positive degree. |
| [Finding](#finding) | [v1 coherence](../../claims/Yin_C_G0927_v1.md#coherence) | Full derivation of (8) for Haar twists at the additional power, including threshold and constant. |
| [Finding](#finding) | [v1 schedule](../../claims/Yin_C_G0927_v1.md#separation) | Dyadic schedule and orders only. |
| [Finding](#finding) | [v1 selection](../../claims/Yin_C_G0927_v1.md#decision-simultaneous-collision-zeros) | Changed declarations and their scope for reliance on the same mathematical interfaces. |
| [Finding](#finding) | [Measure](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic normalization with leading coefficient and multiplicities. |
| [Finding](#finding) | [Gap](../../tasks/Yin_T_G0001_v1.md#contract) | Original integer polynomial domain and unrestricted quantifier for the conditional implication only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit, measure and degree under relative norm for existence. |
| [Finding](#finding) | [Power digits](../../claims/Yin_C_G0911_v1.md#digits) | Full powered lists at the prime two and identification with minima. |
| [Finding](#finding) | [Cyclotomic comparison](../../claims/Yin_C_G0147_v125.md#tests) | Disjoint torsion padding and unchanged measure only, with different orders in v2. |
| [Finding](#finding) | [Rational models](../../claims/Yin_C_G0910_v6.md#range) | Genuine denominator and distinction between monic archimedean and primitive total measure. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_G0910_v6.md#amplification) | Trace perturbation and irreducible reciprocal lift used to test the denominator premise. |
| [Finding](#finding) | [Trace valuation](../../claims/Yin_C_G0910_v5.md#arithmetic) | Endpoint valuations, coprime trace degree and compact embedding in the denominator test. |
| [Finding](#finding) | [Hyperplane comparison](../../claims/Yin_C_G0924_v1.md#congruences) | Linear hyperplanes and interpolation method only. |
| [Finding](#finding) | [Contracting metric](../../claims/Yin_C_G0345_v570.md#matrix) | Cyclic coefficient functional and Gaussian gain for the single powered minimum. |
| [Finding](#finding) | [Shattering](../../claims/Yin_C_G0345_v570.md#shattering) | Minimal representatives, combinatorial count and change to nats. |
| [Finding](#finding) | [Observation volume](../../claims/Yin_C_G0277_v1.md#argument) | Real and complex block volume in (3) as a comparison. |
| [Finding](#finding) | [Section inequality](../literature/Kla22/readme.md#edition) | Source identification and normalization, with arbitrary subspaces checked directly on p. 1. |
| [Finding](#finding) | [Lattice conventions](../literature/Ban95/Yin_U001.md#lattice-conventions) | Integer dual pairing, gauges, first minimum and covering radius. |
| [Finding](#finding) | [Cube estimate](../literature/Ban95/Yin_U001.md#cube-covering) | Lemmas 1.5, 2.6 and 2.10, Gaussian tail constants and specialization in dimension h. |
| [Finding](#finding) | [Local zeros](../literature/PS91/Yin_U001.md#ps91-u001) | Lemma 1 normalization and attribution of the locally proved zero count. |
| [Finding](#finding) | [BV20](../literature/BV20/Yin_U001.md#bv20-u001) | ArXiv v4, Lemma 9(ii)–(iv), mixture inequality, Proposition 13 method and log base. |
| [Finding](#finding) | [Gaussian scales](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Invertibility, independence and order of covariances for the v1 singleton argument. |
| [Finding](#finding) | [Gaussian qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings) | F1 and F2 and direct verification at the noise scales used. |
