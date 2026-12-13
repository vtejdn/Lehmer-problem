---
author: Yin
---

# Independent review of simultaneous phase correction and the finite integer test

<a id="finding"></a>
## Whole-proof finding

**The fixed argument supports (A)–(E), the intermediate estimates and the conditional equivalence in the last section.**
I found no blocking mathematical defect for any admissible degree or dyadic \(k\ge2\).
The two source qualifications below do not change this verdict.
The proof gives no divergent lower bound for \(k^{3/2}\mathcal L\) along a subsequence of every hypothetical shrinking family.
This finding makes no Claim or Task decision.

At 2026-12-12T20:23 UTC I completed the mathematical inspection for Sheng Yin as a separate Codex reviewer with no role in proof development and no proposer discussion or defense.
I checked the [entire v3 candidate](../../claims/Yin_C_G0927_v3.md#statement), working-file SHA-256 `45A17687B4D71AEBCFB1D70B42F2D26777C1521666F4F91EDEDD2B801DD0D3D6`, against the two contracts and the actual supporting arguments.
I formed my findings on the proof and its premises before comparing [R1506](Yin_R_G1506_v1.md#finding) and [R1507](Yin_R_G1507_v1.md#finding).
Their earlier candidate hashes differ from the current files.
I checked the interfaces below directly in v1 (SHA-256 `8628FD34BD9D6FCC8BE33566AF4DB1F564B00D466ED4E8B90A576753D7964BF8`) and v2 (SHA-256 `4296B0E6DD2689A2E1A52A4CC6AC90809CC04867951D1E863AC7DEAAE5AAEFE9`).
The prior findings agree at those scopes.
This verdict covers only the specified v3 revision.

### Inputs and the finite dissociated set

Each power has all \(d\) embeddings without repetition by degree preservation.
Thus its total logarithmic measure is \(a\mu\) in nats, with no division by \(d\).
The distinct positive measures separate the minimal polynomials from one another and from \(X-1\).
These polynomials are separable with unit end coefficients, and positive measure excludes torsion and degree one.
The dyadic choice gives \(b>k\) and
\[
 (2k)^{-4}<\mu\le k^{-4},\qquad
 \frac1{32k^2}<\sigma\le\frac{k+1}{2k^3}\le\frac3{16},
 \qquad \frac1{16k}<\nu\le\frac1k .
\]
Both ends of each recurrence are invertible, so the first \(\deg Q\) circles parametrize \(X_Q\) continuously in both directions.
Integral remainder coefficients give the character on these free coordinates, with triviality exactly at zero remainder.
The shift preserves Haar probability, and constants in \(X_H\) rotate any complex sum to its modulus.
For \(N\le kd+1\) one can cancel every observation, giving \(d_N=0\) and \(U_N=1\).

I checked the [joint density argument](../../claims/Yin_C_G0927_v1.md#density) for the full product and the singleton \(P_b\), including their dilations.
Write \(\rho\) for the total measure of such a product.
The contracting roots have modulus product \(e^{-\rho}\) by the unit norm.
In their real quotient the coefficient functional detects a nonzero polynomial before reduction by shifting its leading term to the last coordinate.
Its successive squared readings sum to a positive definite form by exponential decay.
Subtracting the shifted form gives a rank-one defect, so the singular values of the matrix \(B_0\) in this metric are all one except for \(e^{-\rho}\).
This includes a one-dimensional contracting space.

I checked [BV20, arXiv v4, Lemma 9(ii)–(iv), p. 8](https://arxiv.org/pdf/1510.04043v4#page=8) and the [Gaussian qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings).
The vectors are bounded at fixed input, the summands independent and the scales nonsingular.
Multiplication by \(\log 2\) converts bits to nats.
In particular the entropy gain from an independent bounded summand \(U\) in a Gaussian-smoothed vector \(W\) is \(h(W+U)-h(W)\).
It equals the mean relative entropy of the conditional translates against their mixture.
Convolving both laws by independent noise cannot increase this quantity by convexity of \(x\log x\) applied to the averaged likelihood ratio.
Taking \(W\) to be Gaussian gives convolution subadditivity and decrease with noise.
Taking \(W\) to include the other bounded summands gives the increase of the fine-minus-coarse difference under addition.
This works for semidefinite extra covariance and avoids the two approximation issues F1–F2.

For \(M\) digits, separating the independent tail at scale \(B_0^M\) cancels the scale-one gain by change of variables.
The remaining gain is at most the discrete prefix entropy by the finite mixture bound.
In the telescoping lower estimate the covariance increment is \(B_0^{i-1}(I-B_0B_0^t)(B_0^{i-1})^t\).
Keeping digit \(i-1\) and rescaling leaves \(B_0,I\).
In the contracting left singular direction the gain is \(f(e^\rho u)-f(u)\) at amplitude \(u\), where \(f(u)=h(u\xi+G)\) for a fair bit and an independent standard real Gaussian.
The residue determines the prefix vector because the product annihilates \(B_0\).
Thus the log count is at least \(M\) times this gain.

Monotonicity and \(0<f(u)-h(G)\le\tfrac12\log(1+u^2/4)\) follow from noise comparison, strict concavity for distinct translates and the matching Gaussian variance.
Telescoping from \(1\) down to zero proves existence of the stated least \(m\), and binary entropy tends to zero, giving the least \(j\).
For \(\rho\ge1\) the gain is at least \(\gamma\) at \(u=2^{-m}\).
The union and intersection of the last-bit sections count disjoint classes of shattered sets according as the last index is omitted or included.
Induction and the binomial bound with entropy less than \(\gamma\) force a shattered set larger than \(\delta M\).
A collision there would improve a lexicographically least representative while fixing the complement.
For \(\rho<1\), the first dyadic \(q\) with \(q\rho\ge1\) has \(q\rho<2\).
A forbidden word \(R(X^q)\) on dilated indices would give \(R(\alpha^{qa})=0\) for every selected \(a\), contradicting dissociation for the product of those distinct minima.
The density is therefore at least \(\delta/q>\delta\rho/2\).
Restriction and invertible translation give subadditive maximal sizes, hence the infimum formula for fractions.
Passing from \(F\) to \(H\) preserves dissociation.
This verifies \(c_0=\delta/2\) at every finite length without rounding loss.

### The saving and the two limits

For a nonzero multiple of \(F\), evaluation at \(\alpha^a\) equates the first \(k\) power sums of the two coefficient lists, counting repetitions.
If both lengths were at most \(k\), padding by zeros and taking formal logarithms and exponentials modulo \(z^{k+1}\) would identify the two products exactly.
The original entries are nonzero and the supports disjoint with distinct powers.
Thus one length is at least \(k+1\), and balance for \(H\) forces both to be at least \(k+1\).

The product density is nonnegative even at parameter one and has integral one by dissociation.
Inserting \(e(y_j+x_j)\) gives the zero polynomial only by choosing \(-1\) at \(j\in I\) and zero elsewhere, with contribution \(t/2\).
Every other survivor has coefficient norm at most \(1+|\operatorname{supp}\epsilon|\) and at least \(2k+2\), including overlap at \(j\).
At unit parameter and zero phases the sum of all surviving weights is nonnegative and at most one by the integral triangle inequality.
Thus the total possible adverse contribution per coordinate is at most \(t^{2k+1}\), without uniqueness of signed representations.
With \(t=\min(1/2,(c_0/512)^{1/4})\), the ratio of successive \(k^2t^{2k}\) for integer \(k\ge2\) is at most \(9/16\), so
\[
 t^{2k}\le 4t^4/k^2\le c_0/(128k^2)<c_0\sigma/4 .
\]
The mean real part is at least \(c_0t\sigma/4\).

Two integrations by parts give constant \(1/12\) and cosine coefficients \((-1)^\ell/(\pi^2\ell^2)\) for squared circle distance.
Absolute convergence and the mass-one kernels of v2 give equality everywhere, including at the half-integers.
Indeed the kernel of order \(m\) is bounded by \(1/(m\sin^2(\pi a))\) outside distance \(0<a<1/2\) of zero.
The common shift of density \(1+\cos(2\pi u)\) keeps half the first cosine coefficient, hence the saving \(c_0t\sigma/(8\pi^2)\) in (A).
The same averaging at a maximizer gives the lower side of (B) before expectation.
For the upper side each harmonic at a minimizer is bounded in absolute average by \(U_N(\ell y)\) using \(\ell x\) and a constant rotation.
The sum of absolute coefficients is \(1/4-1/12=1/6\) by evaluation at \(1/2\).
Each \(\ell Y\) is Haar by surjectivity on the initial torus.

The extrema vary continuously by compactness and uniform continuity.
Separate choices on adjacent blocks and stationarity give superadditivity for \(N\mathbb E d_N\) and subadditivity for \(N\mathbb E U_N\).
Bounded costs make the normalized remainder vanish for each fixed block length, giving the supremum and infimum respectively.
This proves (B) at fixed input without choosing a simultaneous maximizer for different harmonics.

### Lattice scale and joining

Let \(T\) map amplitudes to the first \(d\) real observations.
Distinct roots give real invertibility by conjugation symmetry and Vandermonde inversion.
Then \(\Lambda=T^{-1}\mathbb Z^d\), and the scaled dual is \(LD_rT^t\mathbb Z^d\).
A complex pair contributes \(2\Re(v_\gamma\gamma^j)\) to the observation, giving the dual row \((2\Re R(\gamma),-2\Im R(\gamma))\).
Its sum norm before scaling is at least \(2|R(\gamma)|\).
A nonzero integer row gives a nonzero evaluation by degree, with absolute norm at least one.
Counting both conjugates, arithmetic-geometric mean gives the dual minimum at least \(Ld(\prod r_\gamma)^{1/d}\).

I checked the [Ban95 conventions and specialization](../literature/Ban95/Yin_U001.md#cube-covering) against the [published article, pp. 218–222 and 224–226](https://link.springer.com/content/pdf/10.1007/BF02574039.pdf#page=6).
At \(p=1\) the coefficient in Lemma 2.6 is \(\pi^{-1/2}\Gamma(1/2)=1\).
Thus the tail outside \(4dB_1\) is at most \(1/4\), and Lemma 2.10 bounds the shifted tail outside \(rB_\infty\) by \(2d e^{-\pi r^2}=1/4\) for \(r=\sqrt{\log(8d)/\pi}\).
The denominator in both estimates is the unshifted Gaussian mass.
The Lemma 1.5 test costs at most \(3/4\).
The final comparison printed in its proof on p. 222 has the sign reversed.
For a missed point Lemma 1.3 gives \(\varphi_L(u)\le\beta(U)\), as already stated earlier in that proof, while dual exclusion and Lemma 1.1 give \(\varphi_L(u)\ge1-2\alpha(V)>\beta(U)\) at these parameters.
This confirms the contradiction and the bound \(4dr\) after rescaling the two gauges.
I accept this external input at the stated scope.
Undoing \(D_r^{-1}\) and allowing \(\sqrt2\) for complex modulus gives exactly (1).

At a join take right minus left at the right origin, modulo \(\Lambda\).
The weights for (1) have product \(e^{ga\mu}\).
On the left, \(|\gamma|^j\) cancels the expanding weight for \(j\le-g\).
On the right the omitted roots have weight one and nonincreasing modulus, including the neutral roots.
Summing at most \(d\) terms on each side gives \(C_de^{-ga\mu/d}\).
Lifting the first \(kd\) or \(kd+1\) coordinates and solving the real Vandermonde system gives the required sums of orbits, with an extra constant for \(H\).
Only surjectivity is needed.
The geometric ratio is at most \(1/2\) in (2).
The common constant is unchanged, and the nontrivial invariant character represented by \(F\bmod H\) confirms nonergodicity on \(X_H\).

### One phase for all blocks

For any \(n\ge1\), separate \(X_F\) optimizers with one common \(c\) dominate the restriction of an \(X_H\) optimizer to the \(m\) successive blocks.
On the source the iterates of any nonzero frequency \(z\in\mathbb Z[\alpha^b]\) are \(z\alpha^{bni}\), distinct by cancellation and nontorsion.
Orthogonality gives squared norm \(1/m\) for the mean of that character.
Products of the preceding kernels give uniform approximation by trigonometric polynomials on the initial \(d\)-torus, hence \(L^1\) convergence for each fixed \(c\).
On a mesh of radius \(a\) the expected supremum error is at most the sum of the finitely many \(L^1\) errors plus \(4\pi a\), since both functions are \(2\pi\)-Lipschitz.
Letting \(m\) grow before shrinking \(a\) gives \(r_\infty\le r_n\).
This does not interchange maximum and expectation for a single observed block.

For the converse, choose \(c\) maximizing the expectation before observing any block.
At level \(i\) there are \(2^{l-i-1}\) gaps of length \(g_i\), with separation \(g_i+1\).
Using \(g_i\) alone suffices since \(g_i\mu/d\ge\log(2^{i+2}C_d/\epsilon)\ge\log 2\).
A retained coordinate encounters one join per level, costing at most \(\epsilon 2^{-i-1}\) there.
The errors sum to at most \(\epsilon\).
The mean gap length per block is bounded by \(G\) because the ceiling costs at most one in weighted mean and \(\sum_{i\ge0}2^{-i-1}(i+2)=3\).
Stationarity at deterministic starts suffices for the block expectations.
The comparison is pointwise before integration and requires no measurable choice of joining orbits.
On retained sites the loss is at most \(2\pi\epsilon\), and replacing the gap score by \(-1\) costs at most \(2G_l/(n+G_l)\) relative to \(r_n\).
The lengths tend to infinity, proving (C) for \(0<\epsilon\le1\).

### Sizes and finite approximations

The elementary bounds \(\log16\le\log(8d)\le8d\) give \(d\le C_d\le16d^2\).
Since \(128kd^2\le(kd)^6\), one has \(\log32\le B\le6\log(kd)\).
The measure interval gives \(k^5dB\le n<16k^5dB+1\le32k^5dB\).
Then \(\log n\le\log32+5\log(kd)+\log B\le7B\).
At \(\epsilon=1/k\) this gives \(G/n\le1/n+1/k\le2/k\).

Each upward dyadic rounding costs a factor at most two.
The remaining logarithmic overhead is \(B+\log k+\log n\le9B\).
Monotonicity in \(a\) gives \(L_a\mid M\), and \(4k\mid M\) by size and dyadicity.
Free coordinates give \(J=M^d\) and \(|\mathcal X|=\prod_{a\le k}L_a^d\), retaining every tuple.
For \(M\), \(b\mu n/d\le k^4B+1/(kd)\).
For the correction grids,
\[
 \frac{\log|\mathcal X|}{n}\le\sigma+\frac{9kdB}{n}
 \le\sigma+9\mu,\qquad
 k^2(\sigma+9\mu)\le\frac{k+1}{2k}+\frac9{k^2}\le3.
\]
The last bound is tight as a parameter inequality at \(k=2\).
This verifies (3) without restricting \(d\) in terms of \(k\).

The image of \(L^{-1}\Lambda\) modulo \(\Lambda\) is exactly the \(L\)-torsion.
The weights in (4) have product \(e^{-(n-1)a\mu}\) and \(r_\gamma|\gamma|^j\le1\) throughout the window.
Summing (1) gives (4), also for \(a=b\).
The ordered nearest-point selection is measurable by finitely many continuous comparisons.
Common random translation preserves distance, keeps the source Haar and makes its partner uniform on \(G_b\).
For each fixed phase the source costs one copy of (4), and approximating a maximizing correction costs at most \(k\) copies.
The restricted maximum cannot exceed the unrestricted one at the same observation.
The constant mesh adds \(1/(8k)\), so (5) follows from
\(2\pi((k+1)/(4k^2n)+1/(8k))\le\pi/k\) even using only \(n\ge1\).

### Exact integer and logarithmic normalization

At each site the constant coefficient is \(k^2+1\) and both signed coefficients are \(k\).
In the normalized product-grid average each remainder row must vanish modulo \(L_a\) in the initial power basis.
A nonzero evaluation in \(L_a\mathbb Z[\alpha^a]\) would have absolute norm at least \(L_a^d\).
The embedding bounds \(n\max(1,|\gamma|^{n-1})\) give product at most \(n^d e^{(n-1)a\mu}<L_a^d\).
Thus the exact tests are \(P_a\mid R_\eta\), jointly equivalent to \(F\mid R_\eta\) by coprimality over \(\mathbb Q\) and monic division over \(\mathbb Z\).
This also gives the Haar identity on \(X_F\).
The factor \(|\mathcal X|^{-1}\) in (7) is exhausted by orthogonality.
All factors are at least \((k-1)^2>0\).

In (6) the \(1/(4k)\) average gives the indicator of \(4k\mid\sum_y R_{\eta(y)}(1)\), once for the entire assignment.
All remaining weights are integers times \(M\)-th roots.
An odd multiplier permutes the row labels and hence preserves the sum.
For each phase \(\zeta\) its odd-power mean is \((2/M)\zeta\sum_{j<M/2}\zeta^{2j}\), equal to zero unless \(\zeta=\pm1\), when it equals \(\zeta\).
This proves integrality directly, and (7) proves positivity.

The real logarithm of each squared modulus has remainder bounded by
\(2\sum_{j\ge2} k^{-j}/j\le k^{-2}/(1-1/k)\le2/k^2\).
Consequently after subtracting \(2n\log k\) and scaling by \(k/(2n)\), even the largest log differs from \(V_n^*\) by at most \(1/k\).
The log of the tuple average loses at most \(k\log|\mathcal X|/(2n)\le3/(2k)\) on that scale.
For fixed \(c\), averaging the row estimates gives
\[
 \left|\frac{k}{2nJ}\log\frac{\prod_{y\in G_b} Z_c(y)}{k^{2nJ}}
       -\frac1J\sum_{y\in G_b}V_n^*(y,c)\right|\le\frac5{2k}.
\]
Only now is the phase maximized.
Replacing that maximum by the log of the phase average costs at most \(k\log(4k)/(2nJ)\le1/k\) since \(n\ge k^5dB\), \(B\ge\log(4k)\) and \(J\ge1\).
Thus the total error in (D) is bounded by
\[
 \frac{1+3/2+1+\pi+2\pi+4}{k}<\frac{18}{k}.
\]

### Translation and divisibility

The zero assignment contributes \((k^2+1)^{nJ}\).
On every other surviving assignment translation by \(\tau\) multiplies the phase by the character of the sum of the signed rows evaluated at \(\tau\).
It fixes the weight and total signed cardinality.
The character is trivial on the stabilizer because the phase is nonzero and unchanged there.
Summing over the quotient gives zero or \(J/s\) times the original term.
The stabilizer acts freely on row labels, so \(s\mid h\) and \(s\mid J\), a power of two.

Each active row costs at least \(k+1\) sites.
For \(h=1\) one has \(s=1\), and \(w\ge4k\) already suffices.
If \(w<4k\) the signed total vanishes, forcing \(H\)-divisibility and hence \(w\ge2k+2\).
For \(h=2\), \(s=1\) needs no extra factor.
If \(s=2\), the two words coincide, so at \(w=2k+2\) their common signed count would be a multiple of \(2k\) of magnitude at most \(k+1<2k\).
This forces balance, impossible for an active row of size \(k+1\).
The extra factor of even \(k\) covers \(s=2\).
For \(h\ge3\),
\[
 w-2k-2\ge(h-2)(k+1)\ge h-1\ge\log_2 h\ge\log_2 s .
\]
Thus every nonvanishing orbit term divided by \(Jk^{2k+2}\) is an algebraic integer.
Their sum is rational by integrality of \(\mathcal I\), hence integral.
This proves (E) without requiring an individual orbit sum to be rational.

### The limiting comparison and original question

Rebasing the logarithm adds exactly \((k/2)\log(1+k^{-2})\) to \(k\mathcal L/2\) to recover the approximation in (D).
It costs at most \(1/(2k)\), so \(19/k\) is valid.
After multiplying by \(\sqrt{k}\) the error tends to zero as \(\mu\to0\).
The positive constants on both sides of (B) then give both directions of divergence on the same subsequence.

I checked the constant in [v1 (8)](../../claims/Yin_C_G0927_v1.md#coherence) independently.
For \(\eta=c_0\nu\), the chord bound for the exponential and dissociation give a log moment at most \(s^2|I|/2\) on a dissociated set.
Translating a set of size \(l\ge\eta M\) through \(M+N-1\) offsets covers each site exactly \(l\) times.
Hölder at parameter \(s(M+N-1)/l\) gives \(s^2N(M+N-1)/(2l)\), hence \(s^2N/(2\eta)\) at fixed \(N\).
For \(X_H\), as in the [single-orbit volume calculation](../../claims/Yin_C_G0277_v1.md#linear-moment-necessary-cost), scaling each root coordinate by \(\max(1,|\gamma|)^{-N}\) in a small injective initial box gives observation-ball volume at least a fixed radius-dependent constant times \(e^{-N\sigma}\), counting complex dimensions twice.
Packing at half radius gives a cover costing \(O_{H,u}(e^{N\sigma})\) at radius \(u/(4\pi)\), \(0<u\le1\).
If \(U_N\ge u\), a center within \(u/(4\pi)\) of the optimizer attains at least \(u/2\).
The exponential bound with \(s=\eta u/2\) and a union bound over centers give exponent \(N(\sigma-\eta u^2/8)\).
Taking the length limit before decreasing \(u\) to the threshold, or using the cap one, gives
\[
 r_\infty\le\min(1,\sqrt{8\sigma/(c_0\nu)}),\qquad
 \sigma/\nu=(k+1)/(2k^2).
\]
No hypothesis \(\sigma<1/8\) from the reciprocal-zero estimates enters here, crucial at \(k=2\).

The [v2 lifting question](../../claims/Yin_C_G0927_v2.md#lifting) concerns this same cost.
For \(N>kd+1\) the last square block of \(T_H\) is unit triangular.
The constraints \(T_H(z-y)\in\mathbb Z^{N-kd-1}\) extend bilaterally and allow every integer coordinate change.
The least-norm solution at each right side is obtained by \(T_H^t(T_HT_H^t)^{-1}\), giving the stated squared norm divided by \(N\).
The source map is onto since its dual is multiplication by \(H(\alpha^b)\ne0\) in the order, a full-rank integer matrix.
The proof of v3 needs neither independence of long targets nor any rounded-block law.

If the unrestricted gap fails, remove zero roots and take positive logarithmic measures below \(\log 2\) tending to zero.
Both endpoint coefficients then have modulus one, and multiplicativity supplies irreducible unit factors of no greater positive measure.
At a degree drop to \(K=\mathbb Q(\xi^a)\), each embedding has \(e=[\mathbb Q(\xi):K]\) extensions with equal modulus on \(\xi\).
The relative norm \(\gamma\) remains a unit and has that modulus to power \(e\).
Thus \(m(\xi)=[K:\mathbb Q(\gamma)]m(\gamma)\) and the degree strictly decreases.
This proves the existence reduction with the required quantifiers.
The phase bound keeps \(\sqrt{k}\,r_\infty\) bounded, so the proposed divergence on a subsequence of every shrinking family would indeed contradict failure of the gap.
The guaranteed saving in (A) times \(\sqrt{k}\) tends to zero, and (E) alone permits even the main term itself.
The integer is defined by finite data per input.
This review makes no complexity claim, numerical evaluation of that integer, proof-assistant verification or Task completion finding.

### Attribution and limits of source inspection

The finite factors and choice of phases match the method in [FSV24, arXiv v4, §4.1 and §5, pp. 8–9 and 11–12](https://arxiv.org/pdf/2103.04767#page=9).
For nontrivial characters here the dual is torsion-free, so the stronger condition with differences up to two would ensure uniqueness after omitting unused indices.
The zero-exponent factor printed below (4.2) on p. 9 and in the [journal version, p. 2943](https://doi.org/10.1017/etds.2024.13) is zero.
It must be one, already by taking the trivial character.
The local finite expansion uses one and sums all representations.
It invokes neither that coefficient formula nor Theorem 5.1 for the reducible \(H\).
[Lin79, §§2–3, pp. 95–96 and 98–99](https://sites.math.washington.edu/~lind/Papers/ErgodicGroupAutomorphismsSpecification.pdf#page=3) distinguishes orbit copying from periodic specification and covers semisimple neutral eigenvalues in part (ii) for ergodic toral automorphisms.
It supplies context only.

I checked [Mas12, Problem 7(a), p. 2](../literature/Mas12/readme.md#newton-identity-selected-attribution) for Newton's identities, [vH16, Theorem 7.19, p. 215](https://web.math.princeton.edu/~rvan/APC550.pdf#page=221) for the shattering inequality and the indexed text of [San15, proof of Theorem 5.13, p. 57 after (5.6)](https://people.maths.ox.ac.uk/~sanders/acha/notes.pdf#page=57) for the exponential estimate.
These steps are proved locally.
The subdivision and kernel arguments agree with the [subadditive limit](../literature/DGB16/Yin_U001.md#entropy-trajectory) and [Fejér identity](../literature/Smy08/Yin_U001.md#smy08-u001) identified in R1507.
I found no unresolved attribution affecting the inspected argument.
The source checks cover the indicated statements, substitutions and selected proof passages only.
They do not certify whole external papers or any priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0927_v3.md#statement) | All hypotheses, powered lists, measures, extrema, quantifiers and conclusions (A)–(E) for every admissible degree and dyadic k. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_G0927_v3.md#correction) | Absolute constants, all finite windows and arbitrary phases, multiplicities, signed support, density, tail and common random shift. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0927_v3.md#comparison) | Both limits, Haar harmonics, endpoint series and both constants in (B). |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0927_v3.md#lattice) | Real parametrization, scaled dual, complex coordinates, norm minimum and covering constant in (1). |
| [Finding](#finding) | [Joining](../../claims/Yin_C_G0927_v3.md#gluing) | Two half-orbits, neutral roots, surjectivity of sums, separation condition and (2) with one constant. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0927_v3.md#blocks) | Both directions of (C) for every positive length and allowed tolerance, order of extrema, stationarity and weighted gaps. |
| [Finding](#finding) | [Grids](../../claims/Yin_C_G0927_v3.md#grids) | Dyadic divisibility, tuple counts, all size bounds, torsion coupling, constant mesh and (3)–(5). |
| [Finding](#finding) | [Integer](../../claims/Yin_C_G0927_v3.md#integer) | Exact (6)–(7), norm exclusion, Haar equality, positivity, joint condition and integrality. |
| [Finding](#finding) | [Estimate](../../claims/Yin_C_G0927_v3.md#estimate) | Row expansion, tuple and phase averages, product normalization and complete error in (D). |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0927_v3.md#congruence) | Translation character, stabilizers for all active row counts, rational quotient and full modulus in (E). |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0927_v3.md#limit) | Change of denominator, error, same-subsequence equivalence, upper bound and conditional implication only. |
| [Finding](#finding) | [v1 statement](../../claims/Yin_C_G0927_v1.md#statement) | Distinct powered minima, total measure and existence descent. |
| [Finding](#finding) | [v1 torus](../../claims/Yin_C_G0927_v1.md#torus) | Bilateral recurrences, free coordinates, characters and constant rotations. |
| [Finding](#finding) | [v1 density](../../claims/Yin_C_G0927_v1.md#density) | Joint and singleton contracting products, Gaussian gains, shattering, dilation and infimum at finite lengths. |
| [Finding](#finding) | [v1 moment](../../claims/Yin_C_G0927_v1.md#moment) | Phased chord bound, translated cover and exact exponential constant before (4). |
| [Finding](#finding) | [v1 cover](../../claims/Yin_C_G0927_v1.md#weights) | Observation volume and cover for squarefree unit polynomials only. |
| [Finding](#finding) | [v1 coherence](../../claims/Yin_C_G0927_v1.md#coherence) | Full threshold argument in (8) at the extra Haar power, including small k. |
| [Finding](#finding) | [v1 separation](../../claims/Yin_C_G0927_v1.md#separation) | Power schedule and Newton argument for signed words. |
| [Finding](#finding) | [v2 setup](../../claims/Yin_C_G0927_v2.md#statement) | Common measure, powers, correction torus and source law only. |
| [Finding](#finding) | [v2 distortion](../../claims/Yin_C_G0927_v2.md#distortion) | Limit, squared-distance coefficients, kernels, Haar scaling and phase comparison. |
| [Finding](#finding) | [v2 lifting](../../claims/Yin_C_G0927_v2.md#lifting) | Same objective, integer formulation, source image and sufficient divergence criterion. |
| [Finding](#finding) | [Unit descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm multiplicity, positivity and termination for existence. |
| [Finding](#finding) | [Contracting metric](../../claims/Yin_C_G0345_v570.md#matrix) | Rank-one defect and Gaussian method as used in v1. |
| [Finding](#finding) | [Shattering](../../claims/Yin_C_G0345_v570.md#shattering) | Minimal representatives and entropy argument converted to nats. |
| [Finding](#finding) | [Volume comparison](../../claims/Yin_C_G0277_v1.md#linear-moment-necessary-cost) | Real and complex block volumes in (3) as used in the v1 cover. |
| [Finding](#finding) | [BV20](../literature/BV20/Yin_U001.md#bv20-u001) | Logarithm convention and Gaussian comparisons as used for v1 density. |
| [Finding](#finding) | [BV20 scales](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Lemma 9(ii)–(iv) for bounded independent vectors and ordered invertible scales. |
| [Finding](#finding) | [BV20 qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings) | F1–F2 and direct comparison at Gaussian scales only. |
| [Finding](#finding) | [Ban95 conventions](../literature/Ban95/Yin_U001.md#lattice-conventions) | Integral dual, gauge, covering radius and first minimum. |
| [Finding](#finding) | [Ban95 covering](../literature/Ban95/Yin_U001.md#cube-covering) | Lemmas 1.5, 2.6 and 2.10, direction of comparison and specialization in dimension d. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, multiplicities and full input class for the conditional implication. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap quantifier only. |
