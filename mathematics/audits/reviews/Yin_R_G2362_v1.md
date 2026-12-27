---
author: Yin
---

# Independent review of sampling signed monomials with one law on the circle

## Finding

I found no mathematical gap in parts I–V of [C943 v3](../../claims/Yin_C_G0943_v3.md#statement), including the growing ranges, the auxiliary estimates and the conditional applications.
In particular, under the binomial minimum hypothesis, a bounded integral of the envelope forces the mean violation probability times $\log s$ to diverge uniformly.
The proposed upper construction from small positive measure remains open.
This finding covers the intermediate argument only and makes no Task decision.

I reviewed the entire working candidate for Sheng Yin (Yin) as a delegated Codex agent in a fresh isolated context at 2026-12-27T19:03 UTC.
The SHA-256 of the file was `2B5EA3439B01259F10F9F2559F72A0ABFB292495F9798E5EF480A65E7E2F9839`.
I had no role in proof development and received no development dialogue or author defense.
I formed my initial findings from the candidate and the relevant mathematical statements and arguments with assessment histories and selectors withheld.
I then checked the selected input decisions, the applicable earlier findings and the cited source inspection records.
The earlier coverage used for the constant-entry multiplier and sampling obstruction belongs to C943 v1.
The SHA-256 in R2351 matches the exact prefix of that file ending with the final sentence of its proof and one line feed.
I checked the interfaces of those results here and did not repeat the audits of all their antecedents.

### Laws, duality and quantifiers

Summing the coefficient triangle inequalities uses nonnegative terms even for a law initially allowed to range over all integer exponents.
The lower and upper length bounds both equal $s$, so the length is $s$ almost surely and every individual triangle inequality is an equality.
This forces the prescribed signs and removes off-support terms simultaneously by countability.
The mean then fixes the expected counts without bounding individual counts by the original multiplicities.
Independent labels give feasibility, and all attainable sample heights lie in a common finite set for fixed $F,s,r$.
The least successful threshold therefore has a witnessing law even with the strict probability cutoff.
For $s=1$ the circle scores and all three minima vanish.

In (1) the sum of the mean constraints forces total mass one.
Bounded coordinates of a converging sequence in the cone bound the nonnegative generator weights, using $s>0$ and $c_u\ge0$.
Projection of $(sp,y)$ for $y<d_s$ gives a separating normal that vanishes on the projection by scaling along its ray.
The coefficient of the last coordinate is positive by comparison with $(sp,d_s)$.
Normalization gives the stated dual direction, and averaging any feasible inequality gives the reverse bound.
Pure rows bound every coordinate above by $1/s$.
After the simultaneous lower truncation each affected row has at least one unit at $-(s-1)/s$, hence scalar product at most zero.
Compactness gives a maximizing weight and the asserted strict violation test with $u$ fixed first.

For each law the strict upper tail makes zero and the actual scores sufficient threshold choices, including ties.
A measurable first minimizer gives (13), and the change of its value is bounded by $\lambda$ times the sum of the absolute changes in row probabilities.
This proves attainment on the compact feasible set and applies also when root scores exceed $\log s$.
For (14) the expected positive excess is at most $r\log s$ times the mean violation.
The strict inequality on $\lambda$ gives success strictly above one half by Markov's inequality, with zero excess handled directly.
For (15) the least quantile has probability at most $\delta$ above it and at most $1-\delta$ strictly below it, including the case of a zero quantile.
Conditioning on success costs at most a factor two in the probability of missing it with all $r$ draws.
Integrating the conditional maximum proves (15), and $V\le e^{2u}(1+\delta s^2)$ proves (7) for that same law.

The estimates hold for each $F$ with common constants, so infima over available choices may be taken on both sides before the limit superior.
For fixed $s,\lambda,\delta$ the limit superior precedes increasing $r$, and only then may $\delta$ decrease to zero.
Success on a further subsequence of every subsequence gives the upper limit bound, and a strictly larger threshold gives eventual success even for an infimum over choices.
For a fixed sequence, success implies single-row probability greater than $2^{-1/r}$ of individual height at most $H$.
Fourier extraction and the chord of the exponential bound each such count by $1+(s-1)H/\log s$ for $s>1$.
Using $s$ elsewhere gives (12), which forces diffuse mass by choosing large fixed $s,r$ after the limit superior.
This argument gives no uniform diffuseness across parameter-dependent choices.

### Angular information and the two mean corrections

Grouping finite relative entropies gives the mixture bound and cancellation of the common conditional ordering law.
Expansion against a common reference gives (16), with marginal null coordinates absent almost everywhere.
Conditioning the reference on the permitted rows and applying convexity of $-\log$ gives (17), hence $K\le A$.
For attainment of $A$ the reference may vary over the compact admissible set since the marginal itself gives equality in the reference minimization.
For a fixed feasible support set the constrained entropy minimum is lower semicontinuous in the reference by compactness, including zero coordinates by the stated scalar bound.
There are finitely many sets and the full set gives a finite choice.
Choosing a minimizing set measurably and using Fatou's inequality gives the claimed minimum.

For every fixed nonzero harmonic the signed phase average has squared integral $\sum p_i^2\le\rho$ by distinctness of the exponents.
Product kernel approximation, continuous bounds on initial arcs and a finite grid give discrepancy tending to zero in probability, including the cut at zero.
Both one-sided distribution values at a jump bound the sorted label displacement, even at tied phases.
This gives both bounds in (18).

For finite common height $H_*$, choose the large fixed sample size in (15) before taking the sequence tail.
The good conditional mean $p_t^g$ satisfies $p\ge(1-\delta)p_t^g$ and is within $\delta$ of $p$ in total variation.
Thus the correction $v_t$ is a probability dominated by $p/\beta$, and its distance from $p_t^g$ is at most $\delta/\beta$.
For $\beta=\sqrt\delta$ the mixture has mean exactly $sp$.
On the small-discrepancy set each randomly shifted slot coordinate is uniform after averaging the shift.
For $s\ge2$ the left endpoints form a rotated regular polygon with zero sum.
The total displacement costs at most $6\pi/32<1$, and conditioning on the slot bounds the ordered density by $(32s/\beta)^s$.
The original law on the exceptional angles adds vanishing height for fixed $s$.
The common mixture reference in the proof bounds information by a quantity tending to zero as $\delta$ decreases after the sequence limit.
This proves (2), including the infinite case by $K\le A$.

For the interval construction the real constraint rank is at most three.
Each endpoint step preserves the current vector in expectation and fixes a further coordinate within its original integer bounds.
Among at most three fractional coordinates the remaining integer sum of fractions is zero, one or two.
The last rounding has absolute change at most two by comparison of probability vectors or their complements.
Replacing phases by centers costs at most $\pi s/m$ in each of the mean and the output.
Conditional on the ordered interval word the within-interval label law agrees with the product reference, and empty intervals never occur.
The entropy cost is at most $s\log m$ even with arbitrarily small positive label probabilities.
The finite choices of directions and the measurable quantile intervals permit measurable laws.

For varying completions this construction with $v_t$ costs at most $s\log(m/\beta)$ against the original product law by the marginal change of reference.
The good mean has modulus at most $e^u$, and changing to $v_t$ adds at most $2s\delta/\beta$.
The resulting extra logarithmic cost is at most $\log(3+2s\delta/\beta+2\pi s/m)$ since $u\ge0$.
Taking the sequence limit first, then shrinking the slack and $\delta$ at fixed $m$, then increasing $m$, proves (2a).

### Exceptional angles and the sharp fixed-size limit

The kernel in (19) has Poisson real part and the even real envelope gives real Taylor coefficients.
Uniform convergence of the boundary moduli and Parseval on smaller circles give (19) by increasing the radius in the squared coefficient sum.
A monomial shift preserves this calculation.
If (20) fails, the nonconstant coefficient norm of $G$ is at most $1/(\sqrt{32}K)$.
Through the first crossing of $4K^2$ the earlier coefficient norm of the row is at most $2K$.
Thus each occupied coefficient retains more than half its modulus since $1-1/64-2/\sqrt{32}>1/2$ and the original modulus is at least one.
The crossing exists by integrality and gives squared output norm greater than $K^2$, contradicting (19).
At $K=4$ the exceptional probability for an independent angle and row is at least $1/(1024\log(s/4))-s^2\rho$ for the weaker test.
Equation (17) gives (5) without any assumption on label dependence.

Under the independent reference, fixing all labels but one with nonzero character coefficient leaves at most one possible exponent for the relation.
The binary entropy bound gives (21) with cost $rC(q)+\log 2$.
For fixed $s,r$ a finite Fourier approximation therefore loses a set of words of probability tending to zero.
Signs supply constant factors, and all remaining nonconstant characters integrate to zero.
The anchored maximum is continuous and bounded, so (3) follows in probability and in mean.
The limit as $r$ increases follows from positive probability of near alignment.
For $s\ge4$ conditioning on the last circle point gives no atom at radius three, and neighborhoods of regular and aligned configurations give $0<a_s<1$.
The vanishing second moment of $sf$ for fixed $s$ allows squeezing the product-law event between nearby radius tests.
This proves (6) by (17).

In the attaining family the conditioning event is invariant under simultaneous rotation and permutations, so each coordinate stays uniform and ordering given the counts is uniform.
The two errors in (18) together consume at most $4\pi sD_t(p)$, exactly the reserved margin.
The density bound costs at most $-\log a_s(t)$, bounded on this set by the radius-two test.
The exceptional angles have vanishing measure and the interval construction there costs at most $s\log m$ for fixed $m>2\pi s$.
Consequently (16) gives $I+C(\bar q)\le-\log a_s+o(1)$.
Boundedness of the correlation already implies the hypothesis of (6), so the lower bound forces equality in the limit and $C(\bar q)\to0$.
This uses the full count model.

### Prediction, coding and preliminary independence

With $u=\tfrac12\log\max(1,V)$ the multiplier is common to the law and $g_0=e^{-L}$.
Averaging (19) gives (22) since $V/\max(1,V)\le1$.
The squared coefficient bound gives $|\Delta|\le s^2e^{2L}/\epsilon^2$.
At a free exponent earlier terms contribute at most $\epsilon g_0$, so its product coefficient costs at least $(1-\epsilon)^2g_0^2$ in squared norm.
This gives the asserted expected count.
Duplicate occurrences point to their first representative, and all subsequent edges decrease the exponent.
The description therefore recovers every label from the root labels by distinctness of the exponents.
Given the description, using independent reference weights $p$ on the roots bounds their conditional entropy by their expected information cost.
Subtracting this from the full marginal cost leaves at least $\log(1/\rho)$ per nonroot occurrence before the description cost.
This gives (8) with its stated constant, and (7) permits the free-count bound $e^{2H}+\eta$ by taking $\epsilon,\delta$ small and then $r$ large.

For corrections the predictor is known from earlier coefficients before rounding at the current position.
A nonzero integer error satisfies $|e_k|\le4|d_k-y_k|^2$ even at ties, giving (23) by (22).
When $|y_k|<\epsilon<1/2$ a correction requires occupancy and costs at least $(1-\epsilon)^2$ in squared prediction error.
This gives both bounds on the probabilities $a_i'$.
The entire predictor sequence has Euclidean norm at most $se^L$ by summing translates of the nonconstant multiplier coefficients.
Thus its large positions, including unoccupied ones, number at most $R$ in (24).
The stop bit and the unary magnitudes make the initial list prefix-free with length at most $1+4\sum|e_k|$.
The decoder can count all large predictions in order before applying each correction, so the ordinal or the actual exponent label suffices.
Using conditional reference costs $\log R$ and $\log(1/p_i)$ gives (24), with expected list cost at most $(1+16e^{2L})\log 2$.

In (25) each nonempty group has mass at most one, so a vertex has at most three occupied terms, including the case of one integral unit.
Equal exponents carry equal signs.
After shifting, Jensen's formula on the polynomial and its reversal bounds the endpoints by $e^{m(X_j)}$.
The three-term height bound controls the middle coefficient by twice this quantity, and the monomial case is exact.
It follows that $e^{m(X_j)}\ge u_j/4$.
The normalized squared values are at most one and their negative logarithms have integrals at most $2\log4$, justifying averaging even for continuously varying vertices.
The weights $u_j^2/U_2$ then give $\int\log A\ge\log(U_2/16)$.

Conditional expectation of the final row gives the vertex sum at a fresh evaluation point.
Conditional independence replaces each cross product by the product of the initial group means.
Averaging two distinct permutation positions subtracts exactly the $\Lambda$ diagonal terms from $|F|^2$, even with repeated exponents.
The total cross weight is $s^2-U_2$, hence $A\le V+s^2/(\Lambda-1)$.
There are at most $s+1$ groups, giving $U_2\ge s^2/(s+1)$ and (25).
For a proposed common height bound one can fix $s$ large, then choose $\delta,r$ in (7) before taking $\Lambda$ large.
The exclusion concerns the stated preliminary independence and conditional means.

### Moment and tail estimates

For (9) the ordered inequality applies to the distinct collected integer frequencies of $D_0B_b$.
Splitting a coefficient into unit contributions only in the numerical sum increases the successive denominators, giving the lower bound $J_{\ell(D_0B_b)}/26$.
The ratio $J_k/k$ decreases, and the squared integral bounds coefficient length by integrality.
The respective exceptional costs are $as$ and $a^2s^2$ times the violation probability.
Convexity and the prescribed mean give expected length at least $s\ell(D_0F)/\Lambda\ge s$.
These facts give both constants in (9).
The sign functional has value $\ell(D_0F)/\Lambda$ on $p$ and is bounded above by the row product length on $b$.
Subtracting $Z/s$ in every coordinate subtracts exactly $Z$ on a row, proving dual feasibility.
For bounded $a$ the first lower bound diverges as $s$ increases, so a uniformly bounded first moment cannot coexist with arbitrarily small violation at each fixed size.

For (29) the pair $1,B_b$ has joint height $h_b$ and gcd one.
C943 v1 supplies a bound depending only on $K$ for both the number of binomials and the multiplied length when $h_b\le K$.
Each logarithmic reciprocal factor has tail at most $e^{-y}$ by uniformity of the integer multiple of the angle.
Integrating $\min(\delta,e^{-y})$ gives $\delta(1+\log(1/\delta))$, uniformly in the frequency and with repeated factors counted.
First fix $r=r(H+1)$ and then choose $\delta(H,K)$ so that $r\omega_K(\delta)\le1$.
If every row passes both tests, summing its score on its own exceptional set over the sample gives $Y_r\le H+1$.
The finite law has precisely the length and mean in C943 v1, and the assumed binomial minimum gives its hypothesis (4).
Its sampling bound and independence give single-row failure probability at least $\gamma=1-2^{-1/r}$.
Markov's inequality gives (29).

Writing $e=\mathbb E_q c_u$, the estimate $Kq(h_b>K)\le H+e\log s$ gives (30).
At fixed $K$ the uniform lower limit of $e\log s$ is at least $K\gamma-H$.
Only now is $K$ increased, with $\gamma$ independent of $K$.
This proves (9a) even if $\delta(H,K)$ decreases very rapidly.
Taking $u=U$ and $q=\bar q$ gives $e\le I$ by (17), so both the divergence of $I\log s$ and the lower bound $\gamma$ on the limit inferior of the fraction above each fixed height cutoff when $I\to0$ follow.

### Strict records and transfer to the roots

At bounded degree the coefficient bounds at multiplicative measure at most two give attainment, so failure of the unrestricted gap would supply strict decreases tending to zero.
Below $\log 2$ a strict record is a monic unit polynomial after sign normalization, since a zero root is removable and the endpoint moduli are at most $e^\mu$.
A proper factorization would give a lower-degree positive competitor by additivity.
If a power lowered the degree, the extensions of each embedding of the power field would give equal moduli for the original root.
The positive parts of the logarithms over each fiber therefore sum to the positive part of the log modulus of the image of the relative norm.
Counting repetitions gives its positive total measure as $\mu$ divided by the index of the norm field in the power field.
This contradicts strict decrease even at equality.
All positive powers consequently have $d$ distinct conjugates.

For (26) the ordered product of unequal distances is the absolute nonzero integer discriminant of the powered polynomial.
Reflection is exact for mixed pairs and uses the closed disk inequality for pairs on the same side.
With $a=e^{-1/d}$ the off-diagonal smoothing costs $d-1$, radial terms cost $2(d-1)n\mu$ for $n>0$, and the diagonal costs at most $d\log(d+1)$.
The absolutely convergent series has nonnegative squared sums after summing over pairs.
Keeping the first and replacing the reflected points costs at most $2n\mu/d$ in the normalized mean.
This gives (26), also for negative frequencies by conjugation.
In (27) the interior and exterior radial losses for exponent $k_i$ sum to at most $k_i\mu+(T-k_i)\mu=T\mu$ over all roots.
Testing the normalized vanishing relation against one phase leaves its signed mass on the diagonal and at most $E_d(T\mu/d)$ off it.
The earlier effective-support estimate is a comparison only.

For fixed tuples the trigonometric approximation is chosen on the torus of individual summands before the exponents vary.
Every exact frequency relation contributes equally to both averages, and (26) handles all remaining characters uniformly.
With $y=W|t_j|$ the score change is at most $2sy$ by the Lipschitz bound for $y\le1$ and the global bound $\log s+y$ otherwise.
This gives simultaneous mean error at most $4sW\mu/d$ for the radial step.
The maximum requires approximation only on the compact phase torus, so the full span condition also transfers untruncated heights and the successful thresholds in both directions.

The empirical cost $\Phi_R$ is bounded by $\lambda$ and is 1-Lipschitz by shifting the threshold in both comparisons.
Pulling sublevel events back to uniform initial intervals handles atoms.
The maximum grid error in expectation is at most the square root of the sum of the $m+1$ variances, each at most $1/(4R)$.
Monotonicity adds $1/m$, proving (28) uniformly in the score law.
The truncated distance condition bounds the distant label mass by $\sqrt\kappa$ at the chosen width, with no distant mass if $\kappa=0$.
Expected counts give exceptional tuple probability at most $Rs\sqrt\kappa$ without independence inside a row.
The bounded cost controls these tuples regardless of their actual root values.
Taking the record limit before increasing $R$ proves (11) uniformly for each law after optimizing its envelope.
The finite lists of thresholds leave precisely the linear programs in (1), and the shifted mean vanishes at every root by divisibility.

For (28a) the kernel first absolute moment is at most $(1+\log M)/M$ by splitting at $1/M$.
The coordinate cost $2\pi$ over $J=Rs$ coordinates and two averages gives the factor $4\pi J$.
There are fewer than $(2M)^J$ characters of coefficient modulus at most $\lambda$, and their substituted frequencies have modulus at most $WJM$.
This yields the final term of (28a).
With the displayed choices in (11a) the empirical error is $O((\log s)^{-1/3})$ and the kernel error is $O(\log J/J)$.
Since $J\log(2M)=o(\log(1/\eta_d))$, the character count with its factor $\lambda$ is $\eta_d^{-o(1)}$ and (26) gives $E_d(\sqrt\kappa JM)\le\eta_d^{1/2-o(1)}$.
The remaining radial and exceptional costs vanish as well.

### Source scope and the outstanding implication

I checked the cited local source evidence at statement and applicability depth.
Den09 v1, Section 1, and Hay59, Part I, Section 1.2, centered formula (1.2), support total natural logarithms and integrable boundary zeros after monomial normalization.
The endpoint argument uses the centered formula with the real log modulus.
DS17 v2, Theorem 1 on page 1, permits complex coefficients in the group estimate.
Its Theorem 2 on page 2 applies to the entire nonzero integer completion of bounded support.
JKS24 v2, Theorem 1.1(i) on page 3 and the period observation on page 4, supply the ordered weights and constant in (9).
I found no unresolved source issue for these uses.
I did not independently re-audit the original source proofs.

Cyclotomic multiplication preserves the positive total measure.
The fixed-support gap thus forces the support and length of every completion to diverge along shrinking records.
Length minimizers exist by integrality and satisfy the binomial minimum up to sign.
The lower bound from C943 v1 transfers through (14) at fixed parameters and through (11) under (10).
Uniform divergence in (9a) gives the iterated limit with fixed $s$ in the inner limit, and (28a) gives the joint limit under (11a).
For $F=P$ the span is $d$ and $\kappa\le\mu$ at shift zero.
The argument supplies neither length minimality for this choice nor (10) for arbitrary minimizing completions.
A bounded envelope integral with violation $O(1/\log s)$ at growing sizes on minimizing completions would contradict (9a).
The corresponding finite test also needs the stated distance and growth bounds.
Zero means at the roots and pointwise sampling leave these upper estimates unproved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0943_v3.md#origin) | I distinguished the two kinds of dependence and the earlier v1 evidence. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0943_v3.md#statement) | I checked all hypotheses, quantifiers and conclusions of I–V. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0943_v3.md#means) | I checked the exact law class, attainment and (12). |
| [Finding](#finding) | [Duality](../../claims/Yin_C_G0943_v3.md#duality) | I checked separation, truncation and the measurable minimum in (1) and (13). |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_G0943_v3.md#orders) | I checked (7), (14), (15), strict success and subsequence order. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0943_v3.md#entropy) | I checked (16), (17), support costs and attainment of the angular minimum. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G0943_v3.md#phases) | I checked (18), tied labels and convergence in probability. |
| [Finding](#finding) | [Mean correction](../../claims/Yin_C_G0943_v3.md#repair) | I checked the slot law, exceptional set and information bounds in (2). |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G0943_v3.md#multiplier) | I checked the real coefficients and limiting norm identity (19). |
| [Finding](#finding) | [Exceptions](../../claims/Yin_C_G0943_v3.md#exceptions) | I checked the crossing argument in (20) and the uniform lower bound (5). |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0943_v3.md#relations) | I checked (21), the random walk limit (3) and the radius test for (6). |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0943_v3.md#attainment) | I checked conditioning, measurable rounding and equality in the limit in (6). |
| [Finding](#finding) | [Varying choices](../../claims/Yin_C_G0943_v3.md#choices) | I checked (2a) with the indicated order of infima and limits. |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_G0943_v3.md#prediction) | I checked (22), the common difference set and the entropy cost in (8). |
| [Finding](#finding) | [Corrections](../../claims/Yin_C_G0943_v3.md#corrections) | I checked (23) and (24), including decoding at empty positions. |
| [Finding](#finding) | [Groups](../../claims/Yin_C_G0943_v3.md#groups) | I checked the vertex masses, cross terms and exclusion in (25). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0943_v3.md#moments) | I checked both inequalities and both dual tests in (9). |
| [Finding](#finding) | [Record phases](../../claims/Yin_C_G0943_v3.md#records) | I checked degree preservation, discriminants and the losses in (26) and (27). |
| [Finding](#finding) | [Tuples](../../claims/Yin_C_G0943_v3.md#transfer) | I checked exact frequency relations and the untruncated radial error. |
| [Finding](#finding) | [Finite costs](../../claims/Yin_C_G0943_v3.md#finite) | I checked (28), the uniform law comparison (11) and the finite programs. |
| [Finding](#finding) | [Growing sizes](../../claims/Yin_C_G0943_v3.md#rate) | I checked every term of (28a) in the range (11a). |
| [Finding](#finding) | [Tails](../../claims/Yin_C_G0943_v3.md#tails) | I checked (29), (30), uniform divergence in (9a) and the marginal consequences. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0943_v3.md#limits) | I checked both limit orders and the missing sufficient upper estimate. |
| [Finding](#finding) | [C943 v1](../../claims/Yin_C_G0943_v1.md#statement) | I checked the constant-entry case of (1)–(2) and the precise sampling assumptions (4)–(6). |
| [Finding](#finding) | [Short fractions](../../claims/Yin_C_G0943_v1.md#fractions) | I traced the bounded numerator and binomial denominator used for integral rows. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0943_v1.md#division) | I checked the strict residue test used to delete a factor. |
| [Finding](#finding) | [Frequencies](../../claims/Yin_C_G0943_v1.md#frequencies) | I checked the uniform bound on the recorded frequencies per position. |
| [Finding](#finding) | [Common product](../../claims/Yin_C_G0943_v1.md#product) | I checked the length and factor count for the pair with entry one. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_G0943_v1.md#sampling) | I checked the fixed covering sets, expectation and probability cutoff at height $H+1$. |
| [Finding](#finding) | [One angle](../../claims/Yin_C_G0943_v1.md#pointwise) | I checked the rank and conditional means used in the group comparison. |
| [Finding](#finding) | [Subsequences](../../claims/Yin_C_G0943_v1.md#limits) | I checked the single-law requirement for each fixed sample size and repetition count. |
| [Finding](#finding) | [C943 v1 decision](../../claims/Yin_C_G0943_v1.md#decision-lists-and-independent-samples) | I checked the selected support for the multiplier and sampling input. |
| [Finding](#finding) | [R2351](Yin_R_G2351_v1.md#finding) | I verified the matching v1 proof prefix and the scope of its independent coverage. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, the unit property and relative norm descent. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the strict-record argument. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of degree preservation for every power. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | I checked the reflected discriminant calculation (3) specialized to the powered list. |
| [Finding](#finding) | [C345 v108 decision](../../claims/Yin_C_G0345_v108.md#decision-cyclotomic-parent-exclusion-reviewed) | I checked the selected support for the phase estimate. |
| [Finding](#finding) | [R562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) | I checked the earlier coverage of smoothing and diagonal costs. |
| [Finding](#finding) | [C92 v1](../../claims/Yin_C_G0092_v1.md#angular-short-annihilator-effective-support) | I checked the comparison with the earlier effective-support bound for short annihilators. |
| [Finding](#finding) | [C92 v1 decision](../../claims/Yin_C_G0092_v1.md#decision-current-isolated-whole-review-20261022-m04) | I checked the selection for the comparison only. |
| [Finding](#finding) | [R796](Yin_R_G0796_v1.md#fresh-c0092-whole-finding) | I checked the scope of the earlier phase energy comparison. |
| [Finding](#finding) | [L19 estimate](../../ledger/Yin_L_G0019_v1.md#controlled-entropy-completion) | I checked the specialization of (1) to a cyclotomic factor. |
| [Finding](#finding) | [L19 support](../../ledger/Yin_L_G0019_v1.md#cyclotomic-support-escape) | I checked the support consequence for the entire completion. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, total logarithms and the one-variable root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula for shifted and reversed polynomials. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | I checked Theorem 2 for integer completions of bounded support. |
| [Finding](#finding) | [DS17 U002](../literature/DS17/Yin_U002.md#sparse-height-bound) | I checked Theorem 1 for the complex three-term case and the monomial boundary. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | I checked Theorem 1.1(i), the ordered weights and conversion to one period. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the unrestricted positive-gap question as context only. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and full polynomial class as context only. |
