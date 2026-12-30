---
author: Yin
---

# Sharp linear recovery of reduced trace multiplicities in C992 v28

## Finding

I found the full argument valid for the stated lift family and the specified linear tests.
The phrase “common finite field” in the statement means a common finite extension of $K$, as the subsequent condition on the weights specifies.
A field of finite cardinality could neither contain $K$ nor carry this valuation.
This wording issue leaves the proof and the sample count unchanged.

I performed this independent review for Sheng Yin at 2026-12-30T20:38 UTC as a separate agent who took no part in developing the proof.
I checked the entire working [candidate](../../claims/Yin_C_G0992_v28.md#statement) with SHA-256 `67C444D26585B50F20122B57FD1D8CEC8567014C2882DE26EF773F46B5CA1E56`.
The delegation supplied the review scope, the candidate hash, prior batch status and the questions to check.
I first formed findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the selected decisions, the relevant portions of their reviews and the two cited source inspections.
I used no development dialogue, author defense or concurrent argument about periods prime to $p$.
This finding covers the intermediate claim only.

### Traces, precision and periods

The two unit end coefficients make every root a unit, so every bilateral power sum is a rational algebraic integer.
Reciprocity gives $P(X)=\prod_{\alpha\in\Omega}(1-\alpha X)$ with multiplicity.
Logarithmic differentiation gives $R/P=\sum_{\alpha\in\Omega}(1-\alpha X)^{-1}$, counting each occurrence even at a multiple root in characteristic zero.
The coefficients of $E/G-R/P$ at zero are in $a\mathcal O_K$, and multiplication by $PG$ gives $Y\in\mathcal O_K[X]$.
This uses only the series calculation of C992 v25.
Here $f=Y/P$, so $af(\eta)=E(\eta)$ for $\eta^T=1$ because $P(\eta)\ne0$.
No assertion about a simple pole of $Y/P$ is needed.

For $r$ distinct reduced roots the first $r$ period differences form a Vandermonde system on those roots with unknowns $m_z(z^u-1)$ for a proposed period $u$.
All multiplicities are nonzero modulo $p$ and the roots are nonzero, so the system proves both the asserted least period and its coprimality to $p$.
In particular $T_0\mid M$ follows from $b>0$ by reduction at the chosen prime.
There are no admissible inputs at $p=2$.

Since $p\nmid M$, the integral power basis of the cyclotomic field and separability of $X^M-1$ modulo $p$ give unramified reduction and distinct reductions of all $M$ roots.
Thus each $\alpha$ has a unique matching $\rho\in\boldsymbol\mu_{T_0}$.
The coefficients of $P(\rho+X)$ lie in the unramified field, even when the common extension is ramified.
With $v(p)=1$, the coefficients below index $m=m_{\bar\rho}$ have valuation at least one and the coefficient at $m$ has valuation zero.
For $0<q=v(\alpha-\rho)<1/m$ the term at $m$ would have valuation $mq<1$, strictly below every lower and every higher term.
Hence $q\ge1/m>1/(p-1)$, where the second inequality uses the strict multiplicity hypothesis.

For $z=\alpha/\rho$, normalization by $n(z-1)$ gives residue one for $p\nmid n$ by summing the geometric series.
For $n=p$ the intermediate binomial terms after normalization have valuations at least $(i-1)q$ for $2\le i<p$, and the last has valuation $(p-1)q-1>0$.
At the excluded boundary $m=p-1$ the estimate on $q$ alone would allow that last valuation to be zero.
The normalized factors multiply under composition of powers and the distance valuation never decreases, proving both parts of (6).
For $n=T_0p^{h-1}$ every $\alpha^j(\alpha^n-1)$ has valuation greater than $h-1$ for every integer $j$.
Their sum is a rational integer, hence divisible by $p^h$.
The periods of a bilateral sequence form a subgroup of the integers, giving $T_0\mid T_h\mid n$ and $T_1=T_0$.

Under the stated contraction, every integer trace difference lies in $(a)$ exactly when it lies in $p^h\mathbb Z$, so the least period is precisely $T_h$.
Since $p^h\in(a)$, the ideal is supported over $p$ and $p^u\in(a)$ for integers $u\ge0$ exactly when $u$ dominates every normalized valuation of $a$ above $p$.
Thus $h=\lceil\max_{\mathfrak p\mid p}v_{\mathfrak p}(a)\rceil$ and at a maximizing prime $\ell\le h-1<b$, including fractional $b$.

### Normalized evaluations

For a primitive $p^s$-th root $\omega$, all primitive powers give the same valuation of their difference from one because the geometric ratios reduce to units.
The product of the differences $1-\omega^j$ over primitive powers is $p$, giving (7).
Every point of $\boldsymbol\mu_T$ splits uniquely as $\xi\omega$ in the two subgroups of coprime orders.
In the geometric sum for $E^0(\xi\omega)/T$, the numerator for each $\alpha$ is $(\alpha/\rho)^T-1$ and has valuation $\ell+q$.
No denominator vanishes because $\alpha$ is nontorsion.
An unmatched reduction leaves valuation $q>0$ after division.
A match forces $\xi=\rho^{-1}$, so for $\omega=1$ the summand reduces to one by (6).
For $\omega\ne1$, the two terms in $\alpha\xi\omega-1=(\omega-1)+\omega(\alpha\xi-1)$ have unequal valuations, leaving $q-v(\omega-1)>0$ after division.
This verifies local integrality and the inverse index in (8), with one contribution per occurrence above the matched point.
In particular the unnormalized exact values all vanish on reduction when $\ell>0$.

### Attainment and sharpness

Relative to any one point of the full grid, only ratios of $p$-power order give positive difference valuations.
At order $p^i$ there are $(p-1)p^{i-1}$ ratios of valuation $1/((p-1)p^{i-1})$ for the difference from one.
The first $s$ complete layers use $p^s-1$ neighbors and contribute $s$.
The next $j$ contributions give exactly $\gamma(p^s+j)$, with $\gamma(1)=0$ and $\gamma(p^\ell)=\ell$.
Thus the maximum is attained around one and $k_*$ exists for every $b>0$.

For the selected $W$, each $Tc_\omega=D_1/D_\omega$ is locally integral and $Tc_1=1$.
Equation (8) therefore gives the required value on $E^0$ simultaneously for all $\xi$.
Every lift is $E^0+aB$ with $B\in\mathcal O_K[X]$ of degree less than $T$ or zero.
Monic division of $B(\xi X)$ preserves integrality, and interpolation of the remainder identifies its coefficient at $k-1$ with $\sum_{\omega\in W}B(\xi\omega)/D_\omega$.
Consequently the change in the test has valuation at least $b+\gamma(k)-\ell>0$ for $k=k_*$.
Both the points in $W$ and the weights work uniformly over the lifts and the choices of $\xi$.

For the converse, we may combine repeated evaluations and discard zero weights.
The empty sum gives zero.
For $1\le k<k_*$, invariance of the integral output under the allowed changes $aX^j$ gives $a\sum_i c_i\eta_i^j$ in the maximal ideal for every $0\le j<T$.
These changes already exist over $K$ by periodic extension.
One may combine the resulting inclusions with integral scalars in the common extension since its maximal ideal is closed under such combinations.
Thus testing $\prod_{l\ne i}(X-\eta_l)$ of degree $k-1<T$ isolates $c_i$ without enlarging the lift family.
For each remaining weight this gives
\[
  0<b+v(c_i)+\sum_{l\ne i}v(\eta_i-\eta_l)
    \le b+v(c_i)+\gamma(k)\le \ell+v(c_i)=v(Tc_i).
\]
This covers arbitrary weights in a finite extension and sampling across several reduced points, including equality $b+\gamma(k)=\ell$.
The periodic extension of the first $T$ traces is itself a lift, so (8) forces the common reduction to be zero even for a test designed for just one visible root.

For $k=1$ the empty product is one, the remainder is constant and the test is $E(\xi)/T$ whenever $\ell<b$, including $\ell=0$.
For integer $b=h\le\ell$, the value at $p^{\ell-h}$ is exactly $\ell-h$, so the first admissible index is $p^{\ell-h}+1$.
Together these prove (4), the two-sample bound at $\ell=h$ and both least-period assertions.

### Common support and strict records

Some reduced root exists and is visible, so (3) gives a nonzero value of $A$ and in particular $Y\ne0$.
The one-variable box argument of C904 v309 applies to the actual pair $(Y,P)$ at $H=T(Y,P)$ even with common factors.
Its finite maxima are one and the archimedean mean dominates $m(P)\ge0$.
It supplies a common translate with $n\ll e^{4H}$ and $\log(2L)\ll e^{4H}$ before summation.
For an original translation by $t$, each term in the product denominator and in the numerator sum uses $k_*$ exponents of the form $t+w\cdot u$.
Rotations change only coefficients, so both supports lie in the translate by $k_*t$ with the same $w$ and radius $k_*L$.
The product denominator is nonzero and the original $Y/P$ gives regularity at every rotated grid point even if the new pair has common zeros.
This supplies no additional coefficient height estimate.

For shrinking strict records C933 v35 gives degrees tending to infinity and eventually irreducible reciprocal units of even degree with positive measure.
Hence $p\ge d$ implies $p>d$ eventually.
Only $d=p-1$ can still violate the strict multiplicity bound, and then failure would require a single root of multiplicity $p-1$, which is visible.
On such a subsequence $r\log p/d=\log(d+1)/d\to0$, contradicting the uniform divergence in C992 v10 after (17) with $c=1$.
That input can use the least period modulo $p$ regardless of the period prescribed for the present lift.

### Source coverage and limits

I found the cited evidence sufficient for the uses above.
I used the ideal exponent convention of BGH21, arXiv v5, §2, page 4.
Dividing by the exponent of $p$ preserves the normalization on extension.
I used the cyclotomic minimal polynomial and full integer ring for positive $M$ from Bel17, author notes of 12 April 2017, pages 6–7.
I used the recorded source inspections at statement level and did not recheck the original proofs.
The prior reviews cited below support only their unchanged input scopes.
The sharp minimum concerns linear tests without an added constant and with a fixed choice of points and weights across all lifts.
It leaves nonlinear recovery, optimization for a chosen lift and the unrestricted Mahler measure problem outside this finding.

### Wording confirmation

At 2026-12-30T20:39 UTC I verified that the statement of C992 v28 now reads “a common finite extension of \(K\) containing the roots” and that the file has SHA-256 `63BEA55896391C0E70EADF2D390CC8C346E0B60D7B823079B7BA1BD062520785`.
Reversing that single substitution in memory reproduced the original SHA-256 `67C444D26585B50F20122B57FD1D8CEC8567014C2882DE26EF773F46B5CA1E56`.
The clarification states the field assumption used in this review, so the finding applies unchanged to the corrected wording.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v28 motivation](../../claims/Yin_C_G0992_v28.md#origin) | I checked the loss of the ordinary reduced values when the period is divisible by the residue characteristic. |
| [Finding](#finding) | [C992 v28 statement](../../claims/Yin_C_G0992_v28.md#statement) | I checked all hypotheses and quantifiers in (1)–(4), including the quotient convention and the permitted lifts and weights. |
| [Finding](#finding) | [Local precision](../../claims/Yin_C_G0992_v28.md#precision) | I checked (5)–(6), repeated reductions, bilateral periods and the contraction with fractional valuations. |
| [Finding](#finding) | [Exact trace values](../../claims/Yin_C_G0992_v28.md#exact) | I checked (7)–(8) at every point, including nonmatching reductions and coincident reduced roots. |
| [Finding](#finding) | [Optimal sampling](../../claims/Yin_C_G0992_v28.md#samples) | I checked all distance layers, interpolation, the singleton case and the lower bound for arbitrary fixed linear tests. |
| [Finding](#finding) | [Short presentations](../../claims/Yin_C_G0992_v28.md#box) | I checked support in one translate, regularity, nonvanishing and the eventual multiplicity bound for every allowed prime. |
| [Finding](#finding) | [C992 v10 hypotheses](../../claims/Yin_C_G0992_v10.md#statement) | I matched the visibility convention and the uniform range of primes on shrinking records. |
| [Finding](#finding) | [C992 v10 periods](../../claims/Yin_C_G0992_v10.md#period) | I checked the Vandermonde argument and separability for the factor of the period prime to the residue characteristic. |
| [Finding](#finding) | [C992 v10 divergence](../../claims/Yin_C_G0992_v10.md#loss) | I checked the consequence of (17) at the possible endpoint of degree one less than the prime. |
| [Finding](#finding) | [C992 v25 notation](../../claims/Yin_C_G0992_v25.md#statement) | I compared (1) with the quotient after clearing the full period factor. |
| [Finding](#finding) | [C992 v25 trace expansion](../../claims/Yin_C_G0992_v25.md#trace) | I checked the extension of the series and coefficient divisibility to a multiset of roots. |
| [Finding](#finding) | [C904 v309 height](../../claims/Yin_C_G0904_v309.md#statement) | I matched the joint height convention on the given pair. |
| [Finding](#finding) | [C904 v309 common box](../../claims/Yin_C_G0904_v309.md#box) | I checked the one-variable presentation and both size bounds before rotation. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the record definition (9), degree growth, eventual reciprocity and the even degree condition. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion of the ideal exponent to the valuation with value one at the rational prime. |
| [Finding](#finding) | [Bel17 cyclotomic integers](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the scope of the integer ring and minimal polynomial statements used for unramified reduction. |
| [Finding](#finding) | [R2871](Yin_R_G2871_v1.md#finding) | I confirmed coverage of the period argument and uniform divergence following (17). |
| [Finding](#finding) | [R2950](Yin_R_G2950_v1.md#finding) | I confirmed coverage of the original series and divisibility calculation. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I confirmed coverage of the common shifts and the nonzero relation over the coefficient field. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I confirmed coverage of the strict minimum and reciprocal unit reduction. |
