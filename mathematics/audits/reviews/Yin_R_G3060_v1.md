---
author: Yin
---

# Independent review of the interval gap for normalized derivatives of arbitrary positive order

## Finding

I found no unresolved mathematical gap in the full argument of [C1011 v8](../../claims/Yin_C_G1011_v8.md#statement).
For fixed $C\ge1$, any one of (1a), (1b) and (1c) suffices for eventual confinement and the two uniform positive gaps.
The structural assertion (2), its symmetry clause and the impossibility under (1c) when $s=o(n)$ also follow.
The sentence after the branch count in (6) needs a dimensional qualification for two independent phases, as detailed below.

At 2026-12-31T06:24 UTC I reviewed the entire working file for Sheng Yin as a separate Codex agent in a fresh context with no role in developing or repairing the proof.
Its whole-file SHA-256 was `D20C6E8C50C8244F0645818A72BBBE2476CCEEC6BE879631E18FB7646D8C8939`.
The assignment supplied the target, scope, research context and adoption metadata for earlier inputs.
I formed my initial findings from the candidate and the mathematics of the cited inputs with assessment histories withheld.
I then checked the relevant fixed decisions, review evidence, local source passages and cited construction context.
I used no development discussion, author defense or neighboring working candidate.

### Normalization, ranks and the positive fraction

Differentiation commutes with translation, and the coefficient at index $j\le s$ acquires the factor $(n-j)!s!/((s-j)!n!)$.
Writing $D_j=\binom n j/G_j$ and $E_j=\binom s j/G_j$ gives $D_jc_j=E_jb_j$ with coprime positive integers $D_j,E_j$.
Thus $D_j\mid b_j$ and $E_j\mid c_j$ at every integer center.
Rolle's theorem with inherited multiplicities keeps the roots real and nonnegative before translation.

Let $r$ count the positive roots of $Q$ and put $h=\min(r,s)$.
The zero and one list has elementary sums $\binom s j$, so the full product in dimension $n$ is $X^{n-s}F$.
The coefficient at index $h$ is nonzero and all later coefficients vanish.
Consequently $F=X^{s-h}f$, where $f$ is monic integral of degree $h$ with only positive roots when $h>0$.
This verifies the exact input required by v4 even for $r<s$.
Keeping one positive root $u$ of $Q$ and lowering the others to zero gives $X^{n-1}(X-us/n)$.
The coordinate monotonicity in v4 gives (4) regardless of the rank fraction, and $r=0$ gives $F=X^s$ directly.

If $s/n\to1$, (4) gives $M(Q)\le4+o(1)$.
On the order-one subsequence v5 applies to this input bound and the integral normalized derivative.
On the subsequence $k\ge2$ the range is bounded and $k=o(n)$, so v6 gives scalar inputs even if $k$ varies through bounded orders.
Their integer roots are eventually at most four.

For $s/n\to\gamma\in(0,1)$, (4) bounds all input roots.
Extract a limit of $r/n$ on any subsequence of failures.
A zero limit allows the center $a=0$.
A positive limit gives a fixed positive lower bound for $h/n$ and hence both ordered ranks in v4.
The zero and one list has only $s$ copies of its sole positive value, so (2) of v4 places $n-o(n)$ copies of a positive integer in $Q$.
Either choice leaves $m=o(n)$ nonzero centered roots bounded in modulus by some fixed $C_0\ge1$.

### Coefficient ratios and the prime test

For a real-rooted polynomial each derivative has precisely the inherited multiple-root contributions and one simple root in each open gap between successive distinct roots.
This exhausts the degree.
Two consecutive zeros $b_i=b_{i+1}=0$ with $i<m$ would give a multiple zero in the derivative of order $n-i-1$, forcing multiplicity at least $n-i+1$ at zero in the centered input, whose actual multiplicity there is $n-m$.
The argument applies equally to coefficients of the translated output using its own degree and nonzero root count.

For $1\le i<j\le\min(m,s)$ with $b_i b_j\ne0$, the positive factors $(s-t)/(n-t)$ strictly decrease because $k>0$.
Their first $i$ terms have larger geometric mean than their first $j$ terms.
For bounded $j$ each differs from $s/n$ by $kt/(n(n-t))=O(1/n)$.
The reduced denominator of $R_l=c_l/b_l$ is at most $|b_l|\le(C_0m)^l$ for $l=i,j$.
Raising to powers and using a common denominator therefore gives
$$
 (C_0m)^{-2ij}\le R_i^j-R_j^i=O(1/n).
$$
For $m\to\infty$ the two pairs of indices $\{1,2\}$ and $\{3,4\}$ each supply a nonzero coefficient, giving $n=O(m^{16})$.
This argument uses no smallness assumption on $k/n$.
For bounded $m$ any two nonzero positive indices would give a uniform positive lower bound, which is impossible.
If $m\ge1$ the last coefficient $b_m$ is nonzero, so $m\ge3$ is excluded by the first pair and $m=2$ forces $b_1=0$.
The two remaining displacements then sum to zero.
The scalar case and $m=1$ require no second ratio.

Suppose $m\to\infty$ along a further subsequence.
Both $n/m$ and $s/m$ diverge, and both parameters have polynomial growth in $m$.
For $p>2m$, divisibility of $\binom N m$ by $p$ is equivalent to $N\bmod p<m$ because $p$ is absent from $m!$.
Hence (6) puts $p$ in $D_m$.
The stated higher-power exclusions cost $o(m)$ in log weight and are even dispensable for this test.

After diagonal extraction, if every nontrivial fixed combination diverges in modulus on division by $m$, the weighted length at $x=p/m$ is $x^{-1}(1-x^{-1})$.
Here the boundary conditions on each phase are planar curves in its own pair of coordinates with $x$.
In the joint three-dimensional domain their inverse images are surfaces of zero volume, by integration over the unused phase.
This is the precise null-boundary justification for the wording after (6).
When a nontrivial combination stays bounded on this scale, division by $n$ forces $\gamma=A/B$ in lowest terms, with $B\ge2$, and the primitive combination satisfies $(Bs-An)/m\to c$ finite.
The real frequency $n/B$ meets the one-phase hypotheses.
Writing $t=\{n/(Bp)\}=(i+u)/B$ gives first phase $u$ and limiting second phase $\{Ai/B+Au/B+c/(Bx)\}$.
The error before reduction modulo one tends uniformly to zero on each fixed interval, and the cuts and equality curves have area zero there.
For $x>B$ and $0\le u<1/x$ at most one of the $B$ equally spaced branches fails the second condition.
Since $dt=du/B$, the surviving length is at least $(1-1/B)/x$, including exact resonance $c=0$.
A rational limit with the primitive combination diverging in modulus is already covered by the first case.

Each lower bound has a divergent integral as the upper endpoint $T$ increases.
Taking the limit at fixed $T$ first rules out any subsequence with bounded $\log D_m/m$.
This contradicts $D_m\mid b_m$ and $0<|b_m|\le C_0^m$.
Thus the bounded case applies, proving (2) by the subsequence test.
The derivative retains at least $s-m$ central roots, so it has at most three distinct roots.

### Few retained roots and bounded inputs

A monic rational irreducible factor of $F$ is integral by the primitive product rule and monicity, and is separable in characteristic zero.
Its degree is at most $d(F)$.
For bounded $d(F)$ the roots in $[0,5]$ give bounded integer coefficients in bounded degree, hence finitely many possible factors.
This proves confinement in the preceding case and on every bounded-$d(F)$ subsequence.
Compactness of $s/n$ now proves (1a) and leaves only $s=o(n)$ with $d(F)\to\infty$ to check.

A root of multiplicity $v\ge2$ in $F$ has multiplicity exactly $v+n-s>n/2$ in $Q$ eventually by the backward Rolle count.
There can be only one such root, and the same multiplicity at every conjugate forces it to be a rational integer $a$.
It belongs to $\{0,1,2,3,4\}$ eventually.
After removing all its copies, or taking $U=F$ when none exist, the squarefree integral $U$ has degree $m=d(F)-1$ or $d(F)$.
In this range $m$ counts roots of $U$ and tends to infinity.
Each fixed degree cutoff accounts for only finitely many possible roots, each used at most once.
The excess function in v4 tends uniformly to zero on the root sets by $M(F)\le4+o(1)$.
The high-degree factor estimate in v4 therefore yields the full arcsine law (7) for $U$.
Compact support permits the first two moments, giving mean tending to two and variance tending to two.

Under (1b), (3) preserves the mean and the average product of two distinct indexed roots.
For a list of length $l\ge2$ the latter equals the squared mean minus the variance divided by $l-1$.
Thus $V_F=(s-1)V_Q/(n-1)\to0$ since $V_Q\le C^2$.
The sum of squares on $U$ is minimized at its own mean, giving $V_F\ge(m/s)V_U$.
Hence $m=o(s)$, so there is a repeated root and its multiplicities in $F,Q$ are $s-m,n-m$ respectively.
Centering at it gives
$$
 1\le |c_m|=|U(a)|\le (C+4)^m(s/n)^m<1
$$
eventually, since every factor of $R_m$ is at most $s/n$.
This proves (1b) without a growth restriction on $n$ in terms of $m$.

### Reverse divisibility for a small retained fraction

Under (1c), $d(F)\to\infty$ and $n=O_C(m^C)=O_C(s^C)$.
For a subsequential limit $\eta$ of $m/s$ below one, the repeated center exists eventually and $c_m=U(a)\ne0$.
Now the divisor is $E_m$ and the coefficient bound involves only output roots.

For $\eta=0$ we have $m=o(s)$ and $s=o(n)$.
Every fixed nontrivial combination of $n,s$ divided by $m$ diverges in modulus, by dominance of the $n$ term when present.
Interchanging $n,s$ in (6) selects primes in $E_m$ with the same divergent integrated weight, and the higher-power estimate now applies to $N=n$ at scale $m$.
This contradicts $0<|c_m|\le5^m$.

For $0<\eta<1$, fix $a$ along a further subsequence.
The integral of $\max(-R,\log|x-a|)$ against the empirical law of $U$ bounds $\log|U(a)|/m$ from above and converges at fixed $R$ by continuity.
Subtracting the truncations from $\log5$ permits increasing convergence as $R\to\infty$.
Under $x=2+2\cos t$ the limiting log integral is the circle mean for $z^2+(2-a)z+1$.
Both roots have modulus one, including double roots for $a=0,4$, so the integral is zero.
Integrality supplies the opposite lower bound zero for the normalized logarithm.

For the specified $\epsilon$, primes in $((1-\epsilon)s,s]$ exceed both $m$ and $s-m$, hence occur once in $\binom s m$.
The frequency $n$ at scale $s$ has $n/s\to\infty$ and polynomial growth.
The normalized log weight on which $n\bmod p\ge m$ tends to $\int_{1-\epsilon}^1(1-\eta/x)\,dx>0$.
These primes miss $\binom n m$ and the allowed $o(s)$ loss leaves $\log E_m\gg_\eta s$, contradicting (8).

### The case of asymptotically full squarefree degree

If $\eta=1$, deleting $s-m=o(s)$ entries preserves the weak limit, so the roots $x_i$ after centering at two satisfy $\sum_i x_i=o(s)$ and $|x_i|\le3$ eventually.
At most $s-m+1=o(s)$ of them vanish.
The consecutive-zero test thus supplies a nonzero $c_j$ at one of the two indicated indices $j=\epsilon s+O(1)$.

For $p\le j$ the first factorial level in $\binom s j$ costs at most $\sum_{p\le j}\log p=j+o(s)$.
The higher levels cost $O(\sqrt{s}\log^2 s)$ since each floor difference is at most one and $p\le\sqrt{s}$ there.
For $p>j$, $p^2>s$ eventually, so a common prime contributes exactly once and only when both remainders are less than $j$.
No prime larger than $s$ contributes.
The higher-power deletion in $(n)_j$ costs $o(s)$ by v6 with $X=s$ and $N=n$.
At fixed $\epsilon$ the finitely many cuts of $\{1/x\}$ and the moving boundaries for either index have negligible limiting weight.
The normalized contribution from $p>j$ is therefore
$$
 \int_\epsilon^1 \mathbf 1_{\{1/x\}<\epsilon/x}\frac{\epsilon}{x}\,dx+o(1).
$$
For each $l=\lfloor1/x\rfloor$ the interval $((1-\epsilon)/l,1/l]$ contributes at most $-\epsilon\log(1-\epsilon)$.
There are at most $1/\epsilon$ such indices, so the integral is at most $2\epsilon$.
Together these estimates give $\log G_j\le(3+o(1))j$.

On $|z|=\sqrt{\epsilon}/6$, the logarithmic series for $\prod_i(1-x_i z)$ has linear part bounded in real part by $o(s)$ and total tail bounded by $18s|z|^2=s\epsilon/2$.
Extracting the $j$-th Fourier coefficient and dividing by the radius to the power $j$ gives $\log|c_j|/j\le\tfrac12\log(1/\epsilon)+\log6+1/2+o(1)$.
The lower bound uses $E_j\mid c_j$ and $(s-t)/(j-t)\ge s/j$ for $0\le t<j$.
With $\epsilon=e^{-16}$ fixed before taking limits, the upper limit of $\log|c_j|/j$ is at most $8+\log6+1/2<13$, while the lower limit is at least $16-3=13$.
This excludes the last case and proves the stronger impossibility in (1c) for $s=o(n)$.

### Uniformity and scope

Bounded $n$ gives only finitely many integral outputs in the bounded interval by the same coefficient bounds.
A sequence of positive excesses tending to zero would thus admit a subsequence with $n\to\infty$ and convergent $s/n$, contradicting the preceding cases for the given fixed $C$.
The lift is monic with quadratic factors $Z^2+(2-x)Z+1$, one per root with multiplicity.
The terms for $0\le x\le4$ vanish, and every larger root contributes $\operatorname{arcosh}((x-2)/2)$ to the total natural logarithmic measure.
A uniform excess gap gives a uniform measure gap by monotonicity.
Failure of $s/n\to0$ or $M(Q)\to\infty$ gives a subsequence in (1a) or (1b).
If $n/d(F)^B$ stays bounded on a subsequence, choosing $C$ at least one, $B$ and that bound gives (1c) there.

For $s$ copies of a positive integer $b$ with $1\le s<n$, the list coefficients gain $b^j$ at index $j$.
This is precisely the substitution $Q\mapsto b^nQ(X/b)$, with the factor $X^{n-s}$ in the full product and the bound in (1b) applied after scaling.
An all-zero list would give $X^n$ directly and lies outside $s\ge1$.
This review concerns the whole integral normalized derivative.
It leaves unrestricted growth outside the three conditions and separate factors of rational outputs open.
It makes no Task determination.

### Input evidence and source completeness

I checked the [v4 concentration decision](../../claims/Yin_C_G1011_v4.md#decision-concentration) and the pertinent findings in [R3056](Yin_R_G3056_v1.md#finding) and [R3057](Yin_R_G3057_v1.md#finding) for the ranks, monotonicity and integral limits.
For order one I used the [v5 fixed-order decision](../../claims/Yin_C_G1011_v5.md#decision-all-times) and the confinement finding in [R3059](Yin_R_G3059_v1.md#finding).
For sublinear orders at least two and the arithmetic estimates I checked the [v6 decision](../../claims/Yin_C_G1011_v6.md#decision-sublinear-derivatives) and the findings and clarifications in [R3054](Yin_R_G3054_v1.md#finding) and [R3055](Yin_R_G3055_v1.md#finding).
I also checked the [C1003 v4 selection](../../claims/Yin_C_G1003_v4.md#decision-growing-exceptional-count) with [R2966](Yin_R_G2966_v1.md#finding) and the [C1011 v1 selection](../../claims/Yin_C_G1011_v1.md#decision-equal-ranks) with [R3051](Yin_R_G3051_v1.md#finding) at the elementary interfaces used here.
I relied on these fixed results within their reviewed scopes and checked their application to v8.
I did not repeat the full reviews of the earlier proofs.

I found the local source evidence sufficient for the uses in v8.
The JY22 estimate for $\psi$ implies the required prime log weights after subtracting the $O(\sqrt X\log^2 X)$ contribution from higher powers.
Hun74 applies over the integers and Mil22 applies over the rationals.
Den09 supplies the normalization, and the local deduction from the centered formula in Hay59 supplies the root sum with integrable boundary zeros.
I checked the recorded statements, locators and applicability without a new inspection of the original publications or their proofs.

<a id="dimension"></a>
### Confirmation of the phase boundaries in (6)

At 2026-12-31T07:03 UTC I rechecked the dimensional clarification in [C1011 v8](../../claims/Yin_C_G1011_v8.md#resonance) with whole-file SHA-256 `9F91BA1F67F90D96A077F1D98E3F261A83C4D9A1847AD1F09872E71DA2D00084`.
The supplied replacement occurred exactly once, and reversing it in memory recovered the original reviewed SHA-256 `D20C6E8C50C8244F0645818A72BBBE2476CCEEC6BE879631E18FB7646D8C8939`.
In the rational case the limiting cuts and equality sets form finitely many curves of area zero in the $(x,t)$ plane on each fixed compact interval of $x>2$.
For independent phases the joint boundary lies in the union of the inverse images of the two planar boundaries, each of volume zero by integration in the unused phase.
This resolves the dimensional qualification in the [original finding](#finding), which remains applicable at its full reviewed scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1011 v8 context](../../claims/Yin_C_G1011_v8.md#origin) | I checked the relation to sublinear orders and the multiplicative construction. |
| [Finding](#finding) | [C1011 v8 statement](../../claims/Yin_C_G1011_v8.md#statement) | I checked every order, the three sufficient conditions, the sharper conclusions and the two gaps. |
| [Finding](#finding) | [Coefficient identities](../../claims/Yin_C_G1011_v8.md#arithmetic) | I checked translation, normalization, both reduced divisors and the hypotheses of the prime estimates. |
| [Finding](#finding) | [Positive retained fraction](../../claims/Yin_C_G1011_v8.md#interval) | I checked the exact rank, root bound, endpoint orders and both alternatives for the positive rank of the input. |
| [Finding](#finding) | [Ratios and resonance](../../claims/Yin_C_G1011_v8.md#resonance) | I checked bounded and growing exceptional counts, both phase limits, symmetry and confinement. |
| [Finding](#finding) | [Small output](../../claims/Yin_C_G1011_v8.md#few) | I checked multiplicities, the squarefree limit, variance contraction and the bounded input contradiction. |
| [Finding](#finding) | [Reverse divisibility](../../claims/Yin_C_G1011_v8.md#inverse) | I checked both limits below one, the integer evaluation, endpoint singularities and the prime weight. |
| [Finding](#finding) | [Dense output](../../claims/Yin_C_G1011_v8.md#dense) | I checked the index choice, all valuation levels, the integral, the coefficient exponent and the strict margin. |
| [Finding](#finding) | [Gap and scope](../../claims/Yin_C_G1011_v8.md#limits) | I checked uniformity, the monic lift, all necessary limits and the scaled list. |
| [Finding](#finding) | [C1011 v4 (1) and (2)](../../claims/Yin_C_G1011_v4.md#statement) | I checked the ordered ranks, integral positive-root factor and conclusion for a varying integer. |
| [Finding](#finding) | [C1011 v4 (4) and (5)](../../claims/Yin_C_G1011_v4.md#bounds) | I checked the last nonzero coefficient and the coordinate comparison with positive mean of the second list. |
| [Finding](#finding) | [C1011 v4 (7)](../../claims/Yin_C_G1011_v4.md#integral) | I checked the high-degree factor limit and disappearance of bounded-degree mass for squarefree outputs. |
| [Finding](#finding) | [C1011 v5](../../claims/Yin_C_G1011_v5.md#statement) | I checked the fixed first order with the input bound obtained from (4). |
| [Finding](#finding) | [C1011 v6 (1) and (2)](../../claims/Yin_C_G1011_v6.md#statement) | I checked the order range, bounded interval hypothesis and the coefficient identity for arbitrary orders. |
| [Finding](#finding) | [C1011 v6 (5)](../../claims/Yin_C_G1011_v6.md#sums) | I checked that the phase estimate permits real frequencies in a fixed polynomial range. |
| [Finding](#finding) | [C1011 v6 (6)](../../claims/Yin_C_G1011_v6.md#primes) | I checked the fixed prime intervals and growth conditions supporting the character estimates. |
| [Finding](#finding) | [C1011 v6 (7)](../../claims/Yin_C_G1011_v6.md#distribution) | I checked separation of fixed characters, moving cuts and the higher-power losses at both scales. |
| [Finding](#finding) | [C1011 v6 (8)](../../claims/Yin_C_G1011_v6.md#common) | I checked the factorial floor count at each prime power. |
| [Finding](#finding) | [C1011 v6 (10)](../../claims/Yin_C_G1011_v6.md#variance) | I checked the denominator comparison for bounded indices with arbitrary positive order. |
| [Finding](#finding) | [C1003 v4 prime count](../../claims/Yin_C_G1003_v4.md#large) | I checked the dyadic central binomial estimate for the stated prime count. |
| [Finding](#finding) | [C1003 v4 real roots](../../claims/Yin_C_G1003_v4.md#mean) | I checked the backward multiplicity test at consecutive coefficients of both translated lists. |
| [Finding](#finding) | [C1011 v1 lift](../../claims/Yin_C_G1011_v1.md#lift) | I checked the individual quadratic factors, including zero and four, independently of any rank equality. |
| [Finding](#finding) | [MSS15 Definition 1.4](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked the signed coefficients and the single binomial denominator at dimension $n$. |
| [Finding](#finding) | [JY22 Theorem 1.1](../literature/JY22/readme.md#error) | I checked the passage from (1.3) to prime log weights and the first-level sum. |
| [Finding](#finding) | [Hun74 Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product rule used to obtain integral monic factors. |
| [Finding](#finding) | [Mil22 Proposition 2.24](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability over the rationals and its use for distinct roots and conjugates. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction for the centered potential and the whole lift. |
| [Finding](#finding) | [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula for quadratics with nonzero constant term and possible boundary zeros. |
| [Finding](#finding) | [Multiplicative test](../../strategies/Yin_S_G0075.md#mechanism) | I checked the two-list construction and omission of zero roots for context only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation solely to identify the scope of the intermediate result. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the total measure convention and unrestricted objective with the restricted conclusion. |
