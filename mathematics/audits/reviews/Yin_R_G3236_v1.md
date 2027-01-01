---
author: Yin
---

# One power or one quotient for the differential charge of a product of conjugates

## Finding

I found no mathematical gap in the full [C995 v4 argument](../../claims/Yin_C_G0995_v4.md#statement) under its stated hypotheses.
The same nontorsion unit works at every prime and satisfies the archimedean bound in (1).
The comparison gives (2) unconditionally within those hypotheses.
The local example concerns uniform sampling from a single list, and the spectral application remains conditional.
This intermediate review gives no Task verdict.

I completed this review at 2027-01-01T08:57 UTC for Sheng Yin, the human record author.
I worked as a separately assigned Codex reviewer in a fresh isolated context with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0995_v4.md` at SHA-256 `1AFFC4180FF7A6E66C1EEAC573582848B68A882048BC6D60CB5A96662F5C5687`.
The digest identifies this candidate alone.
I formed my initial findings from its text and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the selected input decisions, their applicable review findings and the cited source evidence.
I received no proof-development discussion, earlier verdict on this candidate or author defense.

### Records and supported actions

Removing the monomial at zero preserves the circular mean.
The centered Jensen formula cancels the negative root logarithms with multiplicity, retains $\log|a|$ and allows integrable logarithmic singularities on the circle.
For a primitive integer minimal polynomial the finite contributions to degree times absolute height supply the leading coefficient term.
Adding the heights of $x$ and $x^{-1}$ gives $A(x)+V(x)=2h(x)$ with each complex embedding counted once.

The minima through degree $d$ include all integer competitors of that degree.
The coefficient bound at the ceiling $\log 2$ gives finiteness at each bounded degree.
At a strict decrease below that ceiling, removing a zero root or taking a positive-measure proper factor would contradict minimality in lower degree.
The extreme coefficients have modulus one, and the strict threshold used in C933 v35 gives eventual reciprocity.
If a power lowered the degree, the extensions of any embedding of the power field would have the same modulus on the root.
The relative norm would have positive measure at most $\mu$ in smaller degree, since the norm counts each embedding of its own field with the same multiplicity.

Thus distinct conjugates have nontorsion quotient, compression leaves degree $d$, and the quadratic over each trace identifies precisely one inverse pair.
C345 v270 applies at ceiling one to the $d/2$ labels, including the case $u=1$.
In C345 v274 a nonconstant kernel sign on a block gives a double flip by commuting it with a three-cycle meeting both signs.
Conjugation supplies all such flips in every block.
The fourth power of a lift of a supported three-cycle fixes all other roots and has sign product one on the triple, so even flips remove its signs for any representatives.
In the other case kernel signs are constant per block, and two supported lifts of that cycle must coincide.
The lifts of $(1\,2\,i)$ agree on transport from $1$ to $2$ because the square of a product of two distinct such lifts is a kernel element supported on only four pairs.
Their two orbits give the halves, which rational conjugation transports as whole sets.
The degree and height bounds on each half product give measure at most $2ub\,h(\alpha)=\mu$ in degree at most $2u<d$.
Strictness forces torsion, and the rank bound leaves exactly the block sums as relations.
In the inversion case a nonzero relation would give a nonzero one supported on at most two labels by subtraction after a double flip, contrary to the rank input.

The commutator of $(i\,j)(l\,m)$ and $(j\,k)(l\,m)$ on five distinct letters is a three-cycle, and commuting a three-cycle with a flip meeting one moved and one spare position gives a double flip.
This proves perfection also for the complementary groups used below.
The group $J$ fixes $L\cap E$ by abelianity and $B$ by its action on the blocks, so its elements extend fixing $EB$.
Restriction to each solvable Galois intersection over $EB$ kills a perfect group.
A basis of the finite intersection with $\mathcal S$ lies in one finite solvable Galois compositum, proving the lifting assertion.
Normality of $EB$ makes the family defining $\mathcal S$ stable under rational conjugation.
On $M=L_0L$ the lifts fixing $L_0$ are unique for a specified action on $L$.
On $N$ each chosen lift preserves the uniform law by right translation, which suffices without a group section.

### Local comparison, torsion and descent

For a local integral coordinate $t=q(\pi)$ over the unramified integer ring and Eisenstein relation $P_\pi$, differentiation gives the generator $d\pi$ with relation $P_\pi'(\pi)d\pi=0$.
The derivation $q(\pi)\mapsto q'(\pi)\bmod P_\pi'(\pi)$ verifies that this relation suffices.
Hence the charge is $(\nu(P_\pi'(\pi))-\nu(q'(\pi)))_+$, including charge zero for a zero differential.
In the JT26b comparison the unramified coefficients lift integrally through roots of unity of order prime to $p$.
Modulo $p$ the numerator $P_\pi(\langle\pi\rangle)$ and $\xi$ both have tilt valuation $\log p$, since $e\nu(\pi)=\log p$.
Their quotient evaluates to a unit, so expansion modulo $\xi^2$ gives $\nu(\partial\pi)=-\nu(P_\pi'(\pi))$ for this representative.
Changing an integral lift shifts the derivative by an integral element.
This yields $j(t)=(-\nu(\partial t))_+$ and extension invariance in the common algebraic closure, including wild ramification.
The local degree counts the embeddings at each place, giving (8) with finite ramified support for the charges.

For equal valuations the two integral coordinates satisfy $t=wt'$ with $w$ the unit quotient or its inverse.
The product rule bounds $\nu(t'\partial w)$ below by the negative of the larger charge before subtracting $\nu(t')=|\nu(\omega x)|$ for two lifted images in (9).
This avoids division of a congruence by a nonunit.
For units the logarithmic derivative is additive, kills signs even at two, and multiplication by an integer $s\ne0$ reduces the charge by $\operatorname{ord}_p(|s|)\log p$ down to zero.
Every element of $D_t$ is killed by some power of $p$, so integers prime to $p$ act injectively.

The translated cyclotomic equations give charges $(p-2)\log p/(p-1)$ for odd prime order and $\log 2$ for order four at their ramified primes.
Every order above two admits a power of one of these orders, giving total charge at least $(\log 3)/2$.
For a torsion quotient of conjugates the upper bound is $2J_0(x)+V(x)\le 2(J_0(x)+h(x))\le2\kappa<(\log 3)/2$.
Thus $f$ is one or two and $\gamma$ is respectively $x$ or $-x^2$.
Fixing $EL(c)$ fixes $[x]$ and permutes the factors of $\gamma$.
Normality gives the finite $L_0$ in (6), and $z=\gamma/c^f$ is a unit with nonzero class $f[y]$ and zero fixed component.

In C971 v1 the two flips retain $4q_i[a_i]$ and the two cycles retain $(q_i-q_k)([a_i]-[a_l])$.
The perfect subgroup on the remaining letters fixes the representative because it fixes its class and its torsion multiplier is a character.
It can adjust a stabilizer of the retained roots to fix the auxiliary roots using spare letters for both needed parities.
The adjusted automorphism commutes with the differences on $L$ and $L_0$.
The first difference of its quotient on $z$ is torsion by the fixed coordinates, and the second kills it.
This proves descent to the one-root or pair field.
A fractional coefficient on $[a_i]$ in its own field would give positive measure below $\mu$ after subtracting its floor.
This gives $4q_i\in\mathbb Z$ in the inversion case.

In the oriented case the common denominator $Q$ is the $s$ of C971 v1.
Transport and integer combination with the ratio give class $([a_i]-[a_l])/Q$ in the pair field since the integers $Q$ and all $Q(q_r-q_s)$ have gcd one.
The norm over the other $b-1$ positions has class $b[a_i]/Q$, so $Q\mid b$.
The joint degree bound $D=Qd(b-1)$ and the height estimate in that input give $3\mu/(Qd)\ge1/(2\sqrt D W_d^{18})$, hence $uQ\le18\mu^2W_d^{36}$.
The product of the $b-1$ ratios at one numerator has class $b[a_i]$, so each ratio has height at least $b\mu/((b-1)d)$.
The double difference has height at most $4fh(x)$ since the first cancels $c^f$.
Thus $g\le4Qfh(x)d/\mu\le72fh(x)dW_d^{36}<G_d$.
A nonconstant block exists and $g$ divides each $m_j$ by the zero reference coordinate.

### Integrating the level bounds and separating signs

At fixed $\omega$ all the lifted images have the same valuation since their quotients are units.
For $a=|\nu(\omega x)|$ and $t\ge a$, any two choices meeting (9) have quotient of charge at most $t$.
Their logarithmic derivative classes relative to $\omega x$ therefore agree in $D_t$, and taking the $f$-th power also gives equality for the classes of $\omega\pi z$.
The probability bound on a single value implies $P_\omega(t)\le2\Pr_\pi(j(\omega\widehat\pi x)>t-a)$.
Integration contributes at most $2\mathbb E_\pi j(\omega\widehat\pi x)$ above $a$ and at most $a$ below it.
The finite averages of bounded interval indicators justify (10), including equality at the cutoff.

For a zero companion the torsion in $z^4/\prod_l a_l^{4q_l}$ is fixed by $J$.
Division by its flipped image gives (3) exactly, with a nontorsion unit since $q_i\ne0$.
The quotient bound and the archimedean triangle inequality give the two bounds in (1) directly, using $A(R)=2h(R)$.

For full support in the chosen block the complementary perfect subgroup fixes $E_{ij}$.
The torsion discrepancy in (11) is both fixed and inverted by $f_{ij}$, since this flip commutes with $f_{il}$ and inverts $E_{ij}$ and $a_i$.
It is a sign.
Thus the two-sign difference of $F$ depends only on the indicated coordinates, negates under simultaneous reversal and satisfies $U_j(+,+)-U_j(-,+)=D$.
Condition (12) gives $2D\ne0$ because $k=2|4q_i|$.

If some $U_j$ never vanishes, the involution $\epsilon\mapsto\epsilon f_{ij}$ pairs vectors with distinct values of $F$.
Otherwise exactly one of the two indicated entries vanishes for each $j$.
Swapping the labels at $j$ when the first vanishes leaves a uniform parity class, sets the opposite-sign differences to zero and makes every plus-plus difference $D$.
Exchanges through $i$ generate all permutations, so $F$ depends only on weight and decreases by $D$ with each increment of two.
The order of $D$ is at least three, and at least four at two.
With nine signs left, each parity has $256$ completions.
For even parity the weights $0,2,4,6,8$ have counts $1,36,126,84,9$, and odd parity reverses these counts.
Distinct weights giving the same value must be at least six apart, so one weight contributes at most $126$, two contribute at most $85$, and three are impossible.
This includes order three and gives the required half bound.
Integrating the indicator in (12) and using conjugacy gives $J_p(\alpha^k)$ on the right of (10) after averaging.

Four coordinates are independent uniform signs because at least one free coordinate remains to impose parity.
The fourth moment of $X$ is $C^4+6C^2S+3S^2-2\sum_jv_j^4\le3(\mathbb E X^2)^2$.
The two Cauchy inequalities give $\mathbb E|X|\ge\sqrt{S/3}$, with the zero second moment immediate.
The minimum coefficient, the inequality $\sum_j|v_j|\le\sqrt{bS}$ and the mean absolute root logarithm $2\mu/d$ give $A(x)\ge2|q_i|\sqrt{b/3}\,\mu/(fd)$.
Consequently $h(\alpha^k)\le4f\sqrt{3/b}\,A(x)$ with factor at most one even at $f=2,b=192$.
Since $1\le u<16\mu^2W_d^{36}$ and $b\ge d^{2/3}$, we have $k/d\le16f\sqrt3\,\kappa W_d^{18}d^{-1/3}\to0$ uniformly.

### Equivariant roots and pair counts

The pair-field representative makes transport by even permutations independent of the chosen transporter.
Triple transitivity and trivial action on torsion make $W_{ij}W_{jl}/W_{il}$ one constant $\theta$ for distinct triples.
Dividing by $\theta$ gives the product identity, and a third position gives inverse pairs, covering repeated indices.
The common torsion factor $U_{ij}^Q/(a_i/a_j)$ equals its square, hence equals one.
The same calculation for the quotient of two systems gives uniqueness.
A rational conjugation transports the alternating group and uses one common sign on the half.
Taking that sign power of the transported system gives (14) by uniqueness, so the pointwise pair stabilizer fixes the corrected root.

In (15) the reference term cancels under permutation on each block.
For each $j$ the identity $U_{\pi\sigma j,\pi j}U_{\pi j,j}=U_{\pi\sigma j,j}$ gives the same cocycle law for the product as for $\pi z/z$.
Their quotient is a character of $J$ in the torsion of $M$ and is trivial.
Taking arbitrary $f$-th roots of the $g$-th powers introduces only signs in the product, transport and lift identities.
They vanish under $\lambda_t$ even at $p=2$.
All the resulting units for distinct positions are nontorsion by power degree preservation.
Transitivity and invariance under conjugation, signs and inversion give the same height and the same charge at each prime for all pairs.

The normalized within-block differences have gcd one across all blocks.
For each prime some $n_h-n_j$ acts injectively on $D_t$, even when the prime divides $fQ$ or $g$.
Equation (16) gives (17) by subtraction of the reference classes.
If classes repeat, a left transposition of equal images preserves the sum and reverses parity.
In the full group the right transposition of $h,j$ changes the value precisely on the fraction $P_\omega(t)$, giving the desired bound on every atom.
If all classes differ, fixing $\pi h,\pi l$ leaves $b-2$ equiprobable choices for $\pi j$.
At most one choice solves the equality along the three-cycle edge, since its coefficient is $n_j-n_h$.
In each triangle any occurrences beyond the first force at least that many equal edges.
The atom bound is therefore $1/3+1/(b-2)\le1/2$.
The integral of $P_\omega$ counts the mean charge of ordered distinct pairs by the first identity in (17).
Averaging over $\omega$ removes the dependence on the marked block, so (10) proves the finite part of (1) for a single chosen output at all primes.

At infinity the two orders of the images of $h,j$ leave identical marginal laws for each remaining coordinate by triple transitivity.
The absolute difference of conditional means is $|q_h-q_j||w_r-w_s|/f$.
Averaging the two orders costs a factor of one half, canceled by the mean absolute logarithm $2h(a_i/a_l)$.
Since $|q_h-q_j|\ge g/Q$ this gives $A(x)\ge h(R_{il})$ for (5).
Summing the finite bounds once and using $V(x)+2A(x)=4h(x)-V(x)$ proves (2).

### Local example and scope

The initial product $C$ lies in $\mathbb Z_p^\times$ because the factors $w,w^{-1}$ cancel in each pair.
A free singleton ensures $C\not\equiv1\pmod p$, and the final two entries impose only $O(b)$ exclusions together with at most two solutions of $Cv^2\equiv1$.
This leaves a choice for large $p$ and gives product one exactly.
The trace list is stable under $\pi\mapsto-\pi$.
Precisely two differences have valuation $(\log p)/2$ since $t_i-t_i^{-1}$ is a unit and $w-w^{-1}=4\pi/(1-p)$.
Squaring the differences gives discriminant order two.
The derivative $2\pi$ of the Eisenstein polynomial gives $j(\pi)=(\log p)/2$, and the multiplier $2/(1-p)$ in $\lambda(w)$ is a unit.
Below that level the two opposite classes are distinct for odd $p$.
The sizes $2,2,b-4$ give $8(b-3)$ ordered pairs of unequal classes and four charged entries.
Thus the quotient mean is $2(b-3)/(b-1)$ times the entry mean, and the limits $2/9$ and $1/9$ straddle $\kappa$.
For $d=2b$ the bound $G_d=O(\log p\,(\log\log p)^{36})=o(p)$ preserves both costs for every indicated power.
This establishes local sharpness in the stated sampling model only.

Equations (3) through (5) give the specified rational powers, so (2) transfers convergence to zero, and $c=1$ gives the converse.
In (5) raising to $fQ$ can only decrease each charge and multiplies height by $fQ$.
For the conditional application the first inequality of Ope26w uses a nonrational input, as holds for a nontorsion unit.
The local term equals $-j_v$ for negative truncated valuation.
For $0\le d_v\le c_v$ the subtracted square is at most $(\sqrt2-1)^2d_v$ because $2c_v-d_v\ge d_v$, so the term is nonnegative.
The norm comparison $2h_2\le2h+\log2$ therefore gives the strict threshold of C1022 v9 under that premise.
The comparison alone transfers $H(x)\le\kappa/2$ to $H(R)\le\kappa$ and leaves the full threshold transfer unsupported.
Existence on arbitrary shrinking records remains open.

### Evidence and limits

I checked the cited source units at the editions and passages below and used their recorded primary-source inspections.
The fixed input decisions and the indicated parts of their adopted findings cover the interfaces used here.
For C1022 v10 I reproduced the digest in R3222 and R3223 from the body before assessment history with one final newline by reversing the documented TeX spacing change in memory.
That change leaves the local annihilator unchanged.
I checked the local differential comparison directly at the stated period ring conventions.
I used the established upstream classification, reciprocity threshold and height estimates at their reviewed scopes.
I did not inspect the original publications anew or repeat the proofs of those upstream results.
The global spectral inequality remains unverified here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C995 v4 Context](../../claims/Yin_C_G0995_v4.md#origin) | I checked the vanishing of the three-position count at full occupancy and the role of the threshold. |
| [Finding](#finding) | [C995 v4 Comparison](../../claims/Yin_C_G0995_v4.md#statement) | I checked the hypotheses, all allowed multipliers and radicals, and the simultaneous conclusions (1) through (5). |
| [Finding](#finding) | [C995 v4 Group action](../../claims/Yin_C_G0995_v4.md#action) | I checked the supported actions, restriction, torsion, finite descent, bounds (7) and individual lifts. |
| [Finding](#finding) | [C995 v4 Valuation levels](../../claims/Yin_C_G0995_v4.md#levels) | I checked both charts, the quotient law, the common class in (9) and the missing interval in (10). |
| [Finding](#finding) | [C995 v4 Double flips](../../claims/Yin_C_G0995_v4.md#flips) | I checked (3), the direct charge and height bounds, the complementary stabilizer and the sign in (11). |
| [Finding](#finding) | [C995 v4 Parity classes](../../claims/Yin_C_G0995_v4.md#signs) | I checked the relabelling, dependence on weight, nine-sign count and the cases of two and three. |
| [Finding](#finding) | [C995 v4 Height of a power](../../claims/Yin_C_G0995_v4.md#height) | I checked the fourth moment, the minimum coefficient, the endpoint factor and uniform sublinear exponent. |
| [Finding](#finding) | [C995 v4 Coherent roots](../../claims/Yin_C_G0995_v4.md#roots) | I checked the pair field, torsion corrections, uniqueness, rational transport and exact identities (13) through (16). |
| [Finding](#finding) | [C995 v4 Ordered pairs](../../claims/Yin_C_G0995_v4.md#pairs) | I checked (17), both multiplicity cases, integration and the fixed output as the marked block varies. |
| [Finding](#finding) | [C995 v4 Height of a quotient](../../claims/Yin_C_G0995_v4.md#arch) | I checked the two orders, the factor of two from the unit height and the summation in (2). |
| [Finding](#finding) | [C995 v4 Quadratic collisions](../../claims/Yin_C_G0995_v4.md#control) | I checked residue choices, discriminant order, class counts, limits and the range of powers. |
| [Finding](#finding) | [C995 v4 Consequences](../../claims/Yin_C_G0995_v4.md#scope) | I checked both directions for vanishing cost and the precise threshold implication under the spectral premise. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, eventual reciprocity and the norm obstruction to a power degree drop. |
| [Finding](#finding) | [C345 v270 Label theorem](../../claims/Yin_C_G0345_v270.md#statement) | I matched the label multiplicity, ceiling, block action and independence bound. |
| [Finding](#finding) | [C345 v270 Canonical partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked how the independent alternating factors act on the individual blocks. |
| [Finding](#finding) | [C345 v274 Dichotomy](../../claims/Yin_C_G0345_v274.md#statement) | I matched the two alternatives and the least-degree hypothesis for the rank. |
| [Finding](#finding) | [C345 v274 Supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked localization, parity and conjugation of the two orbits on actual roots. |
| [Finding](#finding) | [C345 v274 Half products](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and height descent giving precisely the block relations. |
| [Finding](#finding) | [C995 v1 Base extension](../../claims/Yin_C_G0995_v1.md#actions) | I checked the restriction and normality argument at the cyclotomic base. |
| [Finding](#finding) | [C995 v1 Fixed classes](../../claims/Yin_C_G0995_v1.md#classes) | I checked the two coordinate descriptions and vanishing fixed space used in v3. |
| [Finding](#finding) | [C995 v3 Common hypotheses](../../claims/Yin_C_G0995_v3.md#statement) | I matched the record and radical hypotheses and checked the role of (B), (C) and the count in (D). |
| [Finding](#finding) | [C995 v3 Supported permutations](../../claims/Yin_C_G0995_v3.md#action) | I checked (8), the chosen representatives, fixed multiplier and relations. |
| [Finding](#finding) | [C995 v3 Local rules](../../claims/Yin_C_G0995_v3.md#local) | I checked the unit power formula, uniformizer derivative, embedding averages and equal-valuation quotient. |
| [Finding](#finding) | [C995 v3 Cyclotomic costs](../../claims/Yin_C_G0995_v3.md#torsion) | I checked the odd prime and order four charges and the strict cutoff on the torsion class. |
| [Finding](#finding) | [C995 v3 Class product](../../claims/Yin_C_G0995_v3.md#descent) | I checked the field of the product, integrality, denominator (9) and bound on the common divisor. |
| [Finding](#finding) | [C971 v1 Relative hypotheses](../../claims/Yin_C_G0971_v1.md#statement) | I matched the finite normal field and zero fixed component and identified the denominator in (1). |
| [Finding](#finding) | [C971 v1 Two differences](../../claims/Yin_C_G0971_v1.md#stabilizers) | I checked the actual fields of the representatives in (3) and (4) and the torsion characters. |
| [Finding](#finding) | [C971 v1 Pair denominator](../../claims/Yin_C_G0971_v1.md#oriented) | I checked transport of all differences, the norm, divisibility and the numerical estimate for the least denominator. |
| [Finding](#finding) | [C1022 v10 Annihilator](../../claims/Yin_C_G1022_v10.md#statement) | I matched the integral chart and identity (1) for nonzero inputs in any containing field. |
| [Finding](#finding) | [C1022 v10 Local normalization](../../claims/Yin_C_G1022_v10.md#local) | I checked the exponent, ramification scaling, local degrees and norm weights. |
| [Finding](#finding) | [C1022 v10 Reviewed text](../../claims/Yin_C_G1022_v10.md#decision-minimum-at-an-integral-point) | I verified the recorded spacing change against both prior digests. |
| [Finding](#finding) | [C1022 v9 Conditional bound](../../claims/Yin_C_G1022_v9.md#charge) | I checked both signs of the local term and the norm conversion in (3). |
| [Finding](#finding) | [Den09 U001 Integral](../literature/Den09/Yin_U001.md#mahler-measure) | I matched Haar probability and the natural logarithm in v1, §1, pages 1–2. |
| [Finding](#finding) | [Den09 U001 Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary convention in Part I, §1.2, pages 3–4. |
| [Finding](#finding) | [BGH21 U001 Absolute height](../literature/BGH21/Yin_U001.md#normalization) | I checked the completion weights and finite valuation scale in v5, §2, page 4. |
| [Finding](#finding) | [Smy08 U001 Minimal polynomial](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive normalization and degree factor in v2, pages 322–327. |
| [Finding](#finding) | [Smy08 U003 Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I used the squared differences for the monic trace polynomial as in v2, §9. |
| [Finding](#finding) | [JT26b U001 Differential](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked the local presentation and annihilator in v1, Lemmas 3.1 through 3.3, page 7. |
| [Finding](#finding) | [JT26b U001 First-order comparison](../literature/JT26b/Yin_U001.md#comparison) | I checked the unit calculation and equality of charges in v1, Lemma 4.2, page 9. |
| [Finding](#finding) | [JT26b U001 Global weights](../literature/JT26b/Yin_U001.md#global) | I checked the sum over completions and its extension invariance in v1, §3.2, page 8. |
| [Finding](#finding) | [Ope26w U001 Integral lifts](../literature/Ope26w/Yin_U001.md#first-order-ring) | I checked the square-zero calculation and representative ambiguity in the 14 December 2026 preprint, pages 8 and 10. |
| [Finding](#finding) | [Ope26w U001 Spectral premise](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I matched the first inequality of Theorem 1.1 on page 1 for a nonrational input. |
| [Finding](#finding) | [Ope26w U001 Inspection limits](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the conditional scope of the global deduction. |
| [Finding](#finding) | [R1890 v1 Record evidence](Yin_R_G1890_v1.md#finding) | I compared the finding on strict decreases and relative norms with C933 v35. |
| [Finding](#finding) | [R562 v270 Partition evidence](Yin_R_G0562_v270.md#finding) | I compared the independent factor argument and the accepted primitive action input. |
| [Finding](#finding) | [R562 v274 Root action evidence](Yin_R_G0562_v274.md#finding) | I compared the supported lifts and descent of the half product. |
| [Finding](#finding) | [R2840 v1 Field evidence](Yin_R_G2840_v1.md#finding) | I compared the restriction and solvable intersection argument at the base used here. |
| [Finding](#finding) | [R2629 v1 Descent evidence](Yin_R_G2629_v1.md#finding) | I compared the stabilizer proof and the denominator estimate for the oriented action. |
| [Finding](#finding) | [R3228 v1 Earlier charge comparison](Yin_R_G3228_v1.md#finding) | I checked the reviewed scope of the v3 local, torsion, action and descent arguments. |
| [Finding](#finding) | [R3229 v1 Earlier charge comparison](Yin_R_G3229_v1.md#finding) | I compared the v3 quotient, class product and uniform constants. |
| [Finding](#finding) | [R3222 v1 Local ideal evidence](Yin_R_G3222_v1.md#finding) | I compared the differential and period ring calculation for C1022 v10. |
| [Finding](#finding) | [R3223 v1 Local ideal evidence](Yin_R_G3223_v1.md#finding) | I compared the extension and normalization checks for C1022 v10. |
| [Finding](#finding) | [R3215 v1 Spectral evidence](Yin_R_G3215_v1.md#finding) | I checked the reviewed scope of the first inequality used in C1022 v9. |
| [Finding](#finding) | [R3216 v1 Spectral evidence](Yin_R_G3216_v1.md#finding) | I compared the truncation and the conditional constant in C1022 v9. |
