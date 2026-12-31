---
author: Yin
---

# Initial differential equations and a uniform Mahler gap in C1004 v21

## Finding

I found no mathematical gap in (1) through (7) or the counterexample in [C1004 v21](../../claims/Yin_C_G1004_v21.md#statement) at the stated input scope.
The order comparison uses positive integer bounds and the gap is proved under the given initial relation.
This intermediate review makes no Task decision.

I completed the review at 2026-12-31T01:13 UTC for Sheng Yin (Yin), the human record author.
I checked the entire working file `mathematics/claims/Yin_C_G1004_v21.md` with SHA-256 `36CB6F9BFB9D89DF5BA45D4DD37AB7B0B9EEF6505FE802EB4EFEABC834ED35EB`.
I was a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
The assignment supplied the scope, earlier adoption notices and the points to test.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then compared the applicable fixed decisions, review findings and local source records.
I used no development dialogue, drafts or author defenses.

### From the initial equation to the first estimate

C1004 v17 applies to each sequence of degrees tending to infinity with the fixed bounds in (1), including complex operator coefficients of unrestricted size.
It gives (5) on a further subsequence, with $A(0)=X(0)=P(0)\ne0$ and $A,D$ coprime.
The original leading operator coefficient vanishes at every pole, so the squarefree denominator has degree at most $h$.
Clearing its powers in the conjugated equation for $A$ costs at most $rh$ additional degrees and preserves the actual order $s_0\le r$.
The all-place estimate in v17 supplies $m(D)=0$ even before the multiplicities of $D$ are controlled.

Since $N=d+e\sim d$ and $a=o(d)$, the nonzero difference $X-A$ has degree $N$ and $a<n\le N$ eventually.
Thus $W_0$ is nonzero and integral, and $n/N\ge\min(1,\gamma_0/2)$ eventually.
The Jensen bound in v19 counts every interior zero of $A$ even when $X$ and $A$ share factors.
Its size parameter is $T+m(X)\le(1+H)T$ with $T=1+m(A)\le1+\log\ell(A)=o(N)$.
Taking $\kappa=1$ allows the linear term in the supremum bound to be absorbed into the square root, giving all three estimates in (6).

At a root $x\ne0$ of multiplicity $v\ge r$, the orders of $\theta^i A$ for $0\le i\le s_0$ are exactly $v-i$.
A nonvanishing leading coefficient would give a unique term of smallest order.
There are therefore at most $(r+1)h$ distinct such roots, including their full conjugate classes by integrality of $A$.
For their primitive factors $F$, reversal gives $m(F)=\log|F(0)|+\sum_{|x|<1}\log(1/|x|)$.
Every factor contributing an interior root has positive measure bounded below uniformly, since $\ell(F)\le 2^{\deg F}e^{m(F)}$ gives finitely many possibilities at measure at most one.
Additivity and bounded factor degrees give $O(T)$ roots counted with multiplicity in these factors.
Their Poisson contribution is $O(T\sqrt{T/N})=o(T)$.

The remaining factors in $G$ have multiplicity below $r$ on every conjugate, with $g=\deg G\le a$ and $m(G)\le m(A)$.
Positivity allows the full folded multiset, and the empty case has zero energy.
C345 v987 gives $E_N(G)\le g(2m(G)+g/N+r\log(2N))$.
In C345 v986 the sampling inequality alone applies to the continuous real $s$ in (6), independently of any coprimality condition on a polynomial pair.
The discrepancy is twice the real part of the positive-frequency sum, so Cauchy-Schwarz uses $\mathcal D(s)/2$ on that side and gives exactly the factor $\sqrt{2}$.
On a subsequence with $T\to\infty$, the constant term, the exceptional contribution and $aT/N$ together are $o(T)$.
Squaring the remaining inequality and dividing by $T$ gives
\[
 T\le C(a/N)(T+\log(2N)).
\]
Eventually $Ca/N<1/2$, so $T=o(\log N)$.
Any failure would yield a subsequence with $T\ge c\log N$ for some $c>0$, covered by this argument.

### The second estimate and multiplicities

C1004 v18 (2) applies with coefficient degree bound $(r+1)h$ at arbitrary measure and multiplicities.
In its descent the row orders satisfy $\sum_i s_i\le r$, and each row contributes at most $s_i$ shifts.
Distributing the restoring factors over the rows preserves this sum bound.
Removing all the prescribed cyclotomic powers preserves every interior zero with its full multiplicity.
The resulting nonzero $S$ has degree at most $a+b_1L_1=o(N)$ and block degrees at most $\exp(C_1T)=N^{o(1)}$.
Only the degree estimate is needed here.

For v19 (3) take the fraction above and $\epsilon=1$.
The degree cap $c_0N$ holds eventually and there are only finitely many possible counts $1\le k\le r$.
At each fixed count the last consequence applies, since at most $k-1$ mergers replace a positive width bound $u\ge1$ by at most a fixed multiple of $u^2$ per step.
Coincident shifts and vanishing subtotals are allowed, and the degree of $S$ stays unchanged.
The resulting bound is still $N^{o(1)}$, hence eventually at most $\sqrt N$.
Taking the maximum over the counts proves (7) without a separation or coefficient size assumption.

Now v19 (5) bounds the joint height of $X,A$.
Write $X/A=U/V$ by C147 v199 with lengths bounded by $M$.
At $x\ne0$ a polynomial with $v$ terms has multiplicity below $v$ by invertibility of the Vandermonde matrix on its exponents after scaling the coefficients by the powers of $x$.
Each entry has at most $M$ terms by integrality.
The identity $XV=AU$ bounds the absolute multiplicity difference for $X,A$ by $M$ even for an unreduced presentation.
At roots of $D$ the multiplicity in $A$ is zero, so $\deg D\le hM$.
It follows that the multiplicities in $X$ are at most $l+M$ and those in $A$ at most $l+2M$.

### Common parameters and the converse

The bounded-multiplicity conclusion of v16 now applies to $A$ itself, with at most $r$ intervals.
For constant $A$, (7) bounds its absolute value and one block suffices.
Bounded degree and zero measure give finitely many $D$ by the length bound.
Their leading coefficients are signs and every root is a root of unity since $D(0)=1$.
Choosing $L_0$ divisible by $L_2$ and all their orders gives simple zeros of $1-z^{L_0}$ at every required point.
Taking $b\ge b_2+\max\deg D$ covers overlaps with multiplicity.
The quotient $(1-z^{L_0})^b/(D(1-z^{L_2})^{b_2})$ is integral by division with unit leading coefficient and ranges over a finite set.
It multiplies each short block separately, while the error in (5) remains divisible by $z^n$ with $n\ge\lceil\gamma_0d\rceil$.

The least cost $J$ in the candidate exists for each input by using one full block.
Bounded degrees give bounded costs by the integral coefficient bound, so a sequence of costs tending to infinity would have degrees tending to infinity.
The preceding subsequence would have bounded costs, a contradiction.
For a nonempty class take $J_*$ bounding the costs, use the least common multiple of the finitely many periods and the largest of the powers, and reduce the fraction to $1/J_*$.
All corresponding quotients are integral and form a finite list.
Multiplication adds bounded degrees, multiplies lengths by bounded factors and preserves the congruence at the smaller ceiling.
This gives a single choice in (2) for the full class.

Conversely $V(0)=P(0)\ne0$ forces at least one summand.
In the v16 matrix the shifts enter through $(\theta+n_j)^iF_j$, so the degrees after clearing denominators are bounded independently of $n_j$.
For rank $q\le t$ a nonzero minor of size $q$ and an extra column yield a nonzero relation on all rows, even with repeated summands.
If $\mathcal B$ denotes the resulting operator, $C^{-1}\mathcal B C$ annihilates $V/C$ and replaces $\theta$ by $\theta+(\theta C)/C$.
Clearing denominators preserves the nonzero top coefficient and the order bound $t$.
Since $C(0)=1$, the error $P-V/C$ lies in $z^{\lceil\gamma d\rceil}\mathbb C[[z]]$, an ideal preserved by $\theta$ and polynomial multiplication.
This proves (1) with $\delta=\gamma$.
The admissible positive bounds thus coincide, including simultaneous emptiness.
The stipulated restriction $r\ge1$ matters for bounded degrees, where multiplication by a fixed power of $z$ alone can give initial vanishing.

### Uniform integrals, gaps and the example

After the multiplicity estimate v18 (3) bounds the positive logarithmic integral of $A$.
The identity for the integral of $|L_X-L_A|$ follows pointwise from twice the maximum minus the sum.
Also $\|L_D\|_1\le 2\log\ell(D)$ since $m(D)=0$.
The inequality $(L_P)_+\le (L_A)_++|L_X-L_A|+|L_D|$ holds almost everywhere and gives the required bound on the subsequence.
Divergence would force degrees tending to infinity since $\log\ell(P)\le d\log2+H$, and hence contradict the same subsequence argument.
The bounded integral is the joint height of $P,1$, so C147 v199 gives $P=W/Y$ with both entries nonzero and of uniformly bounded length.
Cross multiplication gives (3) in the integer polynomial ring.

For $m(P)<\log2$, the constant term is a sign.
Normalize $P,V$ by the same sign so that the four entries $P,1,V,C$ have constant term one.
The condition of C345 v961 (2) is exactly $z^{\lceil\gamma d\rceil}\mid PC-V$, with $0<\gamma\le1$ and joint height of $V,C$ at most $\log\max(rB,2^b)$.
Their degrees may be arbitrary.
Below the minimum of $\log2$ and that theorem's threshold, the finite binomial quotient has measure zero by additivity after clearing negative powers.
This proves (4).
For irreducibles, separability gives $l=1$ and the threshold at $H=1$ can be capped at one.

Every integer divisor of $P$ divides $W$.
Content of absolute value at least two costs at least $\log2$, and cyclotomic factors cost zero.
The primitive nontorsion part divides $W^\circ$ over the rationals, so C345 v1004 (2) gives the divisor gap at a fixed integer length bound at least two.
A primitive unit contributes zero.
Only this divisor consequence uses that theorem.

For distinct growing primes the cancellation leaves exactly the simple primitive $pq$-th roots, so $d=(p-1)(q-1)$ and $m(P)=0$.
The complementary factor $(1-z^p)(1-z^q)/(1-z)$ is integral.
Multiplying (5) by $(1-z^p)(1-z^q)$ and reducing modulo $z^{\min(n,pq)}$ gives the displayed difference in the example.
Its degree is at most $\max(\deg D+1,a+p+q)=o(d)$ whereas the modulus exponent is at least $\min(\gamma_0,1)d$.
Identical vanishing would force $p-1$ distinct nontrivial roots of unity into $D$ of bounded degree with $D(0)=1$.
This contradicts $p\to\infty$ even along a subsequence.

### Source evidence and limits

I found the cited evidence sufficient for these uses.
Den09 U001 gives total natural logarithmic measure including the leading coefficient on circle probability.
Hay59 U001 supports the centered formula with integrable boundary zeros, and any initial power of $z$ can be removed on the circle.
Smy08 U001 gives the zero measure characterization with products and multiplicities.
I used these local inspections without a new review of the original source proofs.

The mathematical bodies of v16 through v19 before assessment history, with one final newline, match the hashes in [R2993](Yin_R_G2993_v1.md#finding), [R2997](Yin_R_G2997_v1.md#finding), [R2996](Yin_R_G2996_v1.md#finding) and [R2998](Yin_R_G2998_v1.md#finding), respectively.
I used the selected earlier results at the interfaces checked above, including the layer bound in [R2283](Yin_R_G2283_v1.md#finding) and the normalized gap in [R2167](Yin_R_G2167_v1.md#finding) and [R2168](Yin_R_G2168_v1.md#finding).
For C345 v986 and C147 v199 this comparison gives hashes different from those recorded in [R2280](Yin_R_G2280_v1.md#finding) and [R1473](Yin_R_G1473_v1.md#finding).
I checked the present sampling calculation directly and followed the present pair proof through the exact relation.
In the latter, the shifted coefficient energy outside the enlarged set sums to at most $|S|\epsilon$, so (5) and (6) force a collision by strict entropy loss.
Restoring the discarded tails costs less than $c/2$ per coefficient on top of $c/4$ from rounding, below the first nonzero integer coefficient bound $c$ after division by the analytic denominator.
This verifies the length conclusion at the required scope.

For C345 v1004 I retain the verification limits of its source section and [R2347](Yin_R_G2347_v1.md#finding), including the first assertion of Nguyen-Dang's Theorem A over the rationals in Hexagon 2612.05226v1 and the external kernel and correspondence assumptions for the formal input.
I performed no new kernel check or recursive source audit.
The argument supplies no initial relation for unrestricted shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v21 context](../../claims/Yin_C_G1004_v21.md#origin) | I distinguished the stated motivation from the mathematical inputs to this intermediate result. |
| [Finding](#finding) | [C1004 v21 statement](../../claims/Yin_C_G1004_v21.md#statement) | I checked the family quantifiers, positive order bounds and all conclusions in (1) through (4). |
| [Finding](#finding) | [First estimate](../../claims/Yin_C_G1004_v21.md#approximation) | I checked (5), (6), the two multiplicity ranges, the energy estimate and both absorptions. |
| [Finding](#finding) | [Bounded numerator](../../claims/Yin_C_G1004_v21.md#bounded) | I checked (7), the width and degree conditions, joint height and multiplicity differences. |
| [Finding](#finding) | [Equivalence](../../claims/Yin_C_G1004_v21.md#equivalence) | I checked both finite choices of multipliers, the ceiling, the reverse operator and the least bounds. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1004_v21.md#consequences) | I checked uniformity of (3), the normalized gap, the divisor reduction and the irreducible case. |
| [Finding](#finding) | [Prime products](../../claims/Yin_C_G1004_v21.md#example) | I checked the multiple of length two, cancellation and the contradiction in the degree of the denominator. |
| [Finding](#finding) | [C1004 v17](../../claims/Yin_C_G1004_v17.md#statement) | I checked the subsequence, proportional agreement, reduced integral pair, logarithmic length and exact order. |
| [Finding](#finding) | [C1004 v17 poles](../../claims/Yin_C_G1004_v17.md#poles) | I checked the degree cost of conjugation and the bound on distinct denominator roots. |
| [Finding](#finding) | [C1004 v17 denominator](../../claims/Yin_C_G1004_v17.md#height) | I checked the zero measure and constant term normalization used in (5). |
| [Finding](#finding) | [C1004 v18](../../claims/Yin_C_G1004_v18.md#statement) | I checked the unrestricted width estimate (2) and the bounded multiplicity requirement of (3). |
| [Finding](#finding) | [C1004 v18 order sum](../../claims/Yin_C_G1004_v18.md#sublog) | I checked the aggregate order bound in (4) used in the descent. |
| [Finding](#finding) | [C1004 v18 descent](../../claims/Yin_C_G1004_v18.md#induction) | I checked how the smaller orders bound the total shift count. |
| [Finding](#finding) | [C1004 v18 multiplier](../../claims/Yin_C_G1004_v18.md#normalization) | I checked the fixed multiplier, the removed orders and the cost of restoring bounded multiplicities. |
| [Finding](#finding) | [C1004 v19](../../claims/Yin_C_G1004_v19.md#statement) | I checked the degree fraction, the interior root condition and the final consequence of (3). |
| [Finding](#finding) | [C1004 v19 Jensen bound](../../claims/Yin_C_G1004_v19.md#jensen) | I checked (4) and (5) with possible common factors and the full zero multiset. |
| [Finding](#finding) | [C1004 v19 radius](../../claims/Yin_C_G1004_v19.md#envelope) | I checked the mean, energy and supremum at unit parameter and degree $N$. |
| [Finding](#finding) | [C1004 v19 merging](../../claims/Yin_C_G1004_v19.md#shifts) | I checked the finite mergers for widths of size $N^{o(1)}$ with no prescribed separation. |
| [Finding](#finding) | [C345 v986](../../claims/Yin_C_G0345_v986.md#sampling) | I verified (6) for the folded multiset with smoothing at degree $N$. |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) for the primitive residual product, including the unit case. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | I checked the pair estimate for $X/A$ and $P/1$ without requiring reduced presentations. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked the lower bound from the first nonzero integer coefficient. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the two rounding bounds and the order of choices for strict loss. |
| [Finding](#finding) | [C147 v199 supports](../../claims/Yin_C_G0147_v199.md#supports) | I checked the bound on shift count and the choice of a band of small energy. |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | I checked that the tail estimate gives an exact nonzero relation of uniformly bounded length. |
| [Finding](#finding) | [C1004 v16](../../claims/Yin_C_G1004_v16.md#statement) | I checked the classification for the entire numerator after proving bounded multiplicities. |
| [Finding](#finding) | [C1004 v16 restoration](../../claims/Yin_C_G1004_v16.md#common) | I checked that restoring all removed factors preserves the number of shifts. |
| [Finding](#finding) | [C1004 v16 minors](../../claims/Yin_C_G1004_v16.md#converse) | I checked rank deficiency, degree bounds independent of shifts and conjugation. |
| [Finding](#finding) | [C345 v961](../../claims/Yin_C_G0345_v961.md#statement) | I checked (2) with the four normalized entries and a uniform bound on the height of the comparison pair. |
| [Finding](#finding) | [C345 v961 integral case](../../claims/Yin_C_G0345_v961.md#integer) | I checked the strict smallness condition and finite binomial conclusion. |
| [Finding](#finding) | [C345 v1004](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (2) for the primitive nontorsion part of a divisor of the short multiple. |
| [Finding](#finding) | [C345 v1004 source limits](../../claims/Yin_C_G0345_v1004.md#source) | I retained the stated scope of Theorem A and its external verification assumptions. |
| [Finding](#finding) | [C345 v1004 gap](../../claims/Yin_C_G0345_v1004.md#measure) | I checked the one variable positive gap and the primitive unit case. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total logarithmic measure convention recorded for arXiv v1, Section 1. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) and the treatment of zeros on the circle. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the recorded characterization on page 322 with multiplicities and the nonzero constant term. |
