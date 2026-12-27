---
author: Yin
---

# Independent review of the separation of top-face factors in C345 v1002

## Finding

At 2026-12-27T17:42 UTC I found that (3)–(5), (14) and (15) of [C345 v1002](../../claims/Yin_C_G0345_v1002.md#statement) follow under the stated hypotheses.
There is one incorrect finite-index bound in the [two-pole example](../../claims/Yin_C_G0345_v1002.md#example).
The projection of $U^2L/V$ contains an extra $2q/N_i$ that vanishes in the limit.
This is a local slip with no effect on the proof of (14).
The review concerns this intermediate result and makes no Task decision.

Sheng Yin is the human record author.
I reviewed the entire fixed working candidate as a Codex delegate in a fresh isolated context outside proof development and repair.
The SHA-256 of the entire file was `D9820F68502096A6EEAB1F2831F0FABDB286053128A3C96EE1BC7BB8C90F8A1F`.
I received the fixed input, the original question and the requested checks.
I formed my initial findings from the candidate and the relevant mathematical sections of its cited Claims with assessment histories and selectors withheld.
I then compared the relevant decisions, their selected findings and the cited local source evidence with the uses below.
I used no development dialogue, author defenses or prior verdict on v1002.

### The orbit and the change of equation

In the coordinate case the monomial division puts the top at projection zero and the bottom at $-w$.
The shift leaves the difference between the radial mean and the maximum projection times the parameter unchanged.
Condition (1) excludes collisions on the fixed support eventually.
Thus v997 applies to every indicated choice of nontorsion root, including roots of nonmonic factors.
Its (3) bounds $N_i h(\beta_i)$ and gives $W_i h(\beta_i)\to m(H)$.
The zero-measure exception there forces $m(H)>0$ on a sequence admitting these choices.
The height fraction in the text follows by dividing (4) by $W_i m(Q_{\beta_i})/d_i$.

Each place accounts for its local degree in the embedding sum, with both members of a complex pair counted.
Extension of the field preserves the weighted sum of functions of the local absolute values.
Disk membership can depend on the embedding, so the counts retain the original embeddings even when powers coincide.
The product formula gives $\langle |X_i|\rangle_i=2N_i h(\beta_i)$, and $h(U_i)=q_i h(\beta_i)=o(1)$.
The finite positive part is $N_i\log(\operatorname{lc}Q_{\beta_i})/d_i$.
Consequently $Y_i(T)$ equals the radial quantity $\mathcal M_i(T)-T$ of v997.
Its face limit gives (7), with the orbit limit first, and monotonicity supplies (5) for $g=1$.
Positive width excludes divisibility of any nonzero polynomial in $U$ by $H$, so genericity gives eventual nonvanishing of $g(U_i)$.

For nonconstant $g$, localization preserves the prime ideal of $H$ and the same width test makes $U$ transcendental in its function field $K$.
Extending $U$ to a transcendence basis leaves a fixed finite extension of $K_0$ since there are finitely many generators.
An irreducible divisor of $g$ keeps its multiplicity $m_0$ over the independent remaining variables.
The product of the roots of a monic degree $a$ factor of $T^n-g$ over $K_0$ has order $am_0/n$ there.
For prime $n>m_0$ integrality of this order forces $n\mid a$.
For any root $\tau$, the tower law then gives $n\mid [K:K_0][K(\tau):K]$.
Taking $n>[K:K_0]$ gives degree $n$ over $K$.
The free power basis embeds $S_n/(H)$ into that field extension.
The invertible rescaling of the $Z$ coordinates carries the prime ideal $(H)$ in $S_n$ to $(E_n)$.
This allows rationally irreducible $H$ with several geometric components and repeated roots of $g$.

### Determinant, support and projection

The rounded exponents in (8) are bounded below by $n(2c\eta-1)-\|a\|_1$ and above by $O(n)$ uniformly on the fixed lower support.
Thus the determinant exists over the integral Laurent ring before localization.
Modulo $g$ the positive powers of $\tau$ act by strictly triangular matrices, giving $D_n\equiv F^n\bmod g$.
Coprimality excludes every irreducible divisor of $g$ from $D_n$.
In the product over the distinct radical values the top is $F^n$, so primitivity of that polynomial gives primitivity of $D_n$.
Each lowest form is an invertible rescaling of the original lowest form times a nonzero scalar over a splitting field over $\mathbb Q(U)$.
Their product is nonzero and has projection $-nw$.

Each explicit $U$ or $Z$ exponent in the product is a sum of $n$ bounded integers.
Before reduction, replacing $\tau$ by $\zeta\tau$ permutes the factors for every $n$-th root of unity $\zeta$.
Hence every surviving radical exponent is a multiple of $n$ between zero and $O(n^2)$.
After reduction at most $O(n)$ copies of $g$ enter, giving width $O(n)$ also in $U$.

The adjugate puts $D_n$ in the prime contraction $I_n$, and multiplicativity gives $D_n\mid a^n$ for every $a\in I_n$.
Its positive width survives localization since the inverted elements have width zero.
Primality makes the contraction contain an irreducible divisor of $D_n$, and the divisibility of $a^n$ puts it inside the principal ideal of every such divisor.
Unique factorization makes them associates, and localization loses no factor by the congruence modulo $g$.
Reduction modulo each prime preserves nonzero products of primitive Laurent polynomials, so the scalar after taking the primitive representative is a sign.
Extreme forms multiply in every direction.
Thus the common factor $n/e_n$ in (9) gives
$$
\frac{m((G_n)_+)}{w_n}=\frac{m(F)}w,\qquad
\frac{\Delta_n}{w_n}\le \frac{C_1}w .
$$
This controls both ratios without a bound on the image multiplicity.

For fixed large prime $n$, evaluation at $(x_i',\tau_i)$ kills $E_n$ and therefore $G_n$.
If $G_n\nmid J$, inverting $g$ preserves this nondivisibility.
The inverse rescaling sends $J$ to a nonzero class modulo $H$ on the cover.
Multiplication by this class is invertible over the field above $K$, so its determinant remains nonzero modulo $H$.
Clearing a power of $g$ preserves that property.
Genericity of $x_i$ makes the resulting value eventually nonzero, and the product over the radical values then excludes vanishing on every branch.
The threshold can depend on $n$ and $J$.

The estimate $h(g(U_i))\le\log\ell(g)+\deg(g)h(U_i)$ bounds the new coordinate heights since $h(\tau_i)=h(g(U_i))/n$ and $\|p_n\|_\infty=O(n)$.
At every place $\log|\tau_i|_v=\log|g(U_i)|_v/n$.
Summing the two absolute errors from the direction and the rounding gives exactly the upper bound in (10), with the factor two from the product formula for each number.
The first term tends to zero and the second is $O(1/n)$ with a constant independent of $n$.
The scalars $s_{i,v}$ have finite support and their shifted positive parts sum to the same $L_i(t)$ in every radical field.
The general point estimate (13) of v997 applies to this fixed equation and these generic points of bounded coordinate heights.
At $\kappa=\sqrt n$ the denominator correction is relative $O(n^{-1/2})$, the term involving $t$ is $O(|t|/\sqrt n)$ and the error in direction costs $O(n^{-1/2})$.
For fixed $t,n$ the lower limit in $i$ precedes growth of the boxes in v997.
Only afterwards does $n$ tend to infinity through primes, proving the lower bound of (5).

### Localization and the two limits

For $X_i>0$ the lower terms have normalized projections at most $-\eta$ eventually, giving (11) by integrality at the finite places and a fixed coefficient sum at infinity.
The complex exterior region outside the disks has a positive lower bound for $|f|$ by growth at infinity and compactness on bounded closed subsets.
At a finite prime $|y|_p>1$ and primitivity give a term of modulus at least one.
Since $|f(y)|_p<1$, two maximal terms tie and the leading coefficient must be divisible by $p$.
Their nonzero rational coefficient ratio gives
$$
\log|y|_p\ge\frac{\log p}{\deg f},\qquad
X_i\ge\frac{N_i}{q_i}\frac{\log 2}{\deg f}.
$$
Hence these values diverge uniformly and their total normalized count is $O(q_i/N_i)$.
Factoring $f$ bounds it away from zero outside the exterior disks at the finitely many possible primes, since the distances to all other roots equal $|y|_p$.
This proves (12) even when a complex center lies on the circle.

On the disks for $g$ the lower bound on $|F|_p$ gives $X_i+c\log|g(y)|_p\le (1-c\eta)X_i+O(1)$ for positive $X_i$.
The coefficient is negative, so these terms disappear eventually at finite places and above a fixed threshold at infinity.
For nonpositive finite $X_i$ integrality suffices, and bounded upper $X_i$ at infinity gives a bounded upper $|y|$.
On the disks for $F$ the change is bounded, costing $O(q_i/N_i)$ at finite places and a fixed threshold shift at infinity.
These bounds give (13) with a constant independent of $T$.

Applying the lower estimate with $F=f_j$ for each $j$ gives $\liminf_i wB_{i,j}(T)\ge m(f_j)$ for fixed sufficiently large $T$.
Subtracting the other lower bounds from the limiting total leaves excess at most $\lim_i wY_i(T)-m(f)$, which tends to zero as $T\to\infty$.
This yields the absolute error in (3).
Summing over a group and taking $T=t-C_5$ in (13) gives the upper half of the limit in (5).
Arbitrary choices on every exceptional subsequence give the stated uniformity.

Without complex unit-circle roots in the chosen group, every counted embedding has $X_i\gg N_i/q_i$ by the disk conditions.
The total normalized count of these embeddings over places is therefore $O(q_i/N_i)$.
The distance to the center tends uniformly to zero by (11) and the positive lower bounds for the distances to the other roots, also for a repeated center.
The resulting logarithm error is $o(1)$ per counted embedding, so its scaled mean is $o(1)$ even after multiplication by $N_i/q_i$.
A fixed archimedean subtraction costs $O(Tq_i/N_i)$.
Using $W_i/N_i\to w$ gives (4) with each embedding counted once and the multiplicities retained in the measure.
For algebraic integers no finite $X_i$ is positive.

For primitive $b$ the unimodular substitution preserves every support pairing before renormalization and transports nonzero relations bijectively.
The new width and half the minimum drop are $w/a$ and $\eta/a$ for the limiting scale ratio $a$, so $ac>a/\eta$ is admissible.
The mean error between the new radial variable and $aX_i$ is $o(1)$ by the absolute first moment bound.
The positive part is Lipschitz, giving the original estimates after scaling both thresholds.
For $b=e b_0$, substitution by the $e$-th power preserves content, disjoint root sets and circle measure.
Localization for the lifted disks assigns every contributing embedding to the original group under this power map.
For (4) all counted points eventually lie in that range and the division of each center logarithm by $e$ cancels the division of $q_i$ by $e$.

### Lifting the rows and checking the two poles

The diagonal subsequence decides every fixed integral relation on the joint exponent list.
The subgroup of eventual equalities is saturated because the evaluations are integral, and its finite basis vanishes simultaneously on a tail.
The free quotient then gives eventual injectivity on each fixed support by testing its nonzero differences.
An entry evaluating to one is primitive.
For the added coordinate a fixed relation forces $q_i/\gcd(q_i,j_i)$ to divide its last coefficient, hence that coefficient vanishes and the old relation test applies.
A factorization of the linear graph would give a factor of width zero in $Y$ dividing both rows after a monomial shift.
Coprimality makes that factor a unit.

In the example $f=2U^2-11U+15$ gives both lengths $29$ eventually, and the reversal gives the stated reciprocity and endpoints.
A common nonzero root satisfies $f(\xi)f^*(\xi)=\xi^2$.
There are finitely many candidates, all off the circle since $|f|\ge6$ there, and each allows at most one $K$ by $\xi^K=-f^*(\xi)$.
Eventual injectivity would preserve the positive span of any fixed common Laurent nonunit of the lifts.
This proves coprimality, and the isolated coefficient of $V$ gives joint primitivity.

In line 432 of the reviewed file the claimed upper bound before passage to the limit fails, for example when $\epsilon=1/2$ and $K=M/2$.
The exact bounds are
$$
\epsilon qM/N_i\le qK/N_i\le(1-\epsilon)qM/N_i,\qquad
(\epsilon M+2)q/N_i\le q(M+2-K)/N_i\le((1-\epsilon)M+2)q/N_i .
$$
The basis evaluations are $O(M)$ and the fixed class of $M$ gives the reverse norm bound, so $N_i\asymp qM$.
Thus $2q/N_i\to0$, and both limiting projections are strictly between zero and $\gamma$.
The top is exactly $YL f(U)$, the width is $\gamma$ and the slow exponent is $q$.

On an exceptional subsequence v997 gives $Wm(Q)/d\to m(H)\ge m(f)=\log15$ with a fixed finite limit.
Boundedness of either quantity in (14) now bounds both.
As $q\to\infty$, the root formula in both orientations forces unit endpoints of $Q$.
This removes the possible finite contribution at $2$ even though $2U-5$ has an exterior root there.
Equation (4) gives $Wk_3/(qd)\to1$ and $Wk_{5/2}/(qd)\to\log5/\log(5/2)$.
The two counts are eventually positive bounded integers.
Their ratios lie in a finite set of rational numbers.
The required limit is irrational since $5^b2^a=5^a$ is impossible for positive integers $a,b$.
This proves both uniform divergences.

### Short rational maps

The field equality at $q$ gives the same equality at $t=\gcd(q,j)$ by inclusion.
Equation (1) of v208 forces the minimum length at $\alpha^q$ to diverge, so $B(\alpha^q)\ne0$ eventually.
At $\alpha^t$ the two distinct residue classes give a nonzero relation of length at most $L$, so $t$ stays bounded.
Conjugacy to the inverse and the length bound $2L^2$ on the difference of the reversed products give v994 (8).
A constant or signed monomial would force $\alpha^{j-mq}=\pm1$ for some integer $m$, impossible here.
Cross multiplication gives equal moduli of the reduced rows on the circle.
Coprimality gives a common rational polynomial multiplier from the reduced to the original pair.
Clearing its least denominator and reducing at any prime dividing that denominator contradicts joint primitivity, so the multiplier is integral.
Hence the joint height is $m(U)=m(V)\le\log(L/2)$.

After extracting fixed coefficient lists, joint lifting and cancellation preserve the ratio since every fixed nonzero canceled factor eventually specializes nontrivially.
Shifting both supports and restricting to their generated subgroup preserves coprimality since a nonunit there still has several terms in the larger lattice.
The union contains zero and spans a positive-dimensional real space.
The resulting graph specializes to a nonzero relation at $\alpha$ by cross multiplication and $V(\alpha^q)\ne0$.
Its term count is bounded on this subsequence, so v186 (1) gives $W_i\mu/d\gg1$.
Thus $W_i/q\to\infty$ and $\|b_i\|_\infty\to\infty$.
The last normalized component tends to zero, and the spanning property forces positive limiting width after extracting a direction.

A shared nontorsion zero of the specialized rows would give, on taking any $q$-th root, a nontorsion graph point satisfying the additional equation $a=0$.
The graph cannot divide $a$ by its $Y$-width, so v997 excludes an infinite sequence of such zeros.
Specialization preserves joint content by injectivity.
Removing the common monomial and the full common cyclotomic multiplicities leaves an integral jointly primitive coprime pair, hence the reduced pair up to sign.
The factor $C_i(z^q)$ has degree $o(W_i)$ by the cyclotomic assertion of v997 with multiplicities.
Disjoint residues and coprimality at zero give $\operatorname{span}(F)=qD+O(j)$.
It follows that $qD\sim W_i$ and $D\to\infty$.

The two relation tests give Lawton's hypothesis for the graph and the first row separately.
The removed factors have zero measure, so $m(F)\to m(H)$ and $m(U)\to m(a)$ on this subsequence.
The reversed-product identity lifts by injectivity on its fixed support, giving $|a|=|b|$ on the torus.
For almost every base point the linear polynomial in $Y$ has nonzero center value and its zero lies on the unit circle.
Jensen and logarithmic integrability give $m(H)=m(a)$.
The uniform factor formula of v997 now applies to every indicated factor of $F$, including $Q_\alpha$.
After shift and sign normalization the constant is either at least two or equal to one.
The first case gives $m(F)\ge\log2$.
In the second, the occupied residues differ by $\pm j$ modulo $q$, so v903 (1) applies with order $q/t\to\infty$.
A signed translate would make the reduced ratio a signed monomial, already excluded.

Bounded degree along a subsequence would force $\mu\to0$ there, contradicting coefficient finiteness at bounded degree and measure for nontorsion units.
Both power fields have degree $d$, so $P_j$ is monic irreducible with unit constant and $m(P_j)=j\mu=o(d)$.
The parameter $d/(1+\log(2d)+2j\mu)$ of v995 tends to infinity and the joint height is bounded.
Its (3) therefore gives $m(T_0)/d=m(U)+o(1)$ uniformly in the map degree.
Evaluation and primitivity give $P_q\mid T_0$, and subtracting one copy of measure $q\mu$ gives $(D-1)q\mu+o(d)$ for the complement.
Extraction from any putative exceptional sequence proves the uniform assertions in (15).
For the strict records in v996 the degree conditions hold for every positive power, inversion preserves the primitive cost, and (6) there gives a fixed joint length bound at bounded complementary cost.

### Evidence and limits

I checked the fixed conclusions against their selected decisions and the relevant findings listed below.
I read the argument of v997 through its two bounds and face limits, including the fixed-box kernel, and used its established inputs at the scope recorded in R2333.
For the other Claims I checked the indicated mathematical interfaces and reused the recorded reviews at those scopes.
I checked the current definition in v919 directly, including the positive content and the uniqueness up to sign, without assuming byte identity with the earlier candidate inspected in R1610.
C147 v154 supplies the precedent for treating the two rows together.
The diagonal lifting argument is given in v1002.

I accept the cited external inputs at the statement and applicability level from the local inspection evidence.
Den09 v1, §1, pp. 1–2, gives the logarithmic integral, and Smy08 v2, (1)–(5), gives the height normalization with division by the degree.
Den09 v1, Theorem 14 on p. 12, covers integer specialization vectors and torus zeros.
The minimum norm of a nonzero perpendicular vector escapes every fixed bound by finiteness of each bounded set of integral vectors.
Hay59, TIFR electronic edition, Part I §1.2, (1.2), covers the boundary zero in the fiber integral.
Hun74, Lemma III.6.11, pp. 162–163, supplies the content rule, with reduction modulo primes giving its Laurent application directly.
I found no missing source input in the argument reviewed here and used no result from ND26.
This inspection excludes a new audit of the original publications and a recursive review of all earlier proofs.

The separation concerns totals over places for pairwise coprime groups in one slow character.
It supplies no individual allocation within one irreducible group or count formula at a complex unit-circle zero.
Neither application yields a positive lower bound for all relative degrees or a short presentation on every record.
The unrestricted Mahler measure problem lies outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0345_v1002.md#origin) | I checked the distinction between the total face limit in v997 and the new separation on one orbit. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0345_v1002.md#statement) | I checked the quantifiers, allowed roots, places, disks, groupings, thresholds and all three assertions (3)–(5). |
| [Finding](#finding) | [Place weights](../../claims/Yin_C_G0345_v1002.md#orbit) | I checked the local degrees, height fraction, finite term, translation, nonvanishing and (7). |
| [Finding](#finding) | [Radical extension](../../claims/Yin_C_G0345_v1002.md#radical) | I checked the scaling exponents, valuation test, tower degrees, freeness and primality after rescaling. |
| [Finding](#finding) | [Image equation](../../claims/Yin_C_G0345_v1002.md#norm) | I checked the integral determinant, contraction, primitive factor, support bounds and both width ratios in (9). |
| [Finding](#finding) | [Transformed points](../../claims/Yin_C_G0345_v1002.md#points) | I checked genericity for every branch, coordinate heights, the all-place error (10) and the successive limits. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G0345_v1002.md#separation) | I checked the finite valuation gap, individual disk bounds, (11)–(13), the threshold subtraction and the scaled count error. |
| [Finding](#finding) | [Slow character](../../claims/Yin_C_G0345_v1002.md#character) | I checked the normalization under the lattice change and the matching of lifted disks and counts under powering. |
| [Finding](#finding) | [Joint lift](../../claims/Yin_C_G0345_v1002.md#lift) | I checked saturation, fixed supports, the added residue coordinate and irreducibility of the graph. |
| [Finding](#finding) | [Exterior poles](../../claims/Yin_C_G0345_v1002.md#example) | I checked the row arithmetic, the finite-index error at line 432, the limiting face and the integer count contradiction in (14). |
| [Finding](#finding) | [Short map](../../claims/Yin_C_G0345_v1002.md#calibration) | I checked the two field equalities, cancellation, width and degree estimates, whole measures, every selected factor, the pullback and the record application. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v1002.md#limits) | I checked the restrictions concerning groups, unit-circle centers, relative degrees and complementary factors. |
| [Finding](#finding) | [C345 v997 theorem](../../claims/Yin_C_G0345_v997.md#statement) | I checked (1), (3) and (4), uniformity in nontorsion roots and the degree conclusions for the original sections and lifted graphs. |
| [Finding](#finding) | [C345 v997 places](../../claims/Yin_C_G0345_v997.md#places) | I checked (5) and (6) for the radial variable and the scalars over the radical fields. |
| [Finding](#finding) | [C345 v997 genericity](../../claims/Yin_C_G0345_v997.md#generic) | I checked the fixed rational equation test used for the complement, the cleared norm and the common row zeros. |
| [Finding](#finding) | [C345 v997 kernel](../../claims/Yin_C_G0345_v997.md#kernel) | I checked why bounded coordinate heights and rational genericity suffice separately on each fixed box. |
| [Finding](#finding) | [C345 v997 boxes](../../claims/Yin_C_G0345_v997.md#box) | I checked the transverse width and the last coordinate convention for the transformed equation. |
| [Finding](#finding) | [C345 v997 volume](../../claims/Yin_C_G0345_v997.md#volume) | I checked the role of saturation and both weighted volume estimates in the fixed-equation bounds. |
| [Finding](#finding) | [C345 v997 minors](../../claims/Yin_C_G0345_v997.md#minors) | I checked the coefficient of the direction error and the restriction of weights in (10). |
| [Finding](#finding) | [C345 v997 lower estimate](../../claims/Yin_C_G0345_v997.md#lower) | I checked (11) and (13) for the top measure, both widths, the error and the order of limits. |
| [Finding](#finding) | [C345 v997 boundary multiple](../../claims/Yin_C_G0345_v997.md#strips) | I checked the rank and volume scaling in the upper estimate used for the total orbit limit. |
| [Finding](#finding) | [C345 v997 upper estimate](../../claims/Yin_C_G0345_v997.md#upper) | I checked the fixed-box limit before growth of the boxes and uniformity over choices of roots. |
| [Finding](#finding) | [C345 v997 consequences](../../claims/Yin_C_G0345_v997.md#limits) | I checked the general positive tail with its finite part, the zero-measure exception and the cyclotomic degree with multiplicities. |
| [Finding](#finding) | [C147 v154](../../claims/Yin_C_G0147_v154.md#descent) | I checked the common treatment of the original pair and the scope of the earlier descent method. |
| [Finding](#finding) | [C345 v919](../../claims/Yin_C_G0345_v919.md#pullback) | I checked the normalization of the two rows and the primitive part of the full pullback. |
| [Finding](#finding) | [C345 v208](../../claims/Yin_C_G0345_v208.md#statement) | I checked (1) at the degree-preserving exponents $q$ and $\gcd(q,j)$ with fixed length budgets. |
| [Finding](#finding) | [C345 v994](../../claims/Yin_C_G0345_v994.md#transfer) | I checked the nonvanishing and length hypotheses for the reciprocal identity (8). |
| [Finding](#finding) | [C345 v186](../../claims/Yin_C_G0345_v186.md#statement) | I checked (1) for the nonzero specialized Laurent relation at the unit with bounded term count. |
| [Finding](#finding) | [C345 v903](../../claims/Yin_C_G0345_v903.md#statement) | I checked (1) for the shifted rows, the effective order and the exclusion of signed translates. |
| [Finding](#finding) | [C345 v995](../../claims/Yin_C_G0345_v995.md#statement) | I checked (3) for the powered source with bounded joint height and unrestricted map degree. |
| [Finding](#finding) | [C345 v996 setting](../../claims/Yin_C_G0345_v996.md#statement) | I checked the strict record assumptions and the complementary cost after one removed factor. |
| [Finding](#finding) | [C345 v996 orientation](../../claims/Yin_C_G0345_v996.md#orientation) | I checked the two allowed conjugate values and the effect of inversion on the pullback. |
| [Finding](#finding) | [C345 v996 length](../../claims/Yin_C_G0345_v996.md#short) | I checked that a fixed complementary budget gives a fixed length in (6). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, integrability, monomial invariance and the one-variable formula. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum, degree normalization, local weights, endpoint bounds and bounded-degree finiteness. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma and the reduction argument for products and cancellation. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Theorem 14 for the whole graph and the first row under the two separate relation tests. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula with nonzero center value and zero on the bounding circle. |
| [Finding](#finding) | [R2333 v1](Yin_R_G2333_v1.md#finding) | I compared the independent coverage of v997 with the genericity, two-width estimate, radial limit and exceptional cases used here. |
| [Finding](#finding) | [R1408 v1](Yin_R_G1408_v1.md#finding) | I compared the cited precedent for preserving both rows and their common multiplicities. |
| [Finding](#finding) | [R1610 v1](Yin_R_G1610_v1.md#finding) | I compared the prior normalization check with the current definition in v919. |
| [Finding](#finding) | [R562 v208](Yin_R_G0562_v208.md#short-power-exponent) | I checked the reviewed uniform bound for a single exponent preserving the field. |
| [Finding](#finding) | [R2329 v1](Yin_R_G2329_v1.md#finding) | I checked the recorded scope of the transfer by conjugation at bounded length. |
| [Finding](#finding) | [R562 v186](Yin_R_G0562_v186.md#quadratic-divisor) | I checked the prior coverage of the width bound for a unit and a Laurent relation. |
| [Finding](#finding) | [R1494 v1](Yin_R_G1494_v1.md#finding) | I checked the reviewed order dependence and the precise exception in the two-class inequality. |
| [Finding](#finding) | [R2330 v1](Yin_R_G2330_v1.md#finding) | I checked the reviewed estimate at bounded joint height for sources of vanishing absolute height. |
| [Finding](#finding) | [R2331 v1](Yin_R_G2331_v1.md#finding) | I checked the reviewed strict record orientation and the fixed budget length conclusion. |
