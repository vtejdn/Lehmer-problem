---
author: Yin
---

# Independent review of arc counts and approximation of a circle logarithm

<a id="finding"></a>
## Finding on C933 v210

At 2026-12-28T13:34 UTC I found no mathematical gap in [C933 v210](../../claims/Yin_C_G0933_v210.md#statement), including (1) through (23), the signed counterexample and the final sufficiency test.
I checked the entire working candidate before assessment at SHA-256 `1F23993444743EAAC1F965D46C1A4E354239AA11DBE285FC54DDEE78BB9E3F20`.
The comparisons give necessary lower bounds on a hypothetical shrinking sequence.
The construction required to contradict them remains open.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in an isolated context with no role in proof development or repair.
I received the fixed candidate, review instructions and startup facts.
I formed and reported initial findings from the candidate alone before checking the mathematical inputs, their selected decisions, prior findings and source evidence.
I received no proposer discussion, defense or earlier verdict on this candidate.
This review covers the intermediate Claim and its mathematical comparisons.
I did not assess the history of the investigation, adopt a decision or review Task completion.

### Arc counts for real \(R\ge1\)

The second antiderivative with the specified value and zero derivative at \(1/2\) gives the tent formula away from zero.
The integral of each tent is \(t^2\), so the formula converges in \(L^1\) and remains valid after convolution with a finite signed measure.
The reflected half-open indicator counts the forward arc with the correct endpoints.
Integrating the absolute count and the absolute centering term gives at most \(2t\|\sigma\|_{\rm TV}\).
This justifies both split integrals and the short-arc estimate, including atomic measures.
For frequency \(j\ne0\), integrating \(O(\min(1,(|j|t)^{-2}))\) gives \(O(1/|j|)\).
Weighted Cauchy–Schwarz and Parseval thus charge the energy to the quadratic part and the error to the linear part with precisely the factor \(R\).
An integrable function with square summable coefficients agrees with the corresponding \(L^2\) function by Fourier uniqueness.
The zero mode costs no energy.

For a positive measure of mass \(d\), maximality gives the parent bound \(16dR|Q|\), with the complementary restriction bounded on the dyadic algebra.
For each fixed larger arc \(W\), averaging its kernel over the smaller disjoint arcs bounds its contribution to \(\sum a_Q^2 S_Q\) by \(O(a_W^2)\).
Discarding at most half the squared lengths leaves a nonempty family whenever the finite starting family was nonempty.
The Abel kernel tends to \(-1/(2\sin^2\pi y)\) off zero, and the scaled Fourier decay bounds the near part of (9).
At a minimizing arc the larger scales cost \(O(S_{Q_*})\).
For a smaller scale, minimality gives \(D_*+\rho(x,x_W)\le2(a_W+\rho(x,x_W))\), so disjoint averaging costs \(O(1)\).
This bounds \(L\phi\) uniformly and \(E(\phi)\) by a constant times \(B\).
The positive mass on each kept arc gives at least \(6dR a_Q^2\) after centering.
In the pairing with \(Lv\), multiplying by \(R\) makes the mixed term \(\sqrt{dR^2B}\sqrt{E(b)/d}\).
Absorption before exhaustion proves (8) with an absolute constant.

On \(Q\), the infimum of \(\ell\) is at least \(a_Q\), and its oscillation is at most \(a_Q\).
Comparing the average on each arc to the supremum gives \(\int\ell\,d\sigma\ll dR B\).
If mass at \(y\) can reach \(z\), then \(\rho(y,z)\le\ell(y)/4\le\ell(z)/3\).
Every selected arc meeting that ball has length at most \(4\ell(z)/3\), giving the stated ball mass estimate by disjointness.
Dividing by the moving interval length and retaining the complementary bound gives density \(O(dR)\).
The symmetric logarithmic difference has mean zero and the integral of its positive part is \(O(|u|)\) in turns.
Averaging it gives \(R\|v_*-v\|_1\ll dR^2B\).
Pairing with \(Lv_*\) and using (8) proves (10).

For the smoothed measure, the untruncated discrepancy integral is controlled by \(\sum_{j\ne0}|\widehat{\sigma_*}(j)|^2/|j|=4E(v_*)\) before division by \(d\).
For the difference measure the centering term cancels.
When \(2t<\ell(x)\), each counted point has \(\ell(y)>t\) and the set of starts counting it has length at most \(t\).
Tonelli gives the claimed linear charge, since the density bound also controls \(\int\ell\,d\sigma_*\).
On the complementary range, crossing either endpoint \(z\) costs at most \(O(dR\ell(z))\) in mass and requires \(t\ge\ell(z)/3\).
After squaring, translating and integrating in \(t\), the charge is \(O(dR^2\int\ell\,dx)\).
A zero scale gives no crossing, including when the whole family is empty.
The clipped function grows by at most four on doubling, which permits addition of the two discrepancies.

For the signed example the density is positive off the bump and has bounded absolute integral by (9) after division by the scale.
Every test arc in the stated rectangle contains \([3\epsilon,4\epsilon)\) and misses the bump.
It therefore has mass bounded below by an absolute positive constant.
The clipped integrand before division by \(t^2\) is then \(\gg t\), producing the logarithm with only \(O(\epsilon)\) trial cost.
Adding Haar measure changes neither quantity.

For positive measures the negative discrepancies have size at most \(dt\).
The strict dyadic cutoffs for the positive discrepancies lose at most a factor two even at an exact power of two.
In (11) a counted maximal arc has length between \(t/4\) and \(t/2\), so at most four fit and the allowed starts have measure at least \(t/2\).
Conversely the complement and the arcs of length at most \(t\) supply at most \(56rdt\) together.
The larger arcs thus supply over half of any discrepancy exceeding \(128rdt\).
Their integrated charge is \(O(r\sum_Q a_Q\sigma(Q))\).
The first seven indices are controlled by \(J_1\), and grouping masses under a lower threshold gives \(T_s\ll T_r\) for every \(s\ge r\ge1\).
This proves (2) for a grid chosen in advance.

### Determinants, records and high densities

A root contributes the centered logarithm with Fourier coefficient \(-\bar w^j/(2j)\) at \(j>0\), also at \(|w|=1\) by square summability and almost everywhere radial convergence.
In (12), wherever \(v>b\) we have \(h=v\) and \(P_s h\ge P_s v\).
The multiplier \((1-e^{-s|j|})/s\) increases to \(|j|\) as \(s\) decreases to zero.
Positivity of the Poisson averages of the root measures gives \(L_s v\le d/2\), so the increase costs at most \(d\int(v-b)_+\).
The maximum with a trigonometric polynomial is continuous across the finitely many circle zeros.

For the centered trigonometric polynomial in (13) the analytic exponential has constant one and no zeros on any closed disk.
Its Taylor polynomials eventually have the same properties on a fixed disk of radius greater than one.
Their normalized logarithms converge there with geometrically bounded coefficients, so the finite polynomial determinant argument passes to this factor.
The resulting exponent is \(4\sum_{j>0}j|\widehat h(j)|^2=2E(h)\).
The constant mode contributes \(2n\int h\).
Fejér means converge uniformly for continuous \(h\) and decrease the energy, so the bound holds at fixed \(n\) without a uniform determinant limit.
Positive definite Gram order and \(\int h=\int(b-v)_+\) now charge the two error signs at rates \(2\) and \(2R\).
Fourier truncation gives (3) for every finite-energy trial, including degree one and complex monic polynomials.

Under the real reciprocal hypotheses the displaced trial costs \(A/2+RS\).
At \(L=51200Rd\), v183 (2) bounds \(\mathcal B(Rd)\) by \(\gamma_L+1/32\).
The \(L-d\) decreasing nonnegative increments fit into at most \(51200\) blocks each of length at most \(Rd\).
For a polynomial \(X\) with both end coefficients nonzero the sum of absolute logarithmic radii is \(2m(X)-\log|\operatorname{lc}(X)X(0)|\).
This gives (4) and covers the nonmonic integral comparators in (6).

In v178 (A) the shift and remainder determinants agree, the even parameter may be chosen asymptotic to \(k\), and \(\log\lceil H/d\rceil\sim4\log k\).
This yields (5) from (2) and (3), independently of the shorter arithmetic lower bound.
Real projection contracts the energy by pairing opposite frequencies.
At \(R=1\) the additive errors in (4) are negligible, giving both comparisons with \(G\).
The earlier functional in v183 has twice this quadratic cost, consistent with the comparison in the introduction.

At \(R=\lceil k\rceil\) the shorter length in v181 (6) fits below \((1+R)d\) and the projection error is \(o(1)\).
Under \(G\le C_0 k\) the first \(O(a\log k+1)\) thresholds cost at most \(O_{C_0}((a\log k+1)k)\).
A small fixed \(a>0\) leaves a threshold at least \(k^a\) contributing \(\gg k\).
Nesting transfers that bound to every smaller \(r\), and masses below \(\epsilon k\) contribute at most \(\epsilon kd\) to their square sum.
This verifies (14) for both measures, with the extra hypothesis and without choosing the rotation of the grid from the roots.

### Signed lists and rotation orders

In (15) the three transformations permute a primitive orbit in the indicated cases, including orders one and two.
Injectivity on squaring excludes opposite roots, and the two squared polynomials are irreducible of measure \(2\mu\), excluding \(P\) as a factor.
The positive family costs at most \(5Rd\) in degree and \(5\mu\) in measure.
Summing over the two inverse branches gives Fourier coefficient \(2\widehat b(2j)\) at \(j\), bounding the energy seminorm by \(\sqrt2\) times the original.
The minimizing density at \(t=600Rd\) satisfies \(S\le A/(120R)\) and has supremum \(O(R)\).
The individual estimates of v180 apply before averaging, so the denominator is charged only once regardless of the total weight.
In particular \((5R+1)S/2\le A/40\).
The nonconstant pairing costs at most \(\sqrt{2AE(b)/d}\), leaving \(19A/40\) after absorption.
This argument uses no fixed upper bound on \(R\).

In v192 the quadratic term is \(2E/n\).
The two inequalities (7) there hold with a common upper bound on total degree, including a constant entry.
The nonnegative logarithmic resultant of an integral coprime pair gives (16).
After clearing denominators the numerator keeps \(P^h\) and only whole cyclotomic factors beside it.
Every cancellation decreases or preserves total measure by the constant-one normalization.
Taking \(n=2hRd\) gives the exact factor \(h/R\) in (16).
Approximating real coefficients from within the budget is legitimate by \(R\)-Lipschitz continuity for fixed data.
The signed direction of (1) then suffices for both measures in (6).

With no \(Q_i\), the nonidentity rotation product has normalized degree cost \(d\) and measure cost \(\mu\), and is coprime to \(P\) under injectivity at \(q\).
The torsion lists cost at most \(2V\).
The average is \(a\Pi_q U\), with \(1\le a\le2\), so the two trial costs increase by at most \(a^2\) and \(3a\) at scale \(3R\).
This proves (17) uniformly, also for composite orders and \(q=2\).
A general rotated comparator could share a root with \(P\).

The length \((1+R)d\) lies in the interval of v198 (2) for \(R\le k\) eventually.
Monotonicity then supplies the term \(G\) and extends the estimate past \(k\) by rounding down.
Rounding \(\max(k,V/d)\) up changes its size by at most a factor two.
Using the zero or constant trial gives (7), its projected versions and each stated cost regime since \(1/\mu=k^3/2\).
For (19) the small constant on the measure term allows absorption.
Even after deletion the total variation is at most \(4Rd\), giving the loss \(8dR^2t_0\).
The discriminant bound gives \(G/d\to0\), and \(B_R/(dR^2)\to0\) uniformly since \(k\ll G\).

### Initial sums, Euler exponents and substitutions

In (20) the even smoothing kernel has degree below \(N\) even at \(N=1\).
Its two-sided energy costs at most half the displayed moment sum before division by \(d\), and its error costs \(O(dR^2/N)\) after multiplying by \(R\).
The inverse root convention gives the indicated positive frequency in both versions.
Angular projection costs at most another \(4R\mu\) after deletion.

For ordinary sums one can enlarge the common denominator \(h\) before choosing \(n=4hRd\ge N\).
Each reduced rotation pair has degree sum at most \(n\), measure sum at most \(2h\mu\) and distinct interior depth at most \(2\mu\).
Only the first two bounds count repetitions.
The product of resultants over the nonidentity labels is a nonzero rational algebraic integer by uniqueness of the constant-one reduction and Galois invariance.
The coefficient \(2/n\) is common to all labels, so the signed term can be dropped after averaging.
Convexity and the first inequality of v192 (7) lower bound the average displacement energy by \(h I_R(\Pi_q U)/(8R)\).
In v192 (9), \(t_j\) is multiplied by \(h(1-\zeta^j)\) on taking the quotient.
Multiplying by \(R/h\) leaves \(4hR/n=1/d\) on the sum and \(nR/(hN)=4dR^2/N\) on the depth term.
All constants survive passage to the finite real lists at each \(q,N\).

For exact matching write \(x=N/d\).
When \(x\le1\), the choice in (21) gives \(R^2\gg x B_R\) and \(R\gg\sqrt{kx}\).
Together with \(R\ge1\) and \(kx\le k\), this recovers \(\log(2+kx)\), including \(kx\le1\).
In the Euler expansion every divisor of a retained index is retained and factoring binomials costs at most \(W\).
For \(x>1\) the rotation difference vanishes through degree \(N-1\) and is nonzero at a root of \(P\) by nontorsion and injectivity at \(q\).
Thus \(N\le d+W\), giving \(x\le2R\) for the new choice of \(R\).
Again \(R^2\gg xB_R\), now with \(R\gg\sqrt{k}\).
For \(1<x\le k^2\) this supplies the required logarithm, and beyond \(k^2\) the bound \(R^2\ge x^2/4\) supplies it since \(k\log(2+kx)\ll x\).
At \(N=d\) the additive one can be absorbed as \(k\to\infty\).
The comparison with v192 extends past \(d\) by monotonicity of the sum.
For \(x\le1\) the new lower bound on \(1+W/d\) dominates the order \(xT^{1/10}/(\log T)^3\) from C917 v238.
That earlier bound can grow faster as \(x\) increases without limit.

Removing a maximal substitution by a power of two preserves irreducibility, reciprocity and measure.
An opposite pair in the resulting even-degree polynomial would force another such substitution.
Averaging over the \(a\)-th roots keeps the coefficients at \(aj\), giving \(E(\mathcal A_a b)\le E(b)/a\).
Pullback gives equality for the two costs with degree normalizations \(d_0,d\) on the original logarithms.
The full powered comparator has degree unchanged and measure multiplied by \(a\), and its weight is divided by \(a\).
If a root \(\alpha\) of the original comparator satisfied \(P_0(\alpha^a)=0\), then \(P(\alpha)=0\), contradicting coprimality.
This proves (6) even without power-degree assumptions.
Using v198 (1) with \(T=\log(1/\mu)\) and the discriminant bound proves the stated replacements.
For bounded combined cost, \(R\gg G+T\log T\) excludes the choice \(R=\lceil T\rceil\) eventually, proving (23) with a constant depending on that cost bound.
The same reasoning applies with \(k\) under full power degrees.
For deletion the additional condition concerns only the chosen \(q\).
A prime above the finite exceptional orders and \(N\) leaves the initial interval intact, whereas a pure \(q\)-substitution is annihilated.

### Evidence and limits

Failure of the common gap would force infinitely many strict decreases by coefficient finiteness at each bounded degree.
At a strict decrease the minimizer is irreducible by additivity, and below Smyth's threshold its monic normalization is reciprocal.
For a power field \(L\) the relative norm \(\beta\) has total logarithmic measure \(\mu/[L:\mathbb Q(\beta)]\), since the extensions above each embedding have equal moduli.
A degree drop would contradict strictness.
Thus (6) and (18) exclude the proposed small upper bound even along a subsequence.
The shortened test keeps the same measure condition and its omitted integral costs \(o(B_R)\).

I checked the cited pages of Ringer's Hexagon preprint 2612.06106v1 against the edition digest.
The probability measure and width are \(\sigma/d\) and \(d\) at the initial scale.
The packing, smoothing and maximum arguments are adapted locally, with no appeal to the higher-rank theorem.
For Simon's Theorem 1.1 (1.5) I used the recorded statement check in C926 v12 and R1625 for attribution.
The Taylor passage is in v12 and uses the finite polynomial computation in C147 v84.
I used the recorded source evidence for the total root formula, cyclotomic factorization and irreducibility, resultant convention, strict reciprocity threshold and prime count at modulus one.
I found no unresolved source issue affecting this use.

I checked the selected decisions and relevant prior findings at the bound passages below.
For the eight cited versions of C933 from v178 through v198, C345 v989, C917 v238 and C926 v12, the mathematical prefixes before assessment with one final LF reproduce the respective recorded review digests.
I checked the current Euler recursion directly because the prefix of C917 v22 differs from the earlier digests in R1522.
I also checked the circle expansion and finite compression directly without inferring historical byte identity.
I used prior coverage of earlier results at the indicated interfaces and did not repeat every transitive proof, audit entire external works or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v210.md#origin) | Mathematical comparisons and source attribution. |
| [Finding](#finding) | [Claims](../../claims/Yin_C_G0933_v210.md#statement) | Both measure classes, all degree hypotheses, real trials, constants and quantifiers in (1) through (7). |
| [Finding](#finding) | [Tent integral](../../claims/Yin_C_G0933_v210.md#tent) | Endpoints, absolute integrability, signed clipping and both Fourier signs. |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G0933_v210.md#packing) | Dyadic domination, retained mass, Abel kernel, absorption and exhaustion in (8) and (9). |
| [Finding](#finding) | [Variable smoothing](../../claims/Yin_C_G0933_v210.md#smoothing) | Moving and stationary mass, both endpoint ranges, (10) and the positive converse. |
| [Finding](#finding) | [Signed example](../../claims/Yin_C_G0933_v210.md#signs) | Smoothness, mass, total variation and logarithmic loss. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_G0933_v210.md#thresholds) | Strict inequalities, bounded overlaps, shift by seven levels in (11) and nesting. |
| [Finding](#finding) | [Gram comparisons](../../claims/Yin_C_G0933_v210.md#determinants) | Root normalization, (12), (13), both limit passages and the constants in (3) and (4). |
| [Finding](#finding) | [Arithmetic lengths](../../claims/Yin_C_G0933_v210.md#records) | Derivation of (5), both angular comparisons and the extra hypothesis for (14). |
| [Finding](#finding) | [Positive list](../../claims/Yin_C_G0933_v210.md#positive) | Three orbit cases, squaring, individual density evaluations and uniformity of (15). |
| [Finding](#finding) | [Both signs](../../claims/Yin_C_G0933_v210.md#signed) | Coprime normalization, (16), denominator scaling, real weights and projection in (6). |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0933_v210.md#deletion) | Nonidentity product, degree and measure budgets, rescaling and the empty comparator restriction in (17). |
| [Finding](#finding) | [All lengths](../../claims/Yin_C_G0933_v210.md#growth) | Rounding, (7), (18), (19), uniform cutoff and both measures. |
| [Finding](#finding) | [Initial interval](../../claims/Yin_C_G0933_v210.md#moments) | All three conventions, distinct depths, common normalization and signed average for every order and length in (20). |
| [Finding](#finding) | [Euler exponents](../../claims/Yin_C_G0933_v210.md#euler) | Real matching, exact divisors, nonvanishing, all length regimes in (21) and (22) and both comparisons. |
| [Finding](#finding) | [Power substitutions](../../claims/Yin_C_G0933_v210.md#substitution) | Maximal dyadic substitution, costs under averaging, replacement scale, deletion condition and (23). |
| [Finding](#finding) | [Remaining test](../../claims/Yin_C_G0933_v210.md#limits) | Strict record reduction, full and shortened sufficiency, unproved construction and signed limitation. |
| [Finding](#finding) | [C147 v84 finite compression](../../claims/Yin_C_G0147_v84.md#section) | Polynomial factors of constant one without closed disk zeros, via the complementary minor. |
| [Finding](#finding) | [C345 v989 discriminant bound](../../claims/Yin_C_G0345_v989.md#width) | Equation (9) with exactly \(d\) shifts and nonzero integral discriminant. |
| [Finding](#finding) | [C917 v5 circle expansion](../../claims/Yin_C_G0917_v5.md#coefficient) | Reflected bases and boundary zeros. |
| [Finding](#finding) | [C917 v22 Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Integral residuals, signs and uniqueness coefficient by coefficient. |
| [Finding](#finding) | [C917 v238 older rotation hypotheses](../../claims/Yin_C_G0917_v238.md#rotations) | All power degrees, corrected germ, initial degree and logarithmic rate. |
| [Finding](#finding) | [C917 v238 earlier Euler bound](../../claims/Yin_C_G0917_v238.md#cost) | Comparison with (8) at empty corrections and arbitrary length. |
| [Finding](#finding) | [C926 v12 analytic factor](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Determinant before taking a square root in (8), Taylor limit and Sim05b attribution. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | Existence, irreducibility, threshold and norm descent in (9). |
| [Finding](#finding) | [C933 v178 long length](../../claims/Yin_C_G0933_v178.md#statement) | First bound of (A), even parameter, length and normalization. |
| [Finding](#finding) | [C933 v178 power degrees and ratios](../../claims/Yin_C_G0933_v178.md#inputs) | Record tail, powered roots, shift identity and monotone increments. |
| [Finding](#finding) | [C933 v178 remainders](../../claims/Yin_C_G0933_v178.md#powers) | Resultants and selection of the powered columns for (A). |
| [Finding](#finding) | [C933 v178 repeated roots](../../claims/Yin_C_G0933_v178.md#sample) | Degree dependence of the sampling error in (D). |
| [Finding](#finding) | [C933 v178 prime asymptotics](../../claims/Yin_C_G0933_v178.md#primes) | Length and measure corrections in (9) through (11). |
| [Finding](#finding) | [C933 v180 minimizing density](../../claims/Yin_C_G0933_v180.md#statement) | Range of \(t\) and both uniform bounds of (1). |
| [Finding](#finding) | [C933 v180 displacement penalty](../../claims/Yin_C_G0933_v180.md#weights) | Weighted series estimate for the chosen minimizer. |
| [Finding](#finding) | [C933 v180 Poisson means](../../claims/Yin_C_G0933_v180.md#transfer) | Individual numerator and denominator bounds before imposing exponent or span conditions. |
| [Finding](#finding) | [C933 v181 shorter length](../../claims/Yin_C_G0933_v181.md#statement) | Second bound of (6), hypotheses and projected determinant interpolation. |
| [Finding](#finding) | [C933 v181 rotated grid](../../claims/Yin_C_G0933_v181.md#grid) | Dependence of the rotation on the projected list and length, for comparison. |
| [Finding](#finding) | [C933 v181 joint determinant](../../claims/Yin_C_G0933_v181.md#joint) | The weighted inequality (15) with its projection error. |
| [Finding](#finding) | [C933 v181 short length coefficient](../../claims/Yin_C_G0933_v181.md#scale) | Asymptotic lower bound at relative length one plus half the even parameter. |
| [Finding](#finding) | [C933 v183 displaced minimum](../../claims/Yin_C_G0933_v183.md#statement) | Constrained list, repeated and boundary roots, range and constants in (2). |
| [Finding](#finding) | [C933 v183 truncation](../../claims/Yin_C_G0933_v183.md#finite) | Model Gram lower estimate and complement kernel. |
| [Finding](#finding) | [C933 v183 Gram ratio](../../claims/Yin_C_G0933_v183.md#compare) | Sign and centering in (8). |
| [Finding](#finding) | [C933 v183 stationarity](../../claims/Yin_C_G0933_v183.md#stationary) | Kernel gain of at least one third of the penalty. |
| [Finding](#finding) | [C933 v183 length reduction](../../claims/Yin_C_G0933_v183.md#length) | Choice of parameter and additive loss in (2). |
| [Finding](#finding) | [C933 v183 approximation](../../claims/Yin_C_G0933_v183.md#approximation) | Trial cost and factor two in the earlier normalization (10) and (11). |
| [Finding](#finding) | [C933 v183 even kernel](../../claims/Yin_C_G0933_v183.md#smoothing) | Second difference, degree, mean and weighted use of (14). |
| [Finding](#finding) | [C933 v186 scale of G](../../claims/Yin_C_G0933_v186.md#statement) | Both bounds and the limiting degree ratio in (1). |
| [Finding](#finding) | [C933 v186 individual evaluations](../../claims/Yin_C_G0933_v186.md#density) | Projection for nonmonic entries in (5) and the two estimates in (7). |
| [Finding](#finding) | [C933 v192 earlier signed comparison](../../claims/Yin_C_G0933_v192.md#statement) | Bounded budgets, real cyclotomic weights, Fourier conventions and normalization. |
| [Finding](#finding) | [C933 v192 primitive orbits](../../claims/Yin_C_G0933_v192.md#torsion) | The three maps and the coprimality hypotheses. |
| [Finding](#finding) | [C933 v192 pair estimates](../../claims/Yin_C_G0933_v192.md#pair) | Complex reduced entries, constants, common upper degree and both parts of (7). |
| [Finding](#finding) | [C933 v192 Taylor estimate](../../claims/Yin_C_G0933_v192.md#taylor) | Equation (9) with trivial auxiliaries, each distinct depth counted once and identical resultant coefficients. |
| [Finding](#finding) | [C933 v192 rational reduction](../../claims/Yin_C_G0933_v192.md#weights) | Signs, surviving numerator and preservation of the budgets. |
| [Finding](#finding) | [C933 v192 rotation product](../../claims/Yin_C_G0933_v192.md#rotations) | Degree, normalized weight, coprimality and torsion factors. |
| [Finding](#finding) | [C933 v192 rotated quotients](../../claims/Yin_C_G0933_v192.md#poles) | Signed multiplicities, integrality, mean resultant (17) and depth after separate reductions. |
| [Finding](#finding) | [C933 v192 earlier cutoff](../../claims/Yin_C_G0933_v192.md#cutoff) | Divergence regime in (20) for every fixed degree bound. |
| [Finding](#finding) | [C933 v197 removal of substitutions](../../claims/Yin_C_G0933_v197.md#stripping) | Preserved measure and irreducibility, specialized to a power of two. |
| [Finding](#finding) | [C933 v198 length interval](../../claims/Yin_C_G0933_v198.md#statement) | Different degree assumptions for (1) and (2) over the complete stated range. |
| [Finding](#finding) | [C933 v198 prime intervals](../../claims/Yin_C_G0933_v198.md#primes) | Options for power degrees used in the general bound. |
| [Finding](#finding) | [C933 v198 intermediate fibers](../../claims/Yin_C_G0933_v198.md#iteration) | Relative length and measure bounds during iteration. |
| [Finding](#finding) | [C933 v198 early stopping](../../claims/Yin_C_G0933_v198.md#weight) | Remaining weight and long determinant when the iteration stops. |
| [Finding](#finding) | [C933 v198 interpolation](../../claims/Yin_C_G0933_v198.md#interpolation) | Lengths down to twice the degree and the role of full power degrees. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted positive gap and the direction of the sufficiency test only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the 2009 preprint, total logarithm, root formula and circle zeros. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, factorization, integrality and irreducibility at statement depth. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Absolute resultant including the leading coefficient. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed page 169. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4 at modulus one, statement depth. |
| [Finding](#finding) | [Rin26 edition](../literature/Rin26/readme.md#edition) | Hexagon version 1 title, date, identifier and recorded digest. |
| [Finding](#finding) | [Rin26 page 7](../../literature/pdf/Rin26--hexagon-v1.pdf#page=7) | Section I.1.1 and the maximum operation in the proof of Lemma I.1.3. |
| [Finding](#finding) | [Rin26 pages 12–13](../../literature/pdf/Rin26--hexagon-v1.pdf#page=12) | Section I.2.3, the circle normalization and arguments of Lemmas I.2.6 and I.2.7. |
| [Finding](#finding) | [Rin26 page 14](../../literature/pdf/Rin26--hexagon-v1.pdf#page=14) | Logarithmic dependence and the majorant step in Lemma I.2.8. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Boundary Fourier expansion in C917 v5. |
| [Finding](#finding) | [R1337](Yin_R_G1337_v1.md#finding) | Finite covariance compression in C147 v84. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Euler recursion in C917 v22 with the historical text qualification above. |
| [Finding](#finding) | [R1625](Yin_R_G1625_v1.md#finding) | Both determinant arguments and the Simon statement check in C926 v12. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Record reduction of C933 v35 only. |
| [Finding](#finding) | [R2176](Yin_R_G2176_v1.md#finding) | All rotation orders and arbitrary lengths in C917 v238 (8). |
| [Finding](#finding) | [R2286](Yin_R_G2286_v1.md#finding) | Discriminant and shift estimate in C345 v989. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | C933 v178 (A), arithmetic hypotheses, sampling and endpoint. |
| [Finding](#finding) | [R2305](Yin_R_G2305_v1.md#finding) | C933 v180 density and individual evaluations, independent of the later arithmetic applications. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | C933 v181 grid and shorter determinant bound. |
| [Finding](#finding) | [R2307](Yin_R_G2307_v1.md#finding) | C933 v183 finite comparison, approximation and smoothing. |
| [Finding](#finding) | [R2309](Yin_R_G2309_v1.md#finding) | C933 v186 initial determinant bounds, angular error and density estimates. |
| [Finding](#finding) | [R2323](Yin_R_G2323_v1.md#finding) | C933 v192 signed pair, Taylor recovery, rotation product, cancellation and Euler comparison. |
| [Finding](#finding) | [R2458](Yin_R_G2458_v1.md#finding) | Removal of a pure substitution in C933 v197. |
| [Finding](#finding) | [R2472](Yin_R_G2472_v1.md#finding) | Distinct degree hypotheses and full interval coverage in C933 v198 (1) and (2). |
