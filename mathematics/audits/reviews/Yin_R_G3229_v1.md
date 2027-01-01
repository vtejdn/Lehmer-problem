---
author: Yin
---

# Height and differential charge of products of conjugates

## Finding

I find no mathematical gap in (A) through (E) of [C995 v3](../../claims/Yin_C_G0995_v3.md#statement) or in the stated consequences at their specified hypotheses.
The obstruction is uniform over the allowed multipliers and radicals for each sufficiently large strict record.
It excludes a violation of the conditional height test on shrinking records with a fixed positive margin above $\kappa$ in $S(T)$.
It gives no such margin for arbitrary records and no verdict on either alternative of the Lehmer problem.

At 2027-01-01T08:22 UTC I completed this independent review for Sheng Yin, the human record author.
I was a fresh-context agent with no role in developing the proof.
I checked the entire working file at SHA-256 `3D368F4BC6B9BB3E41C865026D2FC5CCBA1438C442DB457D158BE88A0808E47E`, including its motivation, statement and all eight sections from local derivatives through the final scope discussion.
This hash identifies the candidate alone at the time of review.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, without proposer discussion, defenses or prior findings.
I then checked the fixed input decisions, applicable review findings and local source audits at the uses bound below.

### Measures, labels and actions on roots

Removing a power of $X$ leaves the boundary integral unchanged.
The interior corrections in Jensen's formula cancel the negative root logarithms in the constant term, with zero correction at circle roots and multiplicities retained.
Thus the total includes $\log|A|$, and division by the degree gives absolute height for a primitive minimal polynomial.
For a nonzero root the reversed primitive polynomial has the same measure and degree, giving $h(z^{-1})=h(z)$ even with denominators.

At fixed degree the coefficient bounds at measure at most $\log 2$ give finiteness.
On a shrinking sequence the degrees therefore diverge, and a proper factorization would give a positive competitor of lower degree.
Strict decrease excludes zero roots, and the bound below $\log 2$ forces a unit constant term.
Smyth's strict threshold gives reciprocity eventually.
If a power lowered the degree, the conjugates over the power field would have equal moduli.
Taking the relative norm would preserve the sum of positive logarithms over each fiber and give a positive measure at most $\mu$ in lower degree after removing embedding multiplicity.
This verifies the use of power preservation and excludes torsion quotients between distinct roots.
Reciprocity then identifies the two roots per label exactly, and the quadratic equation over the trace identifies $n=d/2$ distinct integral conjugates.

I used the reviewed partition of C345 v270 with compressed degree $d$ and ceiling one.
For two different labels in a common block, equality of positive heights makes any proportionality of their classes have scalar of absolute value one, which the label distinction excludes.
Their joint degree is at most $2d(b-1)$ by the first root stabilizer.
The curve estimate of C901 v150 therefore gives $16\mu^2(29920\log(8d))^{36}\ge d/(2(b-1))>u$, also for $u=1$.
Hence $b=d/(2u)\ge d^{2/3}$ eventually, uniformly in the transformation.

The fourth power of a lift of a supported three-cycle fixes the roots outside its three pairs and has sign product one around the cycle.
In the inversion case double flips remove the remaining signs and also correct the even symmetric difference from changing representatives.
In the oriented case the unique supported lifts give two orbits exchanged by inversion, which rational conjugation transports as whole halves.
The alternating groups are perfect, and commuting a three-cycle with a flip on one moved and one spare letter generates a prescribed double flip.
Thus $J$ is perfect.
It fixes $L\cap E$ by abelianity and fixes $B$ by its block action.
Its image on the intersection of $EBL$ with any finite solvable Galois extension of $EB$ is both perfect and solvable, hence trivial.
The intersection with $\mathcal S$ is finite over $EB$ and a basis lies in a single such extension by taking a finite compositum.
Galois restriction therefore gives lifts fixing $\mathcal S$.
Normality over $\mathbb Q$ follows from normality of $EB$ and stability of this family of extensions under conjugation.

In the inversion case a nonzero relation on the representatives would yield a nonzero relation on at most two labels by subtracting its image under a double flip meeting its support.
The independence of different labels excludes this, and double flips force every invariant coordinate to vanish.
In the oriented model the degree bound $2u<d$ and measure bound $2ub\,h(\alpha)=\mu$ force each half product to be torsion by strictness and the zero height criterion.
The rank lower bound $ub-u$ leaves precisely the block sums as relations.
An invariant vector in the sum-zero coordinates is constant and hence zero on each block.
The class of $y$ is nonzero and its images under the lifts are determined by the rational coefficients on the roots.
Consequently $y$ and $x$ lie outside $\mathcal S$, and averaging this class gives zero.
The product of one image of $x$ for each element of $J$ thus has height $|J|h(c)$ and at most $|J|h(x)$, without any requirement that the lifts form a subgroup.

### Local comparison, quotients and torsion

In the first-order ring, changing a representative by $\xi U$ shifts the derivative by $-\theta(U)$.
Expansion modulo $\xi^2$ gives the product rule modulo integral elements, and division by a unit gives the additive logarithmic derivative on units.
Multiplication of its class by a nonzero integer shifts a negative valuation by $\ell_p$ of its absolute value up to truncation, including inversion and annihilation.
The zero exponent separately gives zero charge.

I checked the local comparison in the JT26b audit using the power basis over the unramified ring in C1022 v8.
The distinct fractional valuations of the basis terms detect integrality, and interpolation in the trace pairing gives the inverse different by division by $A_\pi'(\pi)$.
The unramified coefficients lift integrally through roots of unity of order prime to $p$, with the simple root lift agreeing with the algebraic splitting.
Modulo $p$ the numerator $A_\pi(\langle\pi\rangle)$ has tilt valuation $e\nu(\pi)=\log p$, equal to that of $\xi$.
Its quotient by $\xi$ thus evaluates to a unit.
Expanding the polynomial at the lift of $\pi$ gives $\nu(\partial\pi)=-\nu(A_\pi'(\pi))$ for that representative.
Multiplication by $U'(\pi)$ and truncation give (2), including zero derivative and the unramified case.
The common algebraic lift gives extension invariance, and (2) gives invariance under valued isomorphisms.
Each completion accounts for exactly its local degree in the embedding count, proving (3) and field independence with finite support.

For equal valuations the charts agree and $w=t/t'$ is a unit.
The product rule bounds $\nu(t'\partial w)$ below by the negative of the larger charge even when $t'$ is a nonunit.
Subtracting $\nu(t')=|\nu_v(z)|$ gives (B) for the quotient or its inverse.
The finite absolute valuations sum with weights to at most $h(z)+h(z^{-1})=2h(z)$.
Bounding the maximum by the sum yields (5) for conjugates with unit quotient and (6) with the additional $h(c)$ from $h(x/c)$.

The two shifted cyclotomic polynomials are Eisenstein by reduction and their constant terms.
Their derivatives at the uniformizer have valuations $(1-1/(p-1))\log p$ and $(k-1)\log 2$, respectively.
The charge away from the order vanishes by powering, and the local values at the indicated prime hold at every embedding.
Every order above two admits a power of odd prime order or order four, so the global charge is at least $(\log 3)/2$ since powering a unit cannot increase it.
Equation (5) gives the threshold $\tau$ even for two different conjugates of $x$.
Below it the torsion class among the $E$-conjugates is contained in $\{x,-x\}$.

### Descent of representatives and the common divisor

The finite torsion class over $E$ has product $\gamma$ equal to $x^f$ times torsion, so $h(\gamma)=f h(x)$.
An automorphism fixing $EL(c)$ fixes $[x]$ and permutes this class, giving $\gamma\in EL(c)$.
Normality of $\mathcal S$ permits taking the finite normal closure $L_0$ of $c$ and the finitely many needed coefficients from $E$ inside $\mathcal S$.
Then $z=\gamma/c^f\in L_0L$ is a unit since $y^r$ is a unit and $z/y^f$ is torsion.
The relative action contains $J$, and $[z]=f[y]\ne0$ has zero fixed component as required by C971 v1.

Applying the two differences retains $4q_i[a_i]$ for the flips and $(q_i-q_k)([a_i]-[a_l])$ for the cycles, since only $i$ meets both supports.
The perfect subgroup on the remaining $b-1$ or $b-2$ positions fixes the resulting class and acts trivially on the roots of unity of $L_0L$.
Its multiplier on the representative is therefore a homomorphism to an abelian group and vanishes.
A $\mathbb Q$-automorphism of the compositum fixing $a_i$, or fixing $a_i,a_l$ in the oriented case, preserves the block and in the latter case the chosen half.
The complementary subgroup can correct the two or three auxiliary images with spare letters for permutation parity and, when needed, flip parity.
The adjusted automorphism commutes with the two operators on all roots and on $L_0$, since the operators fix $L_0$ pointwise and $L_0$ is normal.
The first difference of the adjusted conjugate quotient of $z$ is torsion because its relevant coordinates vanish.
The second kills that torsion.
Undoing the adjustment preserves the representative, proving descent to $\mathbb Q(a_i)$ or $\mathbb Q(a_i,a_l)$ itself.

The first difference cancels $c^f$, so each double difference has height at most $4f h(x)$.
Subtracting the floor of a fractional $4q_i$ in the one-root field would give positive measure less than $\mu$ through degree $d$.
Thus $Q=4$ works and $|q_i|\mu/d\le f h(x)$.
Reversing one representative if needed produces a nonconstant block without increasing the maximum absolute coefficient.
Equation (8) gives $g\le8f h(x)d/\mu\le32f h(x)dW_d^{18}$.

For oriented halves the $b-1$ ratios at fixed $i$ have equal heights and product $a_i^b$ up to torsion.
This gives $(b-1)h(a_i/a_l)\ge b\mu/d$ and $|q_i-q_k|\mu/d\le4f h(x)$ by homogeneity of height on classes, obtained by clearing a rational denominator.
Transporting the descended representatives to one ordered pair and taking integer combinations with the ratio realizes $([a_i]-[a_l])/Q$ for the least common denominator of all differences.
The stabilizer orbit of $a_l$ has size $b-1$ and the norm gives $b[a_i]/Q$ in the one-root field, forcing $Q\mid b$.
Together with a $Q$-th root of $a_i$ this representative gives an independent pair by the block relations, of joint degree at most $D=Qd(b-1)$ and height sum at most $3\mu/(Qd)$.
The more than $D$ monomials through degree $\lceil\sqrt{2D}\rceil$ are linearly dependent over $\mathbb Q$ at this pair.
A vanishing irreducible factor over $\mathbb Q$ defines a proper $\mathbb Q$-irreducible plane curve in the torus through the pair.
Independence excludes every proper torsion coset, and homogenization bounds the degree of definition by $2\sqrt D\le2d^{3/2}$.
The AV12 bound in dimension two with curve dimension one gives $3\mu/(Qd)\ge1/(2\sqrt D W_d^{18})$ and hence $uQ\le18\mu^2W_d^{36}$.

Subtracting one reference coefficient per block preserves the class and gives integer exponents after multiplication by $Q$.
C971 uses twice this denominator to obtain an equivariant choice, which the present list does not require.
Some block is nonconstant since $[z]\ne0$, and $g\le4Q f h(x)d/\mu\le72f h(x)dW_d^{36}$.
In both models the residual torsion belongs to $E$.
Below $\tau$ we have $f\le2$ and $h(x)<\tau$, giving $g<G_d$ since $144\tau=36\log 3$.
The stated estimate $\log g\le\log d+36\log\log(3d)+O(1)$ follows from $\log(8d^{3/2})\le2\log(3d)$ with an absolute constant.

### Counting at all primes

Fix the integer list before choosing a prime.
At that prime a nonzero within-block difference attains $\operatorname{ord}_p(g)$.
A lift of the supported three-cycle over $\mathcal S$ fixes the multiplier and the torsion factor.
In (10) the three exponents divided by $g$ sum to zero and one is a unit at $p$, so at least two are units even at $p=2$.
The quotient before powering is a unit at every finite place because its positive power is.
Applying (B) to this quotient and using that powering cannot increase its charge gives (11) with the valuation term counted once and no factor $fQ$.

Restriction from the finite normal averaging field is onto the group on $L$.
Transitivity gives uniform blocks, and the supported even permutations transport any ordered triple of distinct positions to any other in a fixed block by correcting parity on two unused positions.
Inversion preserves each charge.
For $s$ positions above $t\ge\ell_p(g)$, exactly $2s(b-s)(b-s-1)$ ordered triples put a single high position in one of the two marked slots.
This count is zero with fewer than two low positions.
The marked high term alone has charge greater than $t-\ell_p(g)$ after multiplication by its exponent, including when another exponent vanishes or a low charge equals $t$.
The unique least valuation precludes cancellation modulo integral elements.
Integrating the tail probability gives $J_p(R)$ and a lower bound with factor $2F_b$ averaged over blocks.
Summing (11) with the cycle chosen separately at each prime and using (4) absorbs the factor two and proves (D) for one common $g$.

### Discriminant support and the oriented identity

At an odd prime dividing $\operatorname{disc}T$ exactly once, multiplication by $T'$ has determinant of valuation one under $\operatorname{ord}_p$.
Its reduction has nullity one, since a larger nullity would allow invertible row operations producing two rows divisible by $p$ and force divisibility of the determinant by $p^2$.
The kernel dimension equals the degree of the reduced gcd, so there is one double residue and every other root is simple.
The two colliding roots form a locally invariant unordered pair.
Their sum belongs to $\mathbb Z_p$ and their squared difference belongs to $p\mathbb Z_p^\times$ since every other difference is a unit.
Thus their difference is a uniformizer in a totally ramified quadratic extension, and the derivative of its minimal polynomial there equals twice the uniformizer.
The two expressions for the roots have unit slopes $\pm1/2$, giving (12) by (2).

The trace derivative $1-a_i^{-2}$ is integral, so both colliding positions have charge at least $(\log p)/2$.
At a simple residue $T'$ is a unit, killing the trace differential.
A positive charge upstairs then requires $a_i^2\equiv1$, giving at most two additional simple positions above the residues $\pm2$, also when the collision is at a branch value.
Thus $s\le4$ in each block and $F_b(s)\ge\rho_b s/b$.
For $p\nmid g$ the two high positions persist throughout $0\le t<(\log p)/2$, yielding $\rho_b\log p/n$ even if they lie in different blocks.
Discarding the other simple discriminant primes costs at most $(\log g)/n$ inside the positive part because their product divides $g$.
Below $\tau$ use (C), and at or above $\tau$ the minimum in (A) already applies.

For (E) the subgroup of valuation at least $-t$ contains the integral elements.
The classes of two logarithmic derivatives modulo this subgroup agree precisely when the quotient of the two units has charge at most $t$.
The ordered pair is uniform conditional on its target block and occurring half, and simultaneous inversion changes both signs and preserves equality.
Counting equal pairs gives $\sum_j r_{p,I,j}(t)(r_{p,I,j}(t)-1)$, with denominator $b(b-1)$.
Powering shifts the tail integral to $\ell_p(q)$, proving (E) with the same $q$ at all primes.
The integrals in both formulas are bounded in support by the local charges of the roots and vanish at primes unramified in $L$.
The ratio has nontorsion class, so none of its positive powers can be a rational unit, and subadditivity gives the height bound $2q\mu/d$.

### Source evidence and limits

I found the cited local source evidence sufficient at these uses.
I used the recorded editions and inspections in the bindings and checked their application here.
I accepted the period ring structure, Smyth's theorem and the published Amoroso and Viada height estimate at those scopes.
I did not inspect the original publications anew, reconstruct the foundations of the period ring or repeat the upstream classification proofs underlying the reviewed block action.
The JT26b comparison uses the common lift for extension invariance and needs no separate reliance on transitivity of the different.
The local calculation uses no global theorem from JT26b.

In the first inequality of Ope26w the local summand is $-j_v$ for negative truncated valuation.
For $0\le d_v\le c_v$ the subtracted square is at most $(\sqrt2-1)^2 d_v$ since $2c_v-d_v\ge d_v$, so the summand is nonnegative.
The archimedean norm comparison adds at most $\tfrac12\log 2$ to height, giving the strict test in C1022 v9.
The global spectral premise remains unverified here.
Independently, $\rho_b\to1$, $(\log G_d)/n\to0$ and $\kappa<\tau$ give the claimed exclusion for fixed positive margin.
For a squarefree polynomial discriminant the omitted dyadic term is at most $(\log 2)/n$ and the field discriminant divides the polynomial discriminant by the square of the order index.
The Minkowski estimate $\sqrt{|\Delta|}\ge(\pi/4)^{r_2}n^n/n!$ with $2r_2\le n$ gives $S(T)\ge2+\log(\pi/4)-o(1)$ in this case.
At high occupancy the triple count can vanish.
In the oriented case a common $q\le Cd$ meeting the proposed charge bound would suffice because twice the height is at most $4C\mu$.
Both the existence of such a power and the required discriminant control remain unresolved on arbitrary shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C995 v3 statement](../../claims/Yin_C_G0995_v3.md#statement) | I checked all quantifiers, normalizations and bounds (A) through (E). |
| [Finding](#finding) | [Local derivatives](../../claims/Yin_C_G0995_v3.md#local) | I checked the integral ambiguity, comparison, embedding weights and inequalities (1) through (6). |
| [Finding](#finding) | [Torsion quotients](../../claims/Yin_C_G0995_v3.md#torsion) | I checked (7) for odd primes and powers of two, the order four endpoint and the threshold for the conjugate count. |
| [Finding](#finding) | [Supported permutations](../../claims/Yin_C_G0995_v3.md#action) | I checked (8), both actions on roots, survival over the solvable closure, nonrationality and the multiplier height. |
| [Finding](#finding) | [Clearing the exponents](../../claims/Yin_C_G0995_v3.md#descent) | I checked compression, the finite normal field, both stabilizers, (9) and the uniform bound (C). |
| [Finding](#finding) | [Three positions](../../claims/Yin_C_G0995_v3.md#triples) | I checked the choice of cycle at each prime in (10), the loss in (11), the conditional count and the integral in (D). |
| [Finding](#finding) | [Simple discriminant primes](../../claims/Yin_C_G0995_v3.md#simple) | I checked the unique collision, (12), all possible branch residues, the loss from the common divisor and (A). |
| [Finding](#finding) | [Oriented pairs](../../claims/Yin_C_G0995_v3.md#pairs) | I checked the simultaneous signs, equality classes, integral in (E), nonrationality and height bound. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0995_v3.md#scope) | I checked the squarefree example, the common power condition and the limits of the exclusion. |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0995_v3.md#origin) | I checked the conditional test and the distinction between the previous relative cost and the present absolute cost. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the degree cutoff, strictness against all integer polynomials, reciprocity and the norm under a degree drop. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | I matched the compressed labels, measure ceiling and degree range to the canonical partition. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the independent alternating factors on the inverse pairs and transitivity on blocks. |
| [Finding](#finding) | [C345 v270 rank](../../claims/Yin_C_G0345_v270.md#rank) | I checked the rank lower bound used with the disjoint half sums. |
| [Finding](#finding) | [C345 v274 statement](../../claims/Yin_C_G0345_v274.md#statement) | I checked the hypotheses for the two actions on actual roots. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the supported lifts, double flips and transport of entire halves. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and height of a half product and the resulting relations at a strict record. |
| [Finding](#finding) | [C901 v150 statement](../../claims/Yin_C_G0901_v150.md#statement) | I checked (2) at two roots per label, including the single block. |
| [Finding](#finding) | [C901 v150 curve](../../claims/Yin_C_G0901_v150.md#curve) | I checked the two joint degree estimates using the plane curve argument and the height constants. |
| [Finding](#finding) | [C995 v1 statement](../../claims/Yin_C_G0995_v1.md#statement) | I checked the fields with base equal to the cyclotomic field and the intersection in (2). |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked perfection and lifting through the finite intersections with solvable extensions. |
| [Finding](#finding) | [C995 v1 classes](../../claims/Yin_C_G0995_v1.md#classes) | I checked the fixed space and its implication for radicals of monomials. |
| [Finding](#finding) | [C995 v1 compression](../../claims/Yin_C_G0995_v1.md#compression) | I checked the conjugate product and the height identity in (7) over the infinite base. |
| [Finding](#finding) | [C995 v1 differences](../../claims/Yin_C_G0995_v1.md#differences) | I checked the unit obtained after division, cancellation of the multiplier and the two height estimates. |
| [Finding](#finding) | [C995 v2 scope](../../claims/Yin_C_G0995_v2.md#limits) | I checked the fixed record and torsion restrictions for context only. |
| [Finding](#finding) | [C971 v1 statement](../../claims/Yin_C_G0971_v1.md#statement) | I matched the compositum, unit, action and zero fixed component and distinguished the two denominators in (1). |
| [Finding](#finding) | [C971 v1 stabilizers](../../claims/Yin_C_G0971_v1.md#stabilizers) | I checked the actual fields of both representatives in (3) and (4), including the correction of auxiliary images. |
| [Finding](#finding) | [C971 v1 denominator](../../claims/Yin_C_G0971_v1.md#oriented) | I checked transport, the relative norm, divisibility and the estimate for the least common denominator of differences. |
| [Finding](#finding) | [C1022 v8 local calculation](../../claims/Yin_C_G1022_v8.md#local) | I checked (7) and (8) for the decomposition, integral power basis, different and valuation conversion. |
| [Finding](#finding) | [C1022 v9 charge](../../claims/Yin_C_G1022_v9.md#charge) | I checked the definition of the charge and the conditional deduction of (3). |
| [Finding](#finding) | [C1022 v9 chain rule](../../claims/Yin_C_G1022_v9.md#chain) | I checked (4) for integral representatives and quotients with a unit denominator. |
| [Finding](#finding) | [C1022 v9 trace map](../../claims/Yin_C_G1022_v9.md#lift) | I used the derivative of the trace in the unit chart with no critical value hypothesis. |
| [Finding](#finding) | [C345 v970 discriminant](../../claims/Yin_C_G0345_v970.md#selection) | I checked the degree and signature dependence of the Minkowski estimate alone. |
| [Finding](#finding) | [L467 v1 cyclotomic examples](../../ledger/Yin_L_G0467_v1.md#spectral-unit-tests) | I compared the odd prime and dyadic computations with (7). |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I matched the logarithmic integral with Haar probability in Section 1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation of the root sum after removal of the zero roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) with multiplicity and circle zeros. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I matched the absolute logarithmic height and the weights for a containing field in Section 2. |
| [Finding](#finding) | [Smy08 v2 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive integer normalization, the leading term and the zero height case for units. |
| [Finding](#finding) | [Smy08 v2 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the squared root differences for the monic trace polynomial in Section 9. |
| [Finding](#finding) | [Ope26w local ring](../literature/Ope26w/Yin_U001.md#first-order-ring) | I checked the conventions on pages 8 and 10 for evaluation, the algebraic lift and integral ambiguity. |
| [Finding](#finding) | [Ope26w Theorem 1.1](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I matched the first inequality on page 1 at the identity metric and a nonrational point. |
| [Finding](#finding) | [Ope26w scope](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the conditional status of the global comparison in the 14 December 2026 edition. |
| [Finding](#finding) | [JT26b v1 differentials](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked Lemmas 3.1 through 3.3 on page 7 for the valuation of the annihilator of an integral differential. |
| [Finding](#finding) | [JT26b v1 comparison](../literature/JT26b/Yin_U001.md#comparison) | I checked the unramified lift and unit calculation for Lemma 4.2 on page 9, including degree one. |
| [Finding](#finding) | [JT26b v1 weights](../literature/JT26b/Yin_U001.md#global) | I checked the integral chart and local degree weights in Section 3.2 on page 8. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the monic nonzero input to the strict inequality on page 169 in the record reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded proof scope for the nonreciprocal bound and its endpoint qualification. |
| [Finding](#finding) | [AV12 Theorem 1.1](../literature/AV12/Yin_U001.md#av12-u001) | I checked the published theorem on page 357 at ambient dimension two for points outside torsion cosets. |
| [Finding](#finding) | [AV12 Definition 2.1](../literature/AV12/Yin_U001.md#degree-of-definition) | I matched the hypersurface degree bound on the projective closure to part (iii) on page 360. |
| [Finding](#finding) | [C345 v383 volume](../../claims/Yin_C_G0345_v383.md#subfields) | I checked the lattice and body in the signature estimate used by C345 v970. |
| [Finding](#finding) | [C901 v84 coordinates](../../claims/Yin_C_G0901_v84.md#modules) | I checked the two rational coordinate spaces used by C995 v1 and C971 v1. |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | I checked the uniform alternatives for minimal blocks entering C345 v270. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | I matched the excluded primitive classical actions to those alternatives. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | I checked the scope of the separate review of the primitive alternatives. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | I checked coverage of all three classical cases in the separate review used for the block input. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the partition and rank coverage and the stated reliance on the classical exclusion. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked the coverage of the signed lifts and half products. |
| [Finding](#finding) | [R562 v1210](Yin_R_G0562_v1210.md#finding) | I checked the general block estimate and the scope of the external height input. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked coverage of strict records and the degree of every positive power. |
| [Finding](#finding) | [R2840 v1](Yin_R_G2840_v1.md#finding) | I checked coverage of the solvable base, vanishing fixed space, compression and differences. |
| [Finding](#finding) | [R2629 v1](Yin_R_G2629_v1.md#finding) | I checked coverage of the two stabilizers, the arbitrary normal auxiliary field and the denominator bound. |
| [Finding](#finding) | [R3218 v1](Yin_R_G3218_v1.md#finding) | I checked coverage of the local power basis and trace dual in C1022 v8. |
| [Finding](#finding) | [R3219 v1](Yin_R_G3219_v1.md#finding) | I checked coverage of the valuation convention and the unramified case in C1022 v8. |
| [Finding](#finding) | [R3215 v1](Yin_R_G3215_v1.md#finding) | I checked the conditional height conversion and the local differentiation coverage in C1022 v9. |
| [Finding](#finding) | [R3216 v1](Yin_R_G3216_v1.md#finding) | I checked the limits of the spectral input and coverage of the trace derivative in C1022 v9. |
| [Finding](#finding) | [R2194 v1](Yin_R_G2194_v1.md#finding) | I checked the arbitrary discriminant version of the lattice estimate used in C345 v970. |
