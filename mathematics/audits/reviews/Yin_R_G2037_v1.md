---
author: Yin
---

# Independent review of partitions of a signed return in C933 v87

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T03:32 UTC I found Theorems 1–5, the implication from (8) and the stated negation of its numerical instance supported at the exact scope of [C933 v87](../../claims/Yin_C_G0933_v87.md#statement).
I found no blocking mathematical defect or unresolved source premise.
The upper estimate (8) remains a hypothesis.
Neither the comparison at Lehmer's polynomial nor the zero-measure cyclotomic family decides the unrestricted question.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, proposer discussion or author defense.
I received the task and allocation context, the fixed path and digest, the requested tests and the FP07 locator question.
Before inspecting the candidate I verified working-file SHA-256 `0BFB2BB9B9D3A254137D5A39C463D954971D15D472445B608A3357EA8E53A3A9`.
I reviewed the opening summary and all 549 lines of that 33,207-byte input before any later decision append.
The candidate itself names earlier dependency reviews and describes their scope.
I read the applicable rules and task materials, examined the proof, mathematical dependencies and source statements and formed my first findings before opening prior project reviews.
I then compared the relevant decisions, findings, relationships and bindings and checked the additional algebraic references they identify.
R535 and R515 give self-review at the norm-grid and norm-descent steps, which I checked directly.
I used prior evidence only within the scopes below.
There was no local `mathematics/erratum.md` or relevant pending source objection.

### The original order and a common signed support

The unit condition makes the positive and negative parts of the logarithms each sum to \(\mu\), giving \(2\mu/d\le H\le\mu\).
Monic division identifies the additive quotient with \(\mathbb Z^d\), including for the reducible example.
The two unit end coefficients make the recurrence invertible in both directions, so the first \(d\) character values parametrize the process with product Haar probability.
In reciprocal degree \(2g\) the change in \(v_d\) records the negatives of all \(g\) free coefficients, including the middle one.
The full input therefore has rank \(g\) on the indicated rational perturbations, even if a particular mask uses only earlier columns.
This gives no recovery or estimate from the scalar \(B_b\) alone.

In (9) each occupied position contributes one of the two opposite frequencies with coefficient \(t/2\).
Integration selects exactly the zero sums in the original order.
The difference of two fair bits gives each specified word on \(A\) mass \(2^{-\lvert A\rvert-w}\).
For (10) the centered sums occupy at most \((4n)^d e^{(n-1)\mu}\) cells even after masking.
Indeed half-open real cells of length one and complex squares of side \(1/\sqrt2\) force every conjugate of a same-cell difference to have modulus below one, contradicting a nonzero integer norm.
The radius \(n\max(1,\lvert\gamma\rvert)^{n-1}/2\) gives the claimed factor \(4n\) per real dimension, counting each complex place twice.
The squared masses sum to at least the reciprocal support size, also for the empty mask.

In (11) the separate integrals impose all color equations on the same word.
Only the occupied positions prescribe colors, giving \(q^{-w}N_q(W)\).
After division by \(2^n\) the weight is binomial with success probability \(1/2\).
The one-sided moment bound has cubed base \(27/32<1-3/20\).
Both tails together cost at most \(2e^{-n/20}\le e^{-n/100}/2\) for \(n\ge100\).
Since \(qU\le1/100\), some central word has admissible fraction at least \(e^{-n/100}/2\ge e^{-3w/50}\ge(3/4)^w\).

Nonzero nontorsion excludes both singletons and pairs.
Removing a minimal zero subsum preserves the return on the complement, with the original signs throughout.
For the short parts the least occupied exponent fixes the translation and (1) bounds the induction ratio by one, starting with the empty partition.
At \(b=3\) only the empty short support contributes.
For each union \(T\) of long parts, the complementary bound multiplies the smaller of the two bounds for colorings on \(T\).
Counting repeated refinements only increases this upper bound.
Among \(2^w\) terms one reaches \((3q/8)^w\).
Writing \(l=\lvert T\rvert\), the first bound would give at most \((q/4)^w\) if \(l<w/2\).
The second gives \(q^{l/b}D_{\ge b}(W|_T)\ge(3q/8)^l6^{w-l}\).
Thus the new return has \(n/6\le l\le2n/3\) and satisfies (2) with a single fixed choice of signs.

### Uniform counts and limits

Over \(\overline{\mathbb Q}\), dividing by the negative first term fixes all coefficients for each ordered sign list.
A vanishing proper subsum containing the anchor has a vanishing complement.
Hence the inherited-sign minimality is exactly what nondegeneracy requires.
The normalized increasing lists inject into tuples in \(\langle\alpha\rangle^{j-1}\), with tuple-group rank \(j-1\).
ESS02 gives (14) after allowing all \(2^j\) sign lists.
The stronger estimate (15) uses C345 v668 with \(r=j\), \(H_2=2^{j-2}\) and the embedding attaining \(H\).
Conjugation preserves every signed subsum test.
At \(k=j\), AV09 uses dimension and rank both \(j-1\), hence \(2j-1\) in the last factor of the exponent.

At \(k=2\) a gap greater than a factor two between every successive pair of moduli would make the largest dominate all others.
Each merge leaves proper groups with nonzero sums and allows at most \(R\) relative integer shifts, also for a contracting conjugate.
The final two groups allow at most one relative exponent.
Marking component roots in a completed labeled tree bounds the forest count by \(2^{2j}(2j-3)!!\).
Inserting a leaf into a tree on \(j-1\) leaves gives \(2j-3\) choices including the position above the root.
Permutations within each sign give distinct labeled arrays even modulo translation, since the finite exponent set has no nonzero period.
Division by the signed multiplicity factorials absorbs the factorial growth, as in the one-interval multinomial estimate.
The sign choices and \(H_2^2\) cost only an absolute exponential.
This second endpoint requires no unit-equation estimate.

Uniformly through \(b_0\), \((6j)^{3j}\le L^{1/2+o(1)}=o(L)\).
Through \(b_1\) the extra logarithmic cost per term is at most \(8b_1^4\log(8b_1)\le(1/16+o(1))L\).
Thus the short-part sum is bounded by the geometric tail \(q^{-1/2}/(1-q^{-1/2})\) in either range.
As \(U\to0^+\), necessarily \(n\to\infty\), \(1/(200U)\le q\le1/(100U)\) eventually and \(L/\log(1/U)\to1\).
Both floors diverge, giving (5) along every such sequence.
The word for the largest cutoff still works at smaller cutoffs by inclusion of partitions.

For (6) the induction ratio is at most \(R^{-2}\sum_{j\ge3}2^{-j}\), with value one for the empty partition as the initial count.
If \(H\ge\eta U\), then \(R\le M_\eta q\), so the terms in (1) are at most \(J^j/q\).
Through \(b_*\) their sum is at most \(b_*q^{-1/2}=o(1)\), and \(b_*\ge L/(4\log J)\) eventually gives \(q^{1/b_*}\le J^4\).
One can decrease \(c_\eta\) to cover both the size range and lower bound in (7).
On the longer intervals \(U\in[\mu,2\mu]\) the substitution \(\eta/2\) is valid.
For \(0<\mu\le1\), \(R\asymp1/H\) and \(\mu/H\le d/2\), with \(H=\mu\) for Salem inputs.

### What the proposed upper estimate would prove

At bounded degree the coefficient bounds at \(M\le2\) give a finite set including the constant two.
Failure of the full gap forces strict record drops to zero.
Below \(\log2\) the leading coefficient and content are units, a zero root is removable and the nonzero constant term has magnitude at most \(M<2\).
A proper factorization would give a lower-degree positive competitor by additivity.
Smyth's strict threshold gives reciprocity eventually.
If \(L_0=\mathbb Q(\alpha^a)\) is a proper subfield of \(K_0=\mathbb Q(\alpha)\), all extensions of an embedding of \(L_0\) give the same modulus on \(\alpha\).
The relative norm \(\gamma\) then has \(m(\gamma)=\mu/[L_0:\mathbb Q(\gamma)]>0\), contradicting the strict drop even when the measure is unchanged.
This yields eligible records of unbounded degree without using any dyadic hypothesis.

At \(n=d^2\), \(U=\mu+\log(4d^2)/d\to0\) on that sequence.
The logarithmic upper ratio from (8) is at most \(1-\delta+o(1)\), contradicting (5) even for an eventual variable cutoff in the stated range.
No comparability of \(U\) and \(\mu\) at this length is needed.
For \(b=8\) the lower exponent \(7/8\) beats \(3/4\) with the stated constants eventually.
The exact negation for \(K=8,\delta=1/4\) on the whole class requires just one eligible polynomial and one return in the weight range with \(D_{\ge8}(W)>(8U^{-3/4})^w\).
Indeed the maximum is finite and a positive count forces a return.
Such a witness alone gives no shrinking sequence.

### The word and every partition with its prescribed signs

I checked the trace expansion, the four interior sign changes and \(P(1)=-1,\ 5^{10}P(6/5)=6762031\).
The monic trace quintic has remainders \(1,1,u\) modulo \(u,u+1,u^2+u+1\) over \(\mathbb F_2\), excluding any factor of degree at most two and hence any proper factorization over the rationals.
An interior real embedding makes the quadratic discriminant \(u^2-4\) negative.
This gives degree ten, one exterior root \(\beta\) and \(0<\log\beta<1/5\).
An equality of positive powers of distinct conjugates could be conjugated to one involving \(\beta\), impossible by its unique modulus.

Multiplication gives \(1-X^5-X^6-X^7+X^{12}\).
The two substitutions for \(X^6\) and \(X^{12}\) cancel the opposite \(X^{18}\) terms, and division of the identity by \(X^6\) gives \(D_0=1\) in the order.
Thus the four shifted blocks contribute \(v_{24},v_{24},-v_{24},-v_{24}\) respectively.
The positive positions are \(0,12,23,24,25,29,30,31,48\).
The negative positions are \(5,7,11,13,17,18,19,35,36,37,41,43\).
The two displayed decompositions are disjoint within each pair and force the atom through 24 into different sets away from 24.
This already proves the required multiplicity.

I also checked all \(2^{21}\) subsets in exact integer arithmetic, first by updating the signed power-basis sum one bit at a time and separately by monic long division on two halves.
Number the occupied positions in increasing order from bit zero.
For the second check, match the remainders of the first ten occupied positions to the negatives of the remainders of the last eleven, retaining every subset in each fiber.
The two lists have 1008 and 1952 distinct values with six common values and 18 matching pairs including the empty pair.
Among the 17 nonempty zero masks the inclusion-minimal ones, numbered from one in increasing hexadecimal order, are

```text
00057f  0005d0  00d4b0  015a2f  015a80  01717f  0171d0  1e8e2f  1e8e80  1ea000  1f2b4f
```

Choosing the atom through the least remaining bit recursively gives exactly
\[
 \{1,5,10\},\quad \{2,4,10\},\quad \{6,9\},\quad \{7,8\},\quad \{3,11\}.
\]
The two decompositions in the proof admit the respective refinements \(\{2,4,10\}\) and \(\{7,8\}\).
The enumeration checks this one word only.

### Several placements and the rates

The prescribed blocks include their zeros and leave an arbitrary return on the complement, so every intersection has positive mass for \(t>0\).
The next conditional probability has exactly the ratio in (18).
Pointwise nonnegativity in (9), including at \(t=1\), gives \(F_A\le(1+t)^{49}F_{A\setminus I}\).
Only preceding successes are conditioned on.
The complement of all successful blocks has a partition, and restriction to each block recovers the local partition chosen there.
Expanding \(2^K=\prod_i(1+\mathbf1_{E_i})\) therefore gives (17), including \(n<49\) and \(p_1=2^{-70}\).

For fixed \(t\), concatenation at a known cut is injective both for words and for words with a chosen partition, since translation preserves minimality by invertibility of \(X\).
The log counts are superadditive and lie between zero and \(n\log(1+2CRt)\) by (6).
Subtracting them from this linear upper bound gives nonnegative subadditive sequences.
The fixed block and bounded remainder argument yields the two finite limits separately.
Since \(\lfloor n/49\rfloor/n\to1/49\), their difference is at least \(\log(1+p_t)/49>0\).
No uniform limit in \(t\) or assertion of independent placements is involved.

### Growing conductors and every characteristic

At modulus one the prime count with error \(O(Q/\log^2 Q)\) gives \(s\sim Q/(2\log Q)\) after endpoint and pairing losses of at most one prime each.
Factoring by root orders gives (20), hence integrality by monic division, disjoint simple root sets, reciprocity, constant one and measure zero.
The values at \(1,-1\) follow by cancellation at one and oddness at minus one.
Independently of the pairing, \(d\asymp sQ^2\), \(n=d^2<Q^6\) eventually and \(k\le\lfloor s/2\rfloor<Q\).
All \(1\le a<Q\) are coprime to \(M\).
The inverse power modulo \(M\) really inverts substitution over the integers, since the maps preserve the primitive root sets and \(P_Q\mid X^M-1\).

In characteristic zero every conductor survives, including for arbitrary signed coefficients.
At any prime characteristic, including two, only the pair containing that prime need be discarded, if present.
Divisibility by the reduced product still implies divisibility by each remaining factor without a separability assumption on the discarded factor.
For any remaining pair the nonidentity \(p\)-th and \(r\)-th roots are distinct within each set over the algebraic closure, and their products have order \(pr\).
The two denominator factors in (20) are nonzero there.
For fixed \(\zeta\) the polynomial in the \(p\)-th root has degree at most \(p-1\) and vanishes on all \(p-1\) nonidentity roots.
A missing residue forces the scalar multiple of \(1+\cdots+Y^{p-1}\) to vanish.
The same reasoning modulo \(r\) on each coefficient gives zero sums in every joint residue class.
This uses \(k<p,r\) and works for any nonzero coefficients, including the coincident signs in characteristic two.

Fix an occupied index.
Every surviving pair requires a different index in its residue class, though the same partner may serve several pairs.
Three pairwise coprime conductors would have product at least \(Q^6\), too large to divide a nonzero difference.
Thus \(s-1\le2(k-1)\le s-2\), a contradiction even with the exceptional pair.
The empty set is independent as well.
Real full column rank makes the transpose surjective before passage to tori, and translations lift, giving product Haar probability.

Equal residue lists give equal integer sums in the order by simplicity and monic division.
With \(\sum_i m_i\le4d\), both logarithmic counts divided by \(n\) are \(O(\log d/d)\), including the signed alphabet.
Adaptivity cannot give more distinct binary labels on this same interval.
The example is reducible and torsion, so the limitation concerns these tests alone.

### Sources and limits of the check

I checked the external statements and accept ESS02 Theorem 1.1, AV09 Theorem 6.2, Smy71's strict threshold and Ked07 Theorem 4 at the applications above.
The HAL and Torino renderings agree on the AV09 statement used here.
Only the stronger cutoff needs that input.
I did not re-audit the original proofs or rely on an earlier conditional adoption for a different claim.
DGB16 Lemma 2.2 uses the subadditive argument also given locally.
Leh33 identifies the polynomial without an exhaustive minimum claim.

For FP07 the relevant passage is §2, pp. 2–3 of arXiv v2.
Self-incompatibility and (2.1) are on p. 2 and (2.2) itself is on p. 3.
Intersecting supports exclude repetitions, so the ordered sum divided by the factorial counts exactly the unordered families, with the empty family counted once.
I also checked [FSV24, arXiv v4, Definition 4.2 (C1), p. 10](https://arxiv.org/pdf/2103.04767v4#page=10) for the comparison with excluded nonzero multiples on the indicated sublattice with coefficients from \(-2\) through \(2\).
Neither comparison imports a convergence or dissociation theorem.
This is a mathematical review of the fixed argument with finite cross-checks, without proof-assistant verification, adoption or a Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v87 statement](../../claims/Yin_C_G0933_v87.md#statement) | Definitions, unit domain, inherited signs, empty cases, Theorem 1 and scope of all five theorems. |
| [Finding](#finding) | [Opening and provenance](../../claims/Yin_C_G0933_v87.md#origin) | Opening summary, fixed support question and distinctions from the earlier counts. |
| [Finding](#finding) | [Growing cutoffs](../../claims/Yin_C_G0933_v87.md#cutoffs) | Theorem 2, both integer ranges, simultaneous use and sequential liminf (3)–(5). |
| [Finding](#finding) | [Radial estimates](../../claims/Yin_C_G0933_v87.md#radial) | Theorem 3, (6)–(7), uniform constants, interval condition and Salem specialization. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0933_v87.md#criterion) | Strict records, variable cutoff, sufficient hypothesis (8) and exact single-witness negation. |
| [Finding](#finding) | [Haar proof](../../claims/Yin_C_G0933_v87.md#proof) | Full column rank, integral quotient, torus process, arbitrary masks and (9)–(10). |
| [Finding](#finding) | [Colorings](../../claims/Yin_C_G0933_v87.md#colors) | Equations (11)–(12), word probabilities, empty colors and both tails. |
| [Finding](#finding) | [Partitions](../../claims/Yin_C_G0933_v87.md#partition) | Weighted induction, refinement overcount, extraction of one support and (2). |
| [Finding](#finding) | [Shape counts](../../claims/Yin_C_G0933_v87.md#shape-counts) | Signed normalizations, rank, two endpoints of (15), uniform bounds and floors. |
| [Finding](#finding) | [Matching scale](../../claims/Yin_C_G0933_v87.md#matching) | All-word induction, logarithmic cutoff and changes from U to total measure. |
| [Finding](#finding) | [Disjoint families](../../claims/Yin_C_G0933_v87.md#polymer) | Equation (16), compatibility, Theorem 4, (17) and both rate assertions. |
| [Finding](#finding) | [Signed word](../../claims/Yin_C_G0933_v87.md#witness) | Five-term identity, all four supports, inherited signs and every partition of the word. |
| [Finding](#finding) | [Prescribed placements](../../claims/Yin_C_G0933_v87.md#placements) | All success intersections, (18), restriction of partitions, concatenation and limits. |
| [Finding](#finding) | [Cyclotomic example](../../claims/Yin_C_G0933_v87.md#cyclotomic) | Theorem 5, uniform pairing and power ranges, all fields, Haar law and (19). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0933_v87.md#conductors) | Prime count, (20), degree, endpoints, squarefreeness and integral automorphisms. |
| [Finding](#finding) | [Ranks](../../claims/Yin_C_G0933_v87.md#ranks) | Both missing-residue arguments, characteristic primes, differences and torus image. |
| [Finding](#finding) | [Tree labels](../../claims/Yin_C_G0933_v87.md#tree) | Both alphabets, growth in degree, distinct leaves and scope of the comparison. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v87.md#inputs) | Dependency boundaries, source roles and [FSV24 v4, Definition 4.2 (C1), p. 10](https://arxiv.org/pdf/2103.04767v4#page=10) as a comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of this review within the selected individual Task. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Full positive gap or arbitrarily small positive total measures. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Integer domain, constants, leading coefficient, multiplicities and total logarithm. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 priorities and full arithmetic observation requirement, context only. |
| [Finding](#finding) | [C917 v192](../../claims/Yin_C_G0917_v192.md#arithmetic) | Integral power basis, column and dual Haar convention only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal perturbation space. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree convention and limits of deficient observations. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#statement) | Absolute binary support bound at every length. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#argument) | Hypotheses for the retained support argument. |
| [Finding](#finding) | [C281 v1](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Equation (1), real and complex cell sizes, strict norm argument and masking. |
| [Finding](#finding) | [C345 v668](../../claims/Yin_C_G0345_v668.md#statement) | Equation (1) at k equal to the full length or two, without the later witness assumptions. |
| [Finding](#finding) | [C345 v668](../../claims/Yin_C_G0345_v668.md#forest) | Comparable merges, reconstruction, unit equation and signed permutations. |
| [Finding](#finding) | [C345 v655](../../claims/Yin_C_G0345_v655.md#trees) | Number of rooted binary trees on labeled leaves with unordered children. |
| [Finding](#finding) | [C345 v662](../../claims/Yin_C_G0345_v662.md#multiplicities) | Single-interval factorial estimate for repeated signed labels. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict records (9), all-degree reduction, reciprocity and all powers. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm product (17)–(19) and degree drop. |
| [Finding](#finding) | [C933 v83](../../claims/Yin_C_G0933_v83.md#lehmer) | Polynomial, irreducible Salem domain, power degrees, measure and five-term identity. |
| [Finding](#finding) | [C917 v166](../../claims/Yin_C_G0917_v166.md#statement) | Identification of the Salem base only. |
| [Finding](#finding) | [C226 v1](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Original degree-ten control and unique expanding root. |
| [Finding](#finding) | [C247 v1](../../claims/Yin_C_G0247_v1.md#excess-two-salem-classification) | Exact product by the sixth cyclotomic polynomial only. |
| [Finding](#finding) | [C934 v13](../../claims/Yin_C_G0934_v13.md#calibration) | Unpadded trace expansion, signs and strict measure bound. |
| [Finding](#finding) | [C399 v1](../../claims/Yin_C_G0399_v1.md#lehmer-infinite-core-proof) | Trace quintic and quadratic degree test only. |
| [Finding](#finding) | [C933 v74](../../claims/Yin_C_G0933_v74.md#proof) | Matching adjacent constant coordinates, comparison only. |
| [Finding](#finding) | [C933 v74](../../claims/Yin_C_G0933_v74.md#colors) | Binary pair products, comparison only. |
| [Finding](#finding) | [C345 v678](../../claims/Yin_C_G0345_v678.md#statement) | Periodic masks versus unrestricted dissociation, comparison only. |
| [Finding](#finding) | [ESS02 U001](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Characteristic-zero equation, rank and uniform exponential count. |
| [Finding](#finding) | [ESS02 U001](../literature/ESS02/Yin_U001.md#ess-normalized-power-shapes) | Equation (7) for a fixed sign list, with the first term used as anchor. |
| [Finding](#finding) | [AV09 U001](../literature/AV09/Yin_U001.md#av09-u001) | Edition and scope of the C345 v668 unit-equation input. |
| [Finding](#finding) | [AV09 U001](../literature/AV09/Yin_U001.md#av09-located-count) | The dimension and tuple rank in the explicit count. |
| [Finding](#finding) | [AV09 U001](../literature/AV09/Yin_U001.md#retained-primary-statement) | HAL manuscript, Theorem 6.2 and (6.24), statement and applicability. |
| [Finding](#finding) | [AV09 U001](../literature/AV09/Yin_U001.md#torino-recurrence) | Author-final Theorem 6.2 only, excluding the recurrence corollary. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Inspection depth and endpoint qualification. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for the monic irreducible record. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one, endpoint subtraction and asymptotic scope. |
| [Finding](#finding) | [DGB16 U001](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Use of subadditivity for normalized limits. |
| [Finding](#finding) | [DGB16 U001](../literature/DGB16/Yin_U001.md#retained-dependencies-and-unchecked-scope) | Fekete attribution only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#group-fourier-convention) | Fourier sign and Haar probability convention. |
| [Finding](#finding) | [BM05 U001](../literature/BM05/Yin_U001.md#finite-cover-and-exact-control) | Pushforward under a surjective compact group homomorphism only. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization, integral coefficients and value at one as checks on (20). |
| [Finding](#finding) | [MS26 U001](../literature/MS26/Yin_U001.md#ms26-u001) | Identification of the length-five multiple at (6,5) only. |
| [Finding](#finding) | [FP07 edition](../literature/FP07/readme.md#edition) | Retained arXiv v2 and the compatibility convention. |
| [Finding](#finding) | [FP07 setup](../../literature/pdf/FP07--arxiv-v2.pdf#page=2) | Section 2, self-incompatibility and (2.1). |
| [Finding](#finding) | [FP07 normalization](../../literature/pdf/FP07--arxiv-v2.pdf#page=3) | Equation (2.2), empty term, ordered compatible tuples and factorial. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Printed and PDF page mapping for §13. |
| [Finding](#finding) | [Leh33 example](../../literature/pdf/Leh33.pdf#page=17) | Printed p. 477, exact polynomial and limitation on the search. |
| [Finding](#finding) | [ESS02 original](../../literature/pdf/ESS02.pdf#page=2) | Printed pp. 807–808 and 810, Theorem 1.1, (1.2) and product rank. |
| [Finding](#finding) | [AV09 HAL](../../literature/pdf/AV09.pdf#page=27) | Internal p. 26, Theorem 6.2 in the cited rendering. |
| [Finding](#finding) | [AV09 Torino](../../literature/pdf/AV09--Torino.pdf#page=27) | Internal p. 26, same theorem and constants. |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses and reciprocal conclusion. |
| [Finding](#finding) | [Ked07 original](../../literature/pdf/Ked07.pdf#page=3) | Theorem 4, prime count and absolute error. |
| [Finding](#finding) | [DGB16 original](../../literature/pdf/DGB16.pdf#page=9) | Printed p. 620, Lemma 2.2 and use of Fekete in its proof. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Work and edition identities for the cited inputs and comparisons including FP07 and FSV24. |
| [Finding](#finding) | [C917 v192 decision](../../claims/Yin_C_G0917_v192.md#decision-two-copy-transfer) | Arithmetic convention. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation space. |
| [Finding](#finding) | [C281 v1 decision](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Norm-grid estimate. |
| [Finding](#finding) | [C345 v668 decision](../../claims/Yin_C_G0345_v668.md#decision-archimedean-forest-reviewed) | Endpoint counts and their dependencies. |
| [Finding](#finding) | [C345 v655 decision](../../claims/Yin_C_G0345_v655.md#decision-gap-distribution-reviewed) | Labeled binary trees. |
| [Finding](#finding) | [C345 v662 decision](../../claims/Yin_C_G0345_v662.md#decision-dispersed-intervals-reviewed) | Multiplicity estimate. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Only the strict records argument. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Only the norm descent. |
| [Finding](#finding) | [C933 v83 decision](../../claims/Yin_C_G0933_v83.md#decision-late-euler-observations) | Lehmer example and its algebraic inputs. |
| [Finding](#finding) | [C917 v166 decision](../../claims/Yin_C_G0917_v166.md#decision-lehmer-delay-cost) | Polynomial identification. |
| [Finding](#finding) | [C226 v1 decision](../../claims/Yin_C_G0226_v1.md#decision-complete-retained-proof-adoption) | Salem control. |
| [Finding](#finding) | [C247 v1 decision](../../claims/Yin_C_G0247_v1.md#decision-isolated-whole-review-adoption) | Five-term identity. |
| [Finding](#finding) | [C934 v13 decision](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Trace calibration. |
| [Finding](#finding) | [C399 v1 decision](../../claims/Yin_C_G0399_v1.md#decision-complete-isolated-whole-adoption) | Algebraic input only. |
| [Finding](#finding) | [R535 v1](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-review of C281, including the absolute support estimate. |
| [Finding](#finding) | [R562 v805](Yin_R_G0562_v805.md#finding) | Independent count for all spans, both stopping endpoints and AV09 scope. |
| [Finding](#finding) | [R562 v792](Yin_R_G0562_v792.md#finding) | Independent check of the labeled tree count. |
| [Finding](#finding) | [R562 v799](Yin_R_G0562_v799.md#finding) | Independent check of the permutation and factorial bounds. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Independent record reduction, including all positive powers. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of embedding multiplicities and norm descent. |
| [Finding](#finding) | [R2031 v1](Yin_R_G2031_v1.md#finding) | Independent check of the degree-ten input, power degrees and trace estimates. |
| [Finding](#finding) | [R1893 v1](Yin_R_G1893_v1.md#finding) | Independent quotient, observation rank and Haar check. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Independent check of the rational observation convention. |
| [Finding](#finding) | [R1762 v1](Yin_R_G1762_v1.md#finding) | Independent check of irreducibility, signature and multiplication. |
| [Finding](#finding) | [R513 v1](Yin_R_G0513_v1.md#current-joint-minor-finding) | Self-review of the original Salem control. |
| [Finding](#finding) | [R523 v1](Yin_R_G0523_v1.md#current-excess-two-salem-finding) | Independent check of the identified factor and multiplication. |
| [Finding](#finding) | [R1951 v1](Yin_R_G1951_v1.md#finding) | Independent trace expansion and sign checks. |
| [Finding](#finding) | [R607 v1](Yin_R_G0607_v1.md#whole-lehmer-core-independent-finding) | Independent quintic and nonsquare test, excluding the word computations. |
