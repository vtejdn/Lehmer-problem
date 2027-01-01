---
author: Yin
---

# One quotient radical for the combined height and differential cost

## Finding

I found no mathematical gap in the [reduction in C995 v5](../../claims/Yin_C_G0995_v5.md#statement), including the exception for a radical of one root and the equivalence for a limsup strictly below $c_0$.
For the stated transformations with $H(x)=J_0(x)+2h(x)<(\log 3)/4$ outside that exception, the proof gives a nontorsion unit with $R^{fQ}=(a_i/a_j)^k$ for distinct positions in one block and $k\ne0$.
With $m=\lfloor(b-2)/4\rfloor$, the same unit satisfies $H(R)\le H(x)(b-2)/((1-1/m)(b-4))$ after summing over all places.
The reduction requires no hypothesis on simple discriminant primes or on the global spectral inequality.
This finding concerns the intermediate Claim alone and gives no Task verdict.

At 2027-01-01T08:53 UTC I completed this isolated independent review for Sheng Yin, the human record author.
I was a fresh-context Codex reviewer with no role in developing the proof.
I checked the entire working file through the scope section at SHA-256 `A988373657D1D5D240F6BA92E390AAEC98086E3501D182754E1A38E39E6EF7A9`.
The digest identifies the candidate alone at the time of review.
I formed my initial findings from the candidate and the relevant mathematical bodies of the fixed inputs with assessment histories withheld.
I then checked the applicable input decisions, selected review findings and local source evidence.
I received no proof-development dialogue, prior verdict on this candidate or author defense.

### Records, field action and clearing the exponents

The total measure includes the logarithm of the absolute leading coefficient and counts every root with multiplicity.
At a fixed degree the coefficient bounds at measure at most $\log 2$ give finiteness, so the degrees of shrinking strict records tend to infinity.
A removable zero or a positive-measure proper factor would contradict strict decrease, and below $\log 2$ the extreme coefficients have modulus one.
Smyth's strict threshold gives eventual reciprocity and hence constant term one for the monic records.
If $F=\mathbb Q(\alpha^n)$ had smaller degree, the conjugates over each embedding of $F$ would have equal moduli.
The relative norm would therefore have positive total measure $\mu/[F:\mathbb Q(\mathrm N_{\mathbb Q(\alpha)/F}\alpha)]$ in smaller degree, violating strictness.
Thus distinct roots have nontorsion quotient.
The block input of C995 v3 applies at ceiling one with two roots per inverse pair and gives $b\ge d^{2/3}$ eventually.

For C995 v1 take $K=E$ and $D=1$.
The supported alternating factors are perfect, and commuting a three-cycle with a double flip on a moved and a spare position produces a double flip on the moved position and its image.
Thus the enlarged group $J$ in the inversion case is also perfect.
It fixes the abelian intersection $L\cap E$ and fixes $B$ by its action on blocks.
A basis of $EBL\cap\mathcal S$ over $EB$ lies in one finite solvable Galois extension of $EB$ by taking a finite compositum.
Restriction to the intersection kills $J$ since its image is perfect and solvable.
This gives lifts fixing $\mathcal S$, including all torsion.
Changing representatives on a set $U$ introduces flips on $U\mathbin{\triangle}\pi U$ in that block, an even set removable by double flips.
The new pure permutations therefore still act over the same base.

The class $[y]$ is nonzero.
A vector in the span of the root classes fixed by $J$ has zero coefficients by double flips in the inversion model or constant coefficients on each oriented block in the sum-zero coordinates.
In the latter model each half product is torsion by strictness since its degree is at most $2u<d$ and its measure at most $2ub\,h(\alpha)=\mu$.
Thus the fixed space vanishes in both models, excluding $y$ and hence $x=cy$ from $\mathcal S$.

Since $J_0(x)+h(x)\le H(x)<\tau$, a torsion quotient of conjugates of order above two is impossible.
Such a quotient would have a power of odd prime order or order four, giving charge at least $(\log 3)/2$ by the cyclotomic calculation and the power rule.
The quotient bound gives an upper bound $2(J_0(x)+h(x))<2\tau=(\log 3)/2$, a contradiction.
The torsion class over $E$ therefore has size $f\in\{1,2\}$.
Its product $\epsilon x^f$ belongs to $EL(c)$ because fixing $EL(c)$ fixes $[x]$ and permutes these factors.
Rational conjugation preserves the family of solvable extensions defining $\mathcal S$, so a finite normal closure inside it accommodates $c$ and the necessary coefficients from $E$.
This gives $L_0$ as required and $z=\epsilon y^f\in L_0L$ is a unit with class $f[y]$ and zero fixed component.

In the inversion case write $[z]=\sum_i q_i[a_i]$.
The two double flips meeting at $i$ in the descent of C995 v3 isolate $4q_i[a_i]$ in $\mathbb Q(a_i)$.
A fractional $4q_i$ would yield a positive measure below $\mu$ through degree $d$ after subtracting its floor.
Thus $Q=4$ works through any sign changes with the corresponding negations of $m_i$.
In the oriented case the least common denominator $Q$ of the within-block differences suffices since subtracting a reference coefficient on each block leaves the class unchanged.
Only the differences need integral multiples here, so the further factor two in the field construction of C971 v1 is unnecessary.

### Exact transport and the choice of partners

The first cycle difference has coefficient $(m_i-m_k)/Q$ at $i$ and zero at $l,h$.
The second cycle moves that entry to $l$ and leaves the other terms of the first difference unchanged, so the second difference has class $(m_i-m_k)([a_i]-[a_l])/Q$.
Transport to a common ordered pair and integer powers from Bézout's identity therefore give the required class for $g_I$ in $L_0L$.
Its pointwise pair stabilizer in $\Gamma$ has factors $A_{b-2}$ and the other $A_b$.
It is perfect and fixes torsion, so the multiplier of a representative is a trivial character.
This makes transport of the actual unit well defined.

Two spare letters allow parity correction on triples.
The preliminary triple defect is consequently a single torsion value per block, and dividing all off-diagonal entries by it gives the product law on distinct triples.
Using the triples $(s,t,v)$ and $(t,s,v)$ gives $T_{st}T_{ts}=1$, covering repetitions with $T_{ss}=1$.
The remaining power defect is constant on distinct pairs and obeys the product law, so it equals its square and is one.
In (4) the reference term cancels under permutation of the block.
Equivariance gives $\sigma(T_{\pi i,i})T_{\sigma i,i}=T_{\sigma\pi i,i}$, so both sides are cocycles of the same class.
Their ratio is a homomorphism to fixed torsion and is trivial by perfection of $\Gamma$.

With $m=\lfloor(b-2)/4\rfloor$ one has $m\ge3$ and $2m\le b/2-1$.
A class of size between $b/2$ and $b-2$ supplies two disjoint pools for two marks outside it.
If all classes are smaller, marking a minimum and a maximum leaves each at least $2m$ eligible partners of the required sign, so choosing the first pool leaves room for the second.
If only singleton exceptions occur, two exceptional blocks each have $b-1\ge m+2$ common positions for a pool and a reserved swap.
In the oriented case fewer such exceptions leave either zero class or a rational multiple of one root class, which gives the excluded alternatives since $[z]=f[y]$.
In the inversion case balancing signs among $r'\ge2$ nonzero entries bounds every multiplicity by $\max(b-r',\lceil r'/2\rceil)\le b-2$.
If every block has at most one nonzero entry the exclusions force two occupied blocks.

In a shared block the two disjoint swaps are even together.
In separate blocks each reserved swap restores parity and contributes one in (4).
The marked swap contributes exactly $T_{j,i_l}^{(m_{i_l}-m_j)/g_{I_l}}$.
Taking the prescribed roots gives (5) since a lift fixes $c,\epsilon$ and the only remaining ambiguity is a sign.
The same choices of roots work for every embedding because (5) holds in the algebraic closure.
Each resulting $R_{lj}$ is a unit with a nonzero power equal to a nonzero integral power of a nontorsion quotient.

### Averaging the actual costs

Taking a normal closure puts the finitely many indicated choices in one finite Galois field $N$.
Each fixed lift restricts to an automorphism of $N$, so precomposition preserves uniform embeddings even if the lifts were chosen separately.
At $p$ the number of embeddings for a place is its local degree, and the product formula with the same weights gives $A(x)+V(x)=2h(x)$.
For unit quotients $V=0$.

At a fixed complex embedding the two independently chosen partners give independent real variables $X,Y$ as in (7).
For the tails of $X$ and $-c'-Y$ at a threshold, with probabilities $a,b'$, the expected indicator distance is $a+b'-2ab'$.
Subtracting the half sum of the two independent-copy distances leaves $(a-b')^2$.
Integration is finite by finite support and gives the factor one half in (7) upon averaging embeddings via (5).
For distinct partners in one pool, even permutations interchange $j,j'$ while fixing $i$ and correcting parity on spare letters.
With $u,v$ as in (9), subtracting the two signed expressions gives $(d_j+d_{j'})(u-v)$.
The common sign gives $|d_j+d_{j'}|=|d_j|+|d_{j'}|$, and exchangeability makes the mean of $|u-v|$ equal to each of the means of $|u|,|v|$.
Dividing by $fQ$ gives (9) with the stated factors of two on the individual heights.

At finite places the unramified coefficients lift integrally in the first-order comparison.
For a uniformizer $\pi$ of ramification index $e$ and Eisenstein polynomial $g$, the reductions of $g(\langle\pi\rangle)$ and $\xi$ have the same tilt valuation $e\nu(\pi)=\log p$.
The quotient $g(\langle\pi\rangle)/\xi$ in the integral period ring therefore evaluates to a unit, so expansion gives $\nu(\partial\pi)=-\nu(g'(\pi))$ for this lift.
For $U(\pi)$ the resulting charge is $(\nu(g'(\pi))-\nu(U'(\pi)))_+$, including zero when $U'(\pi)=0$.
This agrees with the annihilator valuation of $U'(\pi)d\pi$ and is independent of extension by the common algebraic lift.
The product rule modulo integral elements passes to $\lambda_t$ for units because $t\ge0$.
The kernel is exactly the units of charge at most $t$, and signs lie in it even at two.

All images in (5) have the same valuation at fixed $\omega$.
For their integral coordinates $w,w'$ the ratio $v=w/w'$ is a unit.
The product rule bounds $\nu(w'\partial v)$ below by the negative of the larger charge, and subtracting $\nu(w')=a$ gives (B) since inversion preserves unit charge.
Thus two choices of charge at most $t-a$ give identical sums of the two $\lambda_t$ classes.
For $t<a$ the event is empty.
Otherwise its mass is bounded by a single convolution atom, at most the geometric mean of the collision probabilities by Cauchy–Schwarz and hence at most their arithmetic mean.
Taking complements bounds the tail of the image charge from below by the mean of the two quotient tails.
For each choice the set of $t\ge0$ with $\mathfrak j>t-a$ has length $\mathfrak j+a$, so the valuation cost is counted exactly once.
Only finitely many primes ramify in $N$ or support a nonzero valuation of $x$.
This justifies integration, averaging and summation in (8), and adding (7) gives (6).

### Sampling distinct positions and selecting one unit

The identity $T_{jo}/T_{io}=T_{ji}$ makes $h_j(Z_j-Z_i)$ the class of $R_j$ even if the reference coincides with an index or moves under the permutation.
The possible signs disappear in the quotient defining $\lambda_t$.
Precomposing with lifts of uniform even permutations samples an ordered triple without replacement by transitivity on triples, with the same two integer coefficients at every embedding.

For the comparison with replacement, condition on $I'$ and put $\rho=p_{h_j}$ and $\rho'=p_{h_{j'}}$ for the two individual disagreement probabilities used to bound (10).
Translation of either distribution leaves its sum of squared masses unchanged.
The conditional equality probability is at most $\sqrt{(1-\rho)(1-\rho')}$, so disagreement has probability at least $(\rho+\rho')/2$.
The coincidences $I'=J'$ and $I'=K'$ contribute $\rho'/b$ and $\rho/b$ respectively to disagreement.
For $J'=K'$ disagreement requires at least one of the two multiples of the shared difference to be nonzero, costing at most $(\rho+\rho')/b$.
A triple coincidence contributes zero.
The lower bound restricted to distinct triples is therefore $(1-4/b)(\rho+\rho')/2$ before conditioning.
Dividing by $(1-1/b)(1-2/b)$ gives (11) since the two distinct-pair probabilities are $\rho/(1-1/b)$ and $\rho'/(1-1/b)$.
This covers repeated class values, zero probabilities and noninvertible integer multipliers.
Averaging over the embeddings returns the tails of the fixed quotient and its two factors, giving (12) upon integration and summation.

The factor $(b-4)/(b-2)$ also weakens (9) legitimately by nonnegativity.
In each pool the diagonal in (6) costs zero and each index occurs $m-1$ times in either coordinate off the diagonal.
Thus the remaining factor is $1-1/m$, and the right side is the product of these two factors times the ordinary mean of the $2m$ global costs.
Selecting a term at most this mean gives (1) with indices $j,i_l$ and exponent $d_{lj}$ in (5).
The product of factors is positive already at $b=14$ and its reciprocal is $1+O(1/b)$.
Keeping the exceptional transformations unchanged and applying this bound on the other terms preserves a limsup strictly below $c_0$ after discarding a finite prefix.
The reverse implication follows by inclusion since any change of representatives can be absorbed in the original exponents.
Passing to the $fQ$-th power could multiply the height by $fQ$.

### Source evidence and limits

The cited local evidence suffices for these uses.
I checked the fixed mathematical bodies against the digests in [R3228](Yin_R_G3228_v1.md#finding), [R3229](Yin_R_G3229_v1.md#finding), [R2840](Yin_R_G2840_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding), [R2629](Yin_R_G2629_v1.md#finding), [R3215](Yin_R_G3215_v1.md#finding) and [R3216](Yin_R_G3216_v1.md#finding) using the text before assessment history with LF endings and one final newline.
I used these reviews at the record, group, denominator, local comparison and conditional height interfaces above.
I relied on the recorded source inspections for the indicated editions, including the attribution on page 1251 of Székely and Rizzo, and checked the finite energy identity directly.
I did not reread the original publications, repeat the classification arguments underlying the canonical partition or reconstruct the period ring foundations.

For the conditional application, $x\notin\mathcal S$ implies $x\notin\mathbb Q$.
The first inequality of Ope26w used in C1022 v9 has local summand $-j_v$ for negative $d_v$ and a nonnegative summand for $0\le d_v\le c_v$ since the penalty is at most $(\sqrt2-1)^2d_v$.
With $2h_2\le2h+\log 2$ this gives $H(x)>0.8588-\log 2$ under that hypothesis.
The bounds $2/3<\log 2<0.7$ and $\log 3>1$ put this threshold strictly between zero and $\tau$.
The global hypothesis remains unverified here, and the reduction leaves open whether either restricted type attains the proposed margin along hypothetical shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C995 v5 statement](../../claims/Yin_C_G0995_v5.md#statement) | I checked the record range, allowed multipliers, cost threshold, exception, bound (1) and both directions of the sequence assertion. |
| [Finding](#finding) | [Equivariant radicals](../../claims/Yin_C_G0995_v5.md#transport) | I checked (2) through (4), the stabilizer, both defect normalizations and the torsion ambiguity of the lifts. |
| [Finding](#finding) | [Disjoint swaps](../../claims/Yin_C_G0995_v5.md#choices) | I checked both block models, the pool sizes, the reserved positions and the exact powers and signs in (5). |
| [Finding](#finding) | [Averaging at all places](../../claims/Yin_C_G0995_v5.md#distance) | I checked the embedding weights, energy identity, convolution estimate, valuation shift and passage from (7) and (8) to (6). |
| [Finding](#finding) | [Archimedean comparison](../../claims/Yin_C_G0995_v5.md#infinite) | I checked the exchange of two partners and the common sign in (9). |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_G0995_v5.md#sampling) | I checked reference cancellation, conditional collisions, all index coincidences and the averaging in (10) through (12). |
| [Finding](#finding) | [Global selection](../../claims/Yin_C_G0995_v5.md#selection) | I checked the diagonal loss, the mean of the global costs and the strict limsup bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0995_v5.md#scope) | I checked the multiplier exception, the height cost of powering and the conditional application. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness among all degrees through the given degree and the eventual hypotheses on shrinking records. |
| [Finding](#finding) | [C995 v3 hypotheses and estimates](../../claims/Yin_C_G0995_v3.md#statement) | I matched the class of transformations, the charge, the equal-valuation bound (B) and the threshold in (C). |
| [Finding](#finding) | [C995 v3 action](../../claims/Yin_C_G0995_v3.md#action) | I checked the block size, survival over the solvable field, changes of representatives and the half products. |
| [Finding](#finding) | [C995 v3 local rules](../../claims/Yin_C_G0995_v3.md#local) | I checked the integral chart, the unit product and power rules, the quotient estimate and the embedding average. |
| [Finding](#finding) | [C995 v3 torsion test](../../claims/Yin_C_G0995_v3.md#torsion) | I checked the charge floor for orders above two and its implication for the multiplicity over the cyclotomic field. |
| [Finding](#finding) | [C995 v3 descent](../../claims/Yin_C_G0995_v3.md#descent) | I checked the finite normal field, the unit representing the multiplied class and the two choices of clearing integer. |
| [Finding](#finding) | [C995 v1 field exclusion](../../claims/Yin_C_G0995_v1.md#statement) | I applied (2) with the cyclotomic base and relative degree bound one. |
| [Finding](#finding) | [C995 v1 supported groups](../../claims/Yin_C_G0995_v1.md#actions) | I checked perfection, support and the required alternating actions over the base. |
| [Finding](#finding) | [C995 v1 fixed space](../../claims/Yin_C_G0995_v1.md#classes) | I checked the vanishing of the fixed space and the consequence for a nontorsion radical times a multiplier. |
| [Finding](#finding) | [C995 v1 torsion class](../../claims/Yin_C_G0995_v1.md#compression) | I checked the product over the finite torsion class in the descent of C995 v3. |
| [Finding](#finding) | [C971 v1 hypotheses](../../claims/Yin_C_G0971_v1.md#statement) | I matched the zero fixed component and the relative action in the denominator argument of C995 v3. |
| [Finding](#finding) | [C971 v1 differences](../../claims/Yin_C_G0971_v1.md#stabilizers) | I checked the descent of the double flip difference to the field of one root and its integrality consequence. |
| [Finding](#finding) | [C971 v1 denominators](../../claims/Yin_C_G0971_v1.md#oriented) | I distinguished the common denominator of differences from the integer used for subsequent field removal. |
| [Finding](#finding) | [C1022 v9 premise](../../claims/Yin_C_G1022_v9.md#statement) | I identified the sole spectral hypothesis in the comparison. |
| [Finding](#finding) | [C1022 v9 conditional test](../../claims/Yin_C_G1022_v9.md#charge) | I checked the chart, finite summand, norm comparison and strict constant in (3). |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure including the leading coefficient and multiplicity. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute height, local degrees and valuation scaling. |
| [Finding](#finding) | [JT26b U001 differential](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked the annihilator valuation in the integral power basis at the stated normalization. |
| [Finding](#finding) | [JT26b U001 comparison](../literature/JT26b/Yin_U001.md#comparison) | I checked the first-order identification in Lemma 4.2 and invariance under extension. |
| [Finding](#finding) | [JT26b U001 global conventions](../literature/JT26b/Yin_U001.md#global) | I checked the projective coordinate, field independence, finite support and local weights. |
| [Finding](#finding) | [SR13 attribution](../literature/SR13/readme.md#real) | I checked the recorded identity before (2.3) and its factor two for independent real variables. |
| [Finding](#finding) | [Ope26w U001 local conventions](../literature/Ope26w/Yin_U001.md#first-order-ring) | I used the square-zero expansion and the ambiguity modulo integral elements in the local comparison. |
| [Finding](#finding) | [Ope26w U001 spectral hypothesis](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I matched the first inequality of Theorem 1.1 at the nonrational point for the conditional comparison. |
| [Finding](#finding) | [Ope26w U001 limits](../literature/Ope26w/Yin_U001.md#audit-scope) | I retained the conditional status of the global comparison. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold used for reciprocity in C933 v35. |
