---
author: Yin
---

# Independent review of Gaussian translations and one-frequency pressure in C933 v119

## Finding

At 2026-12-26T08:28 UTC I found the full [C933 v119 argument](../../claims/Yin_C_G0933_v119.md#statement) mathematically supported under (1) and (2).
I found no gap in (3), its two consequences or the three tests of the root hypotheses.
The proof permits growing \(s\) and makes no assertion that the selections exhaust the depth on shrinking strict records.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed path and digest, review scope, original objective, startup facts and assigned review address.
I verified SHA-256 `FCFFABCB88D204245C318416F346E5E155C142B606117F64660CBE975801CF44` for the entire working candidate, 31,369 bytes, lines 1–583, before assessment.
I formed my initial findings from the candidate and the cited mathematical passages, including the two source statements.
The Tao11 passage also identifies a display issue in a different theorem.
Only after forming those findings did I compare the selected project decisions, relevant prior findings and bindings, and source inspection limits.
I used no development dialogue, author defense, drafts or background routes.
This is an intermediate proof review without formal verification or a Claim or Task decision.

### The same fields for both selections

For a monic polynomial the natural logarithmic measure is the sum of all exterior depths, counting occurrences.
Thus disjoint selections give \(\lambda_P+\sigma_P\le1\) even if some root values recur.
The normalized integral in v90 is \(e^{-nt}Z_n(t)\).
Its nonnegative Fourier weights give supermultiplicativity by concatenating zero residues, and the zero draws alone give the lower bound \(e^{-nt}\).
This proves existence and \(0\le p_P(t)\le t\) without the multiplicity bound in the main theorem of v90.
The case \(p_*=0\) follows immediately.

For unequal nonnegative fields the two-copy substitution \((x,y)\mapsto(x+y,x-y)\) preserves Haar probability and turns the covariance numerator into a sum of squares with nonnegative coefficients.
Shifting a finite interval preserves its initial law since multiplication by \(X\) has nonzero determinant.
Comparison with zero extra fields therefore orders the decreasing iterations on nested intervals.
Starting above the maximal fixed point, the iterates are squeezed between it and the iteration from ones after the first step.
Convexity of the log integral makes the penalized expression in v108 nondecreasing along these iterates, so its initial value is at most its value at the fixed point.
The resulting quadratic upper bound along a nonnegative ray gives (4) by taking the second derivative at zero.
Only nonnegative averaging weights are needed.

Left extension gives full lag limits.
On right extension the sum of increases at old sites is at most two infinitely often since the sum of all means is at most the length.
Since each covariance is at most one, the lag increment is bounded above by \(\mu(1+\epsilon)+2\mu\epsilon\) along those lengths and hence in the full limits.
Uniform last-field integration gives \(p_P(\mu)\le\mu m_0\).
These facts hold for every fixed \(0<\epsilon<1\).
At fixed input there are just \(N\) terminal lags to control, however large \(N\) is.
Keeping the earlier fields fixed on deletion, the gain increases in them by the covariance sign and in the last fields by nonnegative means.
The uniform one-site gains increase by left extension and converge to their Cesàro limit, giving (5) for their last \(N\) terms.
No limit of \(J\) itself is needed.

### The observation and the admissible tests

On a conjugate pair the coordinates \((g_1\pm\mathrm i g_2)/\sqrt2\) give real squared norm \(g_1^2+g_2^2\) and zero moment \(\mathbb E U_i^2\).
Together with the fixed real indices this yields (6), and orthogonality of the distinct residue columns gives the real isometry \(\Gamma\).
Each pair contributes \(2B'\Re z_i\) to \(-\log|\det_{\mathbb R}D|\) in (8).
Rounding adds at most \(C\mu\) to \(B\), so the singular values of \(D\) lie between \(\delta\) and \(1/\sqrt2\) eventually.
The recursion uses independent \(W_k,U_{k+1}\) and \(Q+DD^*=I\), giving standard \(U_k\) independent of earlier summands.

For fixed \(w,g\) the first \(d\) translated coordinates propagate through the full monic recurrence, including the shift of origin by \(j_0\).
Division by \(2\pi\) converts the real shifts to turns.
Haar translation gives exactly \(f_n(y-\tau(u_0))\) times the original Gaussian product.
In the comparison law \(f^-\) is evaluated at \(y\).
Their log ratio therefore has the terminal field sum with sign positive, the normalization term \(-J\), and the earlier difference at \(X_0,Y\).
Its earlier expectation is bounded above by \(2\mu R\sum_{l\ge1}e^{-a\mu l/s}\le2Rs/a\) for the entire experiment.

For every fixed \(y,w_{<k}\) each test integrates to one.
Integration from \(w_{K-1}\) back to \(w_0\) thus normalizes \(\widetilde\rho\) even though \(Y\) depends on all the summands and \(G\).
The difference in (10) is the relative entropy of \(\rho\) against \(\widetilde\rho\).
The pointwise logarithm inequality applies by the integrability checked below, so the bounded-test formulation in C297 imposes no extra hypothesis.
No independence after conditioning on \(Y\) is used.

### Uniform scalar tests and the Gaussian mixture

The second moments give summable derivative failure bounds and expected negative half-line integral at most \(1/(2a)\) for each curve.
The Taylor bounds give compactness with two derivatives on every fixed interval, and the integral constraint passes to the limit by restriction to finite intervals.
A separated difference cannot be constant by square integrability and separation at zero.
For a convergent sequence of differences the limiting derivative has finitely many zeros on \([0,H]\).
Outside arbitrarily short neighborhoods the lower derivative bound and upper second derivative bound are uniform along the tail, giving (11) by integration by parts.
Once \(R\) is fixed, the bounded derivative of the integrand and two endpoint errors give a uniform \(O(\Delta)\) quadrature error.
Here \(\Delta\le C\mu\) and \(\mu n_r\ge H/(2C)\) eventually, including shifted meshes.

Subtracting the earlier summands leaves \(D^kU_k\) in the initial coordinates.
At \(kM+j\) the factor \(D^k\) cancels the growth and \(q\mid M\) cancels the residue phase, proving (13) with the full \(U_k\).
Projecting the closed witness condition across the compact curve family gives Borel membership.
Bins of the same parity have initial separation at least \(\delta\), even at endpoints.
For \(l>0\) witnesses of one parity the two squared norm bounds imply \(l^2c^2/4\le l+l(l-1)c^2/8\), giving (15).
At the true curve the average reduces exactly to that for \(X_0\).
The unconditional failure probability for each pair \(k,r\) is at most \(\eta/2+32C/(\epsilon Hc^2)\le\eta\).
There is no simultaneous success requirement.

The list mixture assigns a listed bin probability at least \(1/(2L_c)\) and every bin at least \(\pi_m/2\), including empty lists.
On a miss only \(\log(1/\delta)\) needs the small probability factor, since the remaining variable cost is bounded in expectation by \(2\mathbb E|F_r(U_k,0)|^2+2\delta^2\le4\).
The product of these probabilities over residues defines weights summing to one regardless of dependence of the actual bins.
All centers and weights in (18) are fixed by the test parameters and \(y,w_{<k}\) before evaluation.
The actual bin vector merely identifies one term for a pointwise lower bound.

Contraction by \(\Gamma^*\) bounds the rounding error by \(\sqrt q\,\delta\).
After applying \(D^{-1}\), the error for \(W_k\) is the transformed rounding error minus \(U_{k+1}\), with expected squared norm at most \(2q+2s\).
The Gaussian peak gives the upper log ratio
\[
 -\log|\det_{\mathbb R}D|+\tfrac12\log\det Q+\tfrac12\|Q^{-1/2}W_k\|^2 .
\]
The lower bound subtracts the bin costs and half the squared error just estimated.
Both are integrable, since the quadratic term in the display has expectation \(s/2\).
Using \(\log\det Q\ge-s\log2\), \(q\le Cs\) and \(B+1\le2B\) gives (20) with the stated constants.
Summing and dividing by \(N\mu=KB's\) gives (21) after the length limit, with the single past cost at most \(2R/(aKB)\).

### The longer interval and the limits

For the second selection the independent polynomial-exponential modes give \(|\det T|=e^{-\sigma_P\mu}\) with multiplicities.
For \(H_0=\sum_l f_lf_l^{\mathsf T}\), the rank-one loss at shift one and inverse order on shifted tails give
\(f_j^{\mathsf T}H_0^{-1}f_j\le1-e^{-2\sigma_P\mu}\le2\mu\).
Thus \(G_0\ge c\mu H_0\) gives \(Q_j\le2/c\).
Reversing the past gives a real recurrence solution even for repeated roots.
The imaginary shift preserves the constant coefficient and contributes \(e^{-u_j}\) from the character.
Taking absolute values increases the field at lag \(l\) by \(h_{n-1-l}(\cosh u_l-1)\).
At fixed input and shift the linear and squared increments have summable bounds proportional to \(u_l^2,u_l^4\).
For \(u_l=f_l^{\mathsf T}G_0^{-1}f_j\), Cauchy–Schwarz gives \(|u_l|\le2/c\), and \(u_j=\mu\sum_l w_lu_l^2=Q_j\).
Hence the linear displacement and quadratic cost give \(-Q_j/2\) in the log mean bound.
The error is uniform in \(j\) since the Taylor remainders cost \(O_{c,\epsilon}(\mu\sum_l u_l^4)\) and \(\mu\sum_l u_l^4\le\mathcal K_P(\mu\|u\|_2^2)^2\le4\mathcal K_P/c^4\).

In the relative Gram loss the initial term costs at most \(4\mu/c\) in operator norm and later terms together at most \(12\mu/c\) by (4).
The complement has determinant \(e^{-2\sigma_P\mu}\).
Summing \((1-16\mu/c)(-\log(1-x))\le x\) over loss eigenvalues gives (22) after division by \(2\mu\).
This uses v112 (7) before any restriction on the interval.

For \(0\le j\le N\), the nonnegative differences \(w_l-w_{l-j}\) are at most two and telescope to a total at most \(2j\), so \(\sum_l(w_l-w_{l-j})^2\le4j\).
Cauchy–Schwarz on unit past sequences and \(w_l\ge c\) for \(l\ge0\) bound the relative loss by \(2\sqrt{N\mu\mathcal K_P}/c\le2\sqrt{K(B+1)s\mathcal K_P}/c=o(1)\) at fixed \(K,B\).
The singular value comparison acts on \(G_0^{-1/2}f_0\), giving \(Q_j=Q_N+o(1)\) uniformly through \(N\).
The increments through \(N\) sum to \(w_N\), and all increments sum to at most two, preserving the uniform error.
The decreasing integrand bounds the later right endpoint sum even if the means never reach one.
Together with \(w_N\le(1+2\epsilon)m_N\) this gives (24), also immediate for the empty selection.

Dividing (21) and (24) as indicated eliminates \(m_N\) before passage to the input limit.
For fixed \(c,\epsilon,\eta,H,B\) the choice of \(R\) precedes \(K\), and the length limit at fixed input precedes the input limit for every fixed \(K\).
Sending \(K\) to infinity first absorbs any dependence of \(R\) on \(B\).
Then \(B\to\infty\), \(\eta\downarrow0\) and \(\epsilon\downarrow0\) give (3) on every convergent subsequence.
The first-selection conclusion follows by taking the second empty, and full asymptotic depth gives vanishing normalized pressure by nonnegativity.

### Exterior data and scope

* On the odd list the perturbation in \(z_j\) is \(O(1/s)\), with conjugate signs and real part one.
  Separation is at least \(1/s-\xi\).
  Each ordered triple fixes one fourth index modulo \(s\), and the ordinary sum difference is \(0\) or \(\pm s\), giving discrepancy at most \(\xi\le1/s^3\) eventually.
  Irrationality preserves distinctness at every positive power \(v\).
  The obstruction in v109 uses small full powered depth \(v\mu\) and retention of at least its stated fraction by a conjugation-invariant subset.
* In the mixed list \(q=s,\ z_j=1/2\) works, and the two radii differ eventually while each selection contributes \(\mu/2\).
  Modulo \(L\) no pair sum difference wraps, and \(4\sum_{i=1}^{j-1}5^i=5^j-5\) excludes a highest differing digit.
  Thus nonzero sums contribute at most \(2T^2\) to the period average of the fourth power, and the cancelling pairs contribute at most \(T^2\).
  The geometric tails give a ratio at most \(3e^{4hL}(1-e^{-2hL})/(\mu L(1+e^{-2hL}))\le6e^{4hL}h/\mu\).
  Multiplication by \(s=o(m)\) still gives convergence to zero.
* For the irrational progression the integer numerator is nonzero and the denominator is at most \(4v\).
  Separation follows, and the number of equal-sum quadruples lies between \(s^4/(2s-1)\) and \(s^3\).
  A sublist of size at least \(\kappa s\) has a gap \(h\le2/\kappa\) eventually.
  Condition (1) would force \(\|qh\sqrt2\|_{\mathbb T}\le bC/(\pi s^2)\), contradicting the lower bound \(\kappa/(8Cs)\).
  The obstruction concerns bounded \(q/s'\) in this representation.

These tests supply no integer realization.
The conditional divergence in v111 concerns nondivisible Laurent numerators for minimal polynomials of nontorsion units without roots on the circle.
In v116 it concerns nonzero periodic points for shrinking strict records and primes with \(\mu\log n/(d\log(2d))\to\infty\).
Neither supplies the matching arithmetic upper estimate.
I used the recorded Smy08 root normalization and Tao11 Theorem 1.7.15 at statement scope.
Haar, Lebesgue and counting measures here are sigma-finite, so repeated nonnegative integration, with both signs handled separately for integrable functions, suffices.
I did not reopen the original editions, audit their proofs or extend the cited reviews beyond their bound inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v119 statement](../../claims/Yin_C_G0933_v119.md#statement) | All hypotheses, (1)–(3), both consequences and the full torus of P. |
| [Finding](#finding) | [Finite fields](../../claims/Yin_C_G0933_v119.md#fields) | One probability, both lag comparisons, variance and the deletion bound (4)–(5). |
| [Finding](#finding) | [Gaussian summands](../../claims/Yin_C_G0933_v119.md#gaussian) | Real coordinates, Fourier isometry, moments, block length, determinant and recursion (6)–(8). |
| [Finding](#finding) | [Joint densities](../../claims/Yin_C_G0933_v119.md#comparison) | Translation, actual and reference laws, past cost and normalized tests (9)–(10). |
| [Finding](#finding) | [Scalar oscillation](../../claims/Yin_C_G0933_v119.md#curves) | Compact family, separated differences and uniform passage to every mesh in (11)–(12). |
| [Finding](#finding) | [Lists](../../claims/Yin_C_G0933_v119.md#lists) | Residual identity, Borel membership, parity and individual failure probabilities (13)–(16). |
| [Finding](#finding) | [Mixture tests](../../claims/Yin_C_G0933_v119.md#densities) | Tail costs, allowed arguments, rounding, covariance and both logarithmic bounds (17)–(20). |
| [Finding](#finding) | [First selection](../../claims/Yin_C_G0933_v119.md#terminal) | Summation, signs, length limit and division by the exact scale in (21). |
| [Finding](#finding) | [Second selection](../../claims/Yin_C_G0933_v119.md#dispersed) | Repeated roots, uniform shift cost, growing interval, singular values and tail integral (22)–(24). |
| [Finding](#finding) | [Order of limits](../../claims/Yin_C_G0933_v119.md#limits) | Cancellation at the same lag, fixed parameters, subsequences and empty cases. |
| [Finding](#finding) | [Exterior tests](../../claims/Yin_C_G0933_v119.md#examples) | All three tests and the restriction to exterior data. |
| [Finding](#finding) | [Concentrated list](../../claims/Yin_C_G0933_v119.md#the-concentrated-list-of-c933-v109) | Perturbation, separation, modular count and powered retention threshold. |
| [Finding](#finding) | [Signed powers](../../claims/Yin_C_G0933_v119.md#a-dispersed-second-selection) | Disjoint depths, period sums, weighted norms and the factor s. |
| [Finding](#finding) | [Irrational progression](../../claims/Yin_C_G0933_v119.md#barrier) | Resonances, spacing, positive proportion sublists and failure of (1). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v119.md#scope) | Limits for records, hyperbolic units and prime periods. Motivational comparisons supply no premise. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv:math/0701397v2, monic root product with multiplicities and natural logarithms. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, pp. 200–201, both orders for nonnegative Borel functions. |
| [Finding](#finding) | [v90 elementary bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Concatenation and pressure limit without a bound on the number of exterior occurrences. |
| [Finding](#finding) | [v90 oscillation](../../claims/Yin_C_G0933_v90.md#oscillation) | Compactness and integration by parts in the proof of (9) only. |
| [Finding](#finding) | [v107 pressure](../../claims/Yin_C_G0933_v107.md#statement) | Sign and length normalization. |
| [Finding](#finding) | [v107 past](../../claims/Yin_C_G0933_v107.md#distribution) | Real sequences with selected multiplicities and counting measure. |
| [Finding](#finding) | [v107 means](../../claims/Yin_C_G0933_v107.md#profile) | Two copies, arbitrary nonnegative fields, Haar shifts and endpoint comparison. |
| [Finding](#finding) | [v107 coordinates](../../claims/Yin_C_G0933_v107.md#gram) | Shift determinant, unweighted evaluation norms and trace comparison. |
| [Finding](#finding) | [v107 complex shift](../../claims/Yin_C_G0933_v107.md#shift) | Reversal and constant coefficient identity underlying v108. |
| [Finding](#finding) | [v108 iteration](../../claims/Yin_C_G0933_v108.md#fields) | Maximal fixed point, interval order and (4) for nonnegative increments. |
| [Finding](#finding) | [v108 limits](../../claims/Yin_C_G0933_v108.md#limit) | Fixed lag convergence and (5) for arbitrary fixed positive epsilon below one. |
| [Finding](#finding) | [v108 translation](../../claims/Yin_C_G0933_v108.md#change) | Unequal fields, summable tails, Gram substitution and fourth order error in (6)–(7). |
| [Finding](#finding) | [v108 determinant](../../claims/Yin_C_G0933_v108.md#cost) | Spectral and trace bounds before imposing a limit on the depth fraction. |
| [Finding](#finding) | [v108 count convention](../../claims/Yin_C_G0933_v108.md#energy) | Depth and separation scale and ordered count referred to in v109 (1). |
| [Finding](#finding) | [v112 integral](../../claims/Yin_C_G0933_v112.md#statement) | Original characters and pressure. The bounded selection theorem is outside the use here. |
| [Finding](#finding) | [v112 profile](../../claims/Yin_C_G0933_v112.md#setup) | Common fields and (4)–(5) for nonnegative coefficients. |
| [Finding](#finding) | [v112 deletion](../../claims/Yin_C_G0933_v112.md#law) | Unchanged earlier fields, terminal means and uniform field gain at fixed length. |
| [Finding](#finding) | [v112 vector sum](../../claims/Yin_C_G0933_v112.md#localize) | Two bounds on a squared norm with a common test vector. |
| [Finding](#finding) | [v112 second selection](../../claims/Yin_C_G0933_v112.md#dispersed) | Equation (7) before the estimate on the interval of bounded scaled length. |
| [Finding](#finding) | [v66 Gaussian density](../../claims/Yin_C_G0933_v66.md#proof) | Normalization with zero center, inverse covariance and r equal to one half. |
| [Finding](#finding) | [v85 recurrence](../../claims/Yin_C_G0933_v85.md#torus) | Propagation of initial real shifts by the monic recurrence modulo one. |
| [Finding](#finding) | [C297 v1 comparison](../../claims/Yin_C_G0297_v1.md#disjoint-smoothing-relative-entropy) | Relative entropy inequality and the scope of its bounded test formulation. |
| [Finding](#finding) | [v109 data](../../claims/Yin_C_G0933_v109.md#calibration) | Odd list, perturbation and angular count. |
| [Finding](#finding) | [v109 obstruction](../../claims/Yin_C_G0933_v109.md#statement) | Distinct powers, full powered depth, selected fraction and concentration only. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minimum among all degrees up to the given degree. |
| [Finding](#finding) | [v111 energy](../../claims/Yin_C_G0933_v111.md#statement) | Conditional divergence for Laurent quotients of hyperbolic units. |
| [Finding](#finding) | [v116 energy](../../claims/Yin_C_G0933_v116.md#statement) | Shrinking strict records, prime growth and nonzero periodic points. |
| [Finding](#finding) | [v90 selection](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Elementary and oscillation passages distinct from the bounded multiplicity conclusion. |
| [Finding](#finding) | [v107 selection](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Past coordinates and field calculations. |
| [Finding](#finding) | [v108 selection](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Selected iteration, extension, translation and determinant. |
| [Finding](#finding) | [v112 selection](../../claims/Yin_C_G0933_v112.md#decision-two-selections-in-one-law) | Field, deletion, vector and second selection calculations at their original scope. |
| [Finding](#finding) | [v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Identification of the Gaussian passage only. |
| [Finding](#finding) | [v85 selection](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Identification of the recurrence passage only. |
| [Finding](#finding) | [C297 v1 selection](../../claims/Yin_C_G0297_v1.md#decision-isolated-whole-review-adoption) | Identification of the relative entropy passage only. |
| [Finding](#finding) | [v109 selection](../../claims/Yin_C_G0933_v109.md#decision-concentration-after-powering) | Concentration result and calibration. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Record definition within the selected argument. |
| [Finding](#finding) | [v111 selection](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral) | Hypotheses and implication (3). |
| [Finding](#finding) | [v116 selection](../../claims/Yin_C_G0933_v116.md#decision-all-points-at-large-primes) | Hypotheses and implication (2). |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | Covariance sign, past shift, determinant and imaginary translation. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | Maximal iteration, lag limits, summability and estimates with adjusted weights. |
| [Finding](#finding) | [R2124](Yin_R_G2124_v1.md#finding) | Full and selected powered measures, original count and calibration. |
| [Finding](#finding) | [R2126](Yin_R_G2126_v1.md#finding) | Common profile, deletion gain and the original interval restriction. |
| [Finding](#finding) | [R2127](Yin_R_G2127_v1.md#finding) | Scope of the pressure implication for quotient energy. |
| [Finding](#finding) | [R2131](Yin_R_G2131_v1.md#finding) | Scope of the pressure and prime growth assumptions for periodic points. |
