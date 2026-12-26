---
author: Yin
---

# One prime for sparse equations on subsets of a conjugate orbit

## Finding

At 2026-12-26T19:54 UTC I found **no unresolved mathematical gap** in the [statement of C904 v286](../../claims/Yin_C_G0904_v286.md#statement) or its five argument sections.
This covers (1)–(7) for sufficiently large degree at fixed measure bound and fixed support parameters, including the specialization of the reduced coefficient rows.
The power multiplier \(l\) ranges over positive integers.
This is an intermediate proof review and makes no Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire 16,092-byte working candidate `mathematics/claims/Yin_C_G0904_v286.md` at SHA-256 `393BEBAB2630A3495F30989736B06B6EB6EC6F47356AD1F3D3465A9959FE715D`.
I received the fixed input, questions, applicable requirements and startup facts without development dialogue or author defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its local inputs with assessment histories excluded.
Only then did I check the fixed input decisions, source evidence and earlier findings at the interfaces below.

### Labels, signs and simultaneous choice of rows

A torsion quotient of two distinct conjugates would identify two embeddings on a positive power, contradicting its degree \(d\).
Thus the torsion-quotient classes in C345 v264 are singletons, and a torsion product forces equality of one conjugate with the inverse of the other by the same quotient test.
Reciprocity and nontorsion give exactly two roots per label.
For \(0<\mu\le M\), C345 v270 applies at the original degree and gives \(u\ll_M\log^{212}(3d)\) and \(b=d/(2u)\to\infty\).
In particular \(b\ge 2s+2\) eventually.
The independence assertion uses one representative per distinct label.
Every such support of size at most \(s\) misses a coordinate in every block, so the constant absolute value condition of v270 forces every coefficient of a relation modulo torsion to be zero.
Independence would fail for a tuple containing both members of an inverse pair.

In each block an injection of the prescribed labels into distinct targets extends to a permutation, made even by interchanging two unused targets if needed.
In the inversion case lift the product of those permutations and correct its signs on the target labels by the localized even flips of C345 v274, using a spare label in each block with odd correction.
In the oriented case the supported cycles give the same permutation on both halves and fix the other blocks.
There is just one partial permutation to extend per block even when both halves occur, since the used labels and target labels are each distinct across the two halves.
This also gives transitivity on ordered tuples from distinct labels within a set \(B\), and root transitivity transports the sets themselves.

For fixed exponents, assume invertibility on each such set.
After choosing \(j<t\) independent rows, the next prescribed set has at least \(b-j\ge t\) labels left, excluding labels used in either half.
Rows on any \(t\) of them span \(\mathbb C^t\), so some row increases rank.
A single Galois element takes the input tuple to the completed tuple by the extensions just checked.
The determinant is a Laurent expression with integer coefficients, so vanishing would be preserved regardless of the coefficient field in a later equation.

### Minimality, all vanishing parts and recovery

Sorting columns and translating exponents preserve singularity of every square minor by permutation and nonzero row scaling.
For a minimal singular list of length \(t\), a zero proper square minor would transfer by tuple transitivity to the same sublist on the initial rows.
Thus all smaller nonempty square minors are nonzero, and \(t=1\) is impossible.

For a component \(J\) of the union graph and a part \(I\), membership of \(\sigma(i)\) in \(J\) agrees with that of \(\sigma_0(i)\) for every row, including loops.
Consequently the permutations with \(\sigma^{-1}J=U\) form a union of entire vanishing parts for each \(U\) of size \(|J|\).
Writing \(V=(z_i^{m_j})\), their signed sum is
\[
 (-1)^{\sum_{i\in U}i+\sum_{j\in J}j}
 \det V_{U,J}\det V_{U^c,J^c}
\]
by the two independent bijections on the row sets and the signs of the row and column shuffles.
The sum vanishes because each part in the union sums to zero, but for a proper nonempty \(J\) both factors are nonzero.
Connectivity therefore holds for the union, with no connectivity assumption on a particular part.

For fixed rows, partition and base permutation in each part, the coefficients after division are \(-\operatorname{sgn}(\sigma)/\operatorname{sgn}(\sigma_0)\).
Minimality of the part excludes every nonempty vanishing subsum on the left.
The tuple group is the image of the displayed homomorphism in v286 over \(\overline{\mathbb Q}\).
Its rank is at most \(t-1\) because all constant exponent vectors map to the identity.
For \(n=|I|-1\ge1\), ESS02 Theorem 1.1 therefore gives at most \(\exp(t(6n)^{3n})\) tuples for this part, with uniqueness already sufficient for \(n=1\).
Multiplying the bounds over the parts and summing over partitions of the \(t!\) indexed terms gives an upper bound depending only on \(t\), even if some choices are incompatible or counted repeatedly.

If two lists give the same tuples, put \(\delta_j=m_j-m'_j\).
Each ratio equality gives \(\prod_i z_i^{\delta_{\sigma(i)}-\delta_{\sigma_0(i)}}=1\).
Independence gives equality of the two coordinates of \(\delta\) on every edge.
Connectivity makes \(\delta\) constant, so normalization at the first exponent leaves at most one list.
This recovers every difference without a bound on the sizes of individual unit-equation solutions.

### Divisors and a common prime

For each normalized minimal singular list, transitivity implies that all \(t\)-row minors vanish on the \(b\) representatives of a set \(B\).
The resulting matrix has rank less than \(t\), hence admits a common nonzero kernel vector over \(\mathbb C\).
The positive gcd \(g\) divides every normalized exponent, and the polynomial of exponents \(m_j/g\) is nonzero since they are distinct.
Power stability gives \(b\) distinct roots \(z^g\), so the degree bound yields \(b\le W/g\).
Thus the product \(P\) of these gcds has \(\log P\ll_s\log^+(W/b)\).
For \(W<b\) the list is empty, and for \(W=b\) every possible gcd is one.

Each prime power contributes at most one to the factorial valuation difference defining \(\binom nj\).
Hence the least common multiple through \(n\) is at least \(2^n/(n+1)\), and discarding prime powers beyond the first costs at most \(\sqrt n\log n\) in its logarithm.
Taking \(n\ll1+\log P\) sufficiently large gives a prime \(p\le n\) missing from \(P\), also when \(P=1\).
Transitivity makes the same lists sufficient for every \(B\).
Any singular list in one residue class with span at most \(W\) would contain a minimal such sublist with \(p\mid g\).
This proves (1)–(2) on each set and hence on all mixed tuples by the row argument.

### Gaps and height after powering

In a field of degree \(D\) containing the coefficients and \(z\), write \(M_{\mathfrak p}\) for the coefficient maximum at a finite prime in the convention of C904 v284 (1).
For a nonzero lower sum \(C\), the unit condition gives \(|C|_{\mathfrak p}\le M_{\mathfrak p}\) even with negative exponents.
At an embedding \(\sigma\) with coefficient maximum \(M_\sigma\), bound \(|\sigma C|\) by \(sM_\sigma|\sigma z|^a\) for modulus at least one and by \(sM_\sigma|\sigma z|^{a+L}\) from the upper sum otherwise.
The sum of \(\log|\sigma z|\) is zero and that of its negative values is \(-Dh\), counting both complex embeddings.
Thus the product formula gives
\[
 0\le \sum_\sigma\log M_\sigma+\sum_{\mathfrak p}\log M_{\mathfrak p}
              +D\log s-DLh
   \le D(H+\log s-Lh).
\]
This handles arbitrary algebraic coefficients in a common field, including finite primes where the maximum is below one.
The argument applies separately to each vanishing conjugate with the given coefficients fixed.

Substitution of \(X^{pl}\) preserves the nonzero coefficient list and its height.
Every gap strictly larger than \((H+\log s)/h\) forces the corresponding initial sum to vanish at all the selected roots.
Subtracting successive such sums, including the empty and total sums, gives nonempty segments of span at most \(W=(s-1)(H+\log s)/h\), with equality allowed.
A segment of \(r\) terms would provide a nonzero kernel vector on any \(r\) of the \(s\) distinct labels, contradicting (2) also for \(r=1\).
Here \(W>0\) even at \(H=0\), and its factor \(s-1\) costs only a constant depending on \(s\) in (3).
The prime precedes all choices of \(l\), field and polynomial.

Along a sequence with \(\mu\to0\), the degree tends to infinity since bounded degree and bounded measure bound every integer coefficient of the minimal polynomial.
For fixed \(s,H\), (3) and \(bh=\mu/(2u)\) give \(p\ll_{s,H}1+\log^+(u/\mu)\).
Since \(\mu/u\to0\), multiplying by \(bh\) proves (4).
For each monic linear factor the finite maxima are one, and Jensen's formula averaged over a common field gives \(h(z^p)=ph\).
Additivity gives at most \(2bph\) for the block product, with just the field-degree normalization.
The rational minimal polynomial retains degree \(d\), so its total logarithmic measure is \(dph=p\mu\).
The term \(\mu\log(1/\mu)\) tends to zero, leaving the sufficient condition \(\mu\log(2u)\to0\) for convergence of the total to zero.
The block estimate alone gives no such conclusion.

### Lists and specialization

In C904 v284 take \(N=N(T_0)\).
The simultaneous products use at most \(S=kN^{k-1}\) terms and have joint coefficient height at most \(H_1=(k-1)(N\cdot(T_0+1)+\log N)\), independently of the field.
The reduced denominator of \(D_1/F_1\) divides each \(F_i\), hence is a Laurent unit by joint coprimality.
Thus \(D_i=QF_i\) with \(Q\) a nonzero Laurent polynomial.
Passing to a compositum with the weights preserves both heights by the embedding counts and the local degree formula.
Each coefficient of \(QA\) is a sum of at most \(k\) products, so its modulus is bounded by the product of the two local maxima with an extra factor of \(k\) only at infinity.
Averaging gives \(H_1+H_0+\log k\) even after cancellations.
The multiple is nonzero, has at most \(S\) terms and preserves all nonzero roots of \(A\).
With \(s_*=\max(2,S)\) fixed before invoking the large-degree assertion, (3) gives (7) and \(C=s_*-1\).
Duplication with zero extra weights preserves the bounds.

For the bivariate example, removal of the common \(X\)-factor subtracts its nonnegative height by additivity at infinity and multiplicativity of finite coefficient maxima.
For almost every \(X\) on the circle, AV19 gives the largest row modulus at most \(2^{k-1}\) times the multiplicative Mahler measure of the reduced \(Y\)-slice.
A monomial shift handles negative frequencies.
The exceptional zeros of any nonzero row form a finite set.
The log maximum is bounded above and bounded below by the integrable log modulus of one row.
The slice inequality then bounds the integral of the negative part of the logarithm of the relation, since its positive part is bounded.
Integration and equality of the finite maxima give \(T_0=M+(k-1)\log 2\).
Root-of-unity weights have joint height zero.
The bound counts zeros of the nonzero specialization **after** removing common factors, excluding zeros attributable solely to the removed factor.
A single reduced row is a Laurent unit.

### Scope of the earlier evidence

I checked the selected proved decisions and the cited portions of their findings for the local inputs below.
In particular, R562 v270 leaves the classical exclusion to separate review, and R562 v269 covers that exclusion for all three types at the same fixed measure bound.
The first 14,548 bytes of C904 v284 through its final prose newline match the SHA-256 recorded by R2221.
The SHA-256 of C904 v274 through its final prose newline before the assessment differs from the digest in R2192.
I checked the present ordered-pair calculation directly against C345 v270 and v274 and used only that comparison, without relying on the exchange or limit assertions.
The earlier rational determinant and integer gap arguments supply methods whose extensions are checked above.

I accept the height normalization, the finite-rank counting theorem and the ordered coefficient estimate at the precise statements and editions documented in the three cited source units.
I found no unresolved source issue affecting these uses.
I used the local source inspections and checked applicability without re-auditing the external proofs or the entire ancestry of the established local inputs.
The result concerns the selected powered orbit and gives neither a degree-independent positive gap nor arbitrarily small positive total measures for the unrestricted problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v286 statement](../../claims/Yin_C_G0904_v286.md#statement) | Power stability, inverse labels, ranges, quantifier order, bounds (1)–(4) and the two height normalizations. |
| [Finding](#finding) | [Simultaneous placements](../../claims/Yin_C_G0904_v286.md#action) | Transitivity within each set, parity and sign corrections, and the rank argument with mixed blocks and halves. |
| [Finding](#finding) | [Minimal singular minor](../../claims/Yin_C_G0904_v286.md#graph) | Proper minors, signed Laplace expansion, all parts in (5), tuple ranks, finite count and recovery modulo translation. |
| [Finding](#finding) | [Common prime](../../claims/Yin_C_G0904_v286.md#prime) | One kernel on the block, distinct powered roots, (6), the empty product and exclusion for every row pattern. |
| [Finding](#finding) | [Gap cuts](../../claims/Yin_C_G0904_v286.md#cut) | Finite and infinite places, strict threshold, simultaneous segments for arbitrary fields and powers, and (3)–(4). |
| [Finding](#finding) | [Polynomial lists](../../claims/Yin_C_G0904_v286.md#lists) | Bound (7), the common multiplier, coefficient heights, support of the multiple and the common-factor restriction. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv math/0701397v2, natural logarithms, Jensen, weighted absolute height, field extensions and primitive minimal polynomials. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton quotient classes, multiplicative labels and the inverse-pair identification. |
| [Finding](#finding) | [C345 v270 hypotheses](../../claims/Yin_C_G0345_v270.md#statement) | Bounded positive measure, sufficiently large compressed degree, block sizes and independence after omissions. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness, growth of the block size and independently supported alternating groups on labels. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Underlying input to the partition result at the same measure bound and degree, checked at statement scope. |
| [Finding](#finding) | [C345 v270 rank](../../claims/Yin_C_G0345_v270.md#rank) | Constant absolute values on each block and omission of a coordinate for any choice of representatives. |
| [Finding](#finding) | [C345 v274 dichotomy](../../claims/Yin_C_G0345_v274.md#statement) | Reciprocity, quotient condition, even flips on each block or a transitive system of inverse halves. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Localized flips and the common natural permutation on both halves fixing all other blocks. |
| [Finding](#finding) | [C904 v274 orbit](../../claims/Yin_C_G0904_v274.md#orbit) | Ordered-pair calculation as a comparison, including the distinction between the two sign cases. |
| [Finding](#finding) | [C345 v183 comparison](../../claims/Yin_C_G0345_v183.md#statement) | Earlier fixed coefficient-length test on the entire orbit and all multiples of a prime. |
| [Finding](#finding) | [C345 v183 prime estimate](../../claims/Yin_C_G0345_v183.md#prime) | Binomial valuations and a prime outside the divisors of an arbitrary positive product. |
| [Finding](#finding) | [C345 v184 determinant](../../claims/Yin_C_G0345_v184.md#determinant) | Fixed signs, nondegenerate ratios and diagonal kernel in the earlier rational-coefficient argument. |
| [Finding](#finding) | [ESS02 U001](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Theorem 1.1, pp. 807–808 and tuple rank on p. 810 of the article in arXiv math/0409604v1, applied to each fixed part. |
| [Finding](#finding) | [C345 v250 cuts](../../claims/Yin_C_G0345_v250.md#cuts) | Lenstra Proposition 2.3, pp. 270–271, as identified there, and the lower and upper sum method before the change of coefficients. |
| [Finding](#finding) | [C904 v284 heights](../../claims/Yin_C_G0904_v284.md#statement) | Formula (1), projective coefficient height, nonnegativity and the field-independent bounds (2)–(3). |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | Retained rows and normalization of the coefficient minors for the presentation input. |
| [Finding](#finding) | [C904 v284 shifts](../../claims/Yin_C_G0904_v284.md#translates) | A common shift set across embeddings and the nonzero short pair over the original number field. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | Preservation of coefficient and term bounds in the pair identity, with univariate shifts allowed. |
| [Finding](#finding) | [C904 v284 lists](../../claims/Yin_C_G0904_v284.md#lists) | Simultaneous term count, bound (6), denominator divisibility and additivity on removing a common factor. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | Theorem 1.1 and Corollary 1.1, p. 2, ordered nonzero coefficients with arbitrary gaps and integer frequencies. |
| [Finding](#finding) | [AV19 edition](../literature/AV19/readme.md#edition) | Identification of the cited preprint as arXiv 1810.12413v1 and its page numbering. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Class-product and label checks for the compression used in the block theorem. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separate coverage of all three classical cases invoked by v270. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Coverage of partition, alternating factors, signed relations and the explicit boundary for the classical exclusion. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Coverage of localized lifts, even corrections and intrinsic orientations. |
| [Finding](#finding) | [R2192](Yin_R_G2192_v1.md#finding) | Earlier ordered-pair and sign inspection, with the working-digest qualification above. |
| [Finding](#finding) | [R562 v183](Yin_R_G0562_v183.md#short-relation-escape) | Prior coverage of the elementary prime estimate including the empty product. |
| [Finding](#finding) | [R562 v184](Yin_R_G0562_v184.md#rational-sparse-powers) | Earlier determinant normalization and ESS tuple-group check, without presupposing the union graph argument. |
| [Finding](#finding) | [R562 v250](Yin_R_G0562_v250.md#finding) | Source correspondence for the gap estimate and subtraction of vanishing sums. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | Reviewed v284 working body, field uniformity, products, coefficient costs and common factors. |
