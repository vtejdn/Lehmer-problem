---
author: Yin
---

# Independent review of the interval gap for integral normalized derivatives

## Finding

At 2026-12-31T06:25 UTC I found no mathematical gap in the full [C1011 v8 statement](../../claims/Yin_C_G1011_v8.md#statement) or its argument through the scaled multiplicative example.
This finding covers the working file with whole-file SHA-256 `D20C6E8C50C8244F0645818A72BBBE2476CCEEC6BE879631E18FB7646D8C8939`.
The bounds are uniform for each fixed $C$ and apply to the entire integral normalized derivative.
The conclusion leaves open the simultaneous failure of all three size conditions and gives no verdict on the unrestricted Lehmer problem.

I reviewed this for Sheng Yin in a fresh isolated agent context with no role in developing the proof.
The assignment supplied the fixed candidate, review questions, project context and administrative identifiers of earlier adoptions.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories and selectors withheld.
I then checked the applicable input decisions, prior findings, source records and the scope of the opening references.
I used no development discussion, author defense or prior assessment of v8.

### Normalization and the two large output regimes

At each differentiation the inherited multiplicities and one root in each open gap account for the entire derivative degree by Rolle’s theorem, keeping all roots real and nonnegative.
In particular a multiple derivative root has multiplicity exactly one higher in the preceding polynomial.
Translation by any integer commutes with the normalized derivative, whose leading coefficient is one.
Differentiating $X^{n-j}$ gives the multiplier $(s)_j/(n)_j$ after normalization.
Cancelling its gcd leaves coprime numerator and denominator, so the latter divides $b_j$ and the former divides $c_j$ even when both coefficients vanish.

The full product with the zero and one list is $X^{n-s}F$ by the signed coefficient formula.
The one-coordinate comparison needs only the positive mean $s/n$ of that list.
With all other input roots lowered to zero the largest output root is $sM(Q)/n$, proving (4) also when the first list has low rank.
The all-zero input gives equality.
When $s/n\to1$, (4) recovers the input bound $4+o(1)$ needed at order one in v5.
On the remaining subsequence $2\le k=o(n)$ the bounded interval hypothesis of v6 holds, including bounded orders, and the resulting scalar root is integral and eventually at most four.

For an interior limit, pass along any putative failures and take a limit of the positive rank fraction of $Q$.
A zero limit gives the center zero directly.
For a positive limit both ranks admit a common fixed positive lower fraction after ordering the lists.
Removing all zero roots from the product preserves integrality and its positive maximum, so v4 applies even if $F(0)=0$.
The list of zeros and ones has largest positive multiplicity $s$, excluding it as the concentrating input.
Thus $m=o(n)$ about some integer $a\ge0$, with a uniform bound $C_0\ge1$ on the centered roots by (4).

### Testing the exceptional roots in (2)

If $m$ is unbounded, take a subsequence with $m\to\infty$.
Two consecutive zeros $b_i=b_{i+1}=0$ for $i<m$ would force at least $n-i+1$ copies of zero after translation, exceeding $n-m$.
This supplies nonzero indices $i\in\{1,2\}$ and $j\in\{3,4\}$ once $m,s\ge4$.
Strict decrease of the positive factors $(s-t)/(n-t)$ gives $R_i^j>R_j^i$ by comparing their geometric means.
Each factor differs from $s/n$ by $kt/(n(n-t))=O(1/n)$ at these indices even for linear $k$.
The powered rational numbers have denominators at most $(C_0m)^{ij}$ each, so their difference is at least $(C_0m)^{-2ij}$.
This proves $n=O(m^{16})$ without importing the sublinear order hypothesis.

For $p>2m$, the conditions in (6) put a multiple of $p$ in $(n-m,n]$ and none in $(s-m,s]$.
Since $p>m$, each such prime contributes at least $\log p$ to the log quotient in (5).
The higher power deletion is harmless and redundant on this event.
After diagonal extraction, every relation with finite scaled limit must be proportional to $Bs-An$ with $\gamma=A/B$ in lowest terms.
If no such relation exists, the two-phase limit applies at scale $m$ even for a rational limiting ratio.
Its allowed area at $x=p/m$ is $x^{-1}(1-x^{-1})$.

For a finite scaled relation, the single real parameter $n/B$ has polynomial size and $(n/B)/m\to\infty$.
The phase shift $(Bs-An)/(Bp)$ tends uniformly to $c/(Bx)$ on each fixed prime interval.
At fixed $u=\{Bt\}<1/x$ each branch of $t$ contributes $du/B$ and the $B$ second phases are equally spaced modulo one.
For $x>B$ at most one lies in the forbidden arc, for every shift including zero.
The lower bound $(1-1/B)/x$ therefore survives exact resonance.
The boundary curves in the proof describe individual phase tests in two variables.
In the joint independent test their extensions are surfaces of zero three-dimensional volume, which suffices for product length.
Fixed neighborhoods of the cuts also handle the moving thresholds.
In both cases the lower integral diverges as $T$ increases after the subsequence limit, with no uniform estimate in $T$ required.
Since $m\le s$ eventually, (3) and $0<|b_m|\le C_0^m$ contradict (5).

For bounded $m$, any two nonzero coefficients with distinct positive indices give the same strict difference with a fixed positive lower bound and upper bound $O(1/n)$.
For $m\ge3$ one of $b_1,b_2$ must accompany $b_m$.
For $m=2$ only $b_2$ can survive, so the two centered exceptional roots sum to zero.
The scalar and single-exception cases satisfy (2) directly.
The surviving central multiplicity is at least $s-m$, hence $d(F)\le3$ eventually.
This argument excludes every subsequence of failures and allows the center to vary.

### Small outputs and multiplicities

For bounded $d(F)$ every irreducible monic factor over the rationals is integral by primitivity and has degree at most $d(F)$ by separability.
The elementary symmetric bounds on $[0,5]$ give a finite set of such factors, independent of their repetitions.
Thus bounded distinct count already excludes positive excess tending to zero.

With $s=o(n)$ and $d(F)\to\infty$, a repeated output root of multiplicity $v$ gives exactly $n-s+v>n/2$ input copies.
Conjugacy forces this unique repeated root to be rational and monicity makes it integral.
Its eventual range is $\{0,1,2,3,4\}$.
Removing all its copies gives $m=d(F)-1$, while a squarefree output gives $m=d(F)=s$.
In the integral list argument of v4 every fixed degree cutoff now accounts for vanishing mass by finiteness and squarefreeness.
The excess function there tends uniformly to zero on the root sets, so the remaining mass tends to the full arcsine law.
Bounded support gives convergence of moments, with mean two and variance two by the cosine parametrization.

For a list of length $l\ge2$ with mean $\mu$ and variance $V$, the average product over distinct indices is $\mu^2-V/(l-1)$ by expanding the squared sum.
Preserving both symmetric means in (3) thus gives $V_F=(s-1)V_Q/(n-1)$ once $s\ge2$.
Under (b), the contribution of the simple roots alone is at least $(m/s)V_U$, forcing $m=o(s)$.
The repeated root then accounts for exactly $n-m$ input copies.
At that center $0<|c_m|\le((C+4)s/n)^m<1$ eventually, contradicting integrality.

### Polynomial growth in the distinct output count

Under (c), $d(F)\to\infty$ and $n\le C(m+1)^C$.
These bounds control both scales $m$ and $s$ without an upper bound on the input roots.
For $m/s\to0$, a fixed combination with a nonzero coefficient of $n$ is dominated by that term, and every remaining nontrivial combination has size comparable to $s$.
Both sizes divided by $m$ diverge.
The reversed prime test therefore forces $\log(\binom{s}{m}/G_m)/m\to\infty$, impossible since the nonzero integer $c_m=U(a)$ has modulus at most $5^m$.

For $m/s\to\eta\in(0,1)$ the repeated root again exists and can be fixed on a subsequence.
The truncated logarithms are continuous majorants decreasing to the logarithm and bounded above by $\log 5$.
Subtracting them from this constant justifies monotone convergence after the weak limit.
The circle polynomial $z^2+(2-a)z+1$ has constant term one and only boundary zeros, including a double zero at $a=0$ or $4$.
Its mean log modulus is zero, giving a nonpositive upper limit for $\log|U(a)|/m$, while the nonzero integer $U(a)$ gives a nonnegative lower limit.
Taking $\epsilon=\min(\eta,1-\eta)/4$ ensures $p>\max(m,s-m)$ and $p\le s<2p$ throughout the prime interval eventually.
The valuation in $\binom{s}{m}$ is then one.
At scale $s$, the phase $n/p$ has the required distribution since $n/s\to\infty$ with polynomial growth.
The integral of $1-\eta/x$ over $(1-\epsilon,1]$ is positive, giving log weight of order $s$ with zero valuation in $\binom{n}{m}$.
This contradicts (8) via (3).

When $m/s\to1$ the omitted mass is negligible, so centering at two gives $\sum x_i=o(s)$ and $|x_i|\le3$.
For $h=\lfloor\epsilon s\rfloor$, vanishing of both tested coefficients would require at least $s-h+1$ copies of two, against the bound $s-m+1=o(s)$.
For either index $j=h,h+1$, primes up to $j$ cost at most $\vartheta(j)+O(\sqrt{s}\log^2 s)=j+o(s)$ by the factorial levels.
For $j<p\le s$ the valuation in $\binom{s}{j}$ is at most one since $p^2>s$ eventually.
The two residue tests thus suffice even if a factor in $(n)_j$ contains $p^2$.
The stated higher power exclusions also follow from v6 with $N=s$ or $n$ at scale $m$ in the separated cases and $N=n$ at scale $s$ here and in the preceding case.

With fixed $\epsilon$, replacing $j/s$ by $\epsilon$ moves the cuts by $o(1)$ away from finitely many endpoints.
On each branch $q=\lfloor1/x\rfloor$ the first residue condition restricts $x$ to $((1-\epsilon)/q,1/q]$.
Integrating $\epsilon/x$ there and summing over at most $1/\epsilon$ branches costs at most $-\log(1-\epsilon)\le2\epsilon$.
Thus $\log G_j\le3j+o(j)$, since $j/s\to\epsilon>0$.
On the prescribed circle of radius $r=\sqrt\epsilon/6$, the logarithmic tail is at most $18sr^2=s\epsilon/2$ and the linear term is $o(s)$.
Extracting the coefficient costs $r^{-j}$.
Since $\binom{s}{j}\ge(s/j)^j$ by comparing the individual factors, (3) gives $\log|c_j|/j\ge\log(s/j)-\log G_j/j$.
At the fixed choice $\epsilon=e^{-16}$ the circle estimate gives an upper limit for $\log|c_j|/j$ of at most $8+\log 6+1/2<13$, while (3) and (9) give a lower limit of at least $13$.
This excludes the last subsequential limit of $m/s$ and proves the full impossibility in (c) for $s=o(n)$.

### Uniformity and the lift

For fixed $C$, a sequence with positive excess tending to zero must have unbounded input degree because bounded degrees and roots give only finitely many monic integral outputs.
Taking $n\to\infty$ and a convergent retained fraction on that subsequence exhausts the cases, including fraction one.
Failure of any of the three necessary limits supplies a subsequence satisfying (a), (b) or (c) for some fixed enlarged $C$.
The monic lift has leading coefficient one and each root $x$ supplies $z^2+(2-x)z+1$ with its multiplicity.
The roots at $x=0,4$ give double circle zeros, and each $x>4$ contributes exactly $\operatorname{arcosh}((x-2)/2)$.
A positive lower bound $\Delta$ on the excess therefore gives the positive total log measure bound $\operatorname{arcosh}(1+\Delta/2)$.

With $1\le s<n$ copies of $b>0$ the second list contributes $\binom{s}{j}b^j$ at index $j$.
The product including its zeros is $X^{n-s}$ times the normalized derivative of $b^nQ(X/b)$, a monic integral input for integral $b$.
Condition (b) concerns the scaled maximum $bM(Q)$, and (c) counts distinct roots of the derivative including a possible zero.
The divisibilities require integrality of the whole derivative even when a particular factor is integral.

### Source evidence and review limits

I found the cited evidence sufficient for these uses.
I checked the fixed selections and relevant findings listed below at their stated interfaces, including the clarifications in R3054 and R3055.
The earlier coverage concerns the inputs only.
I accepted the external statements at the recorded editions and applicability depth without a new inspection of their original proofs.

JY22, arXiv v2, Theorem 1.1 (1.3) bounds the prime power sum, and removing exponents at least two costs $O(\sqrt X\log^2 X)$ on each fixed scale.
The remaining prime weights converge to ordinary length after division by $X$.
Mil22, Proposition 2.24 applies over $\mathbb Q$, and Hun74, Lemma III.6.11 applies over $\mathbb Z$.
Clearing denominators in a monic factorization gives a primitive product whose scalar must be a unit, so the positive leading coefficients of both primitive factors equal one.
Den09 supplies the Haar probability normalization.
The root sum is the deduction in its audit from Hay59, Part I, (1.2), where boundary logarithms are integrable.
MSS15 supplies only the coefficient convention used for the product comparison.

<a id="dimension"></a>
### Clarification of the phase boundaries in (6)

At 2026-12-31T07:03 UTC I confirmed the dimensional clarification in C1011 v8 with whole-file SHA-256 `9F91BA1F67F90D96A077F1D98E3F261A83C4D9A1847AD1F09872E71DA2D00084`.
Reversing the single replacement in memory recovered the exact whole-file SHA-256 recorded in the original finding.
In the rational case only finitely many integer cuts and threshold curves occur in the $(x,t)$ plane on each fixed compact interval of $x>2$, so the boundary has area zero.
In the independent case the joint boundary lies in the union of the two planar test boundaries extended over the other phase.
Each extension has zero three-dimensional volume by integration over that phase.
The clarification preserves the estimate in (5) and the original affirmative finding at its full reviewed scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1011_v8.md#origin) | I checked the scope of the comparison with sublinear differentiation and the construction under discussion. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1011_v8.md#statement) | I checked all three alternatives, the classification in (2), the small fraction impossibility and both uniform gaps. |
| [Finding](#finding) | [Coefficient identities](../../claims/Yin_C_G1011_v8.md#arithmetic) | I checked translation, both divisibilities, factorial counts and the hypotheses of the prime estimates. |
| [Finding](#finding) | [Positive retained fraction](../../claims/Yin_C_G1011_v8.md#interval) | I checked (4), the order split at fraction one and both rank limits for interior fractions. |
| [Finding](#finding) | [Exceptional roots](../../claims/Yin_C_G1011_v8.md#resonance) | I checked the rational lower bound, diagonal extraction, phase branches, (5), symmetry and finiteness. |
| [Finding](#finding) | [Repeated roots](../../claims/Yin_C_G1011_v8.md#few) | I checked exact inherited multiplicities, conjugacy, the limiting law and the variance argument for (b). |
| [Finding](#finding) | [Reversed divisibilities](../../claims/Yin_C_G1011_v8.md#inverse) | I checked polynomial size at both scales, the reversed test, the integral logarithm and the prime interval. |
| [Finding](#finding) | [Centering at two](../../claims/Yin_C_G1011_v8.md#dense) | I checked the nonzero index, the valuation bound (9), all fixed cuts and the strict coefficient contradiction. |
| [Finding](#finding) | [Uniform gaps](../../claims/Yin_C_G1011_v8.md#limits) | I checked bounded degrees, subsequences, the total measure, endpoint zeros and scaled inputs. |
| [Finding](#finding) | [C1011 v6 statement](../../claims/Yin_C_G1011_v6.md#statement) | I checked the normalized coefficients and eventual scalar conclusion for orders at least two with sublinear growth. |
| [Finding](#finding) | [C1011 v6 distribution](../../claims/Yin_C_G1011_v6.md#distribution) | I checked real phases, polynomial growth, separation of every fixed character, moving cuts and the higher power ranges. |
| [Finding](#finding) | [C1011 v6 common](../../claims/Yin_C_G1011_v6.md#common) | I checked the factorial carry formula (8) for both binomial arguments. |
| [Finding](#finding) | [C1011 v6 variance](../../claims/Yin_C_G1011_v6.md#variance) | I checked the denominator argument in (10) separately for positive linear order. |
| [Finding](#finding) | [C1011 v4 statement](../../claims/Yin_C_G1011_v4.md#statement) | I checked the multiplicative formula, ordered ranks, integral positive part and the varying concentrating input. |
| [Finding](#finding) | [C1011 v4 bounds](../../claims/Yin_C_G1011_v4.md#bounds) | I checked the one-coordinate estimate before imposing any lower rank fraction. |
| [Finding](#finding) | [C1011 v4 integral](../../claims/Yin_C_G1011_v4.md#integral) | I checked the degree cutoff and the high degree limit for the squarefree residual list. |
| [Finding](#finding) | [C1011 v5 statement](../../claims/Yin_C_G1011_v5.md#statement) | I checked the order one hypothesis on the input maximum after (4). |
| [Finding](#finding) | [C1011 v1 lift](../../claims/Yin_C_G1011_v1.md#lift) | I checked the quadratic factors, both branch values and the exterior logarithm. |
| [Finding](#finding) | [C1003 v4 mean](../../claims/Yin_C_G1003_v4.md#mean) | I checked the consecutive coefficient test by reversing derivative multiplicities. |
| [Finding](#finding) | [C1003 v4 large](../../claims/Yin_C_G1003_v4.md#large) | I checked the dyadic central binomial argument for the prime count. |
| [Finding](#finding) | [JY22](../literature/JY22/readme.md#error) | I checked Theorem 1.1 on p. 2 of v2 and the removal of higher powers for prime weights. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked characteristic zero separability in Proposition 2.24 on book p. 37. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the passage from Lemma III.6.11 on pp. 162–163 to monic integral factors. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the preprint normalization and the audit deduction for the mean logarithm and the lift. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula on pp. 3–4 as used in the Den09 audit for simple and double boundary zeros. |
| [Finding](#finding) | [MSS15](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked Definition 1.4 in v2 at dimension n for the product formula used by v4 and v6. |
| [Finding](#finding) | [S75 mechanism](../../strategies/Yin_S_G0075.md#mechanism) | I checked the opening product definition and the positive rank range as context. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation and its objective as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the original class and the total logarithmic normalization for scope only. |
| [Finding](#finding) | [C1011 v6 decision](../../claims/Yin_C_G1011_v6.md#decision-sublinear-derivatives) | I checked adoption of the sublinear order theorem and the distribution argument. |
| [Finding](#finding) | [C1011 v4 decision](../../claims/Yin_C_G1011_v4.md#decision-concentration) | I checked adoption of the positive rank conclusion and both input interfaces. |
| [Finding](#finding) | [C1011 v5 decision](../../claims/Yin_C_G1011_v5.md#decision-all-times) | I checked adoption of fixed order confinement. |
| [Finding](#finding) | [C1011 v1 decision](../../claims/Yin_C_G1011_v1.md#decision-equal-ranks) | I checked selection of the quadratic lift calculation. |
| [Finding](#finding) | [C1003 v4 decision](../../claims/Yin_C_G1003_v4.md#decision-growing-exceptional-count) | I checked selection of the sections containing the prime count and multiplicity argument. |
| [Finding](#finding) | [R3054](Yin_R_G3054_v1.md#finding) | I checked the reviewed order range, real phase estimates, coefficient tests and subsequent clarifications. |
| [Finding](#finding) | [R3055](Yin_R_G3055_v1.md#finding) | I checked the separate review of moving cuts, higher powers, the order boundary and clarifications. |
| [Finding](#finding) | [R3056](Yin_R_G3056_v1.md#finding) | I checked the concentration, root comparison and integral limit coverage. |
| [Finding](#finding) | [R3057](Yin_R_G3057_v1.md#finding) | I checked the second review of the positive rank hypotheses and degree cutoff. |
| [Finding](#finding) | [R3059](Yin_R_G3059_v1.md#finding) | I checked the order one confinement finding under the input bound. |
| [Finding](#finding) | [R3051](Yin_R_G3051_v1.md#finding) | I checked the finding on reciprocal pairs and both boundary values. |
| [Finding](#finding) | [R2966](Yin_R_G2966_v1.md#finding) | I checked the earlier coverage of the elementary prime count and nonzero index test. |
