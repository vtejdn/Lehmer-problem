---
author: Yin
---

# Independent review of the pole proportion bound in C904 v311

## Finding

At 2026-12-30T11:26 UTC I found **no mathematical gap** in the complete working [C904 v311](../../claims/Yin_C_G0904_v311.md#statement) at SHA-256 `C199734E4D0FB650D5628ECEED9AAF07D3F181D92B53622C578119BA02E88D23`.
The finding covers (1)–(15), the intervening assertions, the shrinking sequence implications and the moving pole example at the input scopes below.
Sheng Yin is the human author of this record.
I reviewed the proof as a delegated Codex agent in a fresh isolated context with no role in its development or repair.
I received the fixed input, questions for scrutiny, Task context and startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, without proposer dialogue or defenses.
I then checked the applicable fixed decisions, earlier findings and local source evidence.
This is an intermediate proof review and supplies no Task verdict.

### Heights and the common support

Removing the lowest monomial leaves a polynomial nonzero at the center and preserves the boundary modulus.
Jensen's formula then gives the stated total measure with the leading coefficient and multiplicities, including integrable logarithms at circle zeros.
The joint logarithm is bounded below almost everywhere by $\log|R|$ and above by a finite constant at each embedding.
Primitivity gives a unit coefficient of $R$ at every finite prime, so $T(F,R)\ge m(R)\ge0$ even for a pair with common factors.
The specified prime weights give the logarithm of the inverse ideal norm of the principal fractional ideal of a nonzero scalar, cancelling the sum over all its complex embeddings.
On field extension each embedding repeats by the relative degree and the sum of ramification indices times residue degrees above each prime gives the same multiplier.
This proves the required scalar and field invariances without a coprimality hypothesis.

A pole on $\Omega$ in (1) forces a zero of $R$, hence divisibility by the primitive minimal polynomial $P$ up to shift and sign.
The union over embeddings of the nontorsion pole sets lies among the roots of $R$ and is Galois stable.
Transitivity therefore puts all of $\Omega$ in this union and gives the asserted primitive squarefree $R_0$.

For (4) the common monomial shift preserves the height.
Division by the analytic denominator in C904 v284 bounds each of the two Taylor square sums by one, so the averaged mass qualifies for C147 v310 (2).
Taking $\tau=c e^{-4H}$ bounds both $n$ and $\log(2L)$ by an absolute multiple of $e^{4H}$ with a fixed sufficiently small $c$.
The first independent rows are chosen before division, so at rank $p$ every maximal minor acquires the factor $e^{-pL_\sigma}$ by triangularity.
At full rank the product formula gives a mean log determinant of at least $-2sH$ after division.
At least $s$ rows lie outside $S$, and the sum of the mean squared norms of any $s$ such rows is at most $C\tau s$.
Using the bound two on each remaining mean and concavity gives at most $-2sH+(s/2)\log(2Cc)$, a contradiction for $2Cc<1$.
The signed minors of a column basis and one additional column thus give a relation over $k$ of joint height at most $pT(F,R)\le2sH$.
Distinct shifts of either single nonzero polynomial are independent, so both entries occur.
Counting the box bounds $s$, and a singleton image would force a constant quotient, excluding $g=0$.

### Order vectors and the two samples

In the finite splitting field every embedding extends by adjoining images of successive generators and using normality.
For each fixed $x\in\Omega$ the fibers of $\sigma\mapsto\sigma^{-1}x$ have equal cardinality.
Conjugating the order at that preimage gives the order at $x$, so each $E_x$ has probability at least $\rho$ even when $k$ is nonnormal.
The identity $FV=RU$ gives the signed difference with the denominator order first.

At a nonzero point of order $m$ the first nonvanishing Euler derivative has value $x^m m! A(x)$ for the local unit $A$, including $m=0$.
In the product indexed by $r$ every factor is nonzero at $x_r$.
For any different $r'$ of at least the same total, some coordinate of $r'$ strictly exceeds the corresponding one of $r$.
This gives a zero at $x_{r'}$, also for ties, hence an invertible triangular evaluation matrix.
Differentiation adds no exponents and the product uses exactly $2t$ factors, so the common support is in the image of the radius $2tL$ box translated by $2ta$.
Its size bounds the number of independent products by $(4tL+1)^n$ even with collisions.
Repeated draws give repeated pairs of coordinates, and each position is read by comparing its two orders, including at common zeros.
This proves (5) for the full list of positions.

Choosing one missed point as a function of the first sample leaves the conditional second count binomial with parameters $B,p$.
Fewer than $\rho B/2$ hits require a deviation of at least $Bp/2$, of probability at most $4(1-p)/(Bp)\le1/2$ since $\rho B\ge32nD$.
This accounts for the leading factor two in (7).
Uniformly splitting the pooled independent draws preserves the joint count law.
For a fixed trace of size $k_0$ the chance that all its positions lie in the second half is zero above $B$ and otherwise equals $\binom{B}{k_0}/\binom{2B}{k_0}\le2^{-k_0}$.
This calculation distinguishes equal draws at different positions.
Only traces of size at least $\rho B/2$ can witness the event, and (5) with $t=2B$ bounds their number.

Here $D\ge\log64>4$ and the ceiling in (6) gives $B\le33nD/\rho$.
Thus $8BL+1\le9BL\le(297/64)De^D\le e^{2D}$ since $e^D/D$ increases above four and $e^4>20$.
The resulting bound $2\exp((2-16\log2)nD)$ is strictly below one.
Deleting repeats from a successful first sample preserves the cover, which is nonempty since $d\ge1$.
At fixed $H$ we have $B\ll_H\rho^{-1}\log(2/\rho)$, and for $\rho=1$ the identity alone suffices.

### Conjugation and coefficient costs

The leading polar coefficient at order $q_x$ has at least one nonzero term and distinct powers of the parameter for distinct indices.
There are at most $d(b-1)$ forbidden values, including none for $b=1$.
A root of unity outside this finite set gives (8) by common denominators and guarantees that both numerators are nonzero.
Every automorphism of the enlarged normal field transports the entire chosen sum, including the scalar, so the order of the pole at $x$ is $q_{\tau^{-1}x}$.
At other points the order of a pole of a sum cannot exceed the largest order among its summands.
In particular a point where every initial pole has disappeared remains regular.

Subtracting $\log|R|$ almost everywhere gives the archimedean part of $T(F_*,R)-m(R)$.
The triangle inequality costs $\log b$ plus the sum of the individual positive logarithms.
At finite primes the coefficient maxima truncated below at one multiply as an upper bound because every conjugate of the scalar is a unit.
Conjugation permutes all places with their weights, giving $T(F_*,R)-m(R)\le\log b+b(H-m(R))$ as in (9).
For fixed $H,\rho$ this permits C904 v309 (8) for the product with maximum multiplicities.
The squarefree conclusion uses the separate selection in (13).

Each term of (8) for the new presentation uses $b$ entries from the same support, so addition of their box coordinates needs radius $bL$ in dimension $n$.
For each coefficient of each product at infinity there are at most $s^b$ choices with size bounded by the product of the joint local maxima.
The sum costs a further factor at most $b$.
At finite places both counting factors disappear by the ultrametric inequality, including when exponents coincide.
Averaging gives (10) with $b$ copies of the bound $2sH$ and no degree factor.

### Descent and vanished poles

Restricting to either nonzero coefficient vector can only decrease each local maximum.
For its conjugate span of dimension $p\le l\le M$, projection onto the pivot columns is bijective and commutes with the Galois action.
The inverse images of the rational coordinate vectors are fixed, giving rational rows.
The maximal minors have joint height at most $pH_1+\log(p!)$ by the determinant expansion, with the factorial only at infinity.
Multiplying each normalized row by the pivot determinant gives signed minors and zeros, so scalar invariance and restriction give the same bound on each row.
Primitive integral representatives have finite maxima one and length at most $l$ times their largest absolute coefficient.
This proves (11), also for a single pivot, and preserves both spans separately.

Vanishing to order at least $j$ is linear after adjoining the point, so the minimum order is unchanged on passing between generating lists.
At $x\in\Omega$ choose a conjugate minimizing the denominator order.
Its numerator order is at least $u(x)$ and the difference is at least one.
At any nontorsion $y$ choose instead a conjugate minimizing the numerator order.
Its denominator order is at most $u(y)+p_{\max}(y)$ and at least $v(y)$.
These are exactly (12), allowing unrelated minimizers and arbitrary common zeros.
In particular $p_{\max}(y)=0$ implies $v(y)\le u(y)$ even if every denominator row vanishes there.

### Complete classes and uniform bounds

One preimage per distinct exponent after subtracting $ba$ recovers every row exactly at $g$, with specialized lengths unchanged and orders unchanged away from zero.
For C147 v303 (2) the list is finite, all specializations are nonzero, the integer radius is $bL$ and the logarithmic length bound is $H_0$.
The indicator of $v>u$ depends only on the concatenated order vector, vanishes on the zero vector and is positive on a realized class by (12).
Thus (13) has no factor for the number of rows or classes.
The selected points form whole rational orbits by integrality of the rows.
Simplicity of the selected roots and inclusion give rational divisibility in $P\mid D_*\mid R_0\mid R$ after shifting.
Writing a rational quotient as a scalar times a primitive integral polynomial, primitivity of the product forces the scalar to be integral.
Additivity and nonnegativity give the claimed measure inequalities.
If $P$ is the only nontorsion factor then $R_0$ is its positive leading associate regardless of multiplicity.

Since $b,s\le M$, the terms in $H_1$ sum to at most $\log M+2M^2H+M\log M\le4M^2(1+H)$.
Using $\log(M!)\le M\log M$ then gives $H_0\le6M^3(1+H)$ and $1+H_0\le7M^3(1+H)$.
One factor $n$ comes from $\log M=n\log(2bL+1)$ and the other from the prefactor in $Z$.
Consequently $Z\ll n^2\log(2bL)+n\log(2n(1+H))$.
For $q=\log(1/\rho)\ge0$, (4) gives $D\ll e^{4H}+q\le e^{4H}(1+q)$ up to an absolute constant.
Hence $\log b\le\log(33n)+q+\log D\ll1+H+q$, giving $Z\le CY$ for an absolute $C\ge1$ as in (14).
The derivative of $\log(2+t)/t$ has the sign of $t/(2+t)-\log(2+t)$, negative since the opposite difference starts at $\log 2$ and increases.
Evaluating at $CY$ loses at most a factor $C^3$ after cubing.
This proves (2), and $1+q\le Y\le e^{12H}(1+q)$ gives (3).

### Consequences and limits

For $\rho\ge\rho_0>0$ the parameter $Y$ lies between $e^{12H}$ and $(1+\log(1/\rho_0))e^{12H}$, yielding the stated $(1+H)^3 e^{-36H}$ dependence.
For $\mu=m(R_0)\to0$ the first inversion of (2) gives $Y\gg\mu^{-1/3}$ and thus $\log(2+Y)\gg\log(1/\mu)$ uniformly for small $\mu$.
Substituting this back and dividing by $e^{8H}$ gives (15), with the subtraction $e^{4H}$.
At fixed height the growing term absorbs that subtraction, proving the exponential upper bound on the actual proportion.

The coefficient bound $2\binom ji$ at measure at most $\log2$ gives finiteness at each bounded degree.
Failure of the full gap therefore forces infinitely many strict decreases with the positive minima tending to zero.
Below $\log2$ the leading coefficient has absolute value one, and removing a zero root or taking a positive measure factor of a reducible minimizer would contradict strict decrease.
After a sign change these records qualify as $P$ since an irreducible monic polynomial with a torsion root has measure zero.
For $R=PC$ with cyclotomic $C$, any nonempty retained portion forces $R_0=P$.
The proposed little-$o$ condition on a subsequence of every shrinking sequence contradicts (15) at bounded height.
With other factors one can invert (2) directly with $m(R)\to0^+$ in place of $\mu$.

In the example monic division gives integral coefficients over the number field and all finite contributions vanish.
Separability gives one distinct pole per embedding, so precisely $d$ conjugates are needed and each point is missed somewhere for $d>1$.
For $a=\sigma\alpha$, the integral of $\log^+(1/|z-a|)$ is at most $\log(1+|a|)-\log^+|a|\le\log2$ by Jensen's formula and the triangle inequality.
A singularity on the circle is integrable.
At $\rho=1/d$ the fixed height bound tends to zero since $\log(2+\log d)/(1+\log d)\to0$.
A selected class can contain several rational orbits, and the proof gives a bound for their product.
Applying this sufficient condition still requires a construction on arbitrary shrinking records.

### Source evidence

The mathematical texts of C904 v309 and C147 v303 through their last prose newlines match the hashes in R2861 and R2544 respectively.
I used their independent coverage of the common box, rational rows, order minima and simultaneous lower bound at those fixed interfaces.
The bounded length theorem used elsewhere in C904 v309 plays no role here.
I checked the selected decisions of the six fixed input Claims and the local source inspections listed below.
My review uses those inputs at their stated interfaces and excludes a fresh audit of the original publications and all upstream proofs.
Hay59's centered formula and boundary argument supply the real log modulus despite the display issue documented in U001.
I accept that formula, the finite splitting field facts in Mil22 and the primitive product lemma in Hun74 at the cited scopes.
The HW87 inspection supports attribution of the two sampling steps to Lemmas 3.4 and 3.5 on pages 135–136.
The pattern count and all probability bounds are proved internally.
I found no outstanding source issue for these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v311.md#origin) | I checked how full survival in v309 differs from survival on a proportion of one rational orbit. |
| [Finding](#finding) | [Proportion bound](../../claims/Yin_C_G0904_v311.md#statement) | I checked the normalization, (1)–(3), both primitive products and the unrestricted parameters. |
| [Finding](#finding) | [Common presentation](../../claims/Yin_C_G0904_v311.md#box) | I checked (4), the extension of embeddings and the uniform probability of each pole event. |
| [Finding](#finding) | [Order vectors](../../claims/Yin_C_G0904_v311.md#patterns) | I checked (5) for repeated positions, ties, high orders and shared zeros. |
| [Finding](#finding) | [Two samples](../../claims/Yin_C_G0904_v311.md#sampling) | I checked (6)–(7), conditioning, pooling, the ceiling, deletion of repeats and both size consequences. |
| [Finding](#finding) | [Linear combination](../../claims/Yin_C_G0904_v311.md#sum) | I checked (8)–(9), avoidance at every root, conjugation of the scalar and both local height estimates. |
| [Finding](#finding) | [Product support](../../claims/Yin_C_G0904_v311.md#product) | I checked the original dimension, the radius and the joint coefficient cost in (10). |
| [Finding](#finding) | [Pivot rows](../../claims/Yin_C_G0904_v311.md#pivots) | I checked rationality, primitive normalization, (11)–(12) and the exclusion of vanished poles. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0904_v311.md#bound) | I checked the lift, integral divisibility, (13)–(14), both dimension factors and the deduction of (2)–(3). |
| [Finding](#finding) | [Shrinking sequences](../../claims/Yin_C_G0904_v311.md#records) | I checked (15), its uniformity and both sufficient conditions with their respective measures. |
| [Finding](#finding) | [Moving pole](../../claims/Yin_C_G0904_v311.md#limits) | I checked the exact cover size, the joint height integral, the decaying bound and the limit of selection by classes. |
| [Finding](#finding) | [C904 v309 heights](../../claims/Yin_C_G0904_v309.md#statement) | I used the two height conventions on the given Laurent pair. |
| [Finding](#finding) | [C904 v309 poles](../../claims/Yin_C_G0904_v309.md#orders) | I checked the positive minimum hypothesis and the product with maximum multiplicities in (8). |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common shifts and rank contradiction with the actual height bound. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5)–(6) for the two separate nonzero coefficient vectors. |
| [Finding](#finding) | [C904 v309 minima](../../claims/Yin_C_G0904_v309.md#minima) | I checked the order comparisons with common factors that vary with the embedding. |
| [Finding](#finding) | [C904 v309 classes](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the scope of the quantitative pole estimate and its independence from the bounded length theorem. |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the local weights, scalar invariance and field extension factors in the height convention. |
| [Finding](#finding) | [C904 v284 heights](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) for a pair that may have common factors. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked triangular division and both minor estimates (4)–(5) for a common set of rows. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked how signed minors yield both entries of the relation with the stated height. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for the averaged mass and every permitted choice of retained indices. |
| [Finding](#finding) | [C147 v310 radius](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked the positive integer radius and translation into nonnegative indices. |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I checked (2) for a finite joint list and a positive weight on a realized nonzero class. |
| [Finding](#finding) | [C147 v303 lower bound](../../claims/Yin_C_G0147_v303.md#iteration) | I checked the scope of the uniform estimate for complete classes without a list size cost. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and passage from failure of the full gap to irreducible nontorsion strict records. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I verified the reviewed text and coverage of the v309 presentation, pivots, minima and quantitative pole bound. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I verified the reviewed text and coverage of arbitrary finite lists and realized class selections in C147 v303. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, formula (1.2) and the treatment of zeros on the circle after monomial removal. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked Propositions 2.7 and 3.2, Theorem 3.10 and Remark 3.14 for the normal field, fixed field and root orbit. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 over the integers and its use for integral quotients after shifting. |
| [Finding](#finding) | [HW87](../literature/HW87/readme.md#two-samples) | I checked the attribution of the second independent sample and the random partition of positions in draws with replacement. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total logarithmic measure used in the conditional consequence. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the context of the question. |
| [Finding](#finding) | [Pencil question](../../strategies/Yin_S_G0068.md#mechanism) | I identified the three directions in the cited pencil problem as motivation only. |
