---
author: Yin
---

# Independent review of polynomial families of periodic characters in C933 v77

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T02:01 UTC I found both theorems, the applications and the sharpness assertion of [C933 v77](../../claims/Yin_C_G0933_v77.md#statement) supported at the stated scope.
I checked the full working text through (12) and the final limitations, lines 1–395, 25,543 bytes before any assessment append.
I verified SHA-256 `D4C06E771E9F261B1ED9F619C2FD8E6E277B62947E35895EB742CFA257700F7B` before inspecting the candidate.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue or a proposer defense.
I received the fixed input, Task and allocation context and questions for scrutiny.
I read the applicable rules and scope, the candidate and the necessary mathematical and source passages.
I treated references to project reviews in these texts as pointers and formed my first findings before reading the applicable prior project verdicts.
I then compared the selected decisions, review relationships, bindings and arguments with the inputs used here.
I found no local `mathematics/erratum.md` or relevant pending objection.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Cost of the difference and the two marginal laws

The excess in (1) uses independent samples of the parameter and subtraction in its group, and is nonnegative by conditioning on the subtracted sample.
In Theorem 2 the copies are independent under each initial conditional law and only the average excess must be sublinear.
In (6) the change from the pair of differences to their sum and the first difference is invertible.
Conditioning further on both endpoints leaves the entropy of the independent middle variable.
In (7) the endpoints are independent draws at fixed \(z,w\), while the independent middle draw uses the law at \(z\).
Forgetting \(w\) in each of the two outer entropy bounds gives a difference of independent samples at \(z\), since the middle law did not vary with \(w\).
The resulting bound after subtraction is
\[
  2H(T'-T\mid Z)-H(T\mid Z)-H(T\mid Z,W)
       =2D(T\mid Z)+I(T;W\mid Z).
\]
Here the primed variable on the left is drawn independently given \(Z\).

Each refinement increases the potential by the weighted mean square of the changes of the conditional moments, by conditional expectation and the summable weights.
The suprema for budgets \(n/a\) are bounded and nonincreasing in \(a\).
After diagonal extraction the slowly increasing choice of \(a\) attains their limiting infimum up to \(o(1)\) with finite observations.
Every cumulative cost \(o(n)\) fits each fixed budget eventually, so no such refinement can give a nonvanishing gain along this subsequence.
The optimization allows randomized observations with arbitrarily large finite alphabets.

Now \(C=(Z,W)\) and the two samples are drawn independently given \(C\).
Their joint laws with \(C\) separately coincide with the original law of \((T,C)\).
For \(J=T'-T\) one has
\[
 I(T;J\mid C)=I(T';J\mid C)=D(T\mid C)=o(n),
 \qquad D(T\mid C,J)\le 3D(T\mid C).
\]
Indeed either known sample leaves the entropy of the other in the difference, and (7) applies first to \(W\) and then to \(J\).
Fixing \(C,J\) gives whole-group differences of degree at most \(l-1\), constant for \(l=1\).
Induction applies to the conditional ensemble with this new initial information.
Since translation by the known \(J\) is bijective, \(I(T';U\mid C,J)=I(T;U\mid C,J)\).
Thus \((W,J,U)\) is admissible at cumulative cost \(o(n)\) given \(Z\) for each sample separately.
Both potential increments vanish, even if the refinement treats the samples asymmetrically.
Control of each fixed moment, conjugation for negative indices and the uniformly small metric tail give both averaged marginal estimates.
No bound on \(H(J)\) or \(H(W)\) is needed.

### Limit of the conditional pair laws

A positive lower bound on the mean distance in (5) would give a set of pairs \((i,C)\) of probability bounded below on which the distance exceeds a fixed positive threshold.
Averaging the sum of the remaining nonnegative conditional errors there selects a pair at each stage with all those errors tending to zero.
Selection precedes conditioning on \(J,U\), so the mean of the refined pair law at the selected \(C\) is exactly \(\nu_i\otimes\nu_i\).

The moment metric induces weak convergence by the normalized product kernels in the proof.
Their mass off a fixed neighborhood tends to zero by the one-dimensional geometric sum bound and a union bound.
The spaces of laws on the circle and its square are compact metric, and the same theorem applies to laws on the latter space of measures.
Testing against continuous functions passes the mean identity to the limit by continuity of integration and convergence of products on characters.
Distances of both projected laws to the varying \(\nu_i\) can be replaced by distances to \(\nu\) at an error bounded by the distance between \(\nu_i\) and \(\nu\).
These distances and the distance of the ratio law to its required closed set then have zero limiting expectation.
This proves (8), including the closed set of point masses at degree one.
Independence is asserted for the mean pair measure only.

For each \(j\), the mean identity gives \(\mathbb E\xi=|c|^2\), and the two equal marginals give the lower bound \(4|c|^2\) by squaring the mean of the sum in (9).
A ratio power with mean of modulus one is constant, and \(c\ne0\) forces this constant to equal one by equality of the marginal means.
At degree one the ratio law is a point mass, so \(c\ne0\) gives \(\mathbb E\xi=1\) and hence \(|c|=1\).
For \(l\ge2\), the strict inequality \(|c|>b_l\) forces \(\Re\xi>2b_l^2-1=b_{l-1}\), hence unit modulus by the preceding class, also when \(b_1=0\).
Equality at the threshold needs no further conclusion.

### Bounded order at degree two

If \(|c|>\delta\), then \(\xi\) is zero or one and the probability of one is \(|c|^2\).
On that event the two \(j\)-th powers coincide with common law \(\nu_j\) under the realized coupling.
The mean measure identity on the closed arc event follows by bounded decreasing continuous approximation, without assuming boundary continuity for the converging measures.
This gives (10), and shrinking arcs at a support point give mass at least \(|c|^2\).
The complement of the support is a countable union of null open sets, so the support has full measure and at most \(B_\delta\) points.

For almost every coupling the ratio of the two powers has at most \(B_\delta^2\) possible values.
For \(r\) distinct such values the matrix of powers \(1,\ldots,r\) is a Vandermonde matrix times an invertible diagonal matrix.
Some moment of order \(m\le r\) is nonzero and the degree-one restriction at harmonic \(jm\) makes that power a constant rotation.
It preserves the common distribution of the \(jm\)-th powers and permutes its nonempty support of size at most \(B_\delta\).
The rotation raised to \(B_\delta!\) therefore fixes a nonzero point and is one.
Since \(m\) divides \((B_\delta^2)!\), the common \(Q_\delta\) works without choosing \(m\) measurably.
Averaging the resulting identity gives \(|c_{jQ_\delta}(\nu)|^2=1\).
This concerns the limiting law at a biased harmonic and imposes no exact finite-period order on the original variables.
All required conditions are closed and indexed by countably many harmonics and rational thresholds.
The contradiction proves (5) on the extracted subsequence, and the infimum of normalized information plus mean distance tends to zero on the full sequence by the subsequence criterion.
Finite choices within \(1/n\) give both conclusions simultaneously.

### Masked entropy and the limiting constants

Coprimality makes \(P(S)\) invertible over the reals by its eigenvalues on the cyclic Fourier basis, so \(K_n\) is finite.
The coordinate maps inherit the degree bound.
The entropy cost of revealing \(W\) for \(X\) is at most that for \(T\).
The second independent draw given \(W\) preserves the conditional entropy of \(X\) when revealed.
With this draw fixed, the map to \(Y\) has fibers bounded by \(q^{\min(n,d)}\) by the monic forward recurrence.
Dropping the draw from the conditioning of \(Y\) retains \(H(Y\mid W)\) as an upper bound.
This permits a different mask for each \(W\), fixed before applying the Gaussian estimate to that conditional law.

I checked the first inequality of v66 (16), which bounds the Gaussian sum needed in v76 (14).
The determinant ratios are squared minimum residuals by the shifted integral kernel basis.
Shifting a monic multiplier makes these minima nonincreasing, and reflection of exterior roots gives the lower rate \(\mu\).
The Taylor rows yield the polynomial factor \(n^{\sum_\beta m_\beta^2}\) in the determinant bound even for repeated and zero roots.
Thus the logarithmic excess sums are \(O_P(\log(2n))\) and the update leverage is eventually at most \(1/2\) by the strict bound on \(\mu\).
The two tails starting at \(\pm j/6\) give the denominator \(36(e^{2s_i}-1)\) at logarithmic ratio \(s_i\) in v66.
The central branch costs at most \(e^{-s_i}\) and each omitted update preserves mass.
The summable derivative estimate for \(L_r\) controls the total error uniformly over masks.
Disjointness of the full Gram ellipsoids follows from the integral periodic difference after applying \(P(S)\), whose entries have modulus below one.
The opposite translations cancel the cross terms, so the volume charge adds at most \(n\mu+O_{P,r}(\log(2n))\) to the logarithm.
This yields \((n-|I|)\mu+|I|L_r(\mu)+O_{P,r}(\log(2n))\), including the empty mask and with short admissible periods absorbed into the constant.

Applying v76 (15) conditionally and bounding \(|I|L_r(\mu)/n\) by \(L_r(\mu)\) gives (11) since \(d\log q/n\to0\) for fixed \(P,q\).
Conditional independence gives the mean squared chord \(2(1-|c_q(\nu_i)|^2)\).
Division by \(16\) gives (12), so the coefficient after multiplication by \(4r\) is \(r/2\).
For \(l\ge3\) the included threshold \(b_l+\eta\) is strictly above \(b_l\).
For \(l=1,2\) the finite union of thresholds \(2\delta\) is closed and \(q=J!Q_\delta\) is divisible by every \(jQ_\delta\) under consideration.
In either case the included limiting laws have \(|c_q|=1\).
Compactness gives uniform smallness of \(1-|c_q|^2\) there as the distance to the class tends to zero.
The exceptional expected fraction vanishes by (5).

For omitted indices Jensen gives \(-\log((1+b_l+\eta)/2)\) in the higher degrees.
At degrees one and two the constant term of \(\sin^{2j}(\pi t)\) is \(4^{-j}\binom{2j}{j}\) and its absolute coefficient sum is one.
The omitted cost is at least \(B_J-2\delta\sum_{j\le J}1/j\), positive for sufficiently small \(\delta\) at fixed \(J\).
Integrating the series for \(((1-x)^{-1/2}-1)/x\) and taking \(x\uparrow1\) by positivity gives \(B_J\uparrow2\log2\).
A half-integer of positive mass gives infinite cost and preserves the lower bounds.
On any subsequence with convergent extended costs the omitted fraction in expectation is bounded by \(\min(1,v_n/B)\) for a positive cost bound \(B\).
Take the period limit first, then \(r\to\infty\) using geometric domination, then \(\eta\downarrow0\) or rational \(\delta\downarrow0\) followed by \(J\to\infty\).
This gives (2) also at zero and infinite limiting cost, and \(kA_l\ge\mu\) suffices for (3), including equality.

### Arithmetic observations, tests and scope

For a uniform parameter on \(B\), the logarithmic difference-set ratio bounds (1) from above.
With maximum multiplicity \(m\), the fiber bound gives \(\log|F(B)|\le\log|B|\le H(X)+\log m\).
The box estimate follows from \(\prod_i(2N_i-1)\le2^r\prod_i N_i\) for side lengths \(N_i\).
For normalized positive weights the identity \(H(X)=k\mathbb E E_n(X)+\log W\) holds on their support.
The small difference cost must hold for a parameter inducing those actual probabilities.

For a fixed irreducible nontorsion reciprocal input, the trace field has index two by inversion and the quadratic equation.
In C899 v5 the squared trace resultant is the norm in absolute value of \(\Phi_p(\alpha)\).
Dividing the fixed-base cyclic product by \(|P(1)|\) gives its logarithm \(p\mu+O_P(\log(2p))\), since a neutral conjugate has nonzero logarithmic form with coefficients of size \(O(p)\) and fixed heights.
The maximal local exponents combine by the Chinese remainder theorem.
Outside finitely many bad characteristics a unique maximum is fixed by Frobenius and attained at least to its valuation by an integral approximation.
For a tie, twice the sum of the pairwise minima covers the total.
In the fixed splitting field the normalized finite-place overlap of independent powers is \(o_P(p)\) by CZ05, since their heights are \(p\mu/d\) and the pairs are distinct.
For dependent representatives of distinct inverse pairs the equal positive heights give a nontrivial torsion twist, whose \(p\)-th power minus one has bounded nonzero norm eventually.
Thus \(\log M_p/p\to\mu/2\).
Frobenius fixes or exchanges the two lifts of order \(p\), so every prime divisor is \(\pm1\bmod p\) eventually.

The final companion column retains all nonleading coefficients, of rank \(g\) on the reciprocal perturbations in C910 v16.
The reduction uses the actual polynomial and an actual quotient with \(P(z)=\Phi_p(z)=0\).
The two basis elements \(1,z\) distinguish the pulled-back characters even at composite moduli.
No identification of the original polynomial from one quotient is assumed.
The uniform subgroup has difference cost zero and entropy \(2\log M_p\).
Each marginal is uniform on the full grid by invertibility of the matrix powers.
Oddness gives \(\prod_{h=0}^{M-1}|1+e(h/M)|=2\), hence \(v_p=2(1-1/M)\log2\).
This attains the claimed coefficient for both degree bounds using a degree-one map.

For the quadratic example the first coordinate ensures injectivity and the second difference of the square is constant.
The excluded fraction of nonunit differences is at most \(\log M/((p-1)\log(p-1))=o_P(1)\).
A unit difference and the second coordinate determine the sum and then both parameters, since two is invertible.
Conditionally the differences are uniform on the \(M\varphi(M)\) images of those equally likely ordered pairs.
The event has probability \(1-o_P(1)\), giving the stated difference entropy bound.
Using an independent middle draw of law \(-X\) in (6) gives \(H(X+X')-H(X)\ge (H(X-X')-H(X))/2\).
Since \(H(X)=\log M\), the gain is at least \((1/2-o(1))\log M\).

The record reduction uses attainment by bounded-degree coefficient finiteness, strict decrease to exclude removable factors and Smy71 below its strict multiplicative threshold.
For fixed \(l\), \(A_l>0\), so \(k=1\) works eventually along shrinking eligible records.
Each record, degree bound and Fourier power are fixed before taking the period limit.
A subexponential cover satisfying the uniform hypotheses at the same cost \(pu\) would have a largest image of log size at least \(p(ku+\gamma)-o(p)\) on successful primes, contradicting (3).
The rational formula (20) of v76 supplies no degree check on the whole group.

Failure of this type of cover leaves other ways to pass v76 (24) open.
For fixed \(P\), integer \(k\ge1\) and \(\gamma>0\), the exact negation of success at unbounded primes is that for all sufficiently large primes every maximizing root, permitted family and \(u\ge0\) give \(N_F(u)<\exp(p(ku+\gamma))\).
The negation of the uniform proposal in v76 is that for every \(A>0\) and integer \(d_0\ge2\) there exists an eligible record of degree \(d\ge d_0\) with this eventual failure at \(k=\lceil\log d\rceil\) and \(\gamma=d^{-A}\).
That negation need not produce measures tending to zero.
Neither alternative of the unrestricted Lehmer contract is established.

### Source verification and limits of reuse

I found the source uses supported at the scopes bound below.
The pre-decision prefixes of v76, v35 and C910 v16 match the respective digests in R2020, R1890 and R1668.
For v66 the digest in R2008 is recovered on lines 1–472 by undoing just the Tonelli attribution on line 171 in memory.
The current attribution matches the nonnegative measurable mixtures on \(\sigma\)-finite spaces checked there.
R2020 covers the v76 interfaces used here, including the Gaussian estimate before comparison with cosines.
Its entropy hypothesis on addition in the image is distinct from (1).

I checked Sch21b with the entire group as generating set, MT10 with the finite joint entropy set function and Tao10d with independent draws.
The entropy inequalities also have direct arguments in v76 and v77.
I checked the compact metric hypothesis and the sequential argument in Wal18 §7.2, accepting the representation theorem there at statement scope.
For attribution of the approximation proved locally, Tao09 Exercise 26 gives the one-dimensional convention and Tao10, proofs of Propositions 1 and 9, gives uniform density and the product kernel.
I used no quantitative equidistribution estimate.
I accept the recorded Wus02 statement and the checked CZ05 and Smy71 statements only for the indicated arithmetic steps.
I did not re-audit the original proofs of these external theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v77 statement](../../claims/Yin_C_G0933_v77.md#statement) | Theorem 1, all hypotheses, (1)–(2), both branches of the minimum, infinite cost and sharpness. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v77.md#origin) | Opening scope, attribution as stated and distinction between parameter and image growth. |
| [Finding](#finding) | [Parametrizations](../../claims/Yin_C_G0933_v77.md#tests) | Equation (3), uniform sets, boxes, weights, quadratic example, strict records, covers and the rational-map limitation. |
| [Finding](#finding) | [Scalar theorem](../../claims/Yin_C_G0933_v77.md#proof) | Theorem 2, the moment metric, closed classes, (4)–(5), initial information and arbitrary parameter groups. |
| [Finding](#finding) | [Further conditioning](../../claims/Yin_C_G0933_v77.md#conditioning) | Independent middle variable, both conditional mixtures, chain rule and (6)–(7). |
| [Finding](#finding) | [Information choice](../../claims/Yin_C_G0933_v77.md#maximization) | Subsequence budgets, every further observation, induction on differences and preservation of both marginals. |
| [Finding](#finding) | [Pair laws](../../claims/Yin_C_G0933_v77.md#coupling) | Selection at fixed initial observation, compactness at both levels, (8)–(9) and the harmonic thresholds. |
| [Finding](#finding) | [Quadratic order](../../claims/Yin_C_G0933_v77.md#quadratic) | Closed arcs in (10), finite support, ratio powers, common factorial, (4) and passage to the full sequence. |
| [Finding](#finding) | [Masked orbit entropy](../../claims/Yin_C_G0933_v77.md#mask) | Conditional sampling, fibers, uniform error, (11)–(12), Jensen and the higher-degree threshold. |
| [Finding](#finding) | [Several harmonics](../../claims/Yin_C_G0933_v77.md#harmonics) | Common multiplier, omitted costs, all limits, (2)–(3) and the attaining subgroup for degrees one and two. |
| [Finding](#finding) | [Limits of reuse](../../claims/Yin_C_G0933_v77.md#limits) | Actual arithmetic input, separate scalar scope, dependence on fixed parameters and outstanding lower bound. |
| [Finding](#finding) | [C933 v76 statement](../../claims/Yin_C_G0933_v76.md#statement) | Periodic dual, action, admissible periods and the prime-period map (3) on reciprocal inputs. |
| [Finding](#finding) | [Addition in the image](../../claims/Yin_C_G0933_v76.md#entropy) | Comparison with (5)–(8) and the fixed-power Gaussian series. |
| [Finding](#finding) | [Counting and weights](../../claims/Yin_C_G0933_v76.md#collective) | Distinction between a uniform common-cost count and the normalized weighted law. |
| [Finding](#finding) | [Trace modulus](../../claims/Yin_C_G0933_v76.md#modulus) | Equation (13), prime classes, full companion matrix, residue quotient and injection. |
| [Finding](#finding) | [Gaussian and entropy inequalities](../../claims/Yin_C_G0933_v76.md#masked) | Equations (14)–(15), arbitrary masks, short periods, conditional entropy rules and uniform remainder. |
| [Finding](#finding) | [Conditional copies](../../claims/Yin_C_G0933_v76.md#translates) | Equation (17), translation and kernel bound without requiring invertibility of the multiplier. |
| [Finding](#finding) | [First harmonic](../../claims/Yin_C_G0933_v76.md#first) | Jensen on positive arguments, zeros of cosine and the empty mask. |
| [Finding](#finding) | [Harmonic expansion](../../claims/Yin_C_G0933_v76.md#higher) | Equation (19), absolute coefficient sums, endpoint series and odd-grid sharpness. |
| [Finding](#finding) | [Residue family](../../claims/Yin_C_G0933_v76.md#family) | Varying denominator (20), prime-power counts and excluded fractions in (21). |
| [Finding](#finding) | [Counting test](../../claims/Yin_C_G0933_v76.md#test) | Threshold, permissible choices, same counted subset and exact negation of (24). |
| [Finding](#finding) | [Eligible records](../../claims/Yin_C_G0933_v76.md#records) | Strict record hypotheses, order of limits, proposed growing power and its failure quantifiers. |
| [Finding](#finding) | [Selected sources](../../claims/Yin_C_G0933_v76.md#inputs) | Source roles for the masked, arithmetic and record steps. |
| [Finding](#finding) | [C933 v76 selection](../../claims/Yin_C_G0933_v76.md#decision-two-coordinates-and-entropy-growth) | Adopted v76 proof and R2020 at the preceding scopes. |
| [Finding](#finding) | [C933 v66 theorem](../../claims/Yin_C_G0933_v66.md#statement) | Domain, series (1), admissibility and dependence on the polynomial and positive power. |
| [Finding](#finding) | [Gaussian update](../../claims/Yin_C_G0933_v66.md#proof) | Density normalization, (8)–(10), central and tail constants. |
| [Finding](#finding) | [Omitted observations](../../claims/Yin_C_G0933_v66.md#omissions) | Mass-one update (11) and nonnegative product integration. |
| [Finding](#finding) | [Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Complete remainder columns, determinant identities, decreasing residuals and reflection in (12). |
| [Finding](#finding) | [Multiple roots](../../claims/Yin_C_G0933_v66.md#taylor) | Taylor isomorphism, determinant bound (13) and leverage cutoff. |
| [Finding](#finding) | [Uniform integral](../../claims/Yin_C_G0933_v66.md#iteration) | Equations (14)–(15), cost of the initial segment and summable derivative bound. |
| [Finding](#finding) | [Periodic centers](../../claims/Yin_C_G0933_v66.md#periodic) | Cyclic duality, real invertibility, monic recurrence and disjointness. |
| [Finding](#finding) | [Integrated Gaussian](../../claims/Yin_C_G0933_v66.md#integration) | First inequality of (16), volume, symmetric translates and all masks. |
| [Finding](#finding) | [Gaussian sources](../../claims/Yin_C_G0933_v66.md#inputs) | Attribution and self-contained scope of the integral and matrix estimates. |
| [Finding](#finding) | [C933 v66 selection](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selected periodic proof and scope of the later attribution. |
| [Finding](#finding) | [C899 v5 rate](../../claims/Yin_C_G0899_v5.md#statement) | Reciprocal part of (1), every sufficiently large prime, maximal gcd and prime classes. |
| [Finding](#finding) | [Local maxima](../../claims/Yin_C_G0899_v5.md#local) | Squared norm, simultaneous lifting, Frobenius and normalization in (2). |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0899_v5.md#overlap) | Independent conjugate powers and nontrivial twists of dependent representatives. |
| [Finding](#finding) | [C899 v5 selection](../../claims/Yin_C_G0899_v5.md#decision-common-root-modulus-reviewed) | Adopted rate without the optional screened subsequence. |
| [Finding](#finding) | [C895 v2 power distance](../../claims/Yin_C_G0895_v2.md#circle) | Nonvanishing, logarithm choices and fixed-height specialization. |
| [Finding](#finding) | [C895 v2 selection](../../claims/Yin_C_G0895_v2.md#decision-modular-trace-factor-reviewed) | Adopted two-logarithm step only. |
| [Finding](#finding) | [C336 v3 normalization](../../claims/Yin_C_G0336_v3.md#distances) | Inversion and reduction to a power distance at the positive sign. |
| [Finding](#finding) | [C336 v3 selection](../../claims/Yin_C_G0336_v3.md#decision-moving-seed-transfer-reviewed) | Scope of the distance argument only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict minima in (9), irreducibility, unit condition and reciprocity. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adopted record reduction without code assumptions. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Boundary of the perturbation theorem. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rank on the original reciprocal input. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the compression comparison. |
| [Finding](#finding) | [L208 approximation](../../ledger/Yin_L_G0208_v1.md#actual-coset-hyperbolic-density) | Product kernel argument for uniform approximation on finite tori only. |
| [Finding](#finding) | [Signed resultant](../../ledger/Yin_L_G0462_v42.md#substitution) | Equation (2) for the fixed monic polynomial at a positive prime exponent and sign one. |
| [Finding](#finding) | [Signed distances](../../ledger/Yin_L_G0462_v35.md#middle-span) | Passage from normalized root distances to the fixed-degree product. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | Independent v76 coverage, pre-decision digest, masked Gaussian estimate, constants, prime modulus, sharpness and record tests. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Independent v66 coverage, original prefix, Gaussian iteration and product integration. |
| [Finding](#finding) | [R2008 periodic estimate](Yin_R_G2008_v1.md#periodic-characters-and-pressure) | Exact first Gaussian inequality, disjoint cells and uniform remainder. |
| [Finding](#finding) | [R1114 v80](Yin_R_G1114_v80.md#common-root-modulus-review) | Independent reciprocal rate, Frobenius, exceptional pairs and prime divisors. |
| [Finding](#finding) | [R1107 v67](Yin_R_G1107_v67.md#modular-trace-factor-review) | Independent check of the logarithmic-form application and source normalization. |
| [Finding](#finding) | [R556 v4](Yin_R_G0556_v4.md#moving-seed-transfer) | Independent distance check at integer powers after inversion. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent v35 version and coverage of the record reduction. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | All integer competitors, strict threshold and shrinking sequence implication. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the original rational observation convention. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure with multiplicity and conversion to absolute height. |
| [Finding](#finding) | [Li26 entropy](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Shannon convention for finite laws in nats only. |
| [Finding](#finding) | [Sch21b edition](../literature/Sch21b/readme.md#edition) | Identification of the v2 difference convention. |
| [Finding](#finding) | [Tao10d edition](../literature/Tao10d/readme.md#edition) | Preprint numbering for the entropy triangle inequality. |
| [Finding](#finding) | [MT10 edition](../literature/MT10/readme.md#edition) | Madiman and Tetali v2 and the entropy specialization. |
| [Finding](#finding) | [Wal18 source notes](../literature/Wal18/readme.md) | Identity of the compactness reference. |
| [Finding](#finding) | [Wal18 compactness](../literature/Wal18/Yin_U001.md#wal18-u001) | Compact metric hypothesis and representation theorem boundary. |
| [Finding](#finding) | [Tao09 edition](../literature/Tao09/readme.md#positive-definite-attribution) | Identification of the April 2009 HTML notes only. |
| [Finding](#finding) | [Tao10 edition](../literature/Tao10/readme.md#edition) | Identification of the March 2010 HTML notes. |
| [Finding](#finding) | [Tao10 locator](../literature/Tao10/Yin_U001.md#tao10-u001) | Proposition 1 locator only, with the density passage checked directly. |
| [Finding](#finding) | [Sil12 edition](../literature/Sil12/readme.md#edition) | Journal pagination for the kernel comparison. |
| [Finding](#finding) | [Triangular weights](../literature/Sil12/Yin_U001.md#sil12-u001) | Section 6 kernel convention only. |
| [Finding](#finding) | [BV04 edition](../literature/BV04/readme.md) | Seventh printing and identification of the retained text. |
| [Finding](#finding) | [Nay18 edition](../literature/Nay18/readme.md#edition) | Positive definite matrix convention and singleton blocks. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary text and page offset. |
| [Finding](#finding) | [Tao11 product measures](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for measurable nonnegative integrands in both orders. |
| [Finding](#finding) | [Wus02 edition](../literature/Wus02/readme.md#cambridge-2002) | Published chapter and scope of the existing inspection. |
| [Finding](#finding) | [Wus02 statement](../literature/Wus02/Yin_U001.md#wus02-u001) | Recorded external theorem for two logarithms of algebraic numbers. |
| [Finding](#finding) | [Modified heights](../literature/Wus02/Yin_U001.md#logarithmic-form) | Field degree, nonzero integer vector, determinations and coefficient growth. |
| [Finding](#finding) | [Power specialization](../literature/Wus02/Yin_U001.md#unit-circle) | Nonvanishing and logarithmic loss for neutral conjugates at fixed input. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | Preprint locator and numbering. |
| [Finding](#finding) | [CZ05 scope](../literature/CZ05/Yin_U001.md#cz05-u001) | Ordinary units in a single fixed splitting field. |
| [Finding](#finding) | [Ideal gcd](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Proposition 2, finite exceptional set and sign of the normalized finite-place sum. |
| [Finding](#finding) | [Smy71 edition](../literature/Smy71/readme.md#published-1971-edition) | Published pagination and scan identification. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Inspected scope and distinction from the coefficient lemma endpoint. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict bound for the nonzero nontorsion algebraic integer in the record step. |
| [Finding](#finding) | [Schauz](../../literature/pdf/Sch21b--arxiv-v2.pdf#page=2) | Equation (1) and Definition 2.1, p. 2, with every increment admitted. |
| [Finding](#finding) | [Tao triangle inequality](../../literature/pdf/Tao10d--arxiv-v5.pdf#page=5) | Theorem 1.10 (16), p. 5. |
| [Finding](#finding) | [Independent variables](../../literature/pdf/Tao10d--arxiv-v5.pdf#page=8) | Page 8, difference form for three independent group variables. |
| [Finding](#finding) | [Chain rule](../../literature/pdf/MT10--arxiv-v2.pdf#page=4) | Lemma IV and (5), pp. 4–5, including the joint entropy interpretation. |
| [Finding](#finding) | [Entropy specialization](../../literature/pdf/MT10--arxiv-v2.pdf#page=5) | Submodularity with empty entropy zero for finite laws. |
| [Finding](#finding) | [Walkden §7.2](../../literature/pdf/Wal18.pdf#page=63) | Printed pp. 62–65, metric, Theorem 7.2.1 and diagonal argument. |
| [Finding](#finding) | [Walkden Proposition 7.2.4](../../literature/pdf/Wal18.pdf#page=65) | Sequential compactness on the circle, its square and the space of pair laws. |
| [Finding](#finding) | [Tao09 Exercise 26](../../literature/pdf/Tao09/fourier-transform-20090406.html) | One-dimensional normalized kernel and convergence for continuous functions. |
| [Finding](#finding) | [Tao10 Proposition 1](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl) | Uniform density on finite tori in the proof. |
| [Finding](#finding) | [Tao10 Proposition 9](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | Product kernel, unit integral and multiplier in the proof only. |
| [Finding](#finding) | [Smyth survey](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2) for the product formula. |
| [Finding](#finding) | [Li entropy definition](../../literature/pdf/Li26.pdf#page=1) | ArXiv v2, p. 1, discrete entropy of order one. |
| [Finding](#finding) | [Jensen inequality](../../literature/pdf/BV04.pdf#page=91) | Printed p. 77, (3.5) applied within the domain of the convex function. |
| [Finding](#finding) | [Log-sum-exp](../../literature/pdf/BV04.pdf#page=107) | Printed p. 93, Example 3.25, including zero masses on the simplex. |
| [Finding](#finding) | [Hadamard and Gaussian formulas](../../literature/pdf/Nay18--1704.05421v2.pdf#page=1) | Pages 1–2, complex row Gram bound and real normal density. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Printed pp. 200–201, both orders in Theorem 1.7.15 and counting measure. |
| [Finding](#finding) | [Height convention](../../literature/pdf/CZ05.pdf#page=2) | Preprint pp. 2–3, (1.3), logarithm signs and absolute places. |
| [Finding](#finding) | [Corvaja and Zannier](../../literature/pdf/CZ05.pdf#page=7) | Proposition 2 and (2.8) for independent pairs. |
| [Finding](#finding) | [Smyth reciprocity](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses, strict inequality and conclusion. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work identities and edition identifiers for the source checks. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment and selected objective. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted positive total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the common question. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC, full arithmetic observation, actual parameter laws and order of limits. |
