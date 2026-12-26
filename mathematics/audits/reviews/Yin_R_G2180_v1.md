---
author: Yin
---

# Independent review of prediction from a common observation and joint lifts of first residues

## Finding

At 2026-12-26T15:09 UTC I found no mathematical gap in the full [C933 v144 candidate](../../claims/Yin_C_G0933_v144.md#statement) at its stated scope.
Equation (6) bounds the entropy of the independent tuple for admissible finite parameters.
Equation (2) bounds the unconditional entropy of its **sum**, including for varying thresholds satisfying (1).
The dependent correction in (7) and the arbitrary lift in (8) are justified, with (8) at each fixed positive threshold up to one.
This is an intermediate proof review for G0001 and makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed candidate, review questions, original objective and startup facts.
I verified all 15,111 working bytes, lines 1–279 of `mathematics/claims/Yin_C_G0933_v144.md`, SHA-256 `42BBD2D637D21B434B18152ECB8BBE97CED32F7EE1CB48E0C00E866B97064F80`.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting their decisions, earlier findings, bindings and source acceptance evidence.
I used no development dialogue, defense, draft or previous verdict on this candidate.

### What the observation predicts

Irreducibility and positive total logarithmic measure preclude a root of unity, so the cyclic shift spectrum makes the integer matrix \(P(S)\) nonsingular.
In particular \(K=P(S)^{-1}\mathbb Z^n/\mathbb Z^n\) and the input alphabets are finite.
All entropy and information calculations use natural logarithms.
For \(m_j(W)=\mathbb E(e(X_j^{\rm sum})\mid W)\), the phase \(\overline{m_j}/|m_j|\) off its zero set and one elsewhere attains \(c_j=\mathbb E|m_j|\).
Every predictor \(\psi_j(W)\) of modulus at most one has absolute correlation at most \(c_j\) by conditioning on \(W\).
Thus the alternative threshold set can only decrease the fraction charged in (2).

The centered projections \(g_{ij}-c_j\) are pairwise orthogonal in complex \(L^2\) by unconditional independence of the inputs.
Each has inner product \(q_{ij}\) with \(F_j-c_j\), so the squared norm left after subtraction is \(1-c_j^2-\sum_i q_{ij}\).
This proves (3) even when the channel uses additional randomness.

For a single resampled pair \(D_{ia}=(X^{(a)}_{-i},W^{(a)})\), the joint law with \(X_i\) is the original one.
Consequently
\[
 I(X_i;D_{ia})=I(X_i;X_{-i})+I(X_i;W\mid X_{-i})
 =H(W\mid X_{-i})-H(W\mid\mathbf X)\le J.
\]
Here unconditional independence gives \(I(X_i;X_{-i})=0\), and the inequality uses \(H(W\mid X_{-i})\le H(W)\).
For the array, \(H(D_i)\le\sum_a H(D_{ia})\) while \(H(D_i\mid X_i)=\sum_a H(D_{ia}\mid X_i)\) by the conditional product construction.
Subtraction proves (4).
The same array predicts all positions, so restoring \(H(X_i)\) costs at most \(RJ\) once for this input.
No independence given \(W\) or between different arrays is needed.

On \(I_t\) division by \(c_j\ge t>0\) is legitimate.
Given \(X_i\), the unscaled summands in \(L_{ij}\) have modulus one and common mean \(\overline{f_{ij}}g_{ij}\).
Conditional independence gives the exact error
\[
 \mathbb E|L_{ij}-\overline{f_{ij}}|^2
  =\frac{q_{ij}+(1-\mathbb E|g_{ij}|^2)/R}{c_j^2}.
\]
After scaling, the two terms are the mean squared conditional bias and the mean conditional variance.
Projection onto functions of \(D_i\) can only decrease this error, and the residual for the unit target is \(1-\mathbb E|\mathbb E(f_{ij}\mid D_i)|^2\).
This gives (5), also at \(t=1\).
For \(r>0\) its right side averaged over \(i\) is at most \(t^{-2}(1/r+1/R)\).
No convergence of this average for an arbitrary shrinking \(t\) is assumed.

### Conditional laws and the finite estimate

For \(0<\mu\le1/10\) and admissible \(A\), I checked v143 (9) for every law supported in a nonzero shift-invariant subgroup \(U\).
For a root \(\alpha\) of \(P\), the annihilator in \(\mathbb Z[\alpha]\) is an ideal because multiplication by \(\alpha\) shifts characters.
Summing the pairing in both orders gives index \(|U|=e^b\).
For \(L=\lceil b/\mu\rceil\), two distinct evaluations in one fiber and one cell would give a nonzero difference \(y\) with
\[
 e^b\le [\mathbb Z[\alpha]:y\mathbb Z[\alpha]]
      =|\operatorname{Norm}(y)|<e^{(L-1)\mu}<e^b .
\]
The complex cell side lengths account for both embeddings of a conjugate pair.
Thus merging evaluations costs at most \((2+\sqrt2 L)^d\) in the largest mass.
In v68 (1) the maximum precedes mask averaging.
The update at an omission has mass one and the full Gram leverage tends to \(1-e^{-2\mu}<1/2\).
Keeping the central term globally leaves the Gaussian parameter as a prefactor in the tail bound of v68 (8).
Disjoint replication gives a lower bound by a product of maximizing masses, removing the initial constant at fixed input before any parameters vary.
This supplies the absolute constants in v143 (5).

With the same mask on both words the conditional collision probability is at most the merged maximum.
Character averaging gives the squared cosine factors, and independent retention with probability \(\rho=A\mu\) gives the product in v143 (7).
For a difference of two independent copies from the law under test, entropy is at least the original entropy by conditioning on the second copy.
The expected squared sine is half the first-moment deficiency \(1-|\mathbb E e(Z_j)|^2\), cancelling the factor two from \(-\log(1-u)\le2u\) for \(0\le u\le1/2\).
Cyclic averaging counts each prescribed index once for each window offset, even for \(L>n\).
The inequalities \(b\le L\mu<b+\mu\) apply respectively to the saving and the error when \(A\mu\le1/2\) and \(0\le\gamma_A\le1\).

For every positive-mass value of \(D_i\), the law of \(X_i\) stays in \(U_i\).
Only the subgroup must be shift-invariant.
The set \(I_t\) is fixed by the original joint law and is admissible in every such application of (9).
Averaging and applying (5) gives the displayed conditional bound in v144.
After restoring entropy by (4), unconditional independence adds the entropies.
For each chosen position the weighted costs satisfy
\[
 \sum_i(b_i+\mu)(q_{ij}+1/R)
 \le (b_*+\mu)(1-c_j^2)+(B+r\mu)/R .
\]
Multiplication by \(A/(nt^2)\) and summation over \(n\eta_t\) positions gives (6).
Trivial groups contribute deterministic zeros and the empty tuple has zero entropy.
An empty threshold set requires no prediction.

### The two scales and the information lost under addition

Write \(D=d\log(2n)\) and use \(a,q,\delta,w,R\) from v144.
Since \(D\ge\log2\), (1) forces \(\lambda t^2\to\infty\).
In fact \(b_*+D=a\lambda t^2\le\delta^3 w\), so \(w\to\infty\), \(b_*+D=o(w)\) and \(w=o(\lambda)\).
The stopping rule counts original log orders, giving \(k\le B/w+1\) even if many additions coincide.
Each sum subgroup is shift-invariant, of log order at most \(w+b_*\), and its window length is eventually at most \(n\).
Block sums of disjoint inputs are independent.
Conditioning on the whole tuple gives at least as much information about \(W\) as conditioning on the block sums, so their mutual information with \(W\) is at most \(J\).
The joint law of \(X,W\) and every \(c_j\) are unchanged.

Since \(B=O(\lambda)\), we have \(k=O(\lambda/w)\).
Using \(1/(\delta t^2)\le R\le2/(\delta t^2)\) eventually gives
\[
 \frac{kD}{\lambda}=O(\delta^3),\qquad
 \frac{kRJ}{\lambda}=O(q/\delta^2)=O(\delta^2),\qquad
 \frac{k\mu}{\lambda}=O(\mu/w)=o(1).
\]
In the last term of (6), \((w+b_*+\mu)/t^2=O(\delta\lambda)\) and \((B+k\mu)/(Rt^2)\le\delta(B+k\mu)=O(\delta\lambda)\).
These estimates allow \(J=0\) and need no positive lower bound on \(t\) uniform along the sequence.
The coefficient \(1-\gamma_A\eta_t\) is nonnegative, so replacing the grouped log order by \(B\) enlarges the bound.
For each fixed sufficiently large \(A\), eventually \(A\mu\le1/2\).
The upper limit of \((H(X)-(1-\eta_t)B)/\lambda\) is at most \(Ce^{-cA}\limsup B/\lambda\).
Sending \(A\) to infinity last proves (2).

The entropy comparison is \(H(X)\le H(\widetilde{\mathbf X})\le H(\mathbf X)\).
In particular \(H(X)=H(\mathbf X)-H(\mathbf X\mid X)\), with all masses at equal outputs combined.
It equals the logarithm of the number of outputs only for uniform output masses.
Injectivity on the product suffices for zero conditional entropy.
As a test, suppose a qualifying shrinking sequence admits a nonzero shift-invariant \(U\) of log order \(b=o(\lambda)\) with \(D=o(\lambda)\).
Take \(\lfloor\lambda/b\rfloor\) independent uniforms on this same subgroup, \(W=X\) and \(t=1\).
The sum is uniform on \(U\), so \(J=H(X)=b\), all positions qualify and (1) holds, yet \(H(\mathbf X)=B\sim\lambda\).
This conditional example shows precisely why the argument cannot pass (2) back to the original tuple.

### Dependent corrections and joint lifts

For \(W=Z\), one has \(J\le H(Z)\) and the predictor \(e(Z_j)\) has correlation \(\mathbb E e(Y_j)\).
Thus \(\eta_t(Y)\le\eta_t\), and \(H(Y)\le H(X)+H(Z)\) follows from the deterministic addition map and subadditivity even under dependence.
Since \(t\le1\), the assumed \(o(\lambda t^4)\) is \(o(\lambda)\).
This proves (7) without requiring \(Z\in K\).

For the mixture, every coordinate character is nontrivial on nonzero \(K\) by shifting a nonzero point.
The uniform contribution vanishes and every coordinate first moment equals \(a\).
Conditioning on the selector bounds the entropy between \((1-a)\log|K|\) and that value plus \(\log2\).
Under \(\log|K|\sim\lambda\) and \(\lambda\to\infty\), this contradicts the conclusion of (7) for a putative admissible representation at fixed \(0<t\le a<1\).
When the primary orders are small, independent uniforms realize the uniform branch and deterministic inputs realize the zero branch.
The one-bit cost concerns selection of the law and gives no such bound on the entropy of the actual correction.

For (8), the projection onto first residues commutes with the shift.
Set \(m=\max_a\log|Q_a|\), \(h_N=\log|N|\) and \(s=m+h_N+D\).
By the stated hypotheses and v143 (16), \(s=o(\lambda)\), so \(s=o(w')\) and \(w'=\sqrt{\lambda s}=o(\lambda)\).
Zero summands may be discarded, and \(\log|Q|\sim\lambda\) ensures a nonzero summand eventually.
For \(k'\le\log|Q|/w'+1\) blocks, the full preimages have
\[
 b_*\le w'+m+h_N=o(\lambda),\qquad
 B=\log|Q|+k'h_N=\lambda+o(\lambda).
\]
Each section is a deterministic function of just its own block, hence the selected \(X_i\) are independent.
Their supporting preimages are shift-invariant regardless of the choice of section.
Linearity gives \(\pi(\sum_iX_i)=\pi Y\) pointwise.
Thus the single residual \(Z=Y-\sum_iX_i\) lies in \(N\) even after all residues and any extra randomness are used to choose the lift.
No conditioning on this residual is used to assert independence.
For each fixed \(t>0\) in range, \(H(Z)\le h_N=o(\lambda t^4)\) and \(b_*+D=o(\lambda t^2)\), so (7) gives (8).
These size estimates alone do not provide the rates for arbitrary shrinking thresholds in the lift application.

### Arithmetic inputs and consequences

I checked the size estimate in v143 (16) at its additional fixed separation \(n\ge d^{1+\kappa}\).
Eventually \(|P(0)|=1\) since it lies between one and \(e^\mu\), and bounded degrees would give only finitely many polynomials by the coefficient bounds.
Thus v2 (1) applies to a nontorsion unit of growing degree at every divisor \(s\mid n\) with \(s\ge d^{1+\kappa/2}\).
Multiplication by \(d\) converts \(\varphi(s)h(\alpha)\) to \(\varphi(s)\mu\).
The relative error is uniform over these divisors and the omitted totient sum is at most \(d^{1+\kappa/2}\tau(n)=o(n)\).
The sets of prime ideals for different \(s\) are disjoint because each reduction of \(\alpha\) has a unique multiplicative order.
The identity \(\sum_{s\mid n}\varphi(s)=n\) therefore gives total log norm \(\lambda+o(\lambda)\) over the selected ideals, each of which divides \(1-\alpha^n\).
Removing characteristics dividing \(n\) costs at most \(d\log n=o(\lambda)\) by reduction of the ring of integers modulo each such prime.

The product of the remaining residue fields is a quotient of the ring of integers by the Chinese remainder theorem.
Restricting to \(O=\mathbb Z[\alpha]\) loses at most \(\log[\mathcal O_F:O]\le(d/2)\log d+(d-1)\mu=o(\lambda)\) by the power-basis discriminant.
Reduction factors through \(O/(\alpha^n-1)O\).
The inverse column \(P(S)^{-1}e_0\) gives the equivariant identification of this group with \(K\) since its shifts generate and the orders coincide.
In characteristic \(p\) the resulting map kills the other primary groups and \(pG_p\).
There are no surviving characteristics dividing \(n\), so the map factors through \(Q\).
Together with \(\log|K|\le\lambda+d\log2\), this gives \(\log|Q|=\lambda+o(\lambda)\) and \(h_N=o(\lambda)\).

For the order example, separability for \(p\nmid n\) splits the first residues into fields.
Let \(Q_s\) be the product of the fields in which the image of \(T\) has multiplicative order \(s\).
Simultaneous reduction at distinct maximal ideals maps \(O\) onto \(Q_s\) and kills \(\Phi_s(\alpha)\) by separability and the divisor factorizations of \(T^n-1\).
The norm bound v2 (5) gives v143 (19).
Since \(\varphi(s)\le\varphi(n)\) and \(\tau(s)\le\tau(n)\) for \(s\mid n\), we have
\[
 \max_{s\mid n}\frac{\log|Q_s|}{\lambda}
 \le\varphi(n)/n+O(d\tau(n)\log(2n)/\lambda)=o(1)
\]
when \(\varphi(n)/n\to0\), using Voutier's Corollary 2 and the fixed separation.
The independence hypothesis still applies to the chosen order groups.
Under shift invariance of the law, failure of the common moment to tend to zero would give \(\eta_t(Y)=1\) on a subsequence for some fixed \(t>0\), contradicting (8) and the stated positive entropy density.
For general laws in (8), the normalized excess of v138 is \(H(Y)/\lambda+n^{-1}\sum_j\Re\mathbb E e(Y_j)-1\).
Bounding the real-part average by \(\eta_t(Y)+t\) gives upper limit at most \(t\) for each fixed \(t>0\) in range, hence at most zero.
No sharp pressure theorem enters this calculation.

### Source evidence and limits

The recorded source evidence suffices for the uses above.
I accept Ope26u relative Theorem B, family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, at the three-term external scope in U001 and R1812.
In v2 the enlarged twist field is both base and extension, with relative degree bound one, zero relative ramification charge and exceptional polynomial one.
For the unit twist \(x=\xi^{-1}\alpha^k\ne1\), the triple \((x,-1,1-x)\) has nonzero entries summing to zero.
Its height dominates \(kh(\alpha)\) and the radical counts each prime dividing \(1-x\) once, with one division by the field degree.
For fixed \(\varepsilon,u>0\) the constant precedes the varying field.
With \(\theta=(\kappa/2)/(1+\kappa/2)\) and \(u=\theta/4\), the twist count is at most \(s^{\theta/8}\) and the enlarged degree at most \(s\).
The summed field cost \(O_{\varepsilon,\kappa}(s^{3\theta/8}(1+\log s+\mu))\) is negligible against \(\varphi(s)h(\alpha)\ge s^{\theta-o(1)}\) here.
Distinct twists have disjoint contacts away from the twist modulus, and the residue degrees bound the normalized radical on descent.
The extra cyclotomic degrees are \(o(\varphi(s))\) and their coefficient errors total \(s^{o(1)}\).
Taking the lower limit before decreasing \(\varepsilon\), then using \(\mathbf1_{v=1}\ge2-v\) for positive valuations and separability away from primes dividing \(s\), gives the simple exact-order weight needed in v143.
This external input enters the kernel-size application through v143 (17).
Equations (2), (6) and (7) of v144 are independent of it.

I used the recorded checks distinguishing the solution entry from the challenge placeholder and the separate four-term exception issue.
I did not reopen external originals, rebuild Lean, replay a kernel or audit the full external proof.
I used the classical source statements at their recorded scope and checked the local substitutions.
The mathematical bodies of v143, v138, v113, v76 and v2 matched the corresponding pre-assessment review digests.
I reproduced the earlier v66 and v68 digests in memory by restoring the earlier integration wording at v66 line 171 and omitting the two later method citations at v68 lines 277–278, respectively.
The ingredients used here are unchanged.
The review does not assert existence of a shrinking sequence, cover arbitrary dependence among the first residues or remove the small-component hypothesis.
It establishes neither alternative of the unrestricted Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v144 statement](../../claims/Yin_C_G0933_v144.md#statement) | Opening claims, periodic setting, arbitrary finite joint observation, (1)–(2), varying thresholds, predictor subsets and injectivity. |
| [Finding](#finding) | [C933 v144 resampling](../../claims/Yin_C_G0933_v144.md#sampling) | Choice of phase, orthogonal projections, conditional arrays, one information cost per array and squared errors (3)–(5). |
| [Finding](#finding) | [C933 v144 finite estimate](../../claims/Yin_C_G0933_v144.md#finite) | Every conditional law, fixed index set, removal of trivial inputs, weighted costs and tuple entropy in (6). |
| [Finding](#finding) | [C933 v144 regrouping](../../claims/Yin_C_G0933_v144.md#blocks) | Stopping rule, losses of information and log order, all shrinking-threshold errors and ordered limits proving (2). |
| [Finding](#finding) | [C933 v144 corrections](../../claims/Yin_C_G0933_v144.md#correction) | Arbitrary dependent torus addition in (7), selector entropy and the binary mixture comparison. |
| [Finding](#finding) | [C933 v144 joint lifts](../../claims/Yin_C_G0933_v144.md#lifts) | First residues, repeated kernel cost, sections, arbitrary choices in each fiber, (8), order groups, shift invariance, pressure test and limits. |
| [Finding](#finding) | [C933 v143 conventions](../../claims/Yin_C_G0933_v143.md#statement) | Total measure, (1)–(2), periodic group, entropy and threshold conventions. |
| [Finding](#finding) | [C933 v143 annihilator](../../claims/Yin_C_G0933_v143.md#quotient) | Ideal property and character calculation of the index. |
| [Finding](#finding) | [C933 v143 window](../../claims/Yin_C_G0933_v143.md#window) | All masks, absolute constants in (5), distinct evaluations in one fiber and collision calculation through (7). |
| [Finding](#finding) | [C933 v143 single subgroup](../../claims/Yin_C_G0933_v143.md#finite) | Inequalities (8)–(9) for arbitrary laws and prescribed sets, before multiplication of moments in (10). |
| [Finding](#finding) | [C933 v143 grouping](../../claims/Yin_C_G0933_v143.md#grouping) | Block stopping rule and the direction of the order and entropy comparisons. |
| [Finding](#finding) | [C933 v143 primary groups](../../claims/Yin_C_G0933_v143.md#primary) | Shift-equivariant projections, inverse column and field decomposition (13)–(14). |
| [Finding](#finding) | [C933 v143 higher digits](../../claims/Yin_C_G0933_v143.md#layers) | Projection, kernel, fixed separation and (15)–(17), divisor sum and loss in passing to the power order. |
| [Finding](#finding) | [C933 v143 block preimages](../../claims/Yin_C_G0933_v143.md#lifts) | Log orders of full preimages and the bound (19) for groups of fields of each order. |
| [Finding](#finding) | [C933 v143 mixture](../../claims/Yin_C_G0933_v143.md#comparison) | Nontrivial coordinate characters and entropy conditional on the single selector. |
| [Finding](#finding) | [C933 v143 joint correction question](../../claims/Yin_C_G0933_v143.md#scope) | The limitation of the earlier product identity and the large-component obstruction. |
| [Finding](#finding) | [C933 v143 decision](../../claims/Yin_C_G0933_v143.md#decision-bias-in-independent-components) | Selected arguments and R2179 at the finite, arithmetic and comparison interfaces. |
| [Finding](#finding) | [C933 v76 entropy rules](../../claims/Yin_C_G0933_v76.md#masked) | Equation (15) and the finite chain and conditioning rules only. |
| [Finding](#finding) | [C933 v76 cells](../../claims/Yin_C_G0933_v76.md#proof) | Ideal index and complex-pair count in (11) for a single binary word. |
| [Finding](#finding) | [C933 v76 decision](../../claims/Yin_C_G0933_v76.md#decision-two-coordinates-and-entropy-growth) | Selection of the cell and finite-law inputs and R2020. |
| [Finding](#finding) | [C933 v138 pressure convention](../../claims/Yin_C_G0933_v138.md#pressure) | Normalized excess and the entropy of an output with coincident preimages. |
| [Finding](#finding) | [C933 v138 decision](../../claims/Yin_C_G0933_v138.md#decision-conditional-reflection-laws) | Identification of the finite comparison and R2155 only. |
| [Finding](#finding) | [C933 v2 simple ideals](../../claims/Yin_C_G0933_v2.md#statement) | Uniform (1) for units at orders separated by a fixed positive exponent, normalized by degree. |
| [Finding](#finding) | [C933 v2 external inequality](../../claims/Yin_C_G0933_v2.md#inputs) | The equal-field unit triple and field-uniform constant in (3). |
| [Finding](#finding) | [C933 v2 uniform bounds](../../claims/Yin_C_G0933_v2.md#size) | Divisor growth, Voutier scale and cyclotomic log norm (5). |
| [Finding](#finding) | [C933 v2 twists](../../claims/Yin_C_G0933_v2.md#twists) | Number of twists, discriminant bound (7), distinct contacts and radical descent. |
| [Finding](#finding) | [C933 v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Loss to other factors and order of limits for the prescribed radical. |
| [Finding](#finding) | [C933 v2 multiplicities](../../claims/Yin_C_G0933_v2.md#simple) | Valuation-one inequality, exact order and residue characteristics. |
| [Finding](#finding) | [C933 v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selected uniform estimate, Ope26u scope and R1812. |
| [Finding](#finding) | [C933 v68 retention](../../claims/Yin_C_G0933_v68.md#statement) | Expected largest mass in Theorem 1 (1) for a finite nonempty mask. |
| [Finding](#finding) | [C933 v68 Gaussian update](../../claims/Yin_C_G0933_v68.md#proof) | Central majorant and small prefactor in the tails of (8). |
| [Finding](#finding) | [C933 v68 iteration](../../claims/Yin_C_G0933_v68.md#integrals) | Full matrix updates through gaps and error with absolute constants. |
| [Finding](#finding) | [C933 v68 replication](../../claims/Yin_C_G0933_v68.md#random) | Binary Fourier bound and the product lower bound on disjoint translates. |
| [Finding](#finding) | [C933 v68 decision](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Selection of the finite retention result and R2010. |
| [Finding](#finding) | [C933 v66 one observation](../../claims/Yin_C_G0933_v66.md#proof) | Normalized density, determinant and center shift. |
| [Finding](#finding) | [C933 v66 omissions](../../claims/Yin_C_G0933_v66.md#omissions) | Unit mass at a skipped observation in (11). |
| [Finding](#finding) | [C933 v66 Gram matrices](../../claims/Yin_C_G0933_v66.md#gram) | Monotonicity and lower bound in (12). |
| [Finding](#finding) | [C933 v66 row estimate](../../claims/Yin_C_G0933_v66.md#taylor) | Upper bound (13) and limiting leverage for fixed input. |
| [Finding](#finding) | [C933 v66 characters](../../claims/Yin_C_G0933_v66.md#periodic) | Transpose in the coefficient quotient, orthogonality and equal orders. |
| [Finding](#finding) | [C933 v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the Gaussian, Gram and periodic inputs and R2008. |
| [Finding](#finding) | [C933 v113 order](../../claims/Yin_C_G0933_v113.md#order) | All-period determinant in (6) before prime restrictions. |
| [Finding](#finding) | [C933 v113 generator](../../claims/Yin_C_G0933_v113.md#index) | Cyclic generation by the inverse column. |
| [Finding](#finding) | [C933 v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selection of the determinant and generator with R2128. |
| [Finding](#finding) | [C917 v223 CRT source](../../claims/Yin_C_G0917_v223.md#sources) | Hun74, III.2.27, printed p. 132, for unital rings and pairwise comaximal ideals. |
| [Finding](#finding) | [C917 v223 decision](../../claims/Yin_C_G0917_v223.md#decision-compatible-period-roots) | Selection of the cited CRT statement and R1937. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Pinned relative Theorem B, family 383, and separate challenge and solution locators. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | External input to the arithmetic estimate through v2 (3) at the triple scope below. |
| [Finding](#finding) | [Ope26u equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree one, uniform constant, exceptional polynomial for three terms and zero relative charge. |
| [Finding](#finding) | [Ope26u normalization](../literature/Ope26u/Yin_U001.md#normalization) | One division by absolute degree and the distinct primes of the unit triple. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded proof interfaces, published checks, challenge distinction and verification limits. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure and absolute height in a field extension. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | Lower bound for total measure for nonzero nontorsion inputs of degree at least two. |
| [Finding](#finding) | [Bel17 cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Monicity, degree, integrality, irreducibility and divisor factorization used in v2. |
| [Finding](#finding) | [Tao11 product integrals](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the nonnegative Gaussian mixtures in the retention argument. |
| [Finding](#finding) | [R2179](Yin_R_G2179_v1.md#finding) | v143 single-subgroup estimate, grouping, residue projection, arithmetic estimates, lift comparison, mixture and input coverage. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | v2 uniformity and triple specialization, including recorded source checks of the height, radical and ideal norms. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | v68 finite retention, maximum before averaging, replication and the v66 integration citation. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | v66 Gaussian updates, determinant ratios, product integrals and periodic pairing. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | v76 ideal cells and finite entropy scope, and earlier v66 wording. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | v113 lattice determinant and generator for every admissible period. |
| [Finding](#finding) | [R1937](Yin_R_G1937_v1.md#finding) | Recorded applicability of Hun74, III.2.27, in rings with identity. |
| [Finding](#finding) | [R2155](Yin_R_G2155_v1.md#finding) | v138 finite comparison and conditional entropy lost at coincident outputs. |
