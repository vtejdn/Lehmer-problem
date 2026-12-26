---
author: Yin
---

# Independent review of the two exterior selections in C933 v112

## Finding

At 2026-12-26T06:00 UTC I found no gap in the [statement of C933 v112](../../claims/Yin_C_G0933_v112.md#statement) or its proof.
The argument establishes (2) for the stated disjoint selections, (3) for irreducible inputs at each fixed \(B>1\), and the conditional transition with its finite-length lower bound.
It leaves the intermediate depth fraction uncontrolled in general and gives no verdict on G0001.

I conducted this initial review as a separate Codex reviewer for Sheng Yin, with no role in developing the proof.
I received the fixed input identifiers, the mathematical scope and instructions to check the whole argument, including the event, uniformity, order of limits and restrictions to sublists.
I formed my findings from the candidate and the mathematical passages of its inputs before consulting relevant source evidence, decisions and earlier findings.
I used no development dialogue or author defense.
The earlier reviews below concern only the indicated interfaces.
I checked the new applications directly.

The working v112 file had SHA-256 `1AE0A36688289051B5C7571B478D89A52D068157AB69C4B23FC53A3B4E7C10A4`.
For v110 I verified that the first 17,836 bytes had SHA-256 `2D0A0646B21DDB4DF93342E3DB2CD1DEC24063C2ADC47ECC3EFC6B0DF5E02D58`.
Only that predecision body through the proof of concentration (2) supplies mathematics here.
I excluded the appended assessment and did not assume the depth hypothesis (1) of v110.

### The common profile

The integral of v90 is \(e^{-nt}Z_n(t)\) in v112, so the limiting negative logarithm per site is \(\Psi(P,t)=t-p(t)\).
The Fourier coefficients of each normalized factor are nonnegative and sum to one.
Two zero residues concatenate to a zero residue by multiplying the second by the appropriate power of \(X\).
Thus the negative logarithms are subadditive and the limiting rate is the infimum over lengths.
The constant contribution from the zero draws and the pointwise upper bound one give \(0\le p(t)\le t\).
These facts use the full monic recurrence without any bound on the number of exterior roots.
Together with disjointness and the total depth identity, they allow extraction of joint limits \(p_*,\lambda,\sigma\) in \([0,1]\).
For \(p_*>0\) fix \(0<c<p_*\) and \(0<\epsilon<1\), so \(p(\mu)/\mu\ge c\) eventually.

For nonnegative fields the constant coefficient expansion gives nonnegative means.
In the two-copy formula for twice a covariance, the surjection \((x,y)\mapsto(x+y,x-y)\) preserves Haar probability.
The product of two cosine differences becomes the product of the same two sines in each copy times four.
Expanding the resulting exponential gives nonnegative multiples of squares of real integrals, also for unequal fields.
Hence each covariance lies in \([0,1]\), the upper bound following by Cauchy–Schwarz.
The transpose of multiplication by \(X\) preserves Haar probability since \(P(0)\ne0\).
These facts justify order comparison of the decreasing iterations on nested intervals, including shifts to fix the last site.

At each fixed \(P\), adding on the left gives convergence at each lag, and adding on the right increases the lag by one.
For infinitely many lengths the sum of the increases on old sites is at most two, since the total of all means is at most the length.
On those lengths the change at each old site is bounded by \(\mu(1+\epsilon)+2\mu\epsilon\) by integrating the field derivatives.
The full lag limits thus give (4) for each fixed \(0<\epsilon<1\).
Integrating the uniform last field from zero to \(\mu\) bounds the log increment by \(\mu\) times the adjusted endpoint mean, giving \(p(\mu)\le\mu m_0\) on averaging.

For v108 (4), the tangent inequality for the log integral shows that its quadratically penalized value is nondecreasing under iteration.
A start above the maximal fixed point is squeezed after one step between that point and the iteration from ones.
This proves the upper bound even for large nonnegative perturbations.
At the fixed finite field the linear terms agree along the ray \(s u\), \(s\ge0\), and the quadratic coefficient of the log integral is half the variance.
This gives v112 (5) with precisely \(1/(\mu\epsilon)\).
Every use below has nonnegative coefficients.

### The dispersed selection

Write \(\mathcal K_P\) for the supremum in (1).
In the nonzero selected space the polynomial multiples of the exponentials are linearly independent, since the shift factors annihilating the other roots act invertibly on the remaining component.
The shift has determinant of modulus \(e^{-\sigma_P\mu}\), including the selected multiplicities.
For \(H_0=\sum_l f_l f_l^{\mathsf T}\), the rank-one loss under \(T\) gives \(f_0^{\mathsf T}H_0^{-1}f_0=1-e^{-2\sigma_P\mu}\).
The shifted tail is bounded by \(H_0\), so inverse order bounds every squared evaluation norm by \(2\mu\).
Consequently \(G\ge c\mu H_0\) gives \(q_j\le2/c\).

For each fixed lag and input, reversing the past produces a solution of the full recurrence, including when fewer than \(d\) observations are used.
Using its first \(d\) entries divided by \(2\pi\) as the imaginary part of the translation shifts each phase in radians by \(\mathrm i a_l\).
Absolute convergence preserves the constant coefficient, the character gives \(e^{-a_j}\), and taking the modulus multiplies the fields by \(\cosh a_l\).
The resulting increments are nonnegative.
In taking the length limit in v108 (6), the linear and squared increments have summable majorants proportional to \(a_l^2\) and \(a_l^4\) for fixed \(a\).
For \(a_l=f_l^{\mathsf T}G^{-1}f_j\), one has \(|a_l|\le2/c\), \(a_j=\mu\sum_l w_l a_l^2=q_j\), and
\[
  \mu\sum_l a_l^4\le \mathcal K_P(\mu\|a\|_2^2)^2
                  \le 4\mathcal K_P/c^4.
\]
Thus the linear and quadratic terms give \(-q_j/2\) in the upper bound for \(\log m_j\), with error \(O_{c,\epsilon}(\mathcal K_P)\) uniformly over all lags.

Put \(\Delta w_l=w_l-w_{l-1}\).
In \(G^{-1/2}(G-TGT^{\mathsf T})G^{-1/2}\) the initial term costs at most \(4\mu/c\) in norm.
The rest costs at most \(12\mu/c\) since \(\Delta w_l\le(1+2\epsilon)(1+3\epsilon)\mu\) for \(l>0\).
The complement has determinant \(e^{-2\sigma_P\mu}\).
Summing \((1-16\mu/c)(-\log(1-x))\le x\) over the eigenvalues of the difference gives (7) after division by \(2\mu\).
No limit of the selected fraction enters this calculation.

For fixed positive integer \(A\) let \(L=\lfloor A/\mu\rfloor\) and extend the weights by zero at negative indices.
For every \(0\le j\le L\), the nonnegative differences \(w_l-w_{l-j}\) have sum at most \(2j\) and squared sum at most \(4j\).
Cauchy–Schwarz on unit past sequences therefore bounds the relative quadratic form loss by \(2\sqrt{A\mathcal K_P}/c\).
At fixed \(A\) this tends to zero, uniformly in the dimension and \(j\).
The squared singular values of \(G^{-1/2}T^jG^{1/2}\) then give \(q_j=q_L+o_A(1)\) throughout this range.
Since \(\sum_l\Delta w_l\le2\), the error stays small on summation.
The first \(L+1\) increments total \(w_L\).
Their contribution and the later right endpoint sums in (7) are bounded, up to \(o_A(1)\), by
\[
 (1+2\epsilon)\left(-m_L\log m_L+\int_{m_L}^1-\log u\,du\right)
   =(1+2\epsilon)(1-m_L).
\]
Here the integrand decreases and the profile need only have limit at most one.
This proves (6), including the trivial empty case.

### The bounded selection and the simultaneous event

For \(\lambda>0\), extraction fixes the conjugation pattern and all radial limits.
Discarding zero limits loses zero limiting fraction because this list is bounded.
In the construction of v90 the diagonal extraction of rescaled integer angle relations uses only this finite list and the common scale \(\mu\).
After subtraction of the antisymmetric linear drift, relations in the subgroup have error \(o(\mu)\), and for each other fixed character the distance to the nearest integer divided by \(\mu\) diverges.
The geometric sum bound gives (9) on subintervals by trigonometric approximation, with zero boundary mass in time.
The character integrals distinguish the classes even on disconnected \(H\).
This needs only qualitative approximation on a fixed torus.

The iterated integrals of v90 respect the multiplicity bound by increasing polynomial degree only at a matching exponent.
They converge on compact time intervals to \(u^j e^{\eta u}\).
For \(b<0\) the terms on a bounded coordinate box are bounded by a constant times \((1+|\mu b|^m)e^{\kappa\mu b}\) with \(\kappa=\frac12\min_i\lambda_i>0\).
Grouping \(\mu b\) in unit intervals bounds the sum times \(\mu\) uniformly in the input and block length.
Conjugate lists are paired, and taking real parts for a fixed group stays in the span of its full conjugation-closed list.
Each real coordinate has the rate of its group, including both coordinates of a complex coefficient.
Thus \(\det D_A=e^{(1-\delta)\lambda A}\).
The total rate one in v90's volume argument is unnecessary.

Within each \(U_{\eta,j}\) the characters are distinct after grouping.
Their orthogonality forces all its coefficients to vanish if the sum vanishes on \(H\).
Taking all \((\eta,j)\) therefore leaves zero common kernel on the real coefficient space.
Compactness of its unit sphere gives finitely many neighborhoods as in (10), with cutoffs supported inside the corresponding angular neighborhoods and positive at a point of \(H\).
Each cutoff has positive Haar integral by translation invariance and compactness.
The choices and their minimum positive integral can be fixed independently of \(A\).

For a separated pair, (10) is applied to \(D_A(z-z')\), whereas the empirical convergence is applied to \(z-z'\) in the doubled cube.
Every coefficient in a given \(U_{\eta,j}\) has the same rate \(\Re\eta\), so scaling commutes with the character sum.
For every \(h\) in the chosen support on \(H\), the rate factors at each full interval start \(k\ge(1-\delta)A\) dominate those in \(D_A\).
The inverse polynomial translation costs at most a fixed multiple of \((1+A)^m\).
The proof of v90 (9) controls the modulus of the character integral.
Indeed normalization by the largest coefficient gives a subsequential \(C^2\) limit which is real and nonconstant by independence from the constant function.
Off arbitrarily short neighborhoods of its finitely many critical points, integration by parts gives decay of the complex integral.
Thus \(C_2\) can be fixed independently of \(A\) for the \(\xi/3\) bound.
Normalization cancels the angular weight in the endpoint loss \(2/(\delta A)\).
For fixed large \(A\), the sampled linear forms are uniformly bounded on the doubled cube, so a finite net gives uniform convergence there for all finitely many cutoffs.
The denominators satisfy \(\mu U_a^*\to\delta A\int_H g_a\,dh>0\).
These facts give (13) with no uniformity requirement as \(A\) grows.

In a subfamily with one common pair color, the weighted unit vectors on the positive weights have mutual inner products of modulus at most \(\xi\).
All have real pairing at least \(c/2\) with the same offset vector because (11) imposes every test.
For \(r\) such points, \(r^2c^2/4\le r+r(r-1)\xi\) fails for fixed large \(r\).
The finite Ramsey bound applies to unordered pairs since reversal conjugates the correlation.
One can also check this finite implication by successively retaining a largest color class of neighbors of a chosen vertex.
From a sufficiently large finite set this allows \(s(r-1)+1\) choices with a nonempty remainder, so \(r\) chosen vertices have the same forward color.
A maximal separated family therefore has bounded size and covers the good set by the stated inverse images.
The ratio of each box volume to the cube volume is at most \((C_2(1+A)^m)^m/\det D_A\), giving (12) uniformly in all offsets.

### Comparing the two laws

Let \(t_z\) denote the translation of the initial coordinates in turns and \(\rho^-\) the density with the last fields removed.
The recurrence adds \(y_b(z)\) at site \(n-L+b\).
All observations in the exponent of \(\rho^-\) acquire shifts with negative indices \(b\), so for every \(n>L\)
\[
 \nu^-(E)=\int {\bf1}_E(x+t_z)\rho^-(x+t_z)\,dx
 \le e^{2\pi(1+\epsilon)C_0}\int {\bf1}_E(x+t_z)\rho^-(x)\,dx .
\]
The translated indicator is Borel on the product of the cube and the torus.
Averaging with normalized cube volume and using Tonelli for nonnegative functions gives (14) by (12).
The earlier fields stay fixed throughout.

For a fixed sufficiently late input all \(L\) terminal means eventually lie in \([3c/4,m_L]\) as \(n\) grows, by left enlargement and the finite set of lags \(0,\ldots,L-1\).
The coefficients of test \(a\) have squared sum at most \(1/U_a^*\), and those for \(W/(\mu L)\) at most \((1+\epsilon)^2/L\).
The expectation of \(W/(\mu L)\) is at most \((1+\epsilon)m_L\).
Thus the failure probability in (15) is bounded by
\[
  \frac{16}{c^2\epsilon}\sum_{a=1}^s\frac{1}{\mu U_a^*}
    +\frac{(1+\epsilon)^2}{\epsilon\zeta^2\mu L}.
\]
At fixed \(A\), the displayed bound tends along the inputs to
\[
  \frac{16}{c^2\epsilon\delta A}\sum_{a=1}^s\frac{1}{\int_H g_a\,dh}
    +\frac{(1+\epsilon)^2}{\epsilon\zeta^2 A}.
\]
This is \(O(1/A)\) at fixed positive parameters and proves (15) by a union bound, irrespective of overlap or dependence among the tests.

The gain \(J\) is nondecreasing in each earlier field by the covariance sign, and in each last field by nonnegativity of its mean.
It dominates the gain for uniform fields \(\mu\).
Uniform one-step increments are nondecreasing with length by shifting and adding on the left at every value of the last field in \([0,\mu]\).
They are bounded and their averages tend to \(p(\mu)\), so the last \(L\) increments sum to \(Lp(\mu)+o_n(1)\) at fixed input and \(L\).
Combining \(d\nu^-/d\nu_n=e^{J-W}\) on the event in (15) with (14) gives
\[
 \mu L\big((1+\epsilon)m_L+\zeta\big)
 \ge J+(1-\delta)\lambda A-m^2\log(1+A)-\log(2C_3).
\]
Only the uniform lower bound for \(J\) needs a length limit.
Next take the input limit inferior at fixed \(A\), using \(\mu L\to A\), to get (16).

On the subsequence fixing all three limits, (6) bounds \(\limsup m_L\) by \(1-\sigma/(1+2\epsilon)\) for every fixed \(A\).
Combining with (16) and then taking \(A\to\infty\), \(\zeta,\delta\downarrow0\) and finally \(\epsilon\downarrow0\) proves (2).
No common rate of convergence in these parameters is needed.
If \(\lambda=0\) the endpoint lower bound for \(m_L\) suffices in (6).
If \(p_*=0\), disjointness already gives the result.
Further extractions preserve the three limits, accounting for all subsequences.

### The irreducible specialization

The coefficient bound \(\binom d j e^\mu\) leaves only finitely many integer polynomials at bounded degree and bounded measure, forcing \(d\to\infty\) along the sequence.
Eventually \(d>B^2\), so the two closed cutoff conditions are disjoint, the larger depths number at most \(B\), and the remainder is exactly the open range in (3).

I checked the following restriction of v110 with \(D=d/\mu\) unchanged.
For late inputs, \(1\le |P(0)|\le e^\mu\) makes each root a unit, and irreducibility with positive measure excludes torsion.
For \(0<|k|=o(D)\) its \(k\)-th power has absolute height \(|k|\mu/d\to0\) and belongs to no proper algebraic subgroup of \(\mathbb G_m\).
Bilu's one-dimensional theorem applies with a bounded continuous phase test, with equal embedding multiplicities even when powers coincide.
An unbounded number of Fourier coefficients of size at least \(\eta\) in \([-CD,CD]\) would yield a fixed number \(r>\eta^{-2}\) in an interval of length \(o(D)\) on a subsequence, by dividing into equal intervals whose number grows more slowly than the count.
After phase alignment their character sum has squared norm \(r+o(1)\) and mean at least \(r\eta\), which is impossible.
This verifies v110 (5) without any assumption on the depths.

For the polynomials of v110 with \(K,C\) fixed, \(F=\mu|Q|^2\) has Fourier coefficients of magnitude at most \(\mu\) and absolute sum at most \(K\).
Hence \(\int F_r\,d\omega\le O_{C,\eta}(\mu)+K\eta\) uniformly in the polynomial and radius.
Take the input limit before sending \(\eta\downarrow0\).
The monotone sum of absolute coefficients times \(r^{|k|}\) controls changes in the smoothing radius \(r\) in sup norm.
A net with size bounded at each fixed tolerance, followed by decreasing the tolerance, gives \(\int F_*\,d\omega=o(1)\).
The chosen measure \(\Lambda=\sum_{0<h_\beta\le B\mu/d}h_\beta\delta_{\theta_\beta}\) satisfies \(\Lambda\le B\mu\omega\).
Hence \(\int F_*\,d\Lambda=o_B(\mu)\) directly.

All factors of the restricted product \(\Theta\) correspond to these same atoms.
At fixed \(\tau\), the disjoint merged arcs have \(\sum_J a_J=\Lambda(\mathbb T)/\tau\le\mu/\tau\).
The lower Poisson bound on each enlarged arc gives \(\int_U F\le C\tau^{-1}\int F_*\,d\Lambda\).
For the analytic sum in v110 (9), pairing the kernels with \(a_J\le a_I\) bounds the inner weighted sum by a constant via integration on the disjoint arcs \(J\).
The squared norm of the sum is therefore \(O(\sum_J a_J)\).
Off \(U\), both denominators in the logarithmic derivative are bounded below by a constant times \(d_J\).
The errors \(O(h_\beta a_J/d_J^2)\) sum to at most a constant times \(\tau\) times the real part of that analytic sum.
The logarithm is imaginary, giving \(\int_{\mathbb T\setminus U}|1-\Theta|^2\,dx=O(\tau\mu)\).
Multiplying by \(F\le K\) there, using \(|1-\Theta|\le2\) on \(U\), dividing by \(\mu\) and letting \(\tau\downarrow0\) after the input limit gives v110 (7).

Irreducibility in characteristic zero ensures simple roots.
Conjugating a selected geometric series in the circle pairing with \(\Theta Q\) gives evaluation at \(1/\bar\beta\), a zero of the selected product.
Taking normalized restrictions of \(a\) to the tested lags gives uniform vanishing mass up to \(CD\).
The nonincreasing squared evaluation norms sum to the rank, at most \(d\), so at most \(K/\mu\) lags beyond \(CD\) contribute at most \(K/C\).
Let \(C\to\infty\) at fixed \(K\).
On the lags with \(|a_l|^2>\eta\mu\), use \(K=1/\eta\) and the squared evaluation bound \(2\mu\).
The normalized fourth moment is at most \(\eta\) plus twice the mass on those lags.
Taking the input limit before \(\eta\downarrow0\) proves (1), including the empty-space convention.
These steps are independent of the near-total selected depth required by v108 and the global tail condition in v110.

Thus (2) gives (3) at fixed \(B\).
Taking the limit superior before \(B\to\infty\) under the stated extra condition gives \(p(\mu)/\mu\to0\).
Concavity up to \(\mu\), monotonicity thereafter and the infimum over lengths give
\[
 -\frac1n\log(e^{-nt}Z_n(t))
 \ge \Psi(P,t)\ge (1-p(\mu)/\mu)\min(t,\mu)
 \qquad(n\ge1,\ t>0).
\]
The limiting ratio \(\Psi(P,t)/\min(t,\mu)\) equals \(1-p(\mu)/\mu\) at \(t=\mu\).
The separate upper bound \(\Psi\le\mu\) follows from the fixed-\(P\) ellipsoid in v90, since the Taylor rows in v66 give \(\log\sqrt{\det W_n}\le n\mu+O_P(\log(2n))\) with multiplicities.
Only the lower estimate is asserted at every finite length.

I used the cited local source inspections at statement and applicability scope, including Ram30 Theorem B for pairs, Tao11 preliminary Theorem 1.7.15 for the product integral and Bil97 Theorem 1.1 in dimension one.
The repeated order in Tao11 Theorem 1.7.21(iii) and the disputed quantitative rate in Tao10 play no role.
I did not re-audit the original source proofs or the entire earlier chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v112 statement](../../claims/Yin_C_G0933_v112.md#statement) | All hypotheses, both empty cases, (1)–(3), the iterated condition and the finite-length conclusion. |
| [Finding](#finding) | [v112 common fields](../../claims/Yin_C_G0933_v112.md#setup) | Subsequences, endpoint and increment bounds, one-sided variance bound (5) and the target (6). |
| [Finding](#finding) | [v112 dispersed selection](../../claims/Yin_C_G0933_v112.md#dispersed) | Uniform translation and trace in (7), relative loss for all shifts through L, summation and (6). |
| [Finding](#finding) | [v112 real modes](../../claims/Yin_C_G0933_v112.md#modes) | Bounded sublist, positive rates, multiplicities, real coordinates, (8)–(9) and the ambient extension. |
| [Finding](#finding) | [v112 block event](../../claims/Yin_C_G0933_v112.md#localize) | Simultaneous cutoffs, scaled separation, uniform oscillation, finite nets, pair coloring and volume in (10)–(13). |
| [Finding](#finding) | [v112 two laws](../../claims/Yin_C_G0933_v112.md#law) | Translation in turns, fixed earlier fields, both event probabilities, partition gain and the ordered limits in (14)–(16). |
| [Finding](#finding) | [v112 combination](../../claims/Yin_C_G0933_v112.md#combination) | Joint use of the lag profile, all remaining limits, restricted v110 proof, strict cutoff range and transition. |
| [Finding](#finding) | [v112 scope](../../claims/Yin_C_G0933_v112.md#scope) | Mathematical comparison and remaining intermediate depths, without a Task assessment. |
| [Finding](#finding) | [G0001 objective](../../tasks/Yin_T_G0001_v1.md#contract) | Opening mathematical question and total measure convention for scope comparison only. |
| [Finding](#finding) | [v107 normalization](../../claims/Yin_C_G0933_v107.md#statement) | Natural total measure, Haar probability, limiting pressure and finite negative logarithms. |
| [Finding](#finding) | [v107 real past](../../claims/Yin_C_G0933_v107.md#distribution) | Submultisets, polynomial orders, conjugate coefficients, concentration and the stated target (3). |
| [Finding](#finding) | [v107 cosine means](../../claims/Yin_C_G0933_v107.md#profile) | Unequal fields, covariance sign, stationarity, endpoint bound and the uniform increments used for J. |
| [Finding](#finding) | [v107 Gram matrix](../../claims/Yin_C_G0933_v107.md#gram) | Triangular action, positivity, evaluation bound, matrix tails and trace with the selected depth. |
| [Finding](#finding) | [v107 imaginary translation](../../claims/Yin_C_G0933_v107.md#shift) | Reversed recurrence, radians, preservation of the constant coefficient and the hyperbolic cosine factor. |
| [Finding](#finding) | [v108 Theorem 1](../../claims/Yin_C_G0933_v108.md#statement) | Fourth moment normalization and separation of the theorem's total-depth premise from the calculations used. |
| [Finding](#finding) | [v108 iteration](../../claims/Yin_C_G0933_v108.md#fields) | Monotone maximal solution on nested intervals and (4) for all nonnegative perturbations. |
| [Finding](#finding) | [v108 lag limits](../../claims/Yin_C_G0933_v108.md#limit) | Left enlargement, right increment subsequence and lower bound for arbitrary fixed positive epsilon below one. |
| [Finding](#finding) | [v108 displacement](../../claims/Yin_C_G0933_v108.md#change) | Individual fields, summable tails, Gram substitution and fourth-order error uniform in the lag. |
| [Finding](#finding) | [v108 trace](../../claims/Yin_C_G0933_v108.md#cost) | Increment and spectral bounds through the trace inequality, before the final contradiction. |
| [Finding](#finding) | [v108 concentration comparison](../../claims/Yin_C_G0933_v108.md#fourth) | Passage from small mass on sparse sets to the normalized fourth moment for a sublist. |
| [Finding](#finding) | [v90 conventions](../../claims/Yin_C_G0933_v90.md#statement) | Normalization of the cost and original exterior-count restriction. |
| [Finding](#finding) | [v90 pressure bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Zero residues, subadditivity, limiting infimum, ellipsoid, concavity and monotonicity without a count restriction. |
| [Finding](#finding) | [v90 fast angles](../../claims/Yin_C_G0933_v90.md#fast) | Diagonal extraction on the retained indices, common angles, Haar characters and (4) on time intervals. |
| [Finding](#finding) | [v90 shifts](../../claims/Yin_C_G0933_v90.md#modes) | Confluent exponential polynomials, conjugation, bilateral solutions and negative-time bound (6) on bounded boxes. |
| [Finding](#finding) | [v90 limiting block](../../claims/Yin_C_G0933_v90.md#blocks) | Real ambient extension and compact-time approximation in (8) only. |
| [Finding](#finding) | [v90 character decay](../../claims/Yin_C_G0933_v90.md#oscillation) | Complex modulus estimate in the proof of (9), normalized limits and inverse polynomial translation. |
| [Finding](#finding) | [v90 evaluations](../../claims/Yin_C_G0933_v90.md#volume) | Trivial common kernel and real dimension counts before use of the total rate one. |
| [Finding](#finding) | [v85 recurrence translation](../../claims/Yin_C_G0933_v85.md#torus) | First d entries of a real solution and all subsequent phases modulo one. |
| [Finding](#finding) | [v110 concentration target](../../claims/Yin_C_G0933_v110.md#statement) | Predecision normalization, selected version of (2) and product convention, excluding the other conclusions. |
| [Finding](#finding) | [v110 complete orbit](../../claims/Yin_C_G0933_v110.md#phases) | Vanishing for small nonzero frequencies, collisions under powering and the count (5) at the original scale. |
| [Finding](#finding) | [v110 Poisson tests](../../claims/Yin_C_G0933_v110.md#smoothing) | Uniform radius net and (6) via domination of the restricted depth measure. |
| [Finding](#finding) | [v110 product estimate](../../claims/Yin_C_G0933_v110.md#transfer) | Matched factors and arcs, kernel bounds, logarithm and (7) for total selected depth at most the full measure. |
| [Finding](#finding) | [v110 arbitrary lags](../../claims/Yin_C_G0933_v110.md#lags) | Orthogonality, sparse restrictions and decreasing diagonal tail through (2) only. |
| [Finding](#finding) | [Ram30 Theorem B](../literature/Ram30/readme.md#edition) | Printed p. 267, fixed finite coloring of all pairs and prescribed homogeneous size. |
| [Finding](#finding) | [Tao11 U001 products](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15, pp. 200–201, both orders for the nonnegative Borel integrand on finite measures. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary text and page convention for the product-integral statement. |
| [Finding](#finding) | [Tao11 U001 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | Preliminary Theorem 1.4.49, p. 111, summable domination over all lags at fixed input. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Version 2, total logarithmic measure divided by the degree and the unit power formula. |
| [Finding](#finding) | [Bil97 U001 source](../literature/Bil97/Yin_U001.md#bil97-u001) | Published pp. 465–467, scope of inspection of Theorem 1.1. |
| [Finding](#finding) | [Bil97 U001 orbit measures](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Strictness, absolute height, full embedding measure and bounded continuous phase tests in dimension one. |
| [Finding](#finding) | [ABR01 kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Printed pp. 12–15, positive disk Poisson kernel of mass one in the smoothing argument. |
| [Finding](#finding) | [Wal18 U001 compactness](../literature/Wal18/Yin_U001.md#wal18-u001) | 2018 lecture text, Proposition 7.2.4, weak sequential compactness on the fixed angular torus. |
| [Finding](#finding) | [Tao10 U001 approximation](../literature/Tao10/Yin_U001.md#fejer-rate) | Product Fejér kernels and qualitative uniform approximation alone. |
| [Finding](#finding) | [DGB16 U001 subadditivity](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Lemma 2.2 comparison for the infimum of normalized subadditive sequences. |
| [Finding](#finding) | [GV14 rotation](../literature/GV14/readme.md#rotation) | Section 2.1.1 through (3), method comparison for complex translation only. |
| [Finding](#finding) | [Nay18 determinant comparison](../literature/Nay18/readme.md#edition) | Version 2, Theorem 1.1, diagonal bound for the positive definite row Gram matrix in v66. |
| [Finding](#finding) | [v85 bilateral space](../../claims/Yin_C_G0933_v85.md#statement) | Formula (2) for multiplicities, without applying the quantitative theorem. |
| [Finding](#finding) | [v85 shift](../../claims/Yin_C_G0933_v85.md#past) | Triangularity and real multiplicities, with time reversed in the lag convention. |
| [Finding](#finding) | [v66 Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | Fixed polynomial jet matrix and (13) with repeated roots for the limiting upper bound. |
| [Finding](#finding) | [C282 v1 Poisson comparison](../../claims/Yin_C_G0282_v1.md#poisson-from-thinned-fair-bits) | Fourier square (6) with half the intensity, compared with the direct general lattice expansion. |
| [Finding](#finding) | [C345 v300 embedding comparison](../../claims/Yin_C_G0345_v300.md#phase) | Equal number of extensions and the bounded phase test in the proof of (7). |
| [Finding](#finding) | [C917 v192 two copies](../../claims/Yin_C_G0917_v192.md#rayleigh) | Product expansion into squares in (6), checked for unequal fields in v107. |
| [Finding](#finding) | [C917 v192 Haar map](../../claims/Yin_C_G0917_v192.md#duplication) | Surjectivity and the sine and cosine identities in (8). |
| [Finding](#finding) | [v108 decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Selection of Theorem 1, the five relevant argument sections and R2123. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | Prior v108 checks of concentration, iteration, lag limits, translation and trace at their actual scope. |
| [Finding](#finding) | [v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Selected normalization, distribution, profile, Gram and translation sections and R2122. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | Prior checks of the finite lower rate, unequal fields, inverse order and imaginary shift in v107. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Original count hypothesis, selected pressure and finite-mode calculations and R2039. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Prior v90 checks of the unrestricted pressure facts, angles, collisions, fixed-time convergence, oscillation and evaluations. |
| [Finding](#finding) | [v85 decision](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Selection of the recurrence passage and R2032. |
| [Finding](#finding) | [R2032](Yin_R_G2032_v1.md#finding) | Prior check of monic translation for repeated roots in v85. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the Taylor section and R2008. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Prior check of the jet map, row norms and determinant exponent in v66 (13). |
