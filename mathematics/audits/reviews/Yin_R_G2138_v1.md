---
author: Yin
---

# Independent review of the two translations in C933 v122

## Finding

At 2026-12-26T08:59 UTC I found no gap in the [pressure estimate](../../claims/Yin_C_G0933_v122.md#statement), including the compensation estimate (9), the density bounds (B) and (12), their use in (2), and the final example.
The fourth moment in (4) suffices together with (3) at the common scale \(L=s/\mu\).
The conclusion concerns the stated selections of exterior occurrences.
Whether such selections exhaust the depth on shrinking integer inputs and how to obtain the requisite arithmetic energy bound remain open in this argument.

Sheng Yin is the human record author.
I reviewed the entire working file as a Codex agent in a fresh isolated context, with no role in developing or repairing the proof.
The assigned input was `mathematics/claims/Yin_C_G0933_v122.md`, lines 1–596, 32,720 bytes, SHA-256 `B3F3F1499A88AC5647B01FB27F023088896A5BF2D9CDF4AF9D53FE062AE1C145`.
I checked that digest and used the supplied objective, scope and startup facts.
I formed my initial findings from the candidate and the mathematical passages of its local inputs before consulting the fixed input decisions, relevant prior findings and bindings, and source inspection evidence.
I used no development conversation, defenses, drafts or alternative routes.
The earlier reviews below concern their indicated inputs only.
This finding gives an intermediate mathematical review without formal verification or a Claim or Task decision.

### Reference scale, real coordinates and the finite interval

The proof of v108 (8) applies to these root data without a polynomial.
For the upper bound the cutoff in v107 (10) has uniformly summable second differences of total size \(O(1/L)\) for radial exponents between \(2a\) and \(2b\).
The resulting majorant \(O(L)(1+L\|\theta_i-\theta_j\|_{\mathbb T})^{-2}\) has row sums \(O_{a,b,\rho}(L)\) by separation.
Blocks of length \(\lfloor L\rfloor\) give a uniformly summable geometric series.
For the lower bound the logarithms of the inverse squared factors in the product derivative at \(\beta_j^{-1}\) sum to \(O_{a,b}(1)\sum_{k\ge1}(k\rho)^{-2}\) by the chord bound on each half circle.
The derivative thus has modulus at least a constant times \(L\).
Writing \(B\) for the product and \(g\) for the interpolant in v108, the upper estimate bounds the squared Fourier coefficient norm of \(g/B\) by \(O(L^{-1})\sum_i|u'_i|^2\) because the coefficients in the exponential sum are \(\overline{u'_i}/B'(\beta_i^{-1})\).
Since \(|B|=1\) on the circle, the same bound holds for the Taylor coefficients of \(g\).
Pairing them bilinearly with the past sequence gives \(\sum_i u'_i g(\beta_i^{-1})=\sum_i|u'_i|^2\), proving (5) by Cauchy–Schwarz.
For this norm calculation one may use the count \(r\) and the auxiliary \(r/L\).
In particular no lower bound for \(r/s\) enters it.

On a conjugate pair the two entries \((g_1\pm\mathrm i g_2)/\sqrt2\) have joint real squared norm \(g_1^2+g_2^2\).
Thus \(F_i^*1=(\overline{\beta_h^i}/\sqrt s)_h\) and \(V_{ii}=s^{-1}\sum_h|\beta_h|^{2i}\).
For this adjoint vector the infinite reversed row has squared norm \(O_{T_+}(1/\mu)\) by (5), since \(L/s=1/\mu\) and \(r/s\le C\).
Its fourth power sum is bounded by \(\mu\mathcal K_P\) times the square of that bound.
This proves (A) with the original \(\mu\), also for \(r=o(s)\).

For an arbitrary vector the omitted tail in the same reversal multiplies each coefficient by \(\beta_i^{-N}\).
Its squared norm costs at most \(C_1e^{-2aT}\) times \(L\) times the initial coefficient norm squared.
The chosen \(T_0\) therefore leaves the factor \(c_1/2\) in (6).
Each pair gives two real copies of the diagonal factor, so determinant monotonicity gives the lower bound
\[
  \tfrac12\log\det(\mu A)
  \ge (N-1)\mu\sigma_P+\tfrac r2\log(c_1/2).
\]
Replacing \(N-1\) by \(N\) costs at most \(bC\mu\).
The total loss is \(O(s)\) independently of \(T_+\).
For the negative indices the standard deviations are bounded by \(\sqrt C e^{-al/L}\), whose sum is at most \(\sqrt C L/a\).
This gives (7).

### Compensation with common shifts

In (8)–(9) the weights, common filter, phases and candidate family are fixed for the Gaussian average, possibly after conditioning on data jointly independent of \(g\).
For a given pair of filter terms and a fixed first index, translation by the second shift is injective on the distinct base indices.
Aggregation at repeated bases therefore bounds the weighted fourth moment of the corresponding covariance entries by \(W\mu\,O_{T_+}(\mathcal K_P/\mu)\).
Summing at most \(D_0^2\) terms with bounded coefficients gives
\[
 \sup_{t,u}|U_{tu}|=O_{T_+}(1),\qquad
 \sup_t\sum_u w_u|U_{tu}|^4=O_{T_+}(\mathcal K_P).
\]
Neither large common shifts nor coincidences between filter terms change the bound when all sites lie in the interval.
Real coefficients work for lifted phases, and integer coefficients respect the circle quotient.

For \(H_t=\exp(U_{tt}/2+\mathrm i B_t)-1\), the Gaussian characteristic function gives zero mean and
\(\mathbb E H_t\overline{H_u}=e^{U_{tu}}-1\) by using the variance of \(B_t-B_u\).
The absolute value of this covariance is at most a fixed multiple of \(|U_{tu}|\).
Hölder's inequality for the product weights gives a second moment \(O_{T_+}(\mathcal K_P^{1/4})\) for each fixed candidate score.
The deterministic Lipschitz bound in the supremum norm permits a fixed mesh at threshold \(\tau/2\), then a union bound over a uniformly bounded number of points.
This proves (9) for each measurable test with the stated covering bounds.
The probability estimate holds at each conditioning value and is uniform per test, so the nets need no measurable selection across conditioning values.

### General background angles and the density

In (10) the joint sign symmetry centers \(\sin X\) and, together with independent Gaussian symmetry, centers \(b'=b(Y')\).
Integration by parts in the real coordinates gives \(\mathbb E[b'g^*]=D_m F\) since the expected compensated cosine at site \(j\) is \(m_j\).
After compensation the two Gaussian cosine factors have product expectation \(\cosh V_{ij}\), the two sines give \(\sinh V_{ij}\), and mixed products vanish by simultaneous negation.
These formulas also hold on the diagonal and for singular two-site Gaussian laws.
The cosine second moment of the background is \((C_{\cos})_{ij}+m_im_j\).
The two cross terms and the square of the linear response together subtract \(D_mVD_m\) once.
This gives exactly (13) with no assumption of independence between background sites.

Put \(\kappa=\mathcal K_P\).
The fourth power sums of the entries of \(V\) and \(C_{\cos}\) are respectively \(O_{T_+}(\kappa s/\mu^2)\) and \(O_{T_+}(s/\mu^2)\).
The latter follows from the entry bound one and \(\operatorname{tr}(C_{\cos}^2)\le(C/\mu)\operatorname{tr}C_{\cos}\).
On the bounded covariance range the first and third remainders in (13) cost \(O_{T_+}(|V_{ij}|^2)\) each.
Cauchy–Schwarz for the squared middle term gives
\[
  \|E\|_{\mathrm F}^2=O_{T_+}\big((\kappa+\sqrt\kappa)s/\mu^2\big).
\]
The real projection \(FA^{-1}F^*\) has rank \(r\) by (6).
Conjugating it by \(D_m^{-1}\) gives a positive matrix of trace at most \(c^{-2}r\) and Frobenius norm at most \(c^{-2}\sqrt r\).
Its trace pairing with the residual covariance, multiplied by \(\mu\), is exactly the left side of (B).
The \(S\) term costs at most \(Cc^{-2}r\), and the absolute remainder costs \(O_{T_+}(\sqrt{rs}(\sqrt\kappa+\kappa^{1/4}))=o_{T_+}(s)\).
This is uniform in the laws in (10), even for varying small \(r/s\).

The precision in (11) is \(\mu A\).
The test is a normalized positive Borel density, and its expected log ratio is half the log determinant in (6) plus \(r/2\) minus half the left side of (B).
At each fixed input both Gaussian quadratic terms are integrable.
This proves (12) with all \(T_+\) dependence confined to the vanishing error.
For \(r=0\) the signal and compensated errors vanish and the density on the zero space contributes zero log ratio.

### The terminal law and the two translations

For the monic normalization the total depth counts all occurrences, so disjointness gives \(\lambda_P+\sigma_P\le1\).
This already proves (2) along any subsequence with \(p_*=0\).
The normalized integral of v90 equals \(e^{-nt}\mathcal Z_n(t)\).
Its nonnegative Fourier weights have total mass one, and concatenation preserves zero residues.
The negative logarithms are subadditive and lie in \([0,nt]\) by the zero draws.
Dividing lengths into fixed blocks and a bounded remainder gives the limit, hence \(0\le p_P(t)=t-\Psi(P,t)\le t\) without a multiplicity restriction.

For \(p_*>c>0\), the two-copy substitution in v107 preserves product Haar probability and expresses the cosine covariance numerator as a sum of squares with nonnegative weights.
It applies to unequal nonnegative fields.
The transpose of multiplication by \(X\) preserves Haar probability since \(P(0)\ne0\).
Thus left extension orders the finite decreasing iterations at a fixed lag, and right extension orders the limiting means by lag.
The uniform last-field gain is at most \(\mu\) times the adjusted last mean.
Averaging gives the bound \(m_0\ge p_P(\mu)/\mu\) at lag zero.
For fixed \(P,N\) this gives the eventual \(3c/4\) lower bound at every required lag.
The one-site gains at uniform field increase by left extension and converge to their Cesàro limit \(p_P(\mu)\).
Keeping the earlier fields fixed on deletion, the gain increases in those fields by the covariance sign and in the terminal fields by nonnegative means.
This proves (15) with a lower limit for \(J\).

For the iteration in v108 the tangent inequality increases the penalized log integral by at least \(\mu\epsilon/2\) times the squared step length.
Iterates starting above the maximal fixed point are squeezed between it and the iterates from ones after one step.
The resulting quadratic upper bound in positive directions gives v112 (5) by differentiation at zero.
Taking coordinatewise absolute values only increases the cosine variance form, so the bound extends to all real directions.
For the sine form the nonnegative character expansion maximizes the integral at zero offsets.
Differentiating its logarithm twice gives the displayed Hessian in v122 with the negative diagonal \(-h_jm^n_j\) and positive covariance term.
Conjugation by the inverse field matrix gives \(S\preceq\mu^{-1}I\) on the terminal block.
Inversion supplies the joint sign symmetry.
Thus both estimates use the same torus law, with (10) valid for \(3c/4\) and \(C\) enlarged to cover \(\epsilon^{-1}\).

The distinct Fourier columns give \(\Gamma^*\Gamma=I\) in the real spaces.
Rounding changes \(B\) by less than \(q/L\le C_0\mu\).
Each singular value of \(D\) lies in \([\delta,1/\sqrt2]\) eventually, and the real determinant gives \(-\log|\det D|=B'\lambda_Ps\).
Independence of \(W_k,U_{k+1}\) and \(Q+DD^*=I\) give standard \(U_k\) by descending induction.
Both families of real shifts solve the full recurrence, including the negative indices used to initialize the translation.
Dividing by \(2\pi\) gives the correct torus coordinates.
For each fixed Gaussian tuple Haar translation therefore gives the stated joint density.
The log normalizers contribute \(-J\) in (16), and the earlier terms cost at most \(2Rs/a_0+2\sqrt C\,s/a\) by the two geometric sums.
This cost occurs once, with no separation between the selections required.

### The compensated lists and the polygon densities

The v119 compact family with failure parameter \(\eta/2\) misses each curve with probability at most \(\eta/4\) by the summable Taylor coefficient bounds and the expected negative half-line integral at most \(1/(2a_0)\).
The factorial denominators give compact convergence with two derivatives, and the integral constraint passes to limits on finite intervals and then on the half-line.
A difference separated at zero cannot be constant by square integrability.
Along any convergent subsequence of such differences the limiting derivative has finitely many zeros on \([0,H]\).
Off arbitrarily short neighborhoods of those zeros the derivatives are eventually bounded away from zero and second derivatives are bounded.
Integration by parts gives uniform oscillatory decay.
For fixed \(R\) the mesh error is \(O(q/L)\) including both endpoints, giving (17) before choosing \(K\).

At the true variables \(D^k\) cancels the growth over \(kM\) and \(q\mid M\) cancels the residue phase, proving (18).
The list uses just \(y,w_{<k}\).
Compactness gives closed membership for each bin before truncation, and only finitely many bins meet the range at zero.
Conditioning on the torus point and polygon variables leaves \(g\) standard.
For (9) the bases \(kM+j\) are distinct, \(1/n_l\le 2C_0\mu/H\), and restriction of the compact phase family to the mesh preserves uniform covering bounds.
On the event of score error at most \(c/16\), each witness has real pairing at least \(7c/16\) with the same unit vector after removing the noise.
Same-parity bins have separation at least \(\delta\), even at endpoints.
For \(h>0\) witnesses of one parity the two bounds on the squared norm of their sum give
\[
  h\big((7c/16)^2-c^2/8\big)\le 1-c^2/8.
\]
The coefficient is \(17c^2/256\), so the truncation is inactive on this event.
For the true curve the noise-free average falls below \(5c/8\) with probability at most \(128C_0/(\epsilon H c^2)\le\eta/4\).
On the compensation event, a true curve in the family with average at least \(5c/8\) has corrected score at least \(9c/16\).
The three failure costs sum to at most \(\eta/2+o_{T_+}(1)\) per list, uniformly in the indices and sufficiently large \(n\).
This suffices for (20) even when \(q\) grows.

The tail distribution has normalizer at most \(\delta+\pi\).
The mixture gives at least half the tail probability for every bin and at least \(1/(2L_c)\) on the list.
Only the failure cost \(\log(1/\delta)\) needs the small probability factor, since \(\mathbb E|m_{kl}\delta|^2\le4\).
The product probabilities sum to one even for dependent true bins.
Selecting the actual bin vector for a lower bound costs at most \(q(J_c+\eta b_0(B+1))\) in expectation.
The contraction \(\Gamma^*\) gives rounding error at most \(\sqrt q\,\delta\).
After applying \(D^{-1}\), the error for \(W_k\) is that transformed error minus \(U_{k+1}\), with expected square at most \(2q+2s\).
The mixture peak gives the upper log bound with prior quadratic term of expectation \(s/2\).
These bounds prove integrability and (21) using \(\log\det Q\ge-s\log2\), \(q\le C_0s\) and \(B+1\le2B\).

### Addition and limits

For fixed \(y,w,G\) the argument \(y'\) stays constant as the integration variable \(g\) varies in the comparison density.
Integrating the dispersed factor first, then the polygon factors in reverse order, leaves \(f^-(y)\varphi_I(G)\).
Under the actual joint law the very same substitution yields \(Y'=X+Fg\) modulo \(2\pi\), with the original independent \(X,g\).
This uses no conditional independence given \(Y\) and no successful recovery event for the whole polygon.

Let \(\rho\) be the actual density, \(\rho^-=f^-\Phi\) and \(\widetilde\rho\) the comparison density in the addition step.
All three are positive and normalized.
The bounded log torus factors and the two integrability checks above justify
\[
 \mathcal I-\mathbb E\log(\widetilde\rho/\rho^-)
   =\mathbb E\log(\rho/\widetilde\rho)\ge0
\]
by \(-\log x\ge1-x\).
The subtracted term equals the left side of (12) plus the sum of the \(K\) expected log ratios on the left of (21).
The two leading terms add because \(KB's=N\mu\).
After (16) and the length limit at fixed \(P,N\), division by \(N\mu\) leaves the polygon loss at most \(A_0/B+A_1\eta\) and the other fixed costs at most \((A_2+2R/a_0+2\sqrt C/a)/(KB)\).
The errors vanish in the input limit at fixed \(K,B,R\), uniformly for the necessary large \(n\).
In particular \(A_2\) may depend on \(c,\epsilon\) but is independent of \(T_+\).
Taking \(K\) to infinity first absorbs the amplitude chosen after \(B\).
Then \(B\to\infty\) and \(\eta,\epsilon\downarrow0\) give (2) on every convergent subsequence.
Nonnegative pressure gives the stated consequence under asymptotic exhaustion.

### Test of the previous shift estimate

With \(q=s\) and \(z_i=1/2\) the polygon has depth \(\mu/2\), as do the \(2s\) roots with \(\gamma_i=1/4\).
Coprimality excludes common angles since none of the signed powers vanishes modulo \(D_*\).
Separation is at least \(1/D_*\ge1/L\).
Differences of two pair sums are bounded by \(4\cdot5^s<D_*\), and \(4\sum_{i=1}^{j-1}5^i=5^j-5\) excludes a highest differing digit.
Thus nonzero sums have at most two ordered representations and the zero-sum coefficient has modulus at most the sum of squared coefficient moduli.
This proves the period fourth moment bound with factor three, independently of the earlier condition on the two counts.
Summing the geometric tails gives the stated upper bound \(6e^{1/s}/(4s)\).

The indicated cosine uses an allowed conjugate pair and its square has period average \(1/2\).
The fourth moment lower bound after normalization is
\[
 \frac{e^{-4hD_*}}{4\mu D_*}
 \frac{1-e^{-2hD_*}}{1+e^{-2hD_*}}
 =\tfrac14 e^{-1/s}\tanh(1/(4s))\sim\frac1{16s}.
\]
Thus \(\mathcal K_P\to0\) while \(s\mathcal K_P\asymp1\).
Since \(L=sD_*\), shifting by \(L\) leaves exactly \(e^{-1/2}\) of the squared norm in the tail.
All weight differences are nonnegative, and the first \(L\) terms cost at least \(c(1-e^{-1/2})\) for any shift at least \(L\).
This demonstrates failure of the old uniform small-loss conclusion on the root data.
It gives no integer realization or actual pressure value.

### Source and review scope

I checked the cited mathematical uses against the local evidence below.
Smy08 supplies the total root product convention through v119.
The comparison with DGB16 in v90 concerns the subadditive limit, which also follows from the block argument above.
I accept Tao11, preliminary edition, Theorem 1.7.15, printed pp. 200–201, at statement scope.
Haar probability, the finite-dimensional Borel Lebesgue measures and counting measure on the bin vectors are sigma-finite.
All the sums and product integrations therefore follow by repeated nonnegative integration, splitting integrable real functions into their two signs.
The repeated order in the display of Theorem 1.7.21 plays no role.
I found no unresolved source issue affecting these uses.
I did not reopen the original editions or audit their proofs.
The cited Task links give context only, and the earlier interval bound is used for comparison only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Pressure theorem](../../claims/Yin_C_G0933_v122.md#statement) | Full monic normalization, (1)–(2), disjoint occurrences, subsequences and the exhaustion consequence. |
| [Finding](#finding) | [Dispersed data](../../claims/Yin_C_G0933_v122.md#dispersed) | Reference scale, separation, (3)–(4), empty selection, real adjoints and uniformity for bounded \(T\). |
| [Finding](#finding) | [Rows and determinant](../../claims/Yin_C_G0933_v122.md#rows) | Both norm bounds, reversed rows, (A), truncation, real determinant and the past cost (5)–(7). |
| [Finding](#finding) | [Compensation](../../claims/Yin_C_G0933_v122.md#compensation) | Repeated bases in (8), common filters, covariance, covering numbers and per-test conditional estimate (9). |
| [Finding](#finding) | [Dispersed density](../../claims/Yin_C_G0933_v122.md#density) | General laws (10), normalized test (11), uniform error (B) and expected gain (12). |
| [Finding](#finding) | [Covariance calculation](../../claims/Yin_C_G0933_v122.md#covariance) | Cross moment, exact cancellation in (13), fourth powers, (14), projection and Gaussian logarithm. |
| [Finding](#finding) | [Pressure background](../../claims/Yin_C_G0933_v122.md#fields) | Terminal means, both covariance inequalities, sign symmetry and deletion gain (15). |
| [Finding](#finding) | [Joint observation](../../claims/Yin_C_G0933_v122.md#observation) | Block scales, independent variables, full recurrence, change of density and both past costs in (16). |
| [Finding](#finding) | [Polygon lists](../../claims/Yin_C_G0933_v122.md#lists) | Compact family, (17)–(20), common conditioning, Borel truncation, constants and miss probability. |
| [Finding](#finding) | [Polygon densities](../../claims/Yin_C_G0933_v122.md#polygon) | Tail probabilities, rounding, Gaussian mixtures, log integrability and constants in (21). |
| [Finding](#finding) | [Addition](../../claims/Yin_C_G0933_v122.md#addition) | Normalized joint test, exact subtraction, entropy sign, addition of depths, order of limits and uniform constants. |
| [Finding](#finding) | [Exterior example](../../claims/Yin_C_G0933_v122.md#example) | Conjugacy, separation, both bounds on the fourth moment and the positive shift loss. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G0933_v122.md#scope) | Hypotheses for the two estimates and remaining depth and arithmetic requirements. |
| [Finding](#finding) | [v119 selections](../../claims/Yin_C_G0933_v119.md#statement) | Pressure convention, polygon parametrization and the earlier stronger fourth moment condition. |
| [Finding](#finding) | [v119 terminal fields](../../claims/Yin_C_G0933_v119.md#fields) | Terminal means at finitely many lags and deletion with unchanged earlier fields in (4)–(5). |
| [Finding](#finding) | [v119 real coordinates](../../claims/Yin_C_G0933_v119.md#gaussian) | Real Gaussian convention, Fourier isometry, moments and block recursion (6)–(8). |
| [Finding](#finding) | [v119 comparison](../../claims/Yin_C_G0933_v119.md#comparison) | Translated law, negative-time sum and entropy inequality (9)–(10). |
| [Finding](#finding) | [v119 compact curves](../../claims/Yin_C_G0933_v119.md#curves) | Taylor and integral bounds, nonconstant limits, uniform oscillation and quadrature (11)–(12). |
| [Finding](#finding) | [v119 lists](../../claims/Yin_C_G0933_v119.md#lists) | Residual identity, measurability and vector sum behind (13)–(16), with the new thresholds checked separately. |
| [Finding](#finding) | [v119 densities](../../claims/Yin_C_G0933_v119.md#densities) | Product mixture, rounding and integrability of the two log bounds in (17)–(20). |
| [Finding](#finding) | [v119 interval estimate](../../claims/Yin_C_G0933_v119.md#dispersed) | The zero-extended weight differences and factor in (23) used for comparison. |
| [Finding](#finding) | [v119 limits](../../claims/Yin_C_G0933_v119.md#limits) | Length before input limit and choice of amplitude before block count. |
| [Finding](#finding) | [v119 root tests](../../claims/Yin_C_G0933_v119.md#examples) | Scope of the dispersed example as root data only. |
| [Finding](#finding) | [v119 signed powers](../../claims/Yin_C_G0933_v119.md#a-dispersed-second-selection) | Period orthogonality, representation counts and geometric sums with the two counts now equal. |
| [Finding](#finding) | [v119 arithmetic limits](../../claims/Yin_C_G0933_v119.md#scope) | What remains after a vanishing pressure estimate. |
| [Finding](#finding) | [v112 adjusted fields](../../claims/Yin_C_G0933_v112.md#setup) | Endpoint lower bound and nonnegative-ray variance estimate (4)–(5). |
| [Finding](#finding) | [v112 short interval](../../claims/Yin_C_G0933_v112.md#dispersed) | Telescoping and the scale of the earlier quadratic form estimate. |
| [Finding](#finding) | [v112 deletion](../../claims/Yin_C_G0933_v112.md#law) | Monotonicity and convergence of the uniform increments on removal of the final sites. |
| [Finding](#finding) | [v112 vector sum](../../claims/Yin_C_G0933_v112.md#localize) | Two squared norm estimates for vectors with a common positive pairing only. |
| [Finding](#finding) | [v108 fourth moment](../../claims/Yin_C_G0933_v108.md#statement) | Counting measure on real past sequences and the original normalization by total measure. |
| [Finding](#finding) | [v108 scale](../../claims/Yin_C_G0933_v108.md#energy) | Depth and spacing in Theorem 2 for comparison with the use of (8) alone. |
| [Finding](#finding) | [v108 norm equivalence](../../claims/Yin_C_G0933_v108.md#norm) | Uniformity of (8) by cutoff, separation, product derivative, interpolation and duality. |
| [Finding](#finding) | [v108 field iteration](../../claims/Yin_C_G0933_v108.md#fields) | Decreasing iteration, interval order and upper bound (4) for nonnegative increments. |
| [Finding](#finding) | [v108 limiting means](../../claims/Yin_C_G0933_v108.md#limit) | Existence, order by lag and endpoint comparison independently of the specialization of \(\epsilon\). |
| [Finding](#finding) | [v107 conventions](../../claims/Yin_C_G0933_v107.md#statement) | Sign and length normalization of pressure. |
| [Finding](#finding) | [v107 cosine profile](../../claims/Yin_C_G0933_v107.md#profile) | Two-copy positivity, translation of the interval, last-field comparison for arbitrary nonnegative fields. |
| [Finding](#finding) | [v107 cutoff](../../claims/Yin_C_G0933_v107.md#test) | Second differences and (10) for varying radial factors only. |
| [Finding](#finding) | [v90 normalized integral](../../claims/Yin_C_G0933_v90.md#statement) | Conversion from the integral with one minus cosine. |
| [Finding](#finding) | [v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Concatenation of zero residues, zero draws and limit without a bounded count. |
| [Finding](#finding) | [v90 oscillation argument](../../claims/Yin_C_G0933_v90.md#oscillation) | Integration by parts away from zeros of the limiting derivative in the proof of (9). |
| [Finding](#finding) | [v85 recurrence](../../claims/Yin_C_G0933_v85.md#torus) | Propagation from the first \(d\) coordinates modulo one, with shifts converted from radians. |
| [Finding](#finding) | [v66 Gaussian normalization](../../claims/Yin_C_G0933_v66.md#proof) | Change of variables for the density with scalar parameter one half and inverse covariance as the matrix. |
| [Finding](#finding) | [L472 phase Hessian](../../ledger/Yin_L_G0472_v1.md#criterion) | Offset maximum and sine covariance argument, extended in v122 to unequal fields. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, printed pp. 200–201, both orders by nonnegative integration. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv math/0701397v2, monic root product, multiplicities and total natural logarithm through v119. |
| [Finding](#finding) | [DGB16 U001](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Published edition, Lemma 2.2, subadditive limit convention compared in v90. |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Selected polygon proof, original restriction on the dispersed estimate and R2135. |
| [Finding](#finding) | [v112 decision](../../claims/Yin_C_G0933_v112.md#decision-two-selections-in-one-law) | Fields, interval, vector sum and deletion passages selected with R2126. |
| [Finding](#finding) | [v108 decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Selected finite fields, lag extension and fixed-separation norm proof with R2123. |
| [Finding](#finding) | [v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Selected profile and smooth cutoff with R2122. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Elementary and oscillatory arguments selected with R2039, excluding the bounded-count theorem as an input. |
| [Finding](#finding) | [v85 decision](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Recurrence passage selected with R2032. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Gaussian normalization selected with R2008. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | v119 field, polygon and density interfaces, previous interval loss, signed powers and limits. |
| [Finding](#finding) | [R2126](Yin_R_G2126_v1.md#finding) | v112 variance on nonnegative directions, old shift range, vector sum and deletion gain. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | v108 iteration, extension and both inequalities in (8) for fixed scaled separation. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | v107 covariance sign for unequal fields and second differences in (10). |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | v90 zero-residue limit and oscillatory integral argument. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | v85 initial coordinates and monic propagation of translated observations. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | v66 real Gaussian Jacobian and covariance. |
