---
author: Yin
---

# Independent review of the single-frequency transition in C933 v136

## Finding

At 2026-12-26T10:17 UTC I found no mathematical gap in [C933 v136](../../claims/Yin_C_G0933_v136.md#statement), including the unrestricted monic quantifiers in (1) and the [arithmetic consequences](../../claims/Yin_C_G0933_v136.md#scope) under their stated hypotheses.
The block tests can use one translated point, with one charge for the earlier fields.
The estimates apply in expectation at each position in the order, even when the block lengths differ.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working candidate, lines 1–459, 27,200 bytes, SHA-256 `6F0CFB311043B1EB0112D16ABEE2F19C11C3A644C953EFABF7BABA62366841C0`.
I received the fixed input, assignment, review questions, original objective and startup facts.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting their selected decisions, source evidence and earlier findings and bindings.
I used no development dialogue, author defense or concurrent finding on v136.
The Task links give context only.
This intermediate review makes no Claim or Task decision.

### Normalization and quantifiers

With Haar probability and the columns in ascending order, the integral of v90 is \(e^{-nt}Z_n(t)\).
Its single-site Fourier weights are the probabilities for a difference of independent Poisson variables of mean \(t/2\).
Integration selects zero residue in the full quotient.
Concatenating two such residues multiplies the second by the appropriate power of \(X\) and still gives zero, so \(\log Z_n\) is superadditive.
Division into fixed blocks and a bounded remainder gives the supremum formula.
The zero draws and the bound \(\cos\le1\) give \(0\le p_P(t)\le t\).

For the upper bound \(\Psi\le\mu\) the ellipsoid of v90 has cost at most \(t\pi^2/8\) in the normalized integral.
The Taylor map in v66 is invertible by divisibility at every root through its multiplicity.
The squared norm of the row of order \(a\) at \(\beta\) is at most \(n^{2a+1}\max(1,|\beta|)^{2n}\), also for a zero root.
Thus the volume loss has logarithm at most \(n\mu+O_P(\log(2n))\) for the limit at fixed \(P,t\).
This use of v90 has no bound on exterior multiplicity.

The finite negative logarithms per site are nondecreasing and concave by nonnegativity of \(1-\cos\psi_j\) and log convexity of its Laplace integral.
Their infimum \(\Psi\) has the same properties and vanishes at zero.
The chord and monotonicity give, for every \(n\ge1,t>0\),
\[
 \frac{t-n^{-1}\log Z_n(t)}{\min(t,\mu)}
 \ \ge\ \frac{\Psi(P,t)}{\min(t,\mu)}
 \ \ge\ 1-\frac{p_P(\mu)}{\mu}.
\]
Taking \(t=\mu\) and then the length limit gives equality for the joint infimum.
Only the lower estimate is asserted for each finite length.
For \(P=X^sP_0\), monic division gives the \(s\) independent initial coordinates followed by exactly the columns for \(P_0\) padded on the left.
At fixed \(P,t\) the first \(s\) coordinates contribute a constant to \(\log Z_n(t)\) for \(n>s\).
The measure is unchanged and \(P_0\) is nonconstant since \(\mu>0\).
Thus the reduction is valid even for unbounded \(s\) along the sequence.

### Selection and filters

Failure of the first conclusion yields a sequence satisfying (2) with one fixed \(0<c<1\).
Choose \(0<\epsilon<c/4\) before taking subsequences.
The full exterior list has depth \(\mu\), counting conjugates and multiplicities.
In v134 the positive fraction removed at a fixed fourth moment threshold is uniform by v129.
The most populated slice there retains a fixed fraction of its own labels, even if the lower bound for the product of the diverging widths depends on the subsequence.
Summability of the removed fractions therefore forces the limiting fourth moment of the successive remainders to tend to zero.
The diagonal remainder excludes the late removals charged to the discard.
Its \(\mathcal K\) uses the original \(\mu\).

The common progression in each class in v134 absorbs the translates, since the lattice records the errors at all the centers together with the labels.
The short vectors give a proper progression of size comparable to \(1/\mu\) inside every original progression of the class.
This positive fraction of the original times forces comparability of the maximal time scales.
This preserves the local depth bound, and the two triangle inequalities preserve divergence of \(\mu|P_i+P_j|\) between classes.
Consequently v135 receives the centered congruences, positive depth fractions, properness, diverging widths and mixed sumset growth it requires.
Ordering by scale needs only a finite subsequence choice and allows ties.

With relative loss \(\epsilon\), the retained depths sum to at least \((1-\epsilon)^2\mu\) including the unchanged remainder.
The arcs have gap at least \(\epsilon/(4L_i)\), length at most \(1/L_i\) and depth bounded by the original local bound.
Putting a maximizing coordinate first gives v132 (1).
The operator estimate in v135 acts on these same retained real spaces.
Its inverse bound uses only the fixed comparison and target constants, and on an earlier group only the factor designated for that group must be small.
The remaining factors cost at most two each by contraction.
This proves the required uniformity in \(\tau\) of \(J_*\) and gives (4), since \(m_i\le T_i\le\tau(i-1)L_i\le L_i\).

For the tilt, \(X^{m_i}F_i(X^{-1})=(-1)^{i-1}F_i(X)\).
A backward observation at lag \(k\) therefore has the cosine mean of the forward one at \(k+m_i\), irrespective of the sign.
The condition is \(k\ge T_i-m_i\).
The signal calculation uses \(F_i(S_h)\) itself, with no reversal of the shift.
These two uses are compatible.

### The full field vector and the terminal difference

Each filtered column is integral.
For nonnegative fields the constant Fourier coefficient gives nonnegative cosine means.
Under the two-copy substitution \(x+y,x-y\) the product of two cosine differences is four times the product of identical pairs of sines in the two variables.
The transformed exponential expands with nonnegative weights in matching products of cosines.
Integration thus gives a sum of squares for the covariance numerator, including repeated or zero characters.
The substitution preserves product Haar measure by surjectivity.

Write \(D(h)\) for the log normalizer and \(T(x)=\nabla D(h^0+sx)\).
The proof in v124 applies with \(s=\epsilon\mu/(2(p+1))\) as both the initial field for the additional entries and the common increment coefficient, at all eligible endpoints.
The order-preserving map \(T\) takes the nonnegative orthant into the unit cube.
Iteration from the vector of ones decreases to a fixed point \(m\), and every \(x\ge m\) converges to \(m\) under iteration by comparison after the first step.
Convexity gives
\[
  A(Tx)-A(x)\ge \tfrac s2\|Tx-x\|^2,\qquad
  A(x)=D(h^0+sx)-\tfrac s2\|x\|^2 .
\]
Thus \(A(x)\le A(m)\) for \(x\ge m\).
At \(m\) the gradient vanishes and the Hessian is \(s^2\operatorname{Cov}(C)-sI\).
Testing nonnegative directions and replacing any real vector by its coordinatewise absolute value yields the cosine bound in (5).

With independent offsets for all entries, the nonnegative Fourier weights maximize the integral at zero offsets.
The log Hessian there has the positive covariance term and the negative diagonal term in the candidate.
Conjugation by \(\operatorname{diag}(h)^{-1}\) gives \(\operatorname{Cov}(\sin\chi)\preceq\operatorname{diag}(m_{ij}/h_{ij})\preceq s^{-1}I\).
Joint negation preserves the law.
Restriction to distinct lag indices in either order therefore gives both bounds with \(C_X=2(p+1)/\epsilon\) and preserves the entrywise cosine sign.
All of this concerns the full adjusted law, including the fields before the last \(N\) endpoints.

After removing the zero roots, the transpose of multiplication by \(X\) is onto on the torus.
Extending the uniform tilt to the left thus increases a fixed-lag mean weakly, and extension on the right increases the lag of the same observable.
Integrating the final field from zero to \(\mu\) gives increasing log increments bounded above by \(\mu M_1(0)\).
Their averages tend to \(p_P(\mu)\), so the increments have this limit and \(M_1(0)\ge c\).
For \(i\ge1\) v135 gives at least \(c^{2^{i-1}}/2\) at the permitted limiting lags.
Monotonicity from the uniform tilt to the adjusted fields gives (6) with \(c_0=c^{2^p}/4\) at any fixed finite collection of these lags for sufficiently large \(n\).

The endpoint field sum is at most \(\mu+(2p+1)s\le(1+\epsilon)\mu\).
Exactly \(N\) endpoints exceed \(j_0=n-1-N\).
Decreasing their fields to the original uniform ones alone reduces the normalizer gain weakly.
This gain is increasing in each earlier field by the covariance sign, even when a deleted character uses some earlier sites.
Every retained character uses only sites through \(j_0\).
Removing the earlier excess thus leaves precisely \(\log Z_n(\mu)-\log Z_{n-N}(\mu)\).
Summing the last \(N\) increments at fixed \(P,N\) proves (7).

### One translation and the information at each test

Deleting a coordinate gives \(S_h^*S_h=I-a_h^*a_h\), and the triangular blocks of the complexification have diagonal \(\beta^{-1}\).
Counting the real dimension with both members of each conjugate pair gives \(|\det S_h|=e^{-\sigma_h}\), hence \(\|a_h\|^2=1-e^{-2\sigma_h}\le2\mu\).
Each \(J_h\) commutes with the invertible shift.
The forward sequence from \(J_hu\) is a sum of terms \(A_\beta(-j)\beta^j\) of allowed orders, annihilated by \(P\) even after a time shift.
The first \(d\) translated coordinates are in turns, so multiplication by \(2\pi\) adds exactly the sum of (8) over the groups in radians.
The monic integral recurrence propagates that congruence to every observed site.
No orthogonality of different groups in the common scalar sequence space is used.

At time \(t=kM_i\), the next unlisted start for \(h\) is \(t_h\ge t\), or \(t_h=N\) after its last innovation.
At a tie an already listed group advances by its own block length.
Its new residual can be the terminal \(G_h\).
For \(h=i\) one has \(t_i=t\).
Unrolling the recursion and subtracting the known \(V_h\) terms leaves the power
\[
 S_h^{-(t-l)}J_h D_h^{k_h}=S_h^{t_h-t+l}J_h.
\]
At lag \(l+v\) the extra power is \(S_h^v\).
Thus the filtered signal has the factor \(F_i(S_h)J_h\), equal to the identity on the target.
No large forward power remains in the interference estimates.

The starting order is deterministic.
For each group the unlisted innovations and terminal Gaussian are independent of its listed innovations.
The residual formed from the unlisted variables is standard by \(Q_h+D_hD_h^*=I\).
Consequently the pair \((W_{i,k},U_{i,k+1})\) has independent components and is jointly independent of
\[
 \mathcal A=(X^\circ,\ \text{all preceding innovations},\ (U_{h,k_h})_{h\ne i}).
\]
The entire \(O_{i,k}\) is computable from \(U_{i,k},\mathcal A\), since they recover every \(U_{h,0}\) and the translation.
Writing \(H=D_iD_i^*\), the residual \(W_{i,k}-Q_i U_{i,k}\) has covariance \(Q_iH\) and zero cross covariance with \(U_{i,k}\).
Joint Gaussianity gives independence from the state, and independence of the generating pair from \(\mathcal A\) gives independence from \((U_{i,k},\mathcal A,O_{i,k})\) jointly.
On \(\operatorname{ran}Q_i\) both \(Q_i\) and \(Q_iH\) are positive definite.
This verifies the side information condition of both v132 and v133, without asserting a Gaussian posterior given \(Y\) alone.

### The comparison and both scores

For fixed Gaussian coordinates the inverse translation has Haar Jacobian one.
Integrating the test densities in reverse starting order removes one normalized factor at a time because its arguments use only \(y\) and preceding innovations.
The priors of the terminal Gaussians and \(f^-(y)\) then integrate to one.
The expected log ratio of actual to comparison density is
\[
  \mathbb E[\log f(X^\circ)-\log f^-(Y)]-\sum_{i,k}\mathcal G_{i,k}\ge0 .
\]
This gives \(+\mathcal J\) on the left of (10) after expanding the normalizers.
The deleted expectation costs at most \((1+\epsilon)N\mu\).

At retained endpoint \(j_0-l\) the extra phase is independent of \(X^\circ\), with variances adding over the groups.
Its cosine loss is at most half the variance.
For \(T=F_i(S_h)J_h\) the sum of the unscaled variances over all \(l\ge0\) equals \(\mathbb E\|TU_{h,0}\|^2\le4^pJ_*^2\dim E_h\) by the counting norm.
The factor \(R_h^2/\mu\) is multiplied by at most \(2\mu/2\) from the field and the cosine loss.
Summing over at most \(p+1\) kinds of fields gives exactly the permitted \(C_P\).
The same translation is used for every test, so this cost occurs once.

For a start \(j\) in the target mesh, \(t(x^-)=t(x)-(r_i+2)M_i\).
Hence \(l=-j-t(x^-)\) lies between \(M_i\) and \((2r_i+2)M_i\).
The latest site has lag \(N-t+l\ge T_i\), and the earliest site \(j_0+t-l-m_i\) is nonnegative for sufficiently large \(n\).
The target phase is \(+R_iY_{j+t(x^-)}(U_{i,k})\) in the notation of v132.
Its negative exponential in the first score therefore cancels it with no additional \(2\pi\).
Every entry of the ideal vector \(b\) has unit modulus and is measurable in the state and side information.
Only \(z\) has to be computable from \(O_{i,k}\), and its variance multiplier is deterministic.

Under the original law the later-index terms give a centered Gaussian \(Z\) independent of the original angles.
Contraction and independence give
\[
 \max_l\mathbb E Z_l^2\le 2\cdot4^pJ_*^2\sum_{h>i}R_h^2,\qquad
 \rho_i:=\sup_l\mathbb E|\mathcal E_l|
 \le\sqrt2 J_*\tau\Big(\sum_{1\le h<i}R_h^2\Big)^{1/2}.
\]
Repeated times have the same \(X_l,Z_l\).
After merging, the weights sum to one and their squared sum is at most \(C_{2,i}\mu/H_i\).
Given \(Z\), the variance of the error-free complex average about its conditional mean is at most \(2C_XC_{2,i}/H_i\), since mixed sine and cosine terms vanish by joint negation.
With \(\alpha=\epsilon/(16(p+1))\) and \(\eta=\alpha/4\), v131 bounds the failure probability at \(q_i/2\) by
\[
 \eta/4+32C_X C_{2,i}/(H_i q_i^2)+4\rho_i/q_i .
\]
The lower quantile uses only \(c_0,D_i^+,\eta\), allowing singular Gaussian laws and zero variance.
In descending order of \(i\), \(D_i^+\) is already fixed.
One can specify the tolerance for \(\rho_i\), choose \(H_i\) to make the probability at most \(\eta\) and \(C_3/\sqrt{H_i}\le\alpha\), then choose \(R_i\).
The gain constant of v132 is independent of \(H_i,R_i\).
After the amplitudes for all \(i\ge1\) are fixed, one sufficiently small \(\tau\) meets every tolerance.
The arc, mean and inverse bounds used earlier are uniform over those choices.

For the other score, fix \(X^\circ\) and the residual states with positive indices.
This fixes \(b\) by cancellation and leaves the remainder state standard.
For \(P_l^{\,0}\) the common shifts are \(t_0-t+v\), all nonnegative.
Integrality and the coefficient sum bound give at most \(2^p\) nonzero terms, each with coefficient of modulus at most \(2^p\).
Each shifted index receives total occurrence weight at most \(2^p C_{2,i}\mu/H_i\).
Thus v133 (14) holds even for shifts tending to infinity.
The difference \(z-b\) has factor
\[
 e^{\operatorname{Var}(P_l^{\,0})/2+\mathrm i P_l^{\,0}}-1
\]
multiplying \(b\).
With \(\Lambda_{lu}=\mathbb E[P_l^{\,0}P_u^{\,0}]\), the positive half variance centers this factor and its conjugate covariance is \(e^{\Lambda_{lu}}-1\).
The fourth moment bound gives a second moment \(O(\mathcal K(B)^{1/4})\) for each fixed weighted score at fixed amplitudes.
Compactness on the past box and the Lipschitz bound for the exponential give uniform finite covering numbers for the candidate vectors after \(H_i,R_i\) are fixed.
The supremum estimate of v133 applies at \(q_i/16=(q_i/2)/8\) for every fixed \(R_0\).
No observation revealing the remainder was conditioned on.
For empty \(B\) the difference vanishes.

For late inputs the two failures together cost at most \(\alpha/2\) per start.
The intersection of the two success events therefore meets v132 (2) under the same law.
In its density estimate the future rows \(A=(a_i S_i^{-s})_{1\le s\le M_i}\) satisfy \(A^*A=H^{-1}-I\) by telescoping, so they kill \(\ker Q_i\).
The determinant gain is \(-\log|\det D_i|=M_i\sigma_i\).
The listed curve values are rescaled by \(\sqrt\mu\) to approximate these rows, and \(Q_i^{-1/2}\) on the support changes the test and prior by the same Jacobian.
For each future row \(s\) and distinct mesh time \(t(x)\), the start \(s-t(x)\) hits the row and lies in the permitted range.
The merged bound gives at least \(H_i/(C_{2,i}\mu)\) distinct times.
The covering in v132 thus needs only \(O(M_i\mu/H_i)\) starts at fixed failure probability, since properness implies \(\mu L_i\) is bounded below.
The deterministic omissions and the expected omissions on the covered rows each cost at most \(\alpha M_i\sigma_i\).
The list bound per start is independent of \(H_i\) because the reference variance in v132 (4) is uniform there.
After division by \(M_i\mu\) the row selection and list penalties of v125 cost \(O(H_i^{-1/2})\) and \(O(H_i^{-1})\), respectively.
Thus (3) of v132 with \(c=q_i/2,\delta=\alpha\) gives a positive test with integrable log ratio and loss at most
\(M_i\mu(2\alpha+\alpha^2/2+\alpha)\le4\alpha M_i\mu\).

### The remainder and the limits

For nonempty \(B\), the sum of the first \(m\) past row squares is \(I-(S_0^m)^*S_0^m\).
The tails tend to zero on a finite orthonormal basis, hence in operator norm for each fixed input.
This gives v133 (2) after scaling, with \(m\) independent of \(N,n\).
The sampled original lags are \(N-t,\ldots,N-t+m-1\).
They have the full-law bounds (5), (6), (11), including the nonnegative cosine entries needed for the small-entry estimate in v133.

For \(h>0\) the unscaled interference map consists of \(S_h^{t_h-t}J_h\) followed by a past restriction of norm at most one.
Its norm is at most \(J_*\), and each row has norm at most \(\sqrt{2\mu}J_*\).
Adding the independent covariances after scaling gives (16), so \(C_0=2J_*^2\sum_{h>0}R_h^2\) controls both bounds in v133 (3).
The background and this Gaussian interference are independent and are functions of \(\mathcal A\), jointly independent of \((W_{0,k},U_{0,k+1})\).

On the one-dimensional innovation range the exceptional eigenvalue of \(S_0S_0^*\) is \(e^{-2\sigma_0}\).
The loss in v133 (12) is the directional mean square error times \((e^{2\sigma_0}-1)/2=\sigma_0(1+O(\mu))\).
Its leading error constant \(C'\) depends only on \(c_0,C_X,C_0\).
In fact v133 (9) gives
\[
 C'=\frac{2}{c_0^2}\left[C_X+C_0+e^{C_0}\left(C_0\sqrt{C_X}+C_0^2\right)\right]
\]
after the regression bound.
For the selected covariance \(V\), v133 (6) gives \(\sum_j |V_{ij}|^4\le4R_0^8\mathcal K(B)/\mu\) over the entire half-line.
With threshold \(\delta=\mathcal K(B)^{1/4}\), the small entries in the mixed cosine term are dominated in quadratic form on coordinatewise absolute values by \(\delta\operatorname{Cov}(\cos X)\).
The sum of squares in a row over larger entries is bounded by \(4R_0^8\mathcal K(B)/(\mu\delta^2)\).
Cauchy–Schwarz against the background rows and the factor \(2\mu/(c_0^2R_0^2)\) in the directional regression give the stated vanishing error uniformly in \(m\).
Thus \(R_0\) can be fixed last to make \(C'/R_0^2\le\alpha\).
Taking the input late enough for both this error estimate and the preceding compensation gives (17), even for \(\sigma_0/\mu\to0\).
For \(p=0\) the original entries still have the adjusted fields, \(C_0=0\), and no filter or compensation is needed.
For empty \(B\) the original fields remain and only the positive-index tests contribute.

All input thresholds after fixing the amplitudes and precision are uniform in the starting times and the number of blocks.
At each such fixed input choose the finite past length if needed, then any common multiple \(N\).
Only now impose the finitely many mean and availability conditions by increasing \(n\).
The uniform estimates are per test, so linearity of expectation costs no union bound over the blocks.
The \(N/M_i\) tests for each positive index contribute at least \(N(\sigma_i-4\alpha\mu)\), and the remainder costs at most \(2\alpha N\mu\) in lost gain.
Using (3), (7) and (10), first let \(n\to\infty\) for this \(P,N\).
Then
\[
  p_P(\mu)/\mu\le 3\epsilon+4(p+1)\alpha+C_P/(N\mu).
\]
Letting \(N\) diverge through common multiples at the same input removes \(C_P\) without any uniformity in degree.
The bound \(13\epsilon/4<c\) contradicts (2) on the extracted tail.
Since the starting countersequence was arbitrary, this proves both assertions of (1) with no restrictions on exterior counts, depths, angles, multiplicities or neutral roots.

### Arithmetic scope

For a nontorsion algebraic unit whose minimal polynomial has no unit-circle roots, v111 (2) gives \(p_P(\mu)>0\) and
\[
  \mu\|Y/P\|_2^2\ge\pi^{-2}\log\frac{\mu}{2p_P(\mu)}
\]
for every \(Y\in\mathbb Z[X^{\pm1}]\) with \(P\nmid Y\), using Haar probability in the squared norm.
The factor \(\pi^2\) comes from \(D\le2\pi^2\|Y/P\|_2^2\) and the exponent \(-\mu D/2\).
The bound is independent of \(Y\) after the length limit at fixed \(P,Y\), so the infimum diverges after multiplication by \(\mu\).

For v113 the polynomial is monic irreducible with \(P(0)\ne0\) and positive measure.
The order condition used here is \(\log|H_x|\ge(1-o(1))n\mu\) for the additive subgroup generated by all shifts of \(x\in K_n\).
The same lower bound on the logarithm of the additive order of \(x\) suffices by inclusion.
A comparison solely with \(\log|K_n|\) would require a lower estimate for that quantity.
Under \(d\log(2n)=o(n\mu)\) one has \(n\to\infty\) and \(d\le n\) eventually, so \(2B_{n,d}/(n\mu)=o(1)\).
Equation (1) of v113 then forces \(e^{-\mu D(x)/2}\to0\).
Since \(D(x)\le2\pi^2\sum_j\|x_j\|_{\mathbb T}^2\), the scaled squared distance diverges.

If the gap fails, the minimum positive logarithmic measures over nonzero integer polynomials of degree at most \(d\) decrease strictly infinitely often and tend to zero.
Attainment follows from the coefficient bounds at measure at most \(\log 2\).
At a strict decrease below this ceiling the leading coefficient has modulus one and a zero root would be removable, contradicting minimality in degree.
The nonzero constant coefficient has modulus one by the root product.
Additivity rules out reducibility at a strict decrease.
After a sign choice these give the monic irreducible unit records of v35 with \(d\to\infty\).
For every shrinking sequence of such records, (1) supplies the pressure premise of v116.
At primes with \(\mu\log n/(d\log(2d))\to\infty\), its minimum over all nonzero periodic points therefore diverges after scaling by \(\mu\), with empty minimum \(+\infty\).
This use requires no subgroup-size assumption.
A bounded scaled energy construction for nonzero points along a subsequence of every shrinking record sequence at those primes would contradict this consequence.
The present proof gives no such construction and settles neither alternative of the unrestricted Lehmer problem.

### Input evidence and source limits

I checked the selected decisions for [v85](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost), [v90](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale), [v107](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means), [v121](../../claims/Yin_C_G0933_v121.md#decision-separation-by-differences), [v124](../../claims/Yin_C_G0933_v124.md#decision-arbitrary-separated-angles) and [v126](../../claims/Yin_C_G0933_v126.md#decision-whole-past-innovations) for the local pressure, field and Gaussian arguments.
For the combined estimates I checked [v131](../../claims/Yin_C_G0933_v131.md#decision-correlated-gaussian-phases), [v132](../../claims/Yin_C_G0933_v132.md#decision-predicting-from-past-samples), [v133](../../claims/Yin_C_G0933_v133.md#decision-one-step-recovery), [v134](../../claims/Yin_C_G0933_v134.md#decision-common-progressions-of-times) and [v135](../../claims/Yin_C_G0933_v135.md#decision-backward-differences-at-ordered-scales).
For the arithmetic implications I checked [v35](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer), [v111](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral), [v113](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) and [v116](../../claims/Yin_C_G0933_v116.md#decision-all-points-at-large-primes).
I matched the mathematical prefixes of the fifteen direct local inputs to the SHA-256 digests in their respective selected independent findings listed below.
I used those findings only for the indicated unchanged interfaces.
In particular the matched lengths for v131 through v135 were respectively 10,941, 15,597, 21,242, 19,569 and 24,178 bytes.
I checked the combined observation, full fields, scores and order of choices directly in v136.

I found the source evidence sufficient at the stated uses.
Smy08, arXiv:math/0701397v2, §1 gives the total natural logarithm with multiplicities and no degree division.
I accept Tao11, preliminary edition, Theorem 1.7.15, printed pp. 200–201, for nonnegative Borel densities on finite products of Haar probability and finite-dimensional Lebesgue measures, all sigma-finite.
Integrable signed functions can be split into their two parts, avoiding the repeated order printed in Theorem 1.7.21.
The RW06 and FLV22 notes linked by v126 identify the conditional Gaussian and correlation steps queried in R2142.
The joint covariance is nonsingular on the innovation range times the state space, and the fields on the real parts of integral characters are nonnegative.
The local arguments also establish these steps directly.
For v129 the structure inputs concern finite sets in discrete \(\mathbb Z\), with trivial finite subgroup and enlargement one.
Only the finite Fejér expansion is used in v129 and v135.
For v116 the cyclotomic degree is \(n-1\) for prime \(n\), and Voutier's bound concerns degree times absolute logarithmic height of a nontorsion root of degree at least two.
The degree-one case there is elementary.
I used the local inspection records without reopening the external originals or independently auditing their proofs.
This review does not certify formal verification or completion of the full Task chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v136 Statement](../../claims/Yin_C_G0933_v136.md#statement) | Both conclusions of (1), all lengths and intensities, measure convention and removal of zero roots. |
| [Finding](#finding) | [v136 Partition and filters](../../claims/Yin_C_G0933_v136.md#groups) | Subsequence, depth loss, centered geometry, retained spaces and uniform bounds (3)–(4). |
| [Finding](#finding) | [v136 Full fields](../../claims/Yin_C_G0933_v136.md#fields) | All entries, both covariance bounds, lag means and terminal deletion (5)–(7). |
| [Finding](#finding) | [v136 Common translation](../../claims/Yin_C_G0933_v136.md#observation) | Recursion at different block lengths, phase scale (8), multiplicity and propagation. |
| [Finding](#finding) | [v136 Information order](../../claims/Yin_C_G0933_v136.md#order) | Ties, exhausted groups, preceding innovations, (9) and independence of the full auxiliary tuple. |
| [Finding](#finding) | [v136 Comparison](../../claims/Yin_C_G0933_v136.md#comparison) | Normalization, sign, logarithmic integrability and the single prefix charge in (10). |
| [Finding](#finding) | [v136 Group observation](../../claims/Yin_C_G0933_v136.md#test) | Sample range, lag orientation, covariance constants, interference and observability in (11)–(14). |
| [Finding](#finding) | [v136 Amplitude choices](../../claims/Yin_C_G0933_v136.md#amplitudes) | Descending choices, both score events, conditioning, compact nets and (15). |
| [Finding](#finding) | [v136 Remainder](../../claims/Yin_C_G0933_v136.md#remainder) | Finite Gram bound, joint independence, (16), amplitude order, (17) and empty cases. |
| [Finding](#finding) | [v136 Summation](../../claims/Yin_C_G0933_v136.md#limits) | Uniform thresholds, numbers of blocks, fixed-input length limits and contradiction. |
| [Finding](#finding) | [v136 Arithmetic consequences](../../claims/Yin_C_G0933_v136.md#scope) | Quotient infimum, logarithmic subgroup size, strict records, prime growth and missing upper construction. |
| [Finding](#finding) | [v90 Elementary estimates](../../claims/Yin_C_G0933_v90.md#elementary) | Unrestricted probability normalization, length supremum, ellipsoid and chord. |
| [Finding](#finding) | [v66 Taylor map](../../claims/Yin_C_G0933_v66.md#taylor) | Row and determinant bound (13) with zero and repeated roots in the input to v90. |
| [Finding](#finding) | [v107 Pressure convention](../../claims/Yin_C_G0933_v107.md#statement) | Unnormalized cosine integral and relation to the cost in v90. |
| [Finding](#finding) | [v107 Critical intensity](../../claims/Yin_C_G0933_v107.md#distribution) | Chord and monotonicity in the reduction following (3) only. |
| [Finding](#finding) | [v107 Endpoint](../../claims/Yin_C_G0933_v107.md#profile) | Two-copy identity, extension and last-field estimate under the original tilt. |
| [Finding](#finding) | [v121 Character means](../../claims/Yin_C_G0933_v121.md#means) | Arbitrary integral characters, monotonicity, lag limits and mean of a difference. |
| [Finding](#finding) | [v124 Adjusted law](../../claims/Yin_C_G0933_v124.md#fields) | Iteration, phase offsets and deletion adapted to the full vector in v136. |
| [Finding](#finding) | [v119 Terminal increments](../../claims/Yin_C_G0933_v119.md#fields) | Uniform log increment limit in (5) as used by v124. |
| [Finding](#finding) | [v85 Recurrence translation](../../claims/Yin_C_G0933_v85.md#torus) | First coordinates and propagation of real shifts modulo one. |
| [Finding](#finding) | [v126 Innovation support](../../claims/Yin_C_G0933_v126.md#innovation) | Invertible contractions, priors on the actual range and admissible side information. |
| [Finding](#finding) | [v126 Residual law](../../claims/Yin_C_G0933_v126.md#conditioning) | Independent Gaussian residual and determinant identity (6)–(7). |
| [Finding](#finding) | [v126 Whole past](../../claims/Yin_C_G0933_v126.md#recurrence) | Real dimension, scalar evaluation, shift, future values, determinant and (8)–(9). |
| [Finding](#finding) | [v126 Common observation](../../claims/Yin_C_G0933_v126.md#comparison) | Single translation, prefix convention and density comparison extended to the ordered tests. |
| [Finding](#finding) | [v126 Uniform tilt](../../claims/Yin_C_G0933_v126.md#fields) | Positive covariances and increasing log increments before adjustment. |
| [Finding](#finding) | [v134 Decomposition](../../claims/Yin_C_G0933_v134.md#statement) | All hypotheses and simultaneous outputs (1)–(3) with the original total depth. |
| [Finding](#finding) | [v134 Remainder selection](../../claims/Yin_C_G0933_v134.md#partition) | Uniform fractions, diagonal remainder and omitted mass. |
| [Finding](#finding) | [v134 Common scale](../../claims/Yin_C_G0933_v134.md#scale) | Preservation of time scale for each merged class. |
| [Finding](#finding) | [v134 Centered bounds](../../claims/Yin_C_G0933_v134.md#angles) | Removal of the translates and transfer of the local depth bound. |
| [Finding](#finding) | [v134 Mixed sums](../../claims/Yin_C_G0933_v134.md#separation) | Divergence after replacing the original progressions. |
| [Finding](#finding) | [v135 Filter lemma](../../claims/Yin_C_G0933_v135.md#statement) | Full geometric and pressure assumptions, simultaneous (3)–(6) and actual degree. |
| [Finding](#finding) | [v135 Operator corollary](../../claims/Yin_C_G0933_v135.md#operators) | Common retained groups, arc gaps and inverse bound independent of precision in (7). |
| [Finding](#finding) | [v135 Reversal](../../claims/Yin_C_G0933_v135.md#means) | Common original tilt, sign of reversal and forward lag for the backward observation. |
| [Finding](#finding) | [v135 Arc selection](../../claims/Yin_C_G0933_v135.md#arcs) | Reflected grid with relative loss and local depth at the original scale. |
| [Finding](#finding) | [v135 Filter powers](../../claims/Yin_C_G0933_v135.md#backward) | Uniform inverse and suppression on the earlier whole past spaces. |
| [Finding](#finding) | [v135 Orientation](../../claims/Yin_C_G0933_v135.md#scope) | Backward shift powers on all groups and limits of forward estimates. |
| [Finding](#finding) | [v131 Gaussian modulus](../../claims/Yin_C_G0933_v131.md#statement) | Lower quantile at bounded marginal variance with arbitrary correlations. |
| [Finding](#finding) | [v131 Score estimate](../../claims/Yin_C_G0933_v131.md#past) | Lemma 2 with merged times, joint symmetry, error probability and order of choices. |
| [Finding](#finding) | [v131 Probability scope](../../claims/Yin_C_G0933_v131.md#scope) | Variance fixed before sample size and separate probabilities for individual tests. |
| [Finding](#finding) | [v132 Recurrence assumptions](../../claims/Yin_C_G0933_v132.md#statement) | Centered proper boxes, arc bounds, real past and state with independent side information. |
| [Finding](#finding) | [v132 Sampled times](../../claims/Yin_C_G0933_v132.md#samples) | Past box, lag range, repetitions, measurability and joint event (2). |
| [Finding](#finding) | [v132 Gain estimate](../../claims/Yin_C_G0933_v132.md#gain) | All hypotheses of (3), constants, allowed amplitudes and integrable density. |
| [Finding](#finding) | [v132 Compact functions](../../claims/Yin_C_G0933_v132.md#curves) | Modulation sign, exact samples on both boxes and compact family at fixed aperture. |
| [Finding](#finding) | [v132 Analytic separation](../../claims/Yin_C_G0933_v132.md#continuation) | Order of amplitude and mesh limits, thresholds and list bound independent of aperture. |
| [Finding](#finding) | [v132 Density construction](../../claims/Yin_C_G0933_v132.md#density) | Future rows, support restriction, rescaling, expected missed weight and normalized losses. |
| [Finding](#finding) | [v132 Common scores](../../claims/Yin_C_G0933_v132.md#scope) | Simultaneous requirements on the two scores at each start. |
| [Finding](#finding) | [v133 Regression hypotheses](../../claims/Yin_C_G0933_v133.md#statement) | Ambient fourth moment, independent background, both matrix bounds and constant in (5). |
| [Finding](#finding) | [v133 Past rows](../../claims/Yin_C_G0933_v133.md#rows) | Truncation (2) and fourth powers of whole covariance rows in (6). |
| [Finding](#finding) | [v133 Background variance](../../claims/Yin_C_G0933_v133.md#interference) | Bound (9) independent of the selected amplitude. |
| [Finding](#finding) | [v133 Mixed covariance](../../claims/Yin_C_G0933_v133.md#split) | Cosine entry signs and fourth moment control uniform in truncation size. |
| [Finding](#finding) | [v133 Directional error](../../claims/Yin_C_G0933_v133.md#regression) | Gram lower bound and absence of a dimension factor. |
| [Finding](#finding) | [v133 One-step gain](../../claims/Yin_C_G0933_v133.md#innovation) | Range of the defect, joint independence, positive test and relative loss (12). |
| [Finding](#finding) | [v133 One-step conditioning](../../claims/Yin_C_G0933_v133.md#conditioning) | Independence of the generating pair from all auxiliary data and exact error multiplier. |
| [Finding](#finding) | [v133 Compensated score](../../claims/Yin_C_G0933_v133.md#compensation) | Common shifts, occurrence weights, conditional centering, nets and uniform per-test estimate (14)–(15). |
| [Finding](#finding) | [v111 Quotient comparison](../../claims/Yin_C_G0933_v111.md#statement) | Hyperbolic unit assumptions, normalization and (2)–(3) for all Laurent numerators. |
| [Finding](#finding) | [v111 Quotient limits](../../claims/Yin_C_G0933_v111.md#limit) | Fixed numerator before the length limit and uniform logarithmic lower bound afterwards. |
| [Finding](#finding) | [v113 Periodic inequality](../../claims/Yin_C_G0933_v113.md#statement) | Polynomial, shift subgroup, cosine defect, error term and order hypothesis in (1). |
| [Finding](#finding) | [v113 Periodic average](../../claims/Yin_C_G0933_v113.md#dual) | Subgroup character test and factors in the exponential bound. |
| [Finding](#finding) | [v113 Periodic volume](../../claims/Yin_C_G0933_v113.md#volume) | Disjoint translates and the full finite error in (1). |
| [Finding](#finding) | [v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | Minima over all integer polynomials, attainment and reduction at strict decreases below log two. |
| [Finding](#finding) | [v116 Large primes](../../claims/Yin_C_G0933_v116.md#statement) | Exact hypotheses of (1), all nonzero points and empty minimum in (2). |
| [Finding](#finding) | [v116 Pressure after transport](../../claims/Yin_C_G0933_v116.md#transport) | Use of the same pressure and the prime condition in the upper bound on the subgroup. |
| [Finding](#finding) | [v116 Factor retention](../../claims/Yin_C_G0933_v116.md#factor) | Lower bound on subgroup size for a putative bounded-energy point without a generator assumption. |
| [Finding](#finding) | [v125 Row test](../../claims/Yin_C_G0933_v125.md#statement) | Finite adaptive list estimate used for the normalized innovation in v132. |
| [Finding](#finding) | [v125 Row likelihood](../../claims/Yin_C_G0933_v125.md#design) | Conditional unit noise, density normalization and log integrability. |
| [Finding](#finding) | [v125 Row weights](../../claims/Yin_C_G0933_v125.md#weights) | Compression estimate for the retained rows. |
| [Finding](#finding) | [v125 Selection cost](../../claims/Yin_C_G0933_v125.md#selection) | Uniform penalty for the possible row subsets. |
| [Finding](#finding) | [v128 Arc norm comparison](../../claims/Yin_C_G0933_v128.md#statement) | Uniform estimates with no internal separation or multiplicity cap. |
| [Finding](#finding) | [v128 Modulated shift](../../claims/Yin_C_G0933_v128.md#shift) | Defect and bound on the deviation from a scalar on each arc. |
| [Finding](#finding) | [v128 Inverse comparison](../../claims/Yin_C_G0933_v128.md#duality) | Recovery on the whole past and its constant in (17). |
| [Finding](#finding) | [v128 Real form](../../claims/Yin_C_G0933_v128.md#real) | Reflected pairs, dimension and real restriction. |
| [Finding](#finding) | [v128 Signal extension](../../claims/Yin_C_G0933_v128.md#signals) | Logarithm of the modulated shift and the orientation of (20). |
| [Finding](#finding) | [v129 Inverse theorem](../../claims/Yin_C_G0933_v129.md#statement) | Uniform positive depth at a fixed fourth moment threshold. |
| [Finding](#finding) | [v129 Large spectrum](../../claims/Yin_C_G0933_v129.md#energy) | Application of the two structure results in the integers. |
| [Finding](#finding) | [v129 Bounded widths](../../claims/Yin_C_G0933_v129.md#slice) | Cancellation of the number of bounded labels in the density of the slice. |
| [Finding](#finding) | [v129 Symmetric sublist](../../claims/Yin_C_G0933_v129.md#selection) | Depth fraction, local bounds and conjugate multiplicities. |
| [Finding](#finding) | [v120 Mesh decay](../../claims/Yin_C_G0933_v120.md#oscillation) | Compact nonconstant differences and the limit with fixed amplitude on a rectangular mesh. |
| [Finding](#finding) | [v115 Record substitution](../../claims/Yin_C_G0933_v115.md#substitution) | Irreducibility, measure and equality of pressures for the transport in v116. |
| [Finding](#finding) | [v115 Prime permutation](../../claims/Yin_C_G0933_v115.md#permutation) | Simultaneous approximation of the error positions used by v116. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Section 1, total logarithmic root product, multiplicities and Kronecker criterion for irreducible factors. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15 for the densities and iterated integrals on sigma-finite products. |
| [Finding](#finding) | [RW06](../literature/RW06/readme.md#conditional) | Appendix A, (A.6) and (A.20) on the innovation range, as identified for v126. |
| [Finding](#finding) | [FLV22](../literature/FLV22/readme.md#ginibre) | Preprint v4, Lemma 4.2 with nonnegative fields on real parts of torus characters. |
| [Finding](#finding) | [Tao08](../literature/Tao08/Yin_U001.md#energy) | Revised preprint v3, Theorem 5.4 from energy to bounded doubling in v129. |
| [Finding](#finding) | [Tao10b definitions](../literature/Tao10b/Yin_U001.md#properness) | Published p. 173, symmetric boxes and injectivity of labels. |
| [Finding](#finding) | [Tao10b theorem](../literature/Tao10b/Yin_U001.md#proper-progression) | Theorem A.10 at enlargement one for a finite set of integers in v129. |
| [Finding](#finding) | [Tao10](../literature/Tao10/Yin_U001.md#fejer-rate) | Finite kernel formula in the proof of Proposition 9, excluding the disputed rate. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Kea Books edition, Lemma 5.9 and Theorem 5.10 over the rationals in v116. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Author manuscript v1, Corollary 2 for the positive-measure factor of degree at least two in v116. |
| [Finding](#finding) | [R1890 on v35](Yin_R_G1890_v1.md#finding) | Strict decreases and the degree and unit reduction. |
| [Finding](#finding) | [R2032 on v85](Yin_R_G2032_v1.md#finding) | Translation by a solution of the full recurrence. |
| [Finding](#finding) | [R2039 on v90](Yin_R_G2039_v1.md#finding) | Unrestricted elementary estimates separate from the bounded-count transition. |
| [Finding](#finding) | [R2122 on v107](Yin_R_G2122_v1.md#finding) | Length infimum, reduction at the critical intensity and endpoint means. |
| [Finding](#finding) | [R2127 on v111](Yin_R_G2127_v1.md#finding) | Cosine normalization and uniform conclusion after the fixed-numerator limit. |
| [Finding](#finding) | [R2128 on v113](Yin_R_G2128_v1.md#finding) | Shift subgroup and the finite error for every period. |
| [Finding](#finding) | [R2131 on v116](Yin_R_G2131_v1.md#finding) | Prime growth, record substitution and exclusion of every nonzero point of bounded scaled cost. |
| [Finding](#finding) | [R2137 on v121](Yin_R_G2137_v1.md#finding) | Arbitrary character means and extensions under uniform fields. |
| [Finding](#finding) | [R2140 on v124](Yin_R_G2140_v1.md#finding) | Field iteration, offset Hessian and deletion with additional characters. |
| [Finding](#finding) | [R2142 on v126](Yin_R_G2142_v1.md#finding) | Innovation law, recurrence and one comparison, including the relevant attribution questions. |
| [Finding](#finding) | [R2147 on v131](Yin_R_G2147_v1.md#finding) | Modulus quantile and the merged-weight score for one test. |
| [Finding](#finding) | [R2148 on v132](Yin_R_G2148_v1.md#finding) | Conditional gain under both scores, with fixed order of the choices. |
| [Finding](#finding) | [R2149 on v133](Yin_R_G2149_v1.md#finding) | Directional bound, full auxiliary independence and compensation per test. |
| [Finding](#finding) | [R2150 on v134](Yin_R_G2150_v1.md#finding) | Diagonal remainder, centered geometry and separation on one subsequence. |
| [Finding](#finding) | [R2151 on v135](Yin_R_G2151_v1.md#finding) | Simultaneous filters, backward means and operators on the retained spaces. |
