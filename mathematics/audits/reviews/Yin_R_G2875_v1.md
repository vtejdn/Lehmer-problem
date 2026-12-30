---
author: Yin
---

# Independent review of simultaneous tests, whole blocks and heights under composition

## Finding

At 2026-12-30T12:11 UTC I found **no mathematical gap** in the full statement and proof of [C904 v313](../../claims/Yin_C_G0904_v313.md#statement) at the input scopes below.
I reviewed the entire working file with SHA-256 `8624FF76CEF8840A1AC985B7B0C52EE7DA675FB5703A707C5596AAC4F4E07974`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, review questions, Task context and startup facts.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories and selectors withheld.
I then checked the relevant decisions, source evidence and earlier findings at the interfaces used here.
I used no development dialogue or author defenses.
This intermediate review makes no Task assessment.

### Records and heights

The constant two and the coefficient bound $2\binom ji$ at that ceiling in degree $j$ give attainment and force $d\to\infty$ on a shrinking sequence.
Below $\log 2$ a strict drop excludes nonunit leading or constant coefficients, a removable zero and a positive measure factor of smaller degree.
Smyth's strict threshold gives reciprocity eventually, and positive measure and irreducibility exclude torsion roots.
For $E=\mathbb Q(x)$ and $F=\mathbb Q(x^n)$, all extensions of a given embedding of $F$ give $x$ the same modulus.
Consequently the unit $y=N_{E/F}x$ satisfies $\mu=[F:\mathbb Q(y)]m(y)$, where $m(y)$ is the total measure of its minimal polynomial.
A proper degree drop contradicts strictness, even at equality of measures.
Thus distinct roots have nontorsion quotient and the inverse labels each contain two roots of height $h=\mu/d$.

C995 v1 at ceiling and auxiliary degree one gives $u\ll(\log(3d))^{36}$ and hence $b=d/(2u)\ge d^{2/3}$ eventually.
In the oriented case the supported cycles respect the chosen halves.
In the other case the fourth power of a lift of a three-cycle fixes all other roots and has sign product one on the cycle, so even flips remove its remaining signs.
Disjoint supports give the product action on $L$.
There is no bound on the degree of the field of the tested coefficients.

For a prime over $p$, multiplying $-\operatorname{ord}_{\mathfrak p}(a)\log p/e$ by $ef$ gives precisely the logarithm in (1), including for fractional coefficients.
Under extension the relative products of ramification index and residue degree sum to the extension degree, which is also the number of extensions of each complex embedding.
The scalar product formula follows by division in the ideal norm identity.
After rescaling each factor by a maximal coefficient, its reduction is nonzero in the residue Laurent ring, a domain.
This proves multiplicativity in either dimension and makes the quotient norm intrinsic.
Its logarithm scales by a positive local degree under extension, preserving (2).

The positive part of the logarithm is bounded on the torus.
Jensen on almost every slice bounds the mean below by the log modulus of the leading coefficient, whose logarithm is integrable in the remaining variable.
This justifies integration in either order, including circle zeros.
Iteration bounds the mean below by the logarithm of one fixed extreme coefficient at every embedding.
The finite maxima dominate that same coefficient, so the product formula gives $\mathcal M\ge0$.
Additivity and division by the denominator in the local maxima give (7) even with common zeros.
Removing a common factor subtracts its $\mathcal M$, and Laurent units have zero cost.
Coprimality in one variable survives extension by a Bézout identity.
The two cross products for a sum cost at most the product of the pair maxima times two at infinity and times one at finite primes.
A power of $X$ costs nothing, and for $z\in\Omega$ each factor $X-z$ or its reciprocal has finite norm one and pair height at most $\log 2+h$.

### Simultaneous tests and orders

For the single fixed column $a$, rank over $L$ agrees with rank over $K$ by minors.
The span of all annihilating rows therefore has an $L$-basis of at most $n-1$ such rows, even for an infinite collection.
The union $J$ of their tuple labels has size at most $r(n-1)$.
Its pointwise stabilizer fixes the basis rows and preserves their span semilinearly.
No automorphism of the coefficient field fixing $a$ is needed.

In each block at least $rn+2$ labels remain outside $J$.
Within each block the prescribed bijection between two placements in the same orbit avoiding $J$ extends to a permutation fixing $J$, with two unused target labels available to adjust parity.
Thus a vanishing at one such placement places all unmarked rows of that map in the annihilating span.
A basis for the entire orbit of this map occupies at most $rn$ labels.
One simultaneous permutation can send them outside $J$, this time allowing $J$ to move.
The image basis still has full rank by the image of a nonzero minor and lies in the same row space by equivariance.
This proves (3) on the full orbit, including marked placements, with the zero space immediate.

The common shift of the original pair preserves its height.
The common box of C904 v309 applies before cancellation over the given number field.
The averaged Taylor mass is at most two, and $\tau=c e^{-4H}$ makes the determinant upper bound at full rank strictly smaller than its lower bound by the choice $2Cc<1$ in that argument.
This includes $H=0$.
Since the shifts are distinct and the entries are nonzero, both parts of the relation are nonzero and supported on one set of size at most $s(H)$ with $\log(2s)\ll e^{8H}$.

The joint column for $U,V$ has at most $2s$ entries, so $b\ge4s+1$ suffices for all the single-label tests at once.
The binomial expansion at a nonzero center also holds for negative integral exponents.
Each Laurent germ has a lower order bound of its own, making each convolution finite without any uniform bound on the pole orders.
The stabilizer fixes $(L^\Gamma)(z)$, so the example transports consistently.
All coefficients of $U-g_zV$ and of $V$ give equivariant rows.
For each test the zero pattern is constant off the same at most $2s-1$ labels.
Subtracting the finite denominator order gives the intrinsic order of $f-g_z$, including infinite order for an identical germ.
This conclusion survives common factors.
At marked placements the universal implication concerns the linear tests, and division still requires the actual denominator order.
The exceptional set in (3) is for a fixed column.

Using the two separate columns bounds the union for signed orders by $2s-2$ labels over all halves.
For a row with $a_0$ terms the Euler derivatives of orders zero through $a_0-1$ give the Vandermonde determinant times the nonzero product of the powers of the center.
Each order is between zero and $a_0-1$, giving $|p|\le s-1$ also at exceptions.
Multiplication by $(X-z)^{p-p_0}$ changes the signed order to $p-(p-p_0)=p_0$, including at zeros.
At most $4s-4$ roots each require at most $2(s-1)$ factors.
Applying the factors to the appropriate entries of the original pair proves (9) with unchanged finite quotient norms.

### Inversion and integrality

The strict inequality on $q$ leaves a pole on an unmarked label, so some half has positive corrected order.
Inversion is unramified at these points.
Unequal orders with positive maximum leave the larger pole, and equal positive orders forbid at most one $j$ per root since the values $z^{2j}$ are distinct.
The $d+1$ choices therefore leave one common $j$.
The sum has a pole, is invariant under inversion and has order on each included block equal to the larger unmarked signed order of its halves.
This bounds $m_*$ by the original maximum and preserves simplicity when imposed.
There are no new nonzero nontorsion poles.
Writing the invariant function as $a(t)+Xb(t)$ forces $b(t)=0$, and $1-X^{-2}$ never vanishes on $\Omega$.
The two points over each trace are inverse partners, so the orders descend unchanged.

The sum costs at most twice (9) plus $\log 2$, giving exactly (4).
Both summands have the same finite norm, so the ultrametric bound preserves (2) prime by prime.
For each torsion order the chosen power of $X^a-1$ clears all poles of that order since its roots are simple.
The denominator $P^{m_*}C$ now leaves only a possible finite pole at zero in the numerator, hence a Laurent polynomial.
The clearing denominator has finite norm one and $\mathcal M=m_*\mu$.
For any monic integral clearing denominator, the numerator norm equals the quotient norm, so (2) is exactly integrality of that numerator.
The integral pair $1,2(X-z)$ illustrates the failure of (2) when the denominator norm is less than one.
By (7) the replacement costs at most $m_*\mu$ above the reduced height.

For one fixed $H$ along the given subsequence both thresholds eventually hold when $q\to\infty$.
Since $h\le1$ and $m_*\mu\le s(H)-1$, the new height bound is uniform.
Conversely one included block supplies at least $b\to\infty$ labels.
These arguments work with either additional restriction or both together.
Mere unboundedness of $q$ allows passage to a further subsequence.
Neither the original field nor the original principal parts are prescribed in this equivalence.

### Composition and the two independent variables

The extreme coefficients of $D$ are one and a unit, and all coefficients are integral.
The root formula averaged over embeddings gives $\mathcal M(D)=Nh=m_0$, independently of $k$.
Since $N>0$, substitution at $D$ preserves nonconstancy and a polynomial Bézout identity for $A,B_0$ proves coprimality after substitution.
The factor $D^\ell$ of $B_0(D)$ contributes $\ell m_0$ with nonnegative remaining cost.
At each occupied $\beta$ the residual denominator factor and numerator are nonzero, giving exact order $\ell e_\beta$.

The alternating difference $F(X)G(Y)-F(Y)G(X)$ is nonzero and contains $D(X)-D(Y)$ by polynomial division before substitution.
At infinity the product of the pair maxima in the two independent variables incurs just a factor two.
At a finite prime the coefficient maximum is bounded by the square of the pair maximum.
Additivity and nonnegativity on the quotient give (11) for the reduced height.
In particular $D(X)-D(Y)$ itself has finite norm one, since an extreme coefficient at a nonzero exponent survives on a pure $X$ term and is a unit.
Thus its archimedean mean in the integrated form of (12) equals its full $\mathcal M$.

With $v=\max(|k|,|k+N|)\ge1$, clearing negative powers gives reduced degree $\max(k+N,0)-\min(k,0)\le2v$.
The invertible operation subtracting $a$ times the denominator from the numerator preserves both coprimality and the maximum degree.
C979 v13 (5) applies to both rational inputs at scale $2v$, including cancellation of an extreme constant and zeros on the circle.
Indeed removing the power at zero leaves total absolute multiplicity at most $4v$ and a removed exponent of modulus at most $2v$.
The signed radial groups in R2842 bound the positive logarithm at this scale independently of $a$.
This estimate uses neither initial agreement at zero nor a degree bound on the outer map.

For $a\ne0$, the difference of the logarithmic derivatives has mean log modulus $\log|a|+m(\partial D)-m(D)-m(D-a)$, bounded above by $\log(4v)+2K_0$.
The extreme coefficient of $\partial D$ has modulus $v|c|$, canceling the scale loss by Jensen, with inversion for a lower extreme.
For $|a|\le1$ the same nonzero exponent survives in $D-a$, and $m(D)\ge0$ at every embedding.
This proves (12) including $a=0$.
Integrating at $a=D(Y)$ and averaging kills $\log|c|$ by the unit norm.
The resulting bound and (11) give $C_0=\log 8+2K_0$ in (5), and $\ell m_0\le T(R(D))$ with $\ell\ge1$ absorbs $m_0$.

### Permutation estimates and limits

The integral against the first cosine for one linear factor is $-e^{-|\log\rho|}\cos\phi/2$ for a root $\rho e^{i\phi}$.
The radially damped series converges in $L^2$ also at $\rho=1$ by square summability and identification off the singularity.
Inversion preserves this coefficient and the monomial contributes zero.
The integral of the absolute logarithm dominates the absolute cosine integral, giving (14) with the factor $1/2$.

For $j=1,2$ the supported alternating group has an orbit of $b$ distinct powers of each representative over its fixed field.
Their height is $jh$, and uniform restriction of embeddings gives the mean in C981 v2 (3).
The mean square of the first phase average tends to zero and the second phase average tends to zero in mean absolute value, uniformly over blocks.
Thus the expected variance of the real parts tends to $1/2$.
The expected absolute log modulus of each unit is $2h$, so replacing the real parts by $Y_i$ costs at most $4h$ in each of the two squared terms of (15).

Right multiplication of the uniform automorphism by the independent block permutation preserves its law.
Conditionally on the automorphism, the centered block sums are independent with zero means and $\mathbb E_\pi|Z|\le2\mathbb E_\pi|S|$.
For $b\ge6$ two unused targets correct parity for up to four distinct images.
The diagonal and off-diagonal weights $s_2,-s_2$ give exactly $b/(b-1)$ times $s_2$ times the empirical variance.
Averaging therefore gives an absolute lower bound proportional to $V=\sum_i c_i^2$ without requiring simultaneous concentration over the blocks.

For the fourth moment the patterns $4,31,22$ contribute weight sums $s_4,-4s_4,3(s_2^2-s_4)$.
Fixing the doubled index $i$ leaves the ordered distinct sum $2c_i^2-s_2$, giving $6(2s_4-s_2^2)$ for the fourth pattern.
Subtracting these from $s_1^4=0$ gives $3s_2^2-6s_4$ for four distinct indices.
The common conditional expectation within each pattern has modulus at most one, so $s_4\le s_2^2$ gives the block bound.
Only fourth moments and paired second moments survive across blocks, giving $\mathbb E Z^4\ll V^2$.
Hölder gives $\mathbb E|Z|\gg\sqrt V$ for $V>0$, and the zero case is immediate.
Together with right invariance and centering, (14) gives $2T(1,D)-m_0\gg\sqrt V$, so (5) gives $T(R(D))+1\gg\sqrt V$.
Each positive and zero weight pair contributes at least one to the squared differences, giving the second inequality and the stated consequence for $q_D=o(b)$.

Constant weights within each block give $V=0$.
For $q_D$ simple factors at distinct labels with $k=0$, the integral pair $(\partial D,D)$ has finite maximum one and simple poles since the roots are nonzero.
Using (7) and the derivative estimate at scale $q_D$ gives $q_Dh+\log q_D+O(1)=o(\sqrt{q_D})$ as $q_D\to\infty$ with $q_D=o(b)$.
Thus the composition lower bound does not extend to general numerators.

The equivalence and estimates precede the extra selection in C904 v310.
If the unrestricted gap fails, that result supplies a shrinking selected sequence and bounds the number of pole labels there at any fixed height under the pole confinement hypothesis.
Either existence assertion on a subsequence of every such sequence would contradict that bound.
Even if $R(D)$ has other poles, (5) supplies the confined pair $(1,D)$ when the composed heights stay bounded, with precisely $q_D$ occupied labels.
Constructing an integral numerator with uniformly bounded joint height and growing pole count remains open here.

### Source evidence

I found the recorded source evidence sufficient at the stated interfaces.
Den09 supplies the total measure convention and Smy08 supplies the degree divisor in absolute height.
The centered formula and proof in Hay59 cover boundary zeros after monomial shifts and reversal as needed.
The BGH21 normalization counts integer ideal orders, and the Mil22 statement check covers the finite Galois action in characteristic zero.
I used the recorded inspections without a new audit of the original publications.
As noted in R2842, the reference in C979 v13 points to the weights in C917 v94 at `#real-weights`, and estimate (7) appears at `#green`.
I checked the estimate at its actual location.
The eleven directly cited Claim bodies through their final prose newlines match the digests in the corresponding reviews bound below.
I checked the selected decisions and relevant passages at those uses without re-auditing all upstream results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v313 statement](../../claims/Yin_C_G0904_v313.md#statement) | I checked all hypotheses, quantifiers, normalizations, inequalities (3)–(6) and variants of the equivalence. |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0904_v313.md#origin) | I checked the relation to the earlier pole count and the distinction between the two constructions. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0904_v313.md#places) | I checked extension, integrability, finite multiplicativity, cancellation and the costs in (7)–(8). |
| [Finding](#finding) | [Vanishing rows](../../claims/Yin_C_G0904_v313.md#rows) | I checked both basis transports and the common exceptional set for arbitrary collections. |
| [Finding](#finding) | [Laurent tests](../../claims/Yin_C_G0904_v313.md#germs) | I checked the joint column, equivariance, infinite orders and the effect of common zeros. |
| [Finding](#finding) | [Signed orders](../../claims/Yin_C_G0904_v313.md#orders) | I checked the separate exceptional sets, multiplicity bound, correction signs and cost in (9). |
| [Finding](#finding) | [Whole blocks](../../claims/Yin_C_G0904_v313.md#reciprocal) | I checked simultaneous noncancellation, descent to the trace, finite norms, clearing and both implications. |
| [Finding](#finding) | [Two variables](../../claims/Yin_C_G0904_v313.md#difference) | I checked reduced substitution, exact orders, the alternating difference and (10)–(11). |
| [Finding](#finding) | [Degree and scale](../../claims/Yin_C_G0904_v313.md#derivative) | I checked both extreme exponents, uniformity in the subtracted constant, (12) and the all-place average. |
| [Finding](#finding) | [Cosine coefficient](../../claims/Yin_C_G0904_v313.md#cosine) | I checked (13)–(15), including inversion, unit circle roots and uniformity over blocks. |
| [Finding](#finding) | [Permutation moments](../../claims/Yin_C_G0904_v313.md#moments) | I checked conditional centering, parity, all five patterns, interpolation and the count in (6). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v313.md#limits) | I checked the selected-record implication, constant weights and the logarithmic derivative example. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the unrestricted quantifiers solely for context. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, irreducibility, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#actions) | I checked the block size and the supported action on representatives and their inverses. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) for the given Laurent pair before removing common factors. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#statement) | I checked the coprime height convention, including symmetry under exchanging entries. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and scalar norm identity (16). |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I checked the finite weights and scalar invariance in (1). |
| [Finding](#finding) | [C904 v312](../../claims/Yin_C_G0904_v312.md#finite) | I checked the finite reduction argument for Laurent products. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#box) | I checked the shared support bound over arbitrary number fields at the given height. |
| [Finding](#finding) | [C979 v13](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked (5) for both rational inputs and for the final polynomial example. |
| [Finding](#finding) | [C981 v2 hypotheses](../../claims/Yin_C_G0981_v2.md#statement) | I checked the unit, quotient, height and permutation hypotheses. |
| [Finding](#finding) | [C981 v2 phases](../../claims/Yin_C_G0981_v2.md#phases) | I checked the first two phase means in (3) and the Fourier expansion for every radius. |
| [Finding](#finding) | [C904 v310 selection](../../claims/Yin_C_G0904_v310.md#statement) | I checked the selection, height, pole restrictions and uniform count in (1)–(2). |
| [Finding](#finding) | [C904 v310 existence](../../claims/Yin_C_G0904_v310.md#selection) | I checked the descent through smaller degrees under failure of the gap. |
| [Finding](#finding) | [C904 v310 evaluations](../../claims/Yin_C_G0904_v310.md#block) | I compared the earlier movement of a single evaluation vector with the simultaneous tests. |
| [Finding](#finding) | [C904 v310 implication](../../claims/Yin_C_G0904_v310.md#conclusion) | I checked the contradiction on a selected subsequence and its conditional scope. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Section 1 inspection on probability Haar measure, leading coefficients and integrability. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree normalization and local weights in the inspection of pages 322–327. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 used in the record reduction. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion between the two prime valuations on page 4. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR inspection of Part I, Section 1.2, pages 1–4, including the centered formula. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the 2022 book statements on splitting fields and the orbit description on page 46. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the review of the record reduction in C933 v35. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked the review of the pure lifts and size estimate in C995 v1. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the joint height and analytic division for C904 v284. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | I checked the coprime presentation and field independence for C904 v282. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I checked the valuation multiplicities in C904 v275. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I checked the scalar and extension formulas in C904 v279. |
| [Finding](#finding) | [R2870](Yin_R_G2870_v1.md#finding) | I checked the finite norm and cancellation evidence for C904 v312. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the determinant argument for the one-variable box in C904 v309. |
| [Finding](#finding) | [R2842](Yin_R_G2842_v1.md#finding) | I checked the arbitrary rational input, radial groups and location of the estimate used by C979 v13. |
| [Finding](#finding) | [R2697](Yin_R_G2697_v1.md#finding) | I checked the relative power orbits and boundary convergence used by C981 v2. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked the selection, movement and final conditional inference in C904 v310. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the partition and independent alternating factors in (1) used for the block action. |
| [Finding](#finding) | [C901 v150](../../claims/Yin_C_G0901_v150.md#statement) | I checked the unrestricted block estimate (2) at two roots per label. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the supported lifts in the oriented case and the availability of double flips. |
| [Finding](#finding) | [C904 v281](../../claims/Yin_C_G0904_v281.md#action) | I checked the fourth power and the correction of inversion signs. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked the triangular scaling and the lower bound (5) used for the sparse presentation. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked the mass hypothesis and the exterior sum in (1)–(2). |
| [Finding](#finding) | [C917 v94 weights](../../claims/Yin_C_G0917_v94.md#real-weights) | I checked the logarithmic derivative and the definition of its normalized integral. |
| [Finding](#finding) | [C917 v94 estimate](../../claims/Yin_C_G0917_v94.md#green) | I checked the five groups and the Jensen bound in (7). |
| [Finding](#finding) | [C917 v96](../../claims/Yin_C_G0917_v96.md#ranks) | I checked the arbitrary positive scale in the proof of (7). |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#phases) | I checked the relative phase estimate (3) at degree equal to the block size. |
| [Finding](#finding) | [C147 v16](../../claims/Yin_C_G0147_v16.md#sign) | I checked the radial damping justification for the circle logarithm. |
