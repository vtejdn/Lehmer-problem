---
author: Yin
---

# Independent review of two-sided estimation from random exclusions in C933 v199

## Finding

At 2026-12-28T11:24 UTC I found no mathematical gap in [C933 v199](../../claims/Yin_C_G0933_v199.md#statement) through (9), including the strict-past comparison and the stated limits on translation tests.
The shrinking conclusion requires the long-window limit at each fixed input.
The proof gives neither a uniform window length nor a resolution of Lehmer's problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire candidate before assessment, lines 1–350, 24,639 bytes, SHA-256 `47AB6EC25A66C71E2A6AB695C17BEC50EE581054D69162671AB2220763EA076B`.
I received the assigned object, scope, allocation and startup facts.
I formed and reported my initial findings from the candidate and the relevant mathematical arguments before consulting prior assessments, reviews or source records.
I used no development discussion, draft or author defense.
I checked the opening question against the listed Task references without investigating the development history.
This finding concerns the intermediate Claim and makes no adoption or completion decision.

### Information in a finite block

The first \(d\) columns are the standard basis and the integral companion matrix has determinant \(\pm1\).
Thus the negative indices, the shift of a whole window and Haar stationarity use the same state space.
With the count vector fixed, the likelihood relative to independent uniform marks is constant on the feasible set and vanishes elsewhere.
Only positive-volume sets occur under the data law.
For \(N\) marks the conditional information is bounded by \(N\log(1/(1-b))\), since the divergence of their mixture from the reference law is nonnegative.
Averaging gives (2) with the stated mean count, including \(t=0\).
By conditional independence, \(I_n+I_m-I_{n+m}\) equals the mutual information between the two adjacent data blocks of lengths \(n,m\).
This proves subadditivity and the infimum formula.

A mark falls within distance \(u\) of either allowed boundary with probability at most \(2u/(1-b)\).
Thus the minimum clearance cut off at \(1/4\) has the claimed logarithmic tail cost, also when the block has no marks.
For \(n\ge d\) the ellipsoid projects injectively since its diameter is at most \(1/2\), and every phase displacement is smaller than the clearance.
Its volume is \(\operatorname{vol}(B^d)r^d/\sqrt{\det W_n}\).
The small-measure restriction on the mask theorem of v66 is unnecessary for (13) there.
The Taylor map is invertible by multiplicity, and the squared row norm of order \(h\) at \(\beta\) is at most \(n^{2h+1}\max(1,|\beta|)^{2n}\).
Multiplying the bounds after orthogonalization gives \(\log\sqrt{\det W_n}\le n\mu+O_P(\log(2n))\), including repeated and neutral roots.
The same ellipsoid works for both widths with the sum of the two tail constants.

At nonzero integer frequency \(k\) the mark density has coefficient \(-\sin(\pi k b)/(\pi k(1-b))\).
Squaring and pairing opposite frequencies yields the displayed autocorrelation, with summable coefficients and value \(1/(1-b)\) at zero.
This gives nonnegative weights of total mass one.
For a pair of states and a single-site count \(N_j\), the Poisson expectation of \(A(z)^{N_j}\) is \(\exp(t(1-b)(A(z)-1)/b)\).
The state difference is Haar and multiplication by any positive integer preserves Haar, so convexity gives (3) without independence among the harmonics.
Jensen under the data law bounds the divergence in (2) by the logarithm of this second moment.
The chord from zero to \(\mu\) costs at most \(ntp_P(\mu)/\mu\) for \(0\le t\le\mu\).
Independent thinning above \(\mu\) preserves the lower bound at \(\mu\) for every length.

### Slopes, prediction and the past

For a fresh mark the log likelihood ratio on its support given the state is \(-\log(1-q(y))\).
The predictive density gives zero weight to \(q=1\), yielding the factor \(b/(1-b)\) multiplying \(G\).
The integral of \(q\) is \(b\), and the intersection length of the two arcs is \(b(1-\rho_b)\) even at \(b=1/2\).
Consequently \(D=b^{-1}\mathbb E\int q(1-q)\) and (4) follows by integrating the scalar entropy bounds.
Conditioning on more data weakly decreases both errors \(D\) and gains \(G\) by concavity of their integrands.

The fixed-count linear bound controls the differentiated Poisson sums on every compact parameter interval, with the right derivative at zero.
Increasing a count by one adds precisely the fresh-mark information, and the derivative of the mean cancels its prefactor.
When the two batches are independent given the state, their labels carry no further state information after observing the union.
This gives decreasing derivatives.
Each finite block seen from one site is contained in a centered window and contains the radius-\(L\) window except at most \(2L\) sites.
Since \(0\le G\le1\), the normalized derivative converges to the infimum of the centered gains.
The same monotonicity of \(D\) gives its window limit.
For \(t<\mu\) the slope to \(\mu\) is at least \(1-\eta\mu/(\mu-t)\) in the limit, using \(I(t)\le t\).
For \(t>\mu\) the slope from \(\mu\) is at most \(\eta\mu/(t-\mu)\) using \(I(t)\le\mu\).
The upper and lower bounds on \(G\) in (4), respectively, give the two error estimates.
The argument requires no derivative of \(I(t)\) and gives no error bound at \(t=\mu\) beyond (4).

The pressure of v136 uses exactly the same columns, Haar probability, radian phases and total logarithmic Mahler measure.
Its first conclusion gives \(\eta=o(1)\) for any joint shrinking of positive \(\mu,b\), since \(1-b\le c_b\le1\).
For \(\mu\ge a>0\) the strictly positive single-site chord at \(a\) prevents this inference.
Above the threshold by a fixed fraction, one may take \(D_L\le D+\eta\) and apply Markov's inequality at any fixed fraction of \(b\).
Below it, two draws in a radius-\(b/4\) ball contribute at least \(1/2\) to \(1-\rho_b\).
The resulting success bound \(\sqrt{2(1-D_L)}\) holds for any choice of center from the data and independent randomness.
Under the product law that success event has probability \(b/2\), so its binary divergence yields the finite-length lower bound in the statement.

Varying only the last site gives the exact increment in (5).
These increments decrease and their averages converge to \(I(t)\).
The strict-past gain dominates \(I(t)/t\), which tends to \(1/c\) at \(t=c\mu\), \(c>1\).
The ratio \(H(q)/(q\sqrt{1-q})\) has endpoint limits one and zero.
Using the probability weights \(q(y)\,dy/b\) therefore bounds \(G\) by a constant times \(\sqrt D\), ruling out vanishing strict-past error.

### Displacements and omissions

The additional forbidden length for the displaced state is \(b\rho_b(z_j)\).
Poisson averaging gives (6) and equality of the likelihoods on their common support.
Integration of the triangle inequality there gives (7) because shifting the state preserves the averaged risk.
For an infinite interval the common mass is the limit over finite intervals.
Indeed the two laws restricted to mutual feasibility agree on every cylinder by first imposing feasibility on a larger finite interval and then taking decreasing limits.
Outside mutual feasibility their remaining parts are disjoint.
This needs no density relative to an infinite product of uniform marks.
With zero intensity the common mass is one.

Evaluation at the Salem root gives the stated displacement at every integer time.
For \(|bu|\le1/2\) the past requires no wrapping, and the saturated part for \(|u|\ge1\) has exactly \(\lfloor\log|u|/\mu\rfloor\) terms.
The remaining geometric tail lies between \(1/(e^\mu-1)\) and \(e^\mu/(e^\mu-1)\).
This gives the integrability threshold on the limiting parameter line, without a posterior volume limit.
At \(u=1\), \(\mu/(e^\mu-1)\le1\) gives the claimed lower bound.

A finite two-sided cost implies absolute summability of the centered lifts, since \(|u_j|\le\rho_b(z_j)\).
The integer recurrence residual is then finitely supported and the negative Fourier exponents give the forward shift.
At a circle root, irreducibility forces divisibility after clearing negative powers.
Cancellation off the finite zero set and uniqueness of Fourier coefficients then force the centered lift to vanish.
For an irreducible hyperbolic unit a nonzero displacement likewise requires nondivisibility.
The v111 bound \(\mu\|Y/P\|_2^2\ge\pi^{-2}\log(\mu/(2p_P(\mu)))\) is uniform in the Laurent numerator after its fixed-input limit.
Together with v136 it excludes bounded scaled cost since \(u_j^2\le\rho_b(z_j)\).
At a fixed hyperbolic input the Laurent tails decay exponentially and a nondivisible numerator has a nonintegral coordinate.
Shifting it to zero gives positive risk without uniformity in the input.

Given retained data, use the same estimator randomization for the two states drawn from the retained posterior.
The sum of their losses integrated against the common part is at least its mass times their distance.
Each individual integral is dominated by the corresponding full-law risk, giving the factor \(2/a\) after averaging.
For omissions chosen from revealed sites only, conditioning on the revealed history preserves the missing-site kernels given the state.
Their common mass is at least \(e^{-mt}\), so (8) holds uniformly.
The indicated floor costs at most \(2/\sqrt\eta\) and allows a central length with \(\mu m\to\infty\).
For any coupling of the exterior posterior with itself, inserting a third independent draw bounds its mean distance by twice the independent mean.

### Two widths

The excess information per site has upper limit at most \(\eta\mu\) by the two-width volume bound and the finite-length lower bound for the first observations at \(t\ge\mu\).
When adding the second observations in increasing order, (4) bounds each integrated gain below by \(s\) times the error after that site fills.
After centering at the site, extending the first interval to \([-n,n]\) and the second to \([-n,0]\) can only reduce that error.
The common lower bound gives \(nsE_n\) for the block.
Deleting the second observations at zero and the other allowed sites in a single comparison gives one factor \(2\exp(kt+(m+1)s)\).
This proves (9) uniformly in the omissions for each length.
At the displayed scales the exponent stays bounded and \(\eta\mu/s=\sqrt\eta\).
The length limit precedes all changes in \(b'\).
The Salem test has second-observation past cost at most \(\sqrt\eta\), but summability in the first observations would contradict the circle-root argument.

### Evidence and limits

I matched the mathematical bodies of v136 and v111 to the candidate digests in their selected independent findings and checked the relevant bindings.
I reused R2152 and R2153 for the proof of the pressure theorem and R2127 for the quotient comparison at their unchanged scopes.
I checked the stated interfaces and the determinant calculation directly without repeating the entire pressure proof or auditing unrelated consequences.

The earlier local comparisons concern paired Gaussian images of the same independent coordinates, a retained-bit residue and a prescribed stationary output, respectively.
I found the source identifications and comparisons accurate.
In NZ20 the sufficient rate \(2u/(1+u)\) uses log support size for a finite uniform prior.
The cosine Markov bound gives only \(u-p_P(\mu)/\mu\) on the \(n\mu\) scale.
For an unconditioned single mark the information \(-\log(1-b)\) and squared density deviation \(b/(1-b)\) are both asymptotic to \(b\).
AW10 distinguishes conditioning on the entire record from the time prefix and assumes a positive lower bound in its continuous-time setup.
The local calculation permits zero likelihoods and varies the last site's intensity in (5).
I checked the cited editions and passages as comparisons only, without auditing the external proofs or importing a recovery criterion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v199.md#origin) | Task context and distinction between two-sided and past observations. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0933_v199.md#statement) | Full model, (1), shrinking and fixed-input quantifiers, success probabilities and finite-window limitation. |
| [Finding](#finding) | [Information](../../claims/Yin_C_G0933_v199.md#information) | Posterior, (2), block limit, clearance volume, harmonic weights, (3), convexity and thinning. |
| [Finding](#finding) | [Gain](../../claims/Yin_C_G0933_v199.md#derivative) | Fresh-mark likelihood, (4), zero intensities, concavity, boundary terms and slopes on both sides. |
| [Finding](#finding) | [Past](../../claims/Yin_C_G0933_v199.md#causal) | Last-site increment, (5), strict-past gain and error at fixed intensity ratio. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0933_v199.md#translation) | (6)–(7), random estimators, infinite intervals, Salem tail, divisibility and both hyperbolic regimes. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0933_v199.md#deletion) | (8), conditional common mass, adaptive omissions, central block size and posterior couplings. |
| [Finding](#finding) | [Mixed observations](../../claims/Yin_C_G0933_v199.md#mixed) | (9), ordered conditioning, final-site deletion, uniform omissions, scale choices and the future tail. |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G0933_v199.md#scope) | Local and external comparisons, two rate normalizations, one-mark cost and unresolved arithmetic objective. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity and context of the cited assignment only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, polynomial domain and distinction from completion. |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0933_v136.md#statement) | Natural logarithms, Haar normalization, length supremum and critical pressure along every shrinking monic sequence. |
| [Finding](#finding) | [Pressure limit](../../claims/Yin_C_G0933_v136.md#limits) | Fixed input before the two length limits and the shrinking conclusion. |
| [Finding](#finding) | [Arithmetic consequence](../../claims/Yin_C_G0933_v136.md#scope) | Hyperbolic unit quotient infimum only. |
| [Finding](#finding) | [Pressure decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Selection of the pressure statement, arithmetic implication and two findings. |
| [Finding](#finding) | [Pressure assessment](Yin_R_G2152_v1.md#finding) | Independent coverage of v136 (1), limits and hyperbolic comparison at the matching candidate digest. |
| [Finding](#finding) | [Second pressure assessment](Yin_R_G2153_v1.md#finding) | Independent coverage of the same pressure quantifiers and quotient implication. |
| [Finding](#finding) | [Mask hypotheses](../../claims/Yin_C_G0933_v66.md#statement) | Measure restriction of the mask theorem distinguished from the determinant calculation. |
| [Finding](#finding) | [Gram matrix](../../claims/Yin_C_G0933_v66.md#gram) | Column ordering, initial basis and definition of the determinant. |
| [Finding](#finding) | [Taylor estimate](../../claims/Yin_C_G0933_v66.md#taylor) | Direct verification of (13) with multiplicities for arbitrary positive measure. |
| [Finding](#finding) | [Determinant selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the Taylor calculation only. |
| [Finding](#finding) | [Quotient energy](../../claims/Yin_C_G0933_v111.md#statement) | Hyperbolic minimal polynomial of a unit, nondivisibility and (2)–(3). |
| [Finding](#finding) | [Laurent tails](../../claims/Yin_C_G0933_v111.md#quotients) | Two-sided decay, shift direction, centering and Haar norm. |
| [Finding](#finding) | [Numerator uniformity](../../claims/Yin_C_G0933_v111.md#limit) | Infimum after the fixed-numerator estimate. |
| [Finding](#finding) | [Quotient decision](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral) | Selected statement, implication and review. |
| [Finding](#finding) | [Quotient assessment](Yin_R_G2127_v1.md#finding) | Independent coverage of the unchanged v111 bounds, tails and uniformity. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0932_v1.md#statement) | Two-filter definition of the height. |
| [Finding](#finding) | [Gaussian experiment](../../claims/Yin_C_G0932_v1.md#experiment) | Common independent Haar inputs, paired noisy images and bit prediction comparison. |
| [Finding](#finding) | [Erasure setup](../../claims/Yin_C_G0933_v69.md#statement) | Retained bits and the residue coordinates. |
| [Finding](#finding) | [Erasure amplitudes](../../claims/Yin_C_G0933_v69.md#characters) | Conditional Fourier statistic in the stated comparison. |
| [Finding](#finding) | [Stationary corrections](../../claims/Yin_C_G0319_v7.md#statement) | Prescribed stationary output and correction cost only. |
| [Finding](#finding) | [NZ20 edition](../literature/NZ20/readme.md#edition) | arXiv:2007.11138v2 and location of the sufficient overlap condition. |
| [Finding](#finding) | [NZ20 model](../../literature/pdf/NZ20--arxiv-v2.pdf#page=3) | Title page and pp. 3–4, Gaussian experiment, finite prior and log cardinality. |
| [Finding](#finding) | [NZ20 criterion](../../literature/pdf/NZ20--arxiv-v2.pdf#page=5) | Definition 1 and Theorem 2, threshold function and interval. |
| [Finding](#finding) | [AW10 edition](../literature/AW10/readme.md#edition) | arXiv:1101.0302v1 and information formula locators. |
| [Finding](#finding) | [AW10 model](../../literature/pdf/AW10--arxiv-v1.pdf#page=6) | Title page and p. 6, positivity and conditioning in (24) and (26). |
| [Finding](#finding) | [AW10 formulas](../../literature/pdf/AW10--arxiv-v1.pdf#page=8) | Equations (41)–(43), noncausal intensity integral and causal loss. |
