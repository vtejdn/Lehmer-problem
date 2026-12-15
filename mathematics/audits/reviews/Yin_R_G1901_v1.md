---
author: Yin
---

# Time to reach the circle under polynomial heat flow

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T15:09 UTC I found all three parts of [C917 v195](../../claims/Yin_C_G0917_v195.md#statement) supported as stated in (1)–(3).
The estimate for \(dS(P)\) is additive, the sharp constant in (2) is for real inputs, and (3) gives necessary conditions on any witnesses.
Neither the integral factor assertion nor either alternative of the unrestricted Lehmer problem is settled.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the assignment, fixed locator, digest and requested checks and verified SHA-256 `B4E41D4F3E48C7678BC692DCE70A26CBEC4F12CD82207B0903252348084C4581` before inspecting the working file.
I reviewed all 404 lines (21,241 bytes) before any decision append.
I read the rules and Task context, examined the statement, proof, cited mathematical arguments and measure convention, and formed my first findings before consulting prior verdicts.
I then compared the applicable decisions, review findings and bindings with those uses and checked the source passages below.
There was no local `mathematics/erratum.md`.

### Scope of the first estimate

The introductory words “to first order” have to be read at the absolute error scale of (1).
A relative asymptotic would be false even without padding.
For \(P(z)=z^{2n}-3z^n+1\) put \(a=\operatorname{arcosh}(3/2)<1\).
The two distinct nonzero values \(z^n=e^{\pm a}\) give a squarefree reciprocal integral input with \(m(P)=a\) and \(b(P)=a/n\).
The middle coefficient becomes \(-3e^{-sn^2}\), so all roots first lie on the circle at \(s=\log(3/2)/n^2\).
Thus \(dS(P)/b(P)=2\log(3/2)/a<1\) for every \(n\), since \(e^a=(3+\sqrt5)/2>9/4\).
This is consistent with the displayed theorem.

### Root motion, collisions and transport

The generator \(z^2\partial_{zz}-(N-1)z\partial_z\) gives the logarithmic root velocity in v193 (7) by implicit differentiation.
In scaled time each pair contributes \(-N^{-1}\coth((x+i\varphi)/2)\), with imaginary part \(+\sin\varphi/[N(\cosh x-\cos\varphi)]\).
Real reciprocity gives the partner \(1/\bar a\), and the extreme coefficients remain one.
The discriminant as a polynomial in \(e^{-s}\) is nonzero at zero by the simple roots of \(z^N+1\).
Hence even with common or repeated initial roots there are only finitely many exceptional times at each degree.
In v193 the exterior pairs cancel in the derivative of the total logarithm.
The partners and the remaining terms give (3) there, with \(N-2k+2(k-1)=N-2\) for \(k\) exterior roots.
For \(Y=\cosh m_s-1>0\), this gives \(-Y'\ge 1+(N-1)Y\) in the original time.
Continuity joins the comparisons and prevents a positive component from starting at zero.
This verifies monotonicity, finite extinction, attainment and persistence for the use of \(S\).

Pairing in scaled time gives the coefficient \(2/N\) on the sum of \(x\sinh x/(\cosh x-\cos\varphi)\) in the radial loss.
Thus the loss dominates \(4NE\), and the initial sum of squares is at most \(2m(R)^2\) by reflection.
This gives (5) with \(1/(2N)\) after integration.
One can first integrate on compact simple intervals and pass to their endpoints using the continuous root multiset, then let the final time increase.
The error fractions lie in \([0,1]\) at simple times and need no continuity at collisions.

For unequal angles \((u_j+u_l)/(u_j-u_l)=i\cot(\varphi/2)\).
The pair derivative has the stated minus sign and two factors \(1/N\), from averaging and time.
Equal angles at simple times have unequal radii, making the correcting parenthesis zero.
In the divided difference sum the pure powers give \(N(N-1)a_k\) and each mixed sum loses \(Na_k\) on deleting the diagonal.
This yields \(N(N-k)a_k\) plus the stated convolution for every \(k\), including \(k>N\).
The divided difference times \(u_j+u_l\) has modulus at most \(2k\), giving the error in (6).
In \(G\mathcal D G\) the mixed coefficient is \(4\sum_{h=1}^{k-1}h a_h a_{k-h}=2k\sum_{h=1}^{k-1}a_h a_{k-h}\).
Consequently (7) has transport coefficient one, positive \(N^{-1}\mathcal D^2 G\) on the right and error bounded by \(4E\rho(1+\rho)/(1-\rho)^3\).
These coefficient bounds justify the differentiated series on compact subdisks at simple times.

The disk bounds give a uniform local contraction for the backward integral equation on a slightly larger subdisk.
Uniqueness at zero and \(\rho'=\rho\Re G>0\) on nonzero paths permit continuation down to zero time.
The chain rule gives the left side of (7) along the path.
For each summand \(g\), the ratio \(|\mathcal D^2 g|/\Re g\) is at most \(2\rho/(1-\rho)^2\).
After averaging, its time integral with the factor \(1/N\) costs at most the increase of \(2/[N(1-\rho)]\).
Equation (5) bounds the remaining integral by \(4m(R)^2/[N(1-|z|)^3]\).
Continuity of the angular averages joins these inequalities without any cost per collision.
This proves (8) on every terminal subinterval, uniformly in elapsed time, with \(G(t,0)=1\) separately.

### Integer input and the two radial comparisons

The squared chord identity \(|1-qw|^2=(1-q)^2+q|1-w|^2\) for \(|w|=1\) gives the angular comparison.
The ordered sum for \(P\) counts the log absolute discriminant exactly once and is nonnegative by integrality and squarefreeness.
The two costs are \(O(d^2|\log q|)\) and \(O(d\sum |v_j|/(1-q))\), both \(O(d^{3/2})\).
The diagonal costs only \((d/2)\log d\).
Absolute convergence at \(q<1\) gives the squared Fourier sum with the stated negative sign.
Since \(1-e^{-2\delta}/q\) is comparable to \(\delta\) for large \(d\), Cauchy–Schwarz gives \(O(d^{-1/4}/\delta)=O(\delta)\).
At time zero the \(P\) contribution has weight \(d/N\), and every padding term has positive real part in the disk.
The error in (8) is \(O((d/N)d^{-5/8})\) there.
This verifies (10) for unrestricted \(N/d\), including repeated padding roots, with the bound on \(|G-1|\) used only for \(N=d\).

In (11) the difference of squares is \(\sinh^2 h\sin^2\theta\), giving the log derivative bound in either direction.
For \(v\ge d^{-5/8}\) the discarded indices, including the maximizer, number at most \(2d^{3/4}\).
Their cost in the full Poisson sum is \(O(d^{3/4}/\delta)=O(d\delta)\).
The retained gaps lie between \((1-\delta)v\) and \((1+\delta)v\).
The two comparisons with \(v\) and \(\max(v,\delta)\) give (12), since all other actual interactions of a maximizer are nonnegative in its inward velocity.
It holds for every maximizing branch, so switches of the maximum cause no loss on compact simple intervals.
Above \(\delta\) the distance costs at most \(v(t_0)\) in the numerator of the time bound.
Down to \(d^{-5/8}\) the additional numerator is at most \(\delta\log(d^{1/2})\), also valid for a start below either threshold.
The partner at the same angle gives \(-(v^2)'\ge2/N\) while \(v>0\), hence the final cost \(Nd^{-5/4}/2\).
Continuity suffices at the finitely many endpoints.
Multiplying the scaled cost by \(d/N\) gives (1) from above, uniformly even for arbitrarily large padding.
For bounded \(d\) the same partner estimate throughout gives \(dS(PC)\le d b(P)^2/2\), allowing absolute constants in (1).

Without padding, if \(v_0>2\delta\), each active \(v_i>w\ge\delta\) sees small indices with gaps within relative error \(\delta\) of \(v_i\).
Thus (11) and (10) bound their contribution by \(1+O(\delta)\), absorbed by the slope of \(w\).
For the at most \(2/\delta^2\) remaining indices, the positive part is one-Lipschitz and \(|x|\coth(|x|/2)\) is bounded up to \(|x|=2\) by continuous extension.
At equal radii the paired contribution vanishes.
The total possible decrease of \(J\) in time at most one is \(O(d^{-1}\delta^{-4})=O(\delta^4)\), smaller than its initial \(\delta^2/2\) lower bound.
The squared positive part is continuously differentiable across its threshold and \(J\) is continuous through collisions.
Thus the terminal maximum is still positive, proving the claimed lower bound, which is immediate for \(v_0\le2\delta\).

### The real class and sharpness

With \(d=N\), the elementary lower bound gives \(Y\ge\tanh(\delta/2)\), so \(\epsilon/Y\to0\) uniformly.
Integrating the logarithmic radial derivative of the characteristic gives (13) with \(Y-\epsilon\) in the exponent.
For \(t\ge2+\nu\) one may decrease the argument of the hyperbolic tangent to \((2+\nu)(Y-\epsilon)/2\).
Along any putative sequence \(Y\to0\), division by \(Y\) would give \(1\ge1+\nu/2\).
This gives a positive lower bound for each fixed \(\nu>0\) even at unbounded times.
The remaining scaled cost is then \(O_\nu(m(R)+\delta\log N+N^{-1/4})=o(1)\).
Taking the upper limit before decreasing \(\nu\) proves (2).

The Gaussian variance is \(2t/N\), and \(-tN/4+t(j-N/2)^2/N=-tj(N-j)/N\) verifies (14).
For fixed \(0<t<2\) put \(c=1/(4t)-1/8>0\).
After rescaling, the positive term in the moving example is bounded in the integral by a constant times \(N^{-1}u^2 e^{|u|-cu^2}\).
The negative term is at most \(-N^{-1/2}/2\) after averaging, since the weight is at least one.
Here \(m(R)=N^{-1/4}\), and the coefficient of degree \(N-1\) is \(N-2-2\cosh(N^{-1/4})\), nonintegral for large \(N\).
For fixed \(P\), the pointwise weight tends to \(e^{u^2/8}\) by the quadratic term of \(\log\cosh\).
The weighted integrand including the Gaussian is dominated by a constant times \(e^{d|u|/2-cu^2}\), so the limit has the strict sign of \(P(1)\).
In both tests negativity at one forces a real root above one, hence \(NS>t\) by persistence.
Taking \(t\uparrow2\) gives both lower limits, with no smallness requirement on the fixed polynomial.

### The conditional arithmetic conclusion

At bounded degrees the coefficient bound \(2\binom ji\) for \(M\le2\) ensures attainment and forces \(d\to\infty\) along the assumed records.
At a strict drop below \(\log 2\) neither a nonunit leading coefficient nor a removable zero root is possible.
The constant term has absolute value one, and any proper factorization would give a lower-degree positive competitor by additivity.
The monic irreducible polynomial is separable, its root is nonzero and nontorsion, and eventually Smy71 gives reciprocity with positive sign.
Inversion has no fixed points here, so the degree is even.
Every record in a sequence tending to zero has a smaller positive competitor somewhere.
The total logarithm is \(d h(\alpha)\) for such a root.
Vou96 gives \(\mu^{-1/3}/\log d\le 4^{1/3}/\log\log d\) for large \(d\), so \(d^{-1/8}\log d/\mu=o(d^{-1/8}\log^4 d)=o(1)\).
This use of v193 (6) requires no penalty maximizer.

The argument uses the full polynomial before convolution.
Multiplication by any fixed nonzero padding is injective, including on the reciprocal perturbations over the appropriate field.
There is no inference of injectivity for a particular kernel.
The heat multiplier commutes with the multiplier \(k_j/\binom Nj\), so the output equals \((\mathcal H_s(PC))\star_N K\).
At \(s\ge S(PC)\) both inputs to this composition have multiplicative measure one, so Pri08 bounds the measure of the monic output by one as well.
Its monic real quotient by a monic divisor has nonnegative logarithmic measure, including when the quotient is constant.
Thus a positive divisor requires the strict inequality \(s<S(PC)\).

Since \(m(PC)=\mu\to0\) and \(N\ge d\to\infty\), (2) gives \(Ns<NS(PC)\le2+o(1)\) for any such witnesses.
The cost \(\mu^{1/3}\log(e/d)/20\) is at most \(Ns\), and (1) bounds \(NS(PC)\) by \((N/d)(b(P)+O(d^{-1/8}\log d))\) with \(b(P)\le\mu\).
The relative error against \(\mu\) is taken before multiplication by \(N/d\).
In particular \(\log(e/d)\le20(N/d)(1+o(1))\mu^{2/3}\).
For bounded \(N/d\), exponentiating gives \(e/d=1+O(\mu^{2/3})\).
If \(e/d\) stays bounded away from one, a fixed positive lower bound for \(\log(e/d)\) forces \(N/d\gg\mu^{-2/3}\).

Negating the specified assertion (C) requires one nonterminal record with \(0<\mu\le1/4\) for which no admissible choice gives a positive-measure monic integral divisor of degree \(e\) over the reals.
Here the padding is \((1+z)^{N-d}\) and the exclusion must cover every even \(N\), every integer \(d<e\le N\), every kernel and every time meeting the cost.
Negating the variable-padding assertion requires the same failure for all allowed paddings at that record.
The time restrictions establish neither negation.
Even such a failure at one record would only defeat the corresponding sufficient condition.

### Source completeness and prior evidence

I found the source identifications and applicability adequate at the checked scope.
I reused the Smy08 product convention and accepted Smy71, Vou96 and the de Bruijn–Springer inequality in Pri08 at statement scope.
I checked the Smy71 and Vou96 theorem pages directly and used the retained Pri08 reading in L461 and R1897.
The endpoint qualification in Smy71 concerns an unused constant case.
The mathematical prefixes of C917 v193, C933 v35 and C910 v16 through lines 595, 438 and 239 match the respective digests in R1897, R1890 and R1668.
I used only the scopes bound below, with no reliance on a finite record catalogue or a radical estimate.

For the heat normalization I reused the Tao18 display check in v193 and R1897 and checked Kab25 directly.
Its multiplier at time \(-2s\) times \(e^{-sN^2/4}\) is \(e^{-sj(N-j)}\).
Off26 starts the circle comparison at a point mass and gives the transport coefficient \(1/2\) before (1.14), so evaluating its transform at time \(2t\) gives the coefficient in (7).
DNS17 Theorem 1.2 concerns a single Galois orbit with a bound depending on the test function.
The discriminant calculation treats the whole squarefree input directly.
Both references are comparisons only.
I did not re-audit external proofs or make a Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v195](../../claims/Yin_C_G0917_v195.md) | Entire fixed working revision, including the additive interpretation of the opening paragraph. |
| [Finding](#finding) | [Time bounds](../../claims/Yin_C_G0917_v195.md#statement) | Definitions, domains, quantifiers, (1)–(3), both sharpness assertions and both degree consequences. |
| [Finding](#finding) | [Radial loss](../../claims/Yin_C_G0917_v195.md#dissipation) | Scaled equations (4), symmetry, finite exceptional set and integrated error (5). |
| [Finding](#finding) | [Angular moments](../../claims/Yin_C_G0917_v195.md#angular) | Divided differences, coincident angles, diagonal removal and all constants and signs in (6)–(7). |
| [Finding](#finding) | [Backward comparison](../../claims/Yin_C_G0917_v195.md#characteristics) | Existence, uniqueness, disk control, time integration and uniformity in (8). |
| [Finding](#finding) | [Integer contribution](../../claims/Yin_C_G0917_v195.md#integer) | Discriminant, diagonal, Fourier weights, disk scale and arbitrary padding in (9)–(10). |
| [Finding](#finding) | [Last exterior root](../../claims/Yin_C_G0917_v195.md#radial) | Poisson comparison, omitted indices, maxima, collisions, thresholds and original time in (11)–(12). |
| [Finding](#finding) | [Unpadded lower bound](../../claims/Yin_C_G0917_v195.md#lower) | Moving threshold, both interaction estimates, continuity and persistence of positive excess. |
| [Finding](#finding) | [Small real inputs](../../claims/Yin_C_G0917_v195.md#arbitrary) | Inequality (13), uniform positivity for later times and order of limits. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0917_v195.md#sharpness) | Gaussian identity (14), both rescaled integrals, exterior roots and both lower limits. |
| [Finding](#finding) | [Integral factor](../../claims/Yin_C_G0917_v195.md#application) | Both padding rules, strict time cutoff, record scale and degree ratios. |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0917_v195.md#source) | Attribution, comparisons, external proof boundary and limits of the arithmetic conclusions. |
| [Finding](#finding) | [C917 v193](../../claims/Yin_C_G0917_v193.md#statement) | Total logarithm, minimum through degree d and nonterminal strict records. |
| [Finding](#finding) | [Operators](../../claims/Yin_C_G0917_v193.md#operators) | Unsigned composition, kernel class, heat normalization (2) and global estimate (4). |
| [Finding](#finding) | [Condition (C)](../../claims/Yin_C_G0917_v193.md#condition) | Witness quantifiers, cost and divisibility in both padding versions. |
| [Finding](#finding) | [Degree estimate](../../claims/Yin_C_G0917_v193.md#proof) | Equation (6) at the strict record degree, including the height normalization. |
| [Finding](#finding) | [Heat proof](../../claims/Yin_C_G0917_v193.md#heat) | Generator, (7), dissipation, discriminant, collisions and persistence, with Tao18 attribution from the displays before (2) and (3). |
| [Finding](#finding) | [Factor argument](../../claims/Yin_C_G0917_v193.md#transfer) | Pri08 substitution, monicity, additivity and the observation before convolution. |
| [Finding](#finding) | [Open assertion](../../claims/Yin_C_G0917_v193.md#remaining) | Exact negations and the limits of an exclusion. |
| [Finding](#finding) | [v193 decision](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | Selected argument, dependencies and independent evidence for the preceding uses. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree attainment, (9), unit, irreducibility and reciprocal even degree only. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection and review of the record reduction only. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and inspection scope for the product formula. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural logarithm, multiplicities, leading coefficient, additivity, coefficient bounds and absolute height. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, retained proof inspection and its limits. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold for a nonzero algebraic integer other than one. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Unit reduction and unused coefficient endpoint. |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses and positive reciprocity conclusion. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author version and page correspondence. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | Individual degree and explicit bound for a nonzero nontorsion root. |
| [Finding](#finding) | [Vou96 normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Author version p. 1, total logarithm versus height. |
| [Finding](#finding) | [Vou96 theorem](../../literature/pdf/Vou96--arxiv-v1.pdf#page=3) | Unnumbered Theorem on p. 3, degree, hypotheses and inverse cube root bound. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Retained reading of pp. 255–256, (1.1) and Theorem 1.1, with its source limits. |
| [Finding](#finding) | [L461 sources](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, author-hosted Pri08 edition, attribution and proof boundary. |
| [Finding](#finding) | [L461 composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned coefficient multipliers and the multiplicative measure inequality. |
| [Finding](#finding) | [Kab25 evolution](../../literature/pdf/Kab25--arxiv-v3.pdf#page=12) | Section 2.5.2, pp. 12–13, trigonometric normalization and (2.17)–(2.19). |
| [Finding](#finding) | [Kab25 coefficients](../../literature/pdf/Kab25--arxiv-v3.pdf#page=13) | Time sign, centered powers and scalar following (2.19), for attribution only. |
| [Finding](#finding) | [Off26 comparison](../../literature/pdf/Off26--arxiv-v1.pdf#page=9) | Preprint v1, pp. 9–10, initial point mass and time convention on the circle. |
| [Finding](#finding) | [Off26 equation](../../literature/pdf/Off26--arxiv-v1.pdf#page=10) | Transport display before (1.14) only. |
| [Finding](#finding) | [DNS17 comparison](../../literature/pdf/DNS17--published.pdf#page=5) | Printed pp. 1629–1630, generalized degree, test functions and orbit discrepancy. |
| [Finding](#finding) | [DNS17 theorem](../../literature/pdf/DNS17--published.pdf#page=6) | Theorem 1.2 on printed p. 1630, for comparison only. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent v193 coverage of normalization, records, (6), heat, (C), and Pri08 and Tao18 source checks. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent v35 coverage of bounded-degree minima and the strict record reduction. |
| [Finding](#finding) | [Observation setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocity and degree convention for the allocation only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rational affine rank before convolution. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank restriction and selected review only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation convention and rank scope only. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active individual assignment. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted question and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for total logarithmic measure over all nonzero integer polynomials, for scope only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation and simultaneous factor requirements, for context only. |
