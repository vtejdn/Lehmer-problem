---
author: Yin
---

# Binomial denominators after synthetic division and the height of divided differences

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T20:14 UTC I found [C872 v4](../../claims/Yin_C_G0872_v4.md#statement) supported throughout (1)–(15) at the stated hypotheses, including the examples and all joint limits.
For \(d=n-1\) the multiplier and the ordinary coefficients of its value on the quotient both have normalized logarithmic denominator cost \(d+o(d)\).
This rules out sublinear cost by cancellation on that entire output.
The cost of a selected factor and the effect of other transformations remain open.
Neither alternative of the unrestricted Lehmer problem follows.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or author defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `9D3CF4D837D2D1AA1F55E58512FA96838CD6F71F99260BA420EBB37AA702F5C9` before reading the candidate.
I reviewed the 29,643 working bytes through line 489 before any decision append.
I read the applicable rules and Task context, examined the statement, proof, mathematical inputs and source passages and formed my first findings before consulting prior project verdicts.
I then compared the selected decisions, dependency findings and their bindings, and followed the relevant earlier arguments and source checks.
I found no local `mathematics/erratum.md` or applicable pending source objection.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Which primes survive

For each \(k\), the two terms in the maximum defining \(\tau_k\) have weighted mean \(1/(k+1)\).
Taking \(j\) in the indicated subdivision of \([0,1]\) bounds both by \(1/k\), including at either endpoint.
Counting multiples in the factorials gives a difference of floors in \(\{0,1\}\) for each power of \(p\).
Thus the valuation is at most \(\lfloor\log d/\log p\rfloor\), and only the first power matters for \(p>\sqrt d\).
In \(d=kp+r,\ i=ap+b\) the remaining difference is one exactly for \(b>r\).
Then \(a<k\), and (6) is the interval between \((j-1)p+r\) and \(jp\) with \(j=a+1\).
Both inequalities are strict.
For a fixed \(k\) each such test therefore cuts out a final interval of the prime range with the same upper endpoint \(d/k\).
A minimizing pair attains the union, even if it contains no primes.
In particular one index \(i_k\) works throughout (7), independently of any factorization of \(p\) in \(K\).

At \(\mathfrak p\mid p\) the clearing ideal has integer order given by the positive part of the largest deficit.
The positive part imposes integrality of the clearing scalar even for an array without a unit coordinate.
The upper comparison follows from containment of \((L_d(S)^s)\) in this ideal.
On a contributing large prime the order missing from \(s e_{\mathfrak p}\) is at most \(v_{\mathfrak p}(u_{i_k})\).
The weight is \(f_{\mathfrak p}\log p\), and \(\sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=D\) includes ramification.
The missing weight over the whole interval is bounded by the log absolute norm of that one nonzero integer of \(K\), hence by \(DH\).
This gives \(JH\) after summing and dividing by \(D\), with no dependence on the number of primes or support points.

With \(J+1\le\sqrt d\), the remaining primes satisfy \(p\le x=d/(J+1)\).
Each costs at most \(s\log d\), including higher powers, and \(\log x\ge(\log d)/2\).
Ked07 with modulus and residue one, \(A=2\) and \(\epsilon=1\) gives the required prime count and \(\psi(x)=x+o(x)\).
The contribution of higher powers is at most \(\sqrt x\log x\).
Thus (8) bounds the normalized loss by \(JH+O(sd/(J+1))\).
For \(H=o(d)\), taking \(J+1\asymp\sqrt{d/(1+H)}\) in the allowed range gives \(O_s(\sqrt{d(1+H)})=o(d)\).
For the second equality in (3) one first keeps \(J\) fixed.
The supremum of \(\lvert\vartheta(y)-y\rvert/d\) over \(d/(J+1)\le y\le d\) tends to zero.
Subtracting the endpoint values gives the required absolute error even for intervals shorter than a prime spacing.
The remaining prime weight divided by \(d\) and the series tail are both \(O(1/(J+1))\).
Sending \(J\) to infinity proves the assertion along every allowed sequence of fields, arrays and supports for fixed \(s\).

The deficits of \(1/k-\tau_k\) from \(1/(k(k+1))\) are nonnegative and have the same summable majorant.
For fixed \(m=k+1\) their vanishing in the limit is equivalent to (4) by the two bounds on the excess in the maximum.
One interior fraction per denominator suffices, and its numerator may vary with \(d\).
For a prime divisor \(\ell\) of \(m\), every interior fraction of denominator \(\ell\) occurs with denominator \(m\).
The prime example eventually includes \(\lfloor d/\ell\rfloor\) for each fixed \(\ell\), approximating \(1/\ell\) within \(1/d\) after rescaling.
Any fixed list of distinct primes gives separated finite sets of interior fractions, excluding supports of bounded size.
Intervals of every fixed proportional width supply (4) around \(1/m\).
The \(k=1\) term gives (9), while concentration at either end or both forces every fixed summand to vanish by continuity.
The same tail estimate then gives sublinear cost.
Taking \(u_i=B_i^s\) cancels everything but violates the norm hypothesis, since \(\max_i B_i\ge2^d/(d+1)\).

### Division, powers and the original polynomial

In (10) the first expression is triangular and monic of degree \(i<n\) in the integral generator.
Minimality excludes zero, including at the ends \(q_0=1,\ q_d=-a_n/\alpha\).
Subtracting \(\alpha^{i-n}P(\alpha)\) gives the second expression with strictly negative exponents.
Using the first at modulus at most one and the second outside bounds every conjugate by \(n\max_j|a_j|\).
This uses the original polynomial and root at every embedding.
The sparse selections in (8) only bound a loss after integrality and nonvanishing are established.

I substituted \(n\) for the original degree in C929 v2 and used its hypothesis \(N\mu/n\to0\).
Every embedding of the power field extends \(e=n/t\) times, so \(P_{[r]}=F^e\) and \(m(F)/t=r\mu/n\le N\mu/n\).
Bounded-degree coefficient finiteness forces the smallest such \(t\) to tend to infinity, since every powered unit is nontorsion.
C345 v73 applies to the separable minimum \(F\).
Confluence gives the discriminant factor at least one and the derivative rows divided by factorials.
With \(k=\lceil\tau t\rceil\), the first term of the resulting normalized bound is at most \((\log(2t)/t+2N\mu/n)/\tau\).
The second tends uniformly to \(\tau\log(2\exp(1)/\tau)\).
Raising to the multiplicity preserves the log circle norm per degree.
Taking the maximum before sending \(\tau\) to zero proves \(\log(nH_N)=o(d)\), including \(N=1\).

Consequently \(q_i\) and \(q_i^2\) obey the norm hypothesis with full support, which meets (4) by rounding \(d/m\).
Both arrays in (1) use \(s=1\), since application to \(Q\) multiplies \(q_i\) by \(q_i/B_i\).
A coordinate one forces every nonzero clearing scalar to be integral, and its principal ideal lies in the denominator ideal.
The log norm divided by \(n\) is bounded below by the stated cost and above at the optimum by \(\psi(d)\) using the integer lcm.
The positive integral norms have a minimum, with no principality assumption on the denominator ideal.

The binomial kernel at \(\sigma\) is \(\sigma Q\).
Removing one conjugate subtracts \(\log^+|\sigma\alpha|\) from \(\mu\), so the average remaining log measure is \((1-1/n)\mu\).
At ascending exponent \(j=d-i\), the multiplier in Pri08 is \(\sigma q_i/\binom dj\).
Taking both complex polynomials equal to \(\sigma Q\) gives \(\sigma R\) with the single binomial divisor, and the log measure lies between zero by monicity and \(2m(\sigma Q)\).
The ordinary finite coefficient maximum for the homogenized \(R\) uses \(c\), while the kernel height uses \(b\).
This gives (2) with the original field degree \(n\), and the bounded archimedean terms preserve the leading cost \(d\).

After removing one powered root, the \(t\) coefficients of \(F/(X-\alpha^r)\) are a rational basis by the same triangular calculation.
A zero convolution coefficient forces the whole window \([i-t+1,i]\) of \(g\) to vanish.
Since \(0\le i\le n-1\), missing both nonzero ends \(0,n-t\) forces \(t\le i<n-t\), impossible already for \(e\le2\).
Otherwise \(g-A\) starts at order at least \(i+1\).
The displayed differential identity forces \(fA'-(e-1)f'A\) to have order at least \(i\) and degree at most \(i-1\).
Its vanishing gives constant \(A/g=1\) in characteristic zero, contradicting the degrees.
Thus collisions preserve full support after a single division, which still leaves degree \(n-1\).
For products, repeated choices of \(r\) also give the bound \((\sum_\ell a'_\ell)\log(nH_N)\) on the mean log norm.
The same bound works on every nonempty restriction, with denominator exponent \(s\) independent of the numerator powers and degree divisor still \(n\).

For (12), constants of positive log measure are bounded away from zero and a zero constant term in an irreducible nonconstant input forces an associate of \(X\).
Eventually both endpoint moduli equal one and the degrees escape every finite bound.
The two closed endpoint intervals have lengths at most \(\epsilon_2 n\), and their union is invariant under reversal.
C345 v334 therefore forces a supported index at distance greater than \(\epsilon n\) from both ends once \(0<\mu<\eta_2\).
The grade in (9) is now \(n\), over \(\mathbb Q\).
Squaring again preserves the support and only doubles the log norm bound.
This proves the positive lower limit without assuming (4) for \(P\).

### Pairs of conjugate units

The geometric sums are integral with \(b'_1=1\), so the finite term vanishes even though \(b'_0=0\).
Cancelling the factor at \(w=1\) leaves \(L-1\) linear factors with product of leading coefficients \(L\).
For each embedding their log measures are the larger of the two log coefficient moduli.
For \(u_\sigma=\log|\sigma y|\), the unit norm cancels the average of \(u_\sigma/2\) in (14).
Both embeddings of each complex place count, and the grid is averaged independently of the embeddings.

Since \(t=x/y\) is nontorsion, it belongs to no proper algebraic subgroup of the one-dimensional torus and gives no grid zero.
Bil97 gives weak convergence for bounded continuous tests with all extensions of the embeddings of \(\mathbb Q(t)\) counted equally.
Radial projection is continuous there and the mean of \(\lvert\log|\sigma t|\rvert\) is \(2h(t)\).
For fixed clipping level \(T\), the phase replacement error is bounded by
\(\min(2T,e^T\lvert |\sigma t|-1\rvert)\), whose mean tends to zero by convergence in probability.
Subtracting \(F_u(0,0)=|u|/2\) leaves a bounded function with Lipschitz constant at most \(e^T\) in the circle variable.
Adjacent arcs and the omitted grid point then cost \(O_T(1/L)\), uniformly even for unbounded \(u\).

The upper clipping losses have sum of means at most \(h(t)\) for \(T>\log 2\).
The original grid means are nonnegative by the product \(L\) and the absolute norm of the nonzero algebraic integer \(1+t+\cdots+t^{L-1}\), respectively.
The latter uses the product over the entire grid before taking the field norm.
For each log distance the lower loss equals the clipped mean minus the original mean plus the upper loss.
Its upper limit is bounded by the clipped circle mean, which tends to zero by integrability and the zero circle mean of \(\log|1-w|\).
Rotation gives the same circle tail uniformly in the phase.
Since \(F_u\) is 1-Lipschitz in the maximum norm, these bounds give (15) with absolute error \(o(1)\) for arbitrary joint rates.
There is no singular test in the equidistribution step.

Reflection interchanges the distances, making \(V_z\) symmetric in law even when \(z=1\).
The two separate means vanish, so the integral in (15) equals \(\frac12\int\max(|V_z|,|u|)\,d\lambda\).
At \(u=0\) uniform clipping makes the resulting function of \(z\) bounded and continuous.
Only this part is averaged using the limiting phase law.
Under product Haar measure \(w\) and \(z\overline w\) are independent uniform phases.
The larger log chord has mean
\[
 \frac4{\pi^2}\sum_{j\ {\rm odd},\,j\ge1}j^{-3}
 =\frac{7\zeta(3)}{2\pi^2}.
\]
In C904 v113 the linear weight integrates the \(j\)-th cosine to \((1-(-1)^j)/(2j^2)\).
The Abel limit is dominated near the endpoint by the integrable logarithm using the stated square-root lower bound.
This agrees with Smyth's maximum integral and evaluation in Boy81, Appendix 1, (8), after negating both independent phases.

The excess is exactly the positive-part term of (13) up to the preceding \(o(1)\).
Since \(\sum_\sigma|u_\sigma|/(2D)=h(y)\), the maximum bounds the correction above by \(h(y)\) and the whole circle expression below by \(h(y)\).
At the square root \(w_0\) farther from one the two lengths agree and are at least \(\sqrt2\).
On the stated arc both remain above one, giving \(|V_z|\le\eta\) on a set of uniform positive mass \(c_\eta\).
Convexity gives the lower bound \(c_\eta(2h(y)-\eta)_+/2\) on the correction.
Convergence to \(\kappa\) therefore forces \(h(y)\to0\), and the upper bound proves the converse.
Changing \(L-1\) to \(L\) in this finite-limit equivalence is legitimate.
For roots of \(P\), \(h(y)=\mu/n\) and \(h(t)\le2\mu/n\) give the sharp value for nontorsion ratios.
No such conclusion is used for coinciding roots or torsion ratios.

In the last example the prescribed embedding sends \(a^m\) to \(a^{-m}\), so every extension sends \(a\) to \(\xi/a\) for some \(\xi^m=1\).
The roots and inverses are integral, and \(t^m=(2+\sqrt3)^2\) gives positive height tending to zero for \(t\).
Conjugacy and \(h(v^m)\le h(x)+h(a)\) give the asserted divergence of \(h(y)\).
Thus the small ratio height alone cannot discard the radial term.

### Dependency and source scope

I checked the interfaces of R1959 and R1818 for the two heights and local weights, R1688 and R562 v73 for the powered coefficients, and R562 v1765 for the independent chord integral.
The Diophantine estimate of C933, the conditional triple argument of C929 and the Salem return estimates of C904 supply no premise here.
The separate resultant issue in Smy08 concerns a different use of multiplicities.

For the two-interval implication I used the fixed proof and independent coverage of C345 v334.
The finite tests precede the choice of the lower frequency bound, and the cover selects positive widths and gaps independent of the coefficients.
The distinct endpoint rows survive division by common content because the specialized primitive quotient has separated bands and is a nonunit.
Irreducibility then forces the common factor to be a Laurent unit.
I checked the underlying analytic and partial-degree interfaces at the scopes below, reusing their independent findings without evaluating the constants numerically or repeating every earlier proof.

I found no unresolved source or applicability issue.
I checked the specified primary passages for the prime estimates, complex composition, equidistribution, ideal norms, height formulas, binomial comparisons and Smyth's evaluation.
I used the existing source units at the indicated scopes for the remaining standard inputs.
I accept the invoked external statements at that depth without a full review of their original proofs.
Far09 and Hub26 give attribution and comparisons only.
The proof of (3) uses its own support test and norm estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C872 v4 statement](../../claims/Yin_C_G0872_v4.md#statement) | All hypotheses, the two arrays, (1)–(2), both height conventions and the scope of the subsequent assertions. |
| [Finding](#finding) | [Support formula](../../claims/Yin_C_G0872_v4.md#support) | Varying number fields, nonempty supports, norm hypothesis, fixed powers, (3)–(4) and examples. |
| [Finding](#finding) | [Prime intervals](../../claims/Yin_C_G0872_v4.md#prime-intervals) | Floor counts, carries, strict endpoints, (5)–(7) and one common minimizing pair per range. |
| [Finding](#finding) | [Norm losses](../../claims/Yin_C_G0872_v4.md#norms) | Ideal containment, all prime ideals, (8), optimized cutoff, uniform absolute prime errors and both limits. |
| [Finding](#finding) | [Sparse tests](../../claims/Yin_C_G0872_v4.md#sparse) | Prime denominators, rounding, separated fractions, (9), sublinear cost and the size counterexample. |
| [Finding](#finding) | [Synthetic division](../../claims/Yin_C_G0872_v4.md#division) | Both expressions in (10), nonvanishing, all embeddings, scalar optimum, kernel and output estimates. |
| [Finding](#finding) | [Powered quotients](../../claims/Yin_C_G0872_v4.md#powers) | Multiplicity, (11), basis, zero window, differential identity, products, restrictions and normalization. |
| [Finding](#finding) | [Original input](../../claims/Yin_C_G0872_v4.md#input) | Endpoint signs, degree escape, interval contrapositive, reversal and (12) for both numerators. |
| [Finding](#finding) | [Divided differences](../../claims/Yin_C_G0872_v4.md#archimedean) | Unit hypotheses, integrality, grade, factorization, grid average, (13)–(14) and the root-pair specialization. |
| [Finding](#finding) | [Logarithmic tails](../../claims/Yin_C_G0872_v4.md#tails) | Strictness, all embeddings, clipping, centering, grid norms and (15) with independent rates. |
| [Finding](#finding) | [Reflection and sharpness](../../claims/Yin_C_G0872_v4.md#reflection) | Symmetry, continuous phase test, Haar constant, radial correction, both implications and divergent example. |
| [Finding](#finding) | [Provenance and scope](../../claims/Yin_C_G0872_v4.md#sources) | Attribution, actual inputs, full arithmetic observation, excluded cancellation and limits of the result. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Applicable research scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted question and completion boundary only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, multiplicities and both alternatives for all nonzero integer polynomials. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC individual output test and full arithmetic observation, as context only. |
| [Finding](#finding) | [Observation setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocity and degree-preserving powers in the comparison only. |
| [Finding](#finding) | [Linear observations](../../claims/Yin_C_G0910_v16.md#observations) | The deficient-rank comparison only, with no inference of integrality from selected coordinates. |
| [Finding](#finding) | [Binomial height](../../claims/Yin_C_G0872_v3.md#statement) | Grade, all embeddings, integer orders and finite maximum before binomial multiplication in (1). |
| [Finding](#finding) | [Ordinary height](../../claims/Yin_C_G0872_v3.md#relation-height) | Finite maximum on the actual coefficients of a binary form. |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G0872_v3.md#operators) | Kernel, optimal test and denominator ideal with first coordinate one. |
| [Finding](#finding) | [Binomial selection](../../claims/Yin_C_G0872_v3.md#decision-number-field-binomial-arrays) | Selected conventions and multiplier argument with their review. |
| [Finding](#finding) | [R1959](Yin_R_G1959_v1.md#finding) | Independent coverage of those definitions, local factors and multiplier calculation. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v4.md#weights) | Degree sum, ideal norms, extensions, product formula and elementary projective height identities only. |
| [Finding](#finding) | [Weight selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Selected elementary normalization and its source support. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent coverage of the elementary weights and heights only. |
| [Finding](#finding) | [Powered estimate](../../claims/Yin_C_G0929_v2.md#statement) | Uniform coefficient conclusion for the full list under \(N\mu/n\to0\) in the present notation. |
| [Finding](#finding) | [Powered data](../../claims/Yin_C_G0929_v2.md#powered-coefficients) | Full conjugate list and maximum coefficient before any degree reduction. |
| [Finding](#finding) | [Powered heights](../../claims/Yin_C_G0929_v2.md#height) | Exact multiplicity, uniform minimum degree, circle estimate and limit with collisions. |
| [Finding](#finding) | [Powered selection](../../claims/Yin_C_G0929_v2.md#decision-complete-resultant-triples) | Unconditional coefficient and embedding inputs only. |
| [Finding](#finding) | [R1688](Yin_R_G1688_v1.md#finding) | Independent coverage of the power fields, uniform coefficients and limit order. |
| [Finding](#finding) | [Circle estimate](../../claims/Yin_C_G0345_v73.md#statement) | Monic separable integer minimum and all admissible derivative counts. |
| [Finding](#finding) | [Confluence](../../claims/Yin_C_G0345_v73.md#determinant) | Discriminant, divided derivatives and normalized bound for a maximizing point. |
| [Finding](#finding) | [Circle selection](../../claims/Yin_C_G0345_v73.md#decision-endpoint-height-discriminants-reviewed) | Selected finite norm estimate and evidence. |
| [Finding](#finding) | [R562 v73](Yin_R_G0562_v73.md#endpoint-height-review) | Independent check of the determinant bound and limiting optimization. |
| [Finding](#finding) | [Endpoint precedent](../../claims/Yin_C_G0895_v1.md#endpoint-degree) | Normalization of coalescing Vandermonde rows only. |
| [Finding](#finding) | [Endpoint selection](../../claims/Yin_C_G0895_v1.md#decision-trace-factor-transfer-reviewed) | Selected confluence argument only. |
| [Finding](#finding) | [R1107 v64](Yin_R_G1107_v64.md#trace-factor-review) | Independent verification of the factorial normalization at the endpoint. |
| [Finding](#finding) | [Division precedent](../../ledger/Yin_L_G0462_v215.md#division) | The two directions of division and their coefficient bound. |
| [Finding](#finding) | [Binomial precedent](../../claims/Yin_C_G0345_v183.md#prime) | Divisibility by the lcm from the factorial valuation count only. |
| [Finding](#finding) | [Haar integral](../../claims/Yin_C_G0904_v113.md#torus) | Independent chords, angular weight, Abel limit and odd reciprocal cubes. |
| [Finding](#finding) | [Integral selection](../../claims/Yin_C_G0904_v113.md#decision-bounded-measure-time-screen-reviewed) | Selected Haar calculation only. |
| [Finding](#finding) | [R562 v1765](Yin_R_G0562_v1765.md#finding) | Independent coverage of that Haar mean and its normalization. |
| [Finding](#finding) | [Interval theorem](../../claims/Yin_C_G0345_v334.md#statement) | Positive constants for two intervals, irreducibility, positive measure and nonzero constant term. |
| [Finding](#finding) | [Local sublevels](../../claims/Yin_C_G0345_v334.md#finite-type) | Separated frequencies and control of the measure of small values in the interval proof. |
| [Finding](#finding) | [Analytic costs](../../claims/Yin_C_G0345_v334.md#analytic-cost) | Bounds used to control the diagonal logarithmic loss for primitive rows. |
| [Finding](#finding) | [Fourier tests](../../claims/Yin_C_G0345_v334.md#clipped) | Uniform truncation, nonresonance and the comparison including unbounded independent measure. |
| [Finding](#finding) | [Local certificate](../../claims/Yin_C_G0345_v334.md#certificate) | Order of parameters, width margins, primitive quotient and horizontal alternatives. |
| [Finding](#finding) | [Finite cover](../../claims/Yin_C_G0345_v334.md#cover) | Termination of the search and uniform positive constants from the finite cover. |
| [Finding](#finding) | [Interval application](../../claims/Yin_C_G0345_v334.md#application) | Endpoint representatives, disjoint occupied bands, Laurent gcd and bounded degrees. |
| [Finding](#finding) | [Interval limits](../../claims/Yin_C_G0345_v334.md#scope) | Fixed interval count and limitation on common content. |
| [Finding](#finding) | [Interval selection](../../claims/Yin_C_G0345_v334.md#decision-effective-interval-mahler-gap-reviewed) | Selected proof and evidence for the two-interval implication. |
| [Finding](#finding) | [R562 v334](Yin_R_G0562_v334.md#effective-interval-mahler-gap-review) | Independent proof coverage reused for the analytic constants, certificates, termination and gap. |
| [Finding](#finding) | [Frequency model](../../claims/Yin_C_G0345_v333.md#model) | Qualitative precursor and relative modulus in the interval argument. |
| [Finding](#finding) | [Qualitative comparison](../../claims/Yin_C_G0345_v333.md#statement) | Same fixed-count hypotheses, without using this comparison to compute constants. |
| [Finding](#finding) | [Model selection](../../claims/Yin_C_G0345_v333.md#decision-arbitrary-interval-mahler-gap-reviewed) | Scope of the qualitative model only. |
| [Finding](#finding) | [R562 v333](Yin_R_G0562_v333.md#arbitrary-interval-mahler-gap-review) | Independent coverage of the qualitative model for comparison. |
| [Finding](#finding) | [Primitive rows](../../claims/Yin_C_G0345_v332.md#statement) | Common content and separation assumptions behind the analytic estimates. |
| [Finding](#finding) | [Zero measure](../../claims/Yin_C_G0345_v332.md#curvature) | Real coordinates, integral cross-resultant and reflected moment bound. |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G0345_v332.md#packing) | Overfull radii, disjoint tents and disk mass used in the interval proof. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0345_v332.md#green) | Harmonic extension, real gauge and integrated kernel. |
| [Finding](#finding) | [Real charts](../../claims/Yin_C_G0345_v332.md#charts) | Common anchor, derivative thresholds and exceptional cells. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0345_v332.md#blocks) | Dyadic stopping, second normalization and logarithmic loss. |
| [Finding](#finding) | [Analytic selection](../../claims/Yin_C_G0345_v332.md#decision-primitive-relative-band-gap-reviewed) | Selected analytic constructions used by v334. |
| [Finding](#finding) | [R562 v332](Yin_R_G0562_v332.md#primitive-relative-band-gap-review) | Independent coverage reused for those constructions in the primitive setting. |
| [Finding](#finding) | [Slice energy](../../claims/Yin_C_G0345_v331.md#energy) | All cross pairs, leading coefficients and positive moment limit behind v332. |
| [Finding](#finding) | [Energy selection](../../claims/Yin_C_G0345_v331.md#decision-averaged-band-resultant-reviewed) | Selection of the independent-slice argument. |
| [Finding](#finding) | [R562 v331](Yin_R_G0562_v331.md#averaged-band-resultant-review) | Independent coverage of the reflected pair and averaged kernel estimates. |
| [Finding](#finding) | [Partial-degree theorem](../../claims/Yin_C_G0345_v156.md#statement) | The positive bound for a nontorsion horizontal component. |
| [Finding](#finding) | [Relative height](../../claims/Yin_C_G0345_v156.md#trace) | Dimension-one constant in (3) only. |
| [Finding](#finding) | [Fiber heights](../../claims/Yin_C_G0345_v156.md#grid) | Full relative orbit, finite weights and truncation in the partial-degree input. |
| [Finding](#finding) | [Horizontal factors](../../claims/Yin_C_G0345_v156.md#horizontal) | Projected exceptional sets, torsion characters and residual base content. |
| [Finding](#finding) | [Fiber selection](../../claims/Yin_C_G0345_v156.md#decision-monic-fiber-mahler-gap-reviewed) | Selected arithmetic alternatives and their source scope. |
| [Finding](#finding) | [R562 v156](Yin_R_G0562_v156.md#monic-fiber-mahler-gap) | Independent coverage reused for the fiber gap and character factorization. |
| [Finding](#finding) | [Del09](../literature/Del09/Yin_U001.md#del09-u001) | Theorem 1.6, printed p. 984, dimension one and the relative degree in C345 v156. |
| [Finding](#finding) | [Bil97 source record](../literature/Bil97/Yin_U001.md#bil97-u001) | Published edition and accepted theorem scopes for equidistribution and the indirect torsion input. |
| [Finding](#finding) | [Bil97 torsion sets](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | Theorem 5.1 for each fixed component in C345 v156 only. |
| [Finding](#finding) | [Bil97 orbit measures](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Strict sequences, absolute height, all embeddings and bounded continuous tests in dimension one. |
| [Finding](#finding) | [Bilu original](../../literature/pdf/Bil97--published.pdf#page=1) | Printed p. 465, (1), embedding measure and Theorem 1.1 at statement depth. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Jensen integral, integrable circle zeros, root product, multiplicativity, height and bounded-degree finiteness. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer prime ideal valuations and absolute residue norms only. |
| [Finding](#finding) | [Stacks Project](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for the separable degree sum at every prime. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | Lecture 6 and page convention. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Pages 4–5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for principal ideals, products, primes and extension. |
| [Finding](#finding) | [Height formulas](../../literature/pdf/PM26b.pdf#page=8) | Pages 8–9, Lemma 2.1 for conjugacy, inversion, products, powers and normalized valuations. |
| [Finding](#finding) | [Ked07 edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture and page mapping. |
| [Finding](#finding) | [Ked07 estimates](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Absolute errors for the prime count and prime-power sum at modulus one. |
| [Finding](#finding) | [Kedlaya original](../../literature/pdf/Ked07.pdf#page=3) | Page 3, definitions and Theorem 4 with fixed parameters at statement depth. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | [Printed pp. 255–256](https://math.okstate.edu/people/igor/multineq.pdf#page=1), complex polynomials, (1.1), Theorem 1.1 and (1.2). |
| [Finding](#finding) | [Composition source](../../ledger/Yin_L_G0461_v1.md) | Lines 14–21 of Sources and scope, edition and prior inspection of the complex inequality. |
| [Finding](#finding) | [Composition formula](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned coefficient multiplier with the binomial kernel. |
| [Finding](#finding) | [Boy81 edition](../literature/Boy81/readme.md) | Journal pagination and retained edition. |
| [Finding](#finding) | [Smyth evaluation](../../literature/pdf/Boy81--published.pdf#page=10) | Appendix 1, (8), pp. 462–463, maximum of two independent log chords and the series constant. |
| [Finding](#finding) | [Far09](../../literature/pdf/Far09--arxiv-v2.pdf#page=2) | Theorem 1, Kummer statement and exponent convention before Proposition 2, for comparison and attribution. |
| [Finding](#finding) | [Hub26](../../literature/references.bib) | [Version 2, p. 4](https://arxiv.org/pdf/2609.23024v2#page=4), (2.1)–(2.2), [pp. 8–9](https://arxiv.org/pdf/2609.23024v2#page=8), Lemma 5.2 and Corollary 5.3, and [pp. 11–12](https://arxiv.org/pdf/2609.23024v2#page=11), Lemma 5.4, for attribution and comparison only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Editions of BGH21, Bil97, Boy81, Del09, Far09, Hub26, Ked07, PM26b, Pri08, Smy08, Sut21c and The26b. |
