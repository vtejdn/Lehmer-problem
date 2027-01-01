---
author: Yin
---

# A single quotient for the sum of differential charge and twice the height

## Finding

I found no mathematical gap in the [reduction in C995 v5](../../claims/Yin_C_G0995_v5.md#statement) or its consequence for shrinking strict records.
Outside the single root exception, one nontorsion unit satisfies both assertions of (1) with the stated loss.
The same unit works for the sum over all places.
The reduction is unconditional and gives no Task verdict.

At 2027-01-01T08:55 UTC I completed this isolated independent review for Sheng Yin, the human record author.
I worked as a fresh-context Codex reviewer with no part in developing the proof.
I checked the entire working candidate through its scope section at SHA-256 `A988373657D1D5D240F6BA92E390AAEC98086E3501D182754E1A38E39E6EF7A9`.
This digest covers the candidate alone at the time of review.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the applicable fixed decisions, their review evidence and the local source inspections with those uses.
I received no proof-development dialogue, prior verdict on this candidate or author defense.

### Records and the action over the multiplier field

For a primitive minimal polynomial the total natural logarithmic measure includes the logarithm of the absolute leading coefficient and all positive logarithmic root moduli with multiplicity.
It equals the degree times the absolute height.
The coefficient bounds at measure at most $\log 2$ give finiteness in bounded degree, so shrinking positive records force $d\to\infty$.
Strict decrease excludes zero roots and proper factorizations, and below $\log 2$ the extreme coefficients have modulus one.
Smyth's strict threshold gives eventual reciprocity and hence constant term one after monic normalization.
If $F=\mathbb Q(\alpha^n)$ had smaller degree, the extensions of each embedding of $F$ would have equal moduli on $\alpha$.
Thus $\gamma=\mathrm N_{\mathbb Q(\alpha)/F}\alpha$ would have total measure $\mu/[F:\mathbb Q(\gamma)]>0$ in smaller degree, contradicting strictness.

Power degree preservation excludes torsion quotients of different roots, so compression retains degree $d$ and the labels are precisely inverse pairs.
The canonical partition applies at ceiling one, including a single block.
In the block estimate of C901 v150 two different labels in one block give independent roots by equality of their positive heights and distinctness up to sign of their classes.
The first root stabilizer confines the second to at most $2(b-1)$ roots, giving joint degree at most $2d(b-1)$.
Thus $u<16\mu^2(29920\log(8d))^{36}$ gives $b=d/(2u)\ge d^{2/3}$ eventually.

In the inversion case changing representatives on a set introduces flips on its symmetric difference with the image set, always of even size.
Available double flips therefore restore pure permutations after every such choice.
In the oriented case the supported cycles permute each chosen half, whose product has degree at most $2u<d$ and measure at most $2ub\,h(\alpha)=\mu$, hence is torsion.
The rank $ub-u$ leaves exactly the block sums as relations.
Double flips in the signed basis and transitivity in the oriented sum-zero coordinates give zero fixed space for the full supported group $J$ of C995 v3.
A lift fixing $\mathcal S$ acts on $[y]$ through the given rational combination of the root classes.

The alternating factors are perfect, and commuting a three-cycle with a double flip on a moved and a spare letter generates a double flip on consecutive letters of the cycle.
Thus $J$ is perfect, fixes the abelian intersection $L\cap E$ and fixes $B$ by its action on blocks.
A basis of $EBL\cap\mathcal S$ over $EB$ lies in a finite compositum of solvable Galois extensions of $EB$.
The image of $J$ on that intersection is both solvable and perfect, hence trivial.
This supplies lifts fixing $\mathcal S$, including all roots of unity, and realizes the pure subgroup $\Gamma$ over $L_0$.
If $x$ belonged to $\mathcal S$, then $y=x/c$ would belong to it as well, so $[y]$ would be fixed by $J$, contradicting $[y]\ne0$.
This verifies the field exclusion in C995 v1 at $K=E$.

### Local charge and descent

With $\nu(p)=\log p$ the comparison in JT26b identifies the charge of $U(\pi)$ with $(\nu(g'(\pi))-\nu(U'(\pi)))_+$ for the uniformizer polynomial $g$ over the unramified field.
The powers below the ramification index form an integral basis by their distinct fractional valuations in units of $\log p$.
The unramified coefficients lift integrally through roots of unity of order prime to $p$.
Modulo $p$ the numerator $g(\langle\pi\rangle)$ and $\xi$ have the same tilt valuation $\log p$, so their quotient evaluates to a unit.
The first-order expansion then gives the displayed charge as $(-\nu(\partial U(\pi)))_+$, including zero derivative.
The common lift gives invariance under extension, and the polynomial formula gives invariance under valued isomorphisms.
Only ramified places can contribute, and the local degree counts exactly the embeddings above the place.

For units the product rule modulo integral elements makes the logarithmic derivative additive, with signs killed even at two.
For equal valuations the integral coordinates satisfy $t=wt'$ with $w$ the quotient or its inverse.
Bounding $\nu(t'\partial w)$ below by the negative of the larger charge before subtracting $\nu(t')$ gives (B) with cost $|\nu(x)|$ when the first input is $x$.
For conjugates with torsion quotient this bounds the global quotient charge by $2J_0(x)+2h(x)$.
An order above two admits a power of odd prime order or order four, and powering a unit cannot increase charge.
The translated cyclotomic derivatives give $(p-2)\log p/(p-1)$ at odd prime order and $\log 2$ at order four, both at least $(\log 3)/2$.
Hence $J_0(x)+h(x)\le H(x)<\tau$ forces $f\in\{1,2\}$.

Fixing $EL(c)$ fixes $[x]$ and permutes the $f$ factors of its torsion class product $\epsilon x^f$.
Normality of $\mathcal S$ allows a finite Galois $L_0$ inside it containing $c$ and the needed coefficients from $E$.
Thus $z=\epsilon x^f/c^f$ lies in $L_0L$ and is a unit since $y^r$ is a unit.
Its class $f[y]$ has zero fixed component in C971 v1.
In the inversion case the two flips meeting at $i$ isolate $4q_i[a_i]$ in the one-root field for the rational coordinates $q_i$ of $[z]$.
Dividing this representative by $a_i^{\lfloor 4q_i\rfloor}$ would realize any nonzero fractional part as a multiple of $[a_i]$ of height strictly between zero and $\mu/d$ in degree at most $d$.
Strictness excludes this, so $Q=4$ works.
In the oriented case subtracting one reference coefficient per block leaves the class unchanged, so the common denominator of the differences itself suffices for (2).

### Exact transport within each block

For each nonconstant block the two cycles in the candidate meet only at $i$.
The first difference has coefficient $(m_i-m_k)/Q$ there and zero at $l,h$, so the second retains exactly this multiple of $[a_i]-[a_l]$.
Transport to one ordered pair and Bézout give a unit representing $g_I([a_s]-[a_t])/Q$ using the gcd of that block alone.
The pointwise stabilizer in $\Gamma$ is $A_{b-2}$ times the other alternating factors.
It fixes the class and acts trivially on torsion, so its multiplier on this representative is a trivial character by perfection.
Transport is therefore independent of the chosen permutation.

Two spare letters allow parity correction on ordered triples.
Consequently the torsion defect on distinct triples is constant within the block, and dividing all off-diagonal entries there by this constant cancels the defect exactly.
The identities on $(s,t,v)$ and $(t,s,v)$ imply $T_{st}T_{ts}=1$, which extends composition to repeated indices with $T_{ss}=1$.
The remaining power defect is constant on distinct pairs and multiplicative along a triple, so its value equals its square and is one.
This proves both identities in (3).

A common coefficient contributes zero to a permutation difference, so the two sides of (4) agree modulo torsion.
On the right the intermediate index $\sigma i$ in $T_{\sigma\pi i,i}$ gives the cocycle identity by composition and equivariance.
The left side obeys the same identity, and $\Gamma$ fixes the torsion values of their ratio.
The ratio is therefore a character of a perfect group and must be trivial.
This proves exact equality.
The lifts fix both $\epsilon$ and $c$, leaving at most a sign on extracting the $f$-th root.

### Two independent choices

If one coefficient occurs between $b/2$ and $b-2$ times, two marks outside its class have enough partners in that class.
With all multiplicities below $b/2$, the minimum and maximum marks each have at least $b/2-1\ge2m$ eligible remaining partners, so choosing the first set leaves room for the second.
Each set gives nonzero differences of one sign.
If every oriented block is constant apart from at most one exception, fewer than two exceptional blocks would put $f[y]$ at zero or on a single root line.
Clearing a nonzero rational coefficient on that line gives exactly the excluded relation for $y$.
In the inversion case balancing the signs of $k\ge2$ nonzero entries bounds every multiplicity by $\max(b-k,\lceil k/2\rceil)\le b-2$.
Otherwise at least two blocks have a nonzero entry by the same exclusions.

In the two-block case $b-1\ge m+2$ permits a reserved swap of equal coefficients in each block.
These swaps give parity correction and contribute one by (3).
In either case a marked swap contributes $T_{j,i_l}^{(m_{i_l}-m_j)/g_{I_l}}$ in (4), proving (5) with both families fixed before sampling.
All extracted roots are units, and a torsion value would identify two different roots after a positive power.

### A common average at all places

A finite normal field can contain the indicated finitely many roots and all their conjugates.
Precomposition by any chosen lift permutes its embeddings, so averaging the left side of (5) recovers the costs of $x$ for every fixed choice of partners.
The lifts on the larger field need no compatible group law.
The product formula with the local degree weights gives $A(x)+V(x)=2h(x)$, and each unit ratio has zero finite valuation cost.

At each complex embedding the two log moduli $X,Y$ in (5) are independent under the partner draws.
For the tails $a,b'$ of $X,-c'-Y$, the cross indicator cost minus the half sum of the two within-law costs equals $a+b'-2ab'-a(1-a)-b'(1-b')=(a-b')^2$.
Integration is finite by finite support and gives (7) after averaging, since reflection and translation preserve within-law distances.
This verifies the factor one half directly and agrees with the identity attributed to Székely and Rizzo immediately before (2.3).

At a finite embedding all the conjugates in (5) have the same valuation as $x$ because the factors are units.
Put $a=|\nu(\omega x)|$.
For $t\ge a$ any two choices of charge at most $t-a$ have quotient charge at most $t$ by (B).
Their two sums of $\lambda_t$ classes therefore agree, since reduction modulo the ball of valuation at least $-t$ kills exactly the unit charges at most $t$.
For $t<a$ the low-charge event is empty.
Each atom of the sum has mass bounded by the geometric mean of the collision probabilities of its independent summands by Cauchy–Schwarz, hence by their arithmetic mean.
Complementation gives the two within-family ratio tails with independent replacement.
For each conjugate of charge $q$ the set of $t\ge0$ with $q>t-a$ has length $q+a$, yielding $J_0(x)+V(x)$ after averaging and summing.
The finite lists of elements have finite valuation and charge support, so adding (7) and (8) gives (6) with exactly $H(x)$.

### Distinct partners and the common pair

For fixed distinct $j,j'$ precomposition interchanges their positions while fixing the mark by correcting parity on spare letters.
It leaves the numerical coefficients fixed.
Subtracting the two signed expressions in the archimedean comparison gives $(d_j+d_{j'})(u-v)$.
The common sign of the coefficients gives $|d_j+d_{j'}|=|d_j|+|d_{j'}|$, and every ordered pair of distinct positions in this block has the same mean absolute log difference.
Division by $fQ$ gives (9) with the full mean of the two individual height costs.

For the finite comparison fix $p,t,\omega$ and use the same reference $o$ for both partners.
By (3) the quotient of the chosen roots for $T_{so}$ and $T_{io}$ is an $f$-th root of $T_{si}$.
After transport the moving reference cancels in exactly the same way, and every remaining sign dies under $\lambda_t$.
For $Z_s=\lambda_t(\omega T_{so}^{1/f})$ the transported classes are $h_j(Z_{J'}-Z_{I'})$ and $h_{j'}(Z_{K'}-Z_{I'})$ with the same mark $I'$ and fixed integer coefficients.
Uniform pure permutations give the uniform law on distinct triples.

For independent indices with replacement write $D=p_{h_j}+p_{h_{j'}}$ in the notation of (10).
Conditional on $I'$, the two laws are independent translates with squared masses summing respectively to $1-p_{h_j}$ and $1-p_{h_{j'}}$.
Their probability of equality is at most the geometric mean of these numbers, so disagreement has probability at least $D/2$.
The parts of disagreement with $I'=J'$ and $I'=K'$ have masses $p_{h_{j'}}/b$ and $p_{h_j}/b$.
On $J'=K'$ disagreement requires a nonzero value of at least one multiple of the common difference, costing at most $D/b$ in all.
The all-equal triple contributes zero.
Dividing the remaining lower bound $D/2-2D/b$ by $(1-1/b)(1-2/b)$ gives $(b-4)D/(2(b-2)(1-1/b))$.
The factor $1/(1-1/b)$ converts each individual probability to its distinct-pair law because a repeated pair never disagrees.
This verifies (11) even when either disagreement probability vanishes or $p$ divides an exponent.

Averaging over embeddings removes the auxiliary permutations for each of the three events.
The same $j,j'$ and exponents remain in force for every threshold and prime, so integration gives (12) for the actual ratio.
With $\rho=(b-4)/(b-2)$ the height estimate also holds with factor $\rho$ by nonnegativity.
Each off-diagonal marginal is uniform, and the diagonal has probability $1/m$ and cost zero.
Thus (6) bounds $(1-1/m)\rho$ times the mean of the $2m$ individual values of $H$ by $H(x)$.
Selecting one term after all sums gives (1) with the nonzero exponent from (5).

### Scope and source evidence

At $b=14$ one already has $m=3$, and the inverse loss is $1+O(1/b)$ as $b$ grows.
A strict upper limit below $c_0<\tau$ permits discarding a finite prefix.
Retaining $x$ on the single root terms and selecting the unit on every other term cannot increase that upper limit.
Conversely each restricted transformation is allowed originally, with $c=1$ available for the quotient and any reversed representative absorbed by a negative exponent.
The power $fQ$ multiplies height by $fQ$, so the conclusion keeps the radical.

For the conditional application the field exclusion gives $x\notin\mathbb Q$.
In C1022 v9 the spectral summand equals $-j_v$ at negative truncated valuation and is nonnegative otherwise since $2c_v-d_v\ge d_v$.
Together with $2h_2\le2h+\log 2$ the assumed first inequality gives $H(x)>0.8588-\log 2$, whose threshold lies strictly between zero and $\tau$.
The global spectral premise remains unverified here.
The reduction leaves open whether either restricted type attains a fixed margin below this threshold on shrinking records.

I found the local source evidence sufficient for these uses.
I checked the cited applications using the recorded editions and accepted the upstream block theorem, Smyth's theorem, the plane curve height estimate and the period ring structure at their inspected scopes.
I relied on the local inspections for the source passages and did not recheck the original papers, the underlying classification proofs or the foundations of the period ring.
For C933 v35, C995 v1 and v3, C971 v1 and C1022 v9, the text preceding assessment history with LF endings and one final newline reproduces the respective reviewed digests.
The earlier findings below concern the inputs only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question in C995 v5](../../claims/Yin_C_G0995_v5.md#origin) | I checked that the requested comparison uses a common choice across places without a discriminant hypothesis. |
| [Finding](#finding) | [C995 v5 statement](../../claims/Yin_C_G0995_v5.md#statement) | I checked the record range, all multipliers and radicals, the exception, the exact exponent, the loss and both directions of the limiting assertion. |
| [Finding](#finding) | [Equivariant radicals](../../claims/Yin_C_G0995_v5.md#transport) | I checked (2) through (4), the separate block gcds, stabilizers, both defects and the character on the full product. |
| [Finding](#finding) | [Two swaps](../../claims/Yin_C_G0995_v5.md#choices) | I checked every multiplicity case, the changes of signs, both parity corrections and the nontorsion units in (5). |
| [Finding](#finding) | [Common average](../../claims/Yin_C_G0995_v5.md#distance) | I checked (6) through (8), the real identity, the equal-valuation test, atom bounds and the valuation term in the integrated cost. |
| [Finding](#finding) | [Archimedean pairs](../../claims/Yin_C_G0995_v5.md#infinite) | I checked the exchange of positions with fixed coefficients and the common sign in (9). |
| [Finding](#finding) | [Finite pairs](../../claims/Yin_C_G0995_v5.md#sampling) | I checked the common reference, simultaneous triple law, collision estimate, conditioning losses and the integration in (10) through (12). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0995_v5.md#selection) | I checked the diagonal factor, the single choice after summation and the strict upper limit in both directions. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0995_v5.md#scope) | I checked the surviving multiplier, the height of powers and the conditional application to nonrational points. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked same-degree minimality, strict decrease, eventual reciprocity and the relative norm argument for every positive power. |
| [Finding](#finding) | [C995 v3 hypotheses and estimates](../../claims/Yin_C_G0995_v3.md#statement) | I matched the full transformation class, the definition of the torsion multiplicity, (B) and the clearing integer of (C). |
| [Finding](#finding) | [C995 v3 local charge](../../claims/Yin_C_G0995_v3.md#local) | I checked the logarithmic product rule, chart choice, degree weights and valuation error for a quotient. |
| [Finding](#finding) | [C995 v3 torsion test](../../claims/Yin_C_G0995_v3.md#torsion) | I checked the odd prime and order four lower bounds and the strict threshold forcing at most two conjugates. |
| [Finding](#finding) | [C995 v3 action](../../claims/Yin_C_G0995_v3.md#action) | I checked the block size, changed representatives, solvable base, relations and lifts fixing the multiplier. |
| [Finding](#finding) | [C995 v3 descent](../../claims/Yin_C_G0995_v3.md#descent) | I checked the product over the torsion class, the finite normal field, the unit and the two choices of denominator. |
| [Finding](#finding) | [C995 v1 field exclusion](../../claims/Yin_C_G0995_v1.md#statement) | I matched (2) at the cyclotomic base to every allowed nontorsion radical. |
| [Finding](#finding) | [C995 v1 supported groups](../../claims/Yin_C_G0995_v1.md#actions) | I checked perfection, pure alternating factors and survival over the solvable closure. |
| [Finding](#finding) | [C995 v1 fixed classes](../../claims/Yin_C_G0995_v1.md#classes) | I checked the vanishing fixed space and the consequence for a product with the permitted multiplier. |
| [Finding](#finding) | [C995 v1 torsion class product](../../claims/Yin_C_G0995_v1.md#compression) | I checked (7) for the finite conjugate set over the cyclotomic field. |
| [Finding](#finding) | [C995 v1 relative differences](../../claims/Yin_C_G0995_v1.md#differences) | I checked the unit and relative action hypotheses for applying C971 v1. |
| [Finding](#finding) | [C1022 v9 hypothesis](../../claims/Yin_C_G1022_v9.md#statement) | I identified the precise external assumption for the numerical application. |
| [Finding](#finding) | [C1022 v9 charge](../../claims/Yin_C_G1022_v9.md#charge) | I checked both signs of the truncated valuation and the norm comparison in (3). |
| [Finding](#finding) | [C1022 v8 local fields](../../claims/Yin_C_G1022_v8.md#local) | I checked the completion decomposition and the integral power basis over the unramified field. |
| [Finding](#finding) | [C971 v1 assumptions](../../claims/Yin_C_G0971_v1.md#statement) | I matched the finite Galois field, relative group, unit and zero fixed component. |
| [Finding](#finding) | [C971 v1 representatives](../../claims/Yin_C_G0971_v1.md#stabilizers) | I checked the two differences, parity adjustments, stabilizer descent and the integrality of four times each signed coordinate. |
| [Finding](#finding) | [C971 v1 differences](../../claims/Yin_C_G0971_v1.md#oriented) | I checked which denominator clears the oriented differences used in C995 v3. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#statement) | I checked the bounded measure, compressed degree, independent factors and rank bound used for the inverse pairs. |
| [Finding](#finding) | [C345 v270 block kernel](../../claims/Yin_C_G0345_v270.md#partition) | I checked the exclusion of linked blocks given the reviewed primitive actions. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked that the reciprocal unit meets the hypotheses for the two actions. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked support on individual blocks and transport of the canonical halves. |
| [Finding](#finding) | [C345 v274 half products](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and height bounds forcing torsion by strictness. |
| [Finding](#finding) | [C904 v281 lifts](../../claims/Yin_C_G0904_v281.md#action) | I checked the fourth power of a cycle lift and removal of the even sign pattern. |
| [Finding](#finding) | [C901 v84 coordinates](../../claims/Yin_C_G0901_v84.md#modules) | I checked the signed basis and the quotient by block constants. |
| [Finding](#finding) | [C901 v150 block bound](../../claims/Yin_C_G0901_v150.md#statement) | I matched (2) to two roots per label at compressed degree equal to the original degree. |
| [Finding](#finding) | [C901 v150 plane curve](../../claims/Yin_C_G0901_v150.md#curve) | I checked independence, joint degree and the dimension and exponent in the height estimate. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, multiplicities and conversion to absolute height in the recorded v2 edition. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the v5 absolute values and local degree weights for any containing number field. |
| [Finding](#finding) | [JT26b U001 local formula](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked the annihilator valuation in v1, Lemmas 3.1 through 3.3, including the zero differential. |
| [Finding](#finding) | [JT26b U001 comparison](../literature/JT26b/Yin_U001.md#comparison) | I checked the unit in the first-order expansion and extension invariance in Lemma 4.2. |
| [Finding](#finding) | [JT26b U001 global conventions](../literature/JT26b/Yin_U001.md#global) | I checked the integral coordinate, local degree weights and finite support in Section 3.2. |
| [Finding](#finding) | [Székely and Rizzo](../literature/SR13/readme.md#real) | I matched the published identity on page 1251 to the independent reflected law and its copies for attribution. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the hypotheses and multiplicative threshold on page 169 for the eventual reciprocal records. |
| [Finding](#finding) | [AV12 U001](../literature/AV12/Yin_U001.md#av12-u001) | I checked the published Theorem 1.1 at dimension one in the two-dimensional torus for the block estimate. |
| [Finding](#finding) | [AV12 degree of definition](../literature/AV12/Yin_U001.md#degree-of-definition) | I checked that the homogenized plane equation bounds the degree parameter. |
| [Finding](#finding) | [Ope26w U001 local conventions](../literature/Ope26w/Yin_U001.md#first-order-ring) | I matched the algebraic lift and integral ambiguity on pages 8 and 10 of the 14 December 2026 edition. |
| [Finding](#finding) | [Ope26w U001 spectral hypothesis](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I checked the conditional use of the first inequality of Theorem 1.1 for a nonrational point. |
| [Finding](#finding) | [Ope26w U001 inspection limits](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the outstanding global premise behind the numerical application. |
| [Finding](#finding) | [R3228](Yin_R_G3228_v1.md#finding) | I compared the prior coverage of the local charge, torsion threshold, supported group and descent in C995 v3. |
| [Finding](#finding) | [R3229](Yin_R_G3229_v1.md#finding) | I matched the reviewed C995 v3 body and the scope of its unit, quotient and denominator checks. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I matched the reviewed C995 v1 body and the evidence for the action and field exclusion. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the reviewed C933 v35 body and its strict record and norm argument. |
| [Finding](#finding) | [R3215](Yin_R_G3215_v1.md#finding) | I matched the reviewed C1022 v9 body and the conditional conversion to ordinary height. |
| [Finding](#finding) | [R3216](Yin_R_G3216_v1.md#finding) | I checked the scope of the nonrational point test and its strict inequality in C1022 v9. |
| [Finding](#finding) | [R2629](Yin_R_G2629_v1.md#finding) | I matched the reviewed C971 v1 body and its stabilizer and denominator evidence. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the scope of the independent alternating action and its reliance on the primitive classification. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked the evidence for supported lifts and the oriented product descent. |
| [Finding](#finding) | [R562 v1210](Yin_R_G0562_v1210.md#finding) | I checked the coverage of the general block bound and the accepted plane curve theorem. |
