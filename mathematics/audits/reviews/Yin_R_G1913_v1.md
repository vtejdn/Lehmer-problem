---
author: Yin
---

# Binary rank in exact fibers of signed powers and the obstruction for Littlewood multiples

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T16:03 UTC I found the full [statement and proof of C917 v204](../../claims/Yin_C_G0917_v204.md#statement) supported at the stated scope.
The rank obstruction is conditional on a sequence of strict records with positive total logarithmic measures tending to zero.
Identifying the degree-ten example as a record uses the reported catalogue exhaustion.
Its obstruction to odd-coefficient multiples of unchanged measure holds independently of that exhaustion.
I accept only the required necessity in BDM07, Theorem 2.4, with the source qualification below.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
I received the task scope, fixed path and digest, and verified SHA-256 `F1B61604D5CB2DDCED6AF8FDAC36CE210F462E2156AE38BFB538C830221E5E40` before inspecting the working file.
This finding covers its 30,991 bytes through line 459 before any later decision.
I read the applicable rules and task setting, then examined the candidate, mathematical dependencies and source evidence and formed my first findings before consulting the earlier project review findings.
The candidate itself identifies prior reviews in its provenance.
I subsequently compared their relationships, bindings and conclusions with the selected inputs and checked the relevant source passages.
There was no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Exact fibers and the first lengths

The ceiling supplied by the constant two bounds the degree-\(j\) coefficients by \(2\binom ji\), so the minima exist.
Failure of the gap forces infinitely many strict drops tending to zero.
Below the stated cutoffs, content and leading coefficient have absolute value one, a zero root is removable and the nonzero constant coefficient has absolute value at most \(M(P)<2\).
A proper factorization would yield a lower-degree positive competitor by additivity.
Positivity excludes roots of unity for the irreducible minimizer.
Smyth's strict threshold gives reciprocity, and inversion has no fixed root, giving even \(d\ge2\).
In particular \(d<n\), and monic division in the order gives the entire column \(v_d\).
Its coordinates \(1,\ldots,g\) change by \((-c_1,\ldots,-c_g)\) on the reciprocal perturbations, giving rank \(g=d/2\).
The binary quotient acts on the \(n\) coefficient positions of expansions.
It neither replaces equality in the order nor asserts that the component counts recover \(P\).

Nonvanishing and nontorsion distinguish all letters, so lengths zero and one have no cost.
At length two a common letter forces equality, and the zero fiber has \(n\) opposite pairs plus the single expansion consisting of two zeros.
All these vertices have polynomial zero.
Distinct length-two expansions of the same nonzero sum have at most one zero between them and no opposite occurrences after negating the second expansion.
Evaluation at \(\alpha\) and \(\alpha^{-1}\) annihilates the first and penultimate elementary symmetric functions of the three or four remaining occurrences.
For three the monic cubic has only its leading and nonzero constant terms, hence three distinct roots with nontrivial cube-root ratios.
Equal exponents would give ratio \(\pm1\), and unequal exponents would force torsion.
For four the polynomial is even and pairs all roots with their negatives, also with repetitions.
Both alternatives are impossible.
Thus \(b_2=n\) and \(r_2=e_2(V)=0\), and the initial binary quotient includes every quadratic relation for every \(V\).
Charging the zero fiber again would lose a term of order \(\mu\).

### The common quotient and the finite bounds

A single \(V\) for the record makes both coordinates additive under concatenation.
A basis chosen from the coordinate images gives \(2^D\) distinct subset sums in the binary quotient.
The corresponding monomials remain independent by their group algebra images, even in the presence of torsion.
Their degrees are at most \(D\le n\), giving (5), including \(D=0\) and \(D=n\).

After imposing shorter equalities, every shared-letter difference factors through one of them, including for the zero letter.
In each contracted graph a forest realizes the decrease from the prescribed edges.
Summing gives \(b_k-r_k\) pairs, allowing redundant choices if some binary relations already hold.
All binary edges are available, so trees on the remaining components need just \(e_k(V)\) more pairs.
Induction identifies all monomials of equal length and sum through \(n\), and the images \(u^j e_y\) still distinguish different sums.
In degree \(j\) the rank of multiplication by one degree-\(k\) relation is bounded by the dimension in degree \(j-k\), zero for \(j<k\).
The subtracted truncation at \(n-k\) can be increased to the one at \(n\), giving the lower factor \(1-t^k\) even for a zero image.
Each factor lies in \((0,1)\), so overcounting imposed relations preserves the lower bound.

In a common box the modulus of a difference is less than \(1/2\) at real embeddings and \(\sqrt{2}/2\) at complex ones.
For distinct values this would contradict the nonzero integral norm.
For \(R\ge1\) the coordinate count \(4R+2\le8R\) uses two dimensions per complex pair and gives exponent \((n-1)\mu\) with multiplicity.
The bound at radius \(n\max(1,|\sigma\alpha|)^{n-1}\) covers every length through \(n\), including zero.
The geometric majorant gives (6), and its logarithm gives (7) with the stated signs.

### The two inputs to (8)

I checked the estimates before weighting in v201.
Two spare zeros connect a fiber at length at least three by insertion of an opposite pair.
For separated endpoints over a nonzero sum, neither side has a nonempty vanishing submultiset of nonzero letters, and there is at most one zero in total.
There is no formal cancellation.
A proper vanishing subrelation would allow replacing a selected part by the other part of equal or smaller size, padding with zeros if needed and retaining a letter from each endpoint.
The resulting contradiction justifies the nondegeneracy of the normalized equation even with repeated powers.
For \(m=\ell-1\), AV09 applies over \(\overline{\mathbb Q}\) with fixed nonzero signed coefficients and tuple rank \(m\).
Its bound is \((8m)^{4m^4(2m+1)}\).
The pivot has at most \(n\) positions and nontorsion recovers the differences.
The two lengths, signs and endpoint allocations cost at most \(2^{4k+1}\).
The exponent is at most \(320k^5\) and \(\log(16k)\le(5/2)\log(2k)\), leaving room in \(1024k^5\log(2k)\) for these choices and the zero fiber.

On a quotient support of size \(s\), triangular recovery uses diagonal \(P(0)=\pm1\), even at a vanishing output coordinate.
The coefficient budget \(2k\) with a slack variable, signs and endpoint assignments costs at most \(2^{6k+s}\) per support.
Disjoint components of the translates would yield a proper vanishing subsum, so a tree traversal takes at most \(p^{4(s-1)}\) displacement choices after its start.
For \(s\le k\), the common reference pair in the cross multiplication works for all pairs at fixed \(P,k,s\).
Carried supports from distinct components are disjoint, so cancellation of \(Q_0\) gives \(F_E=P Q_E\) on each component, again forcing connectivity.
After pruning, at most \(2s-2\) segments suffice, including zero segments when \(s=1\).
The endpoint choices cost at most \((2k)^{4s}\), and the interior differences give at most \(2s^2\) integer coordinates with total absolute sum at most \(12k\).
They recover the visited support.
The binomial count and \(s\log k\le k\log(1+s^2/k)+2k/e\) give the coefficient \(12+4=16\) in the logarithmic estimate.
For the two ranges whose union defines \(S_k\), the excess exponents beyond \(O(k)\) are at most \(4a_0kL\) and \(32a_0kL\).
Since \(32a_0=1/32\le1/8\), the first bound of (8) follows with an absolute constant.
Neither input depends on \(V\).

### Weight, tails and quantifiers

Voutier's bound for the nonzero nontorsion root gives \(\mu=d h(\alpha)>2/\log^3(3d)\).
Hence \(d\to\infty\), \(L=O(\log\log(3d))\) and \(d\log(8n)+L=o(n\mu/L^2)\).
The floor still gives \(K\to\infty\), and the ceiling gives \(J\ge 2n\mu/L\) and \(J/n\le2\mu/L+1/n\).
Thus \(K=o(J)\), \(J=o(n)\), and possible empty initial windows create no limit issue.

At \(t=t_\mu\) the last fraction of (7) is \(o(\mu)\), since \(-\log(1-t)=O(t)\).
For \(k\ge3\), \(t^k\le w_k\le t^k/(1-t^3)\).
The normalized cost of prescribed edges starts at \(k=3\) with geometric ratio \(e^C\mu^{3/8}\), giving \(O(\mu^{9/8})\).
Through \(K\), \(1024k^4\log(2k)\le L/64\), so the remaining small lengths cost \(O(\mu^{93/64})\).
Above \(J\) the disjoint nonempty letter sets give excess at most \(2n\) per fiber.
The geometric tail has exponent at most
\[
 d\log(8n)+(n-1)\mu-(J+1)(L/2+1/L)
 \le d\log(8n)-2n\mu/L^2 .
\]
Even after adding \(L\) this tends to minus infinity, so that tail is \(o(\mu)\).
All three estimates are uniform in \(V\).

The surviving logarithmic sum is at most \(E_{P,V}(t)/(1-t^3)\).
Multiplication by \(1-t^3\) leaves leading coefficient \((1-t^3)\log(1+t)/\sqrt\mu\to1\) and negative cost at most \(\mu+o(\mu)\).
This proves (2) without treating the relative error on the rank term as \(o(\mu)\) for arbitrary \(D\).
At \(D\ge(1+\varepsilon)n\sqrt\mu\) it gives at least \(\varepsilon\mu/2\) eventually.
For each fixed positive \(\tau<1\) the amplification begins at \(K+1\), and the logarithm in the last limit divided by \(KL\) tends to \(1/2\) for each fixed \(A\).
This gives (3) and, by passing to a subsequence with a fixed excess, (4).
Deleting binary edges cannot decrease the count.
There is no conclusion of divergence at the threshold itself or uniformly for weights tending to zero.

### Periods, supports and attainable edges

Over \(\mathbb F_2\), the class of \(X\) is a unit modulo \((X-1)\bar P\).
Multiplying by \(X-1\) and cancelling in the polynomial ring verifies (10) with all repeated factors, including at one.
Degree gives \(q\ge d+1\).
Each odd multiple reduces to \(H_N\) with \(q\mid N\), so it is divisible by \(H_q\).
Clearing a power of \(X\) does not change this divisibility since \(H_q(0)=1\).
This covers finite sums of signed shifts even when cancellations outside the window are needed.
The binary reduction of the monic lift of \(H_N/\bar P\) gives the required full support after multiplication by \(P\), of degree exactly \(N-1\).
This establishes the minimum length \(q\) for an odd-coefficient multiple without controlling coefficient magnitudes.

The Euclidean subtraction on \(X^a-1,X^b-1\) preserves the full gcd.
Removing the common \(X-1\) yields the stated gcd of the \(H_N\).
Strict decreases of a positive gcd terminate, so a finite subfamily realizes the gcd \(h\) even for an infinite family.
Bézout gives the ideal, and monic division gives rank \(\min(n,h-1)\) on the coefficient window, including the case \(h-1\ge n\).
Containment suffices for \(E_{P,V_h}\le R_P^{\mathcal F}\le R_P\).
Neither an integral lift of every residue nor a path at fixed length follows from the ideal.
The empty family has \(D=n\), which contradicts a polynomial bound on any infinite subsequence of empty families.
The same argument excludes \(h-1\ge n\) infinitely often, so (4) gives the asserted upper estimate in (11).

The order congruence gives \(\beta=\alpha^q\equiv1\bmod 2O\).
I checked C244 directly since R522 is self-review.
Here \(\beta^2-1\in4O\) and \(\beta^2+1\in2O\), so the nonzero degree-ten auxiliary value lies in \(2^9 O\).
The circle maximum \(2^9/5^{5/2}\) occurs at \(\sin^2\theta=4/5\).
The norm over all \(d\) embeddings lies between \(2^{9d}\) and \((2^9/5^{5/2})^d e^{10q\mu}\) in absolute value.
This gives \(q\ge d\log(5)/(4\mu)\) with no powered-degree assumption.
The lower bound divided by \(n\sqrt\mu\) tends to zero since \(d\mu^{3/2}\to\infty\) by Voutier.
The bounds are compatible.

### The fixed example and the source qualification

I compared the displayed \(g\) with Leh33, p. 477, and checked the May 31, 2026 Mos26 coefficient rows through degree ten.
The only row through degree nine is line 152 and the seven degree-ten rows are lines 154–160.
I inspected the J194 comparison and its helpers and independently recomputed the rational cuts from the reflected coefficients.
After \(j\) root squarings the coefficient bounds \(\max_i |a_i|/\binom di\le M(g)^{2^j}\le\sum_i|a_i|\) apply to the transformed polynomial for \(g\), and likewise for each row.
Comparing with \((6/5)^{2^j}\) gives signs \(+,-,+,+,+,+,+,+\) in the indicated row order.
For line 154 the lower cut \(1.176\) and upper cut \(1.177\) separate after 14 and 13 squarings respectively.
These comparisons use integer arithmetic after clearing denominators.
Factoring, removing zero roots, applying the subplastic restriction and restoring signs and \(X\mapsto X^k\) cover all competitors since substitution preserves measure and cannot reduce degree.
This puts \(g\) strictly below the earlier minimum and within both logarithmic cutoffs.
I accept the reported exhaustion below \(1.3\) through degree ten, distinct from the per-degree minima in MRW08.
I did not rerun the original enumeration or the unrelated parts of J194.

Direct convolution of the two displayed binary supports leaves odd counts precisely at \(0,31\).
Since \(\bar g(1)=1\), primality and the degree lower bound give \(q=31\).
Separability of \(X^{31}-1\) leaves exactly ten simple roots of \(\bar g\) among the thirty primitive roots.
For \(m=2^s u\) with \(u\) odd, their multiplicities in \(X^m-1\) are all \(2^s\) or all zero according as \(31\mid u\) or not.
Subtracting the multiplicities from proper divisors in the cyclotomic factorization preserves constancy.
Every reduced cyclotomic product and each \(H_N\) therefore has equal multiplicities on all thirty points.
Multiplying by \(\bar g\) creates a difference of one between the ten and the other twenty, regardless of repetitions or overall sign.

BDM07 defines \(\mathcal D_2\) by oddness at every position through the actual degree on p. 348.
The necessity in Theorem 2.4 on p. 351 applies at \(p=2\) to \(g\) dividing such an \(F\) with \(M(F)=M(g)\).
Indeed the integral cofactor has measure one and nonzero constant coefficient, hence is a signed cyclotomic product by Kronecker.
The preceding multiplicity test checks this use directly.
The source's discussion of one hundred examples on p. 352 supplies no premise here.
The exclusion concerns multiples of \(g\) of unchanged measure and therefore covers Littlewood multiples of that measure.
It leaves both multiples of greater measure and other polynomials of the same measure outside its scope.

I read the reference to the equivalence as identifying the source's odd-coefficient condition in this monic setting.
The unrestricted converse on pp. 351–352 has a qualification under ordinary coefficientwise congruence.
For example \(2X^2+X+1\) reduces to \(\bar\Phi_2\), yet every nonzero integral multiple has even leading coefficient.
The construction on p. 352 also prints \(n=mp^k+1\) while the product claimed congruent to \(X^n-1\) has degree \(mp^k\).
I checked the [published text](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p02.pdf#page=5) and found no correction in a targeted search by title and theorem number.
Neither issue affects the necessity used here.
No converse producing coefficients of absolute value one is asserted.

### Scope of the obstruction and evidence

For arbitrary extra moves a single binary span of the realized differences contains every such edge across the lengths counted.
If the chosen count has a polynomial upper bound along shrinking records, the smaller count with all residue-preserving edges inherits it.
Applying (4) to that span forces dimension at least \(n-(1+o(1))n\sqrt\mu\).
After contraction of the prescribed components, a forest uses exactly \(r_k-r_k^{\mathcal F}\) pairs to recover the chosen connectivity, since each pair removes at most one component.
Summing gives the stated identity, so common bounds on both terms give the v201 estimate with constant \(2C_0\), also on the indicated infinite subsequences.
A bound for the binary count alone supplies no bound on that cost.

The exact negation of the fixed-class estimate is
\[
 \forall\,0<\tau<1\quad\forall A\ge0\quad\forall C_0>0\quad
 \exists P\in\mathcal R\quad R_P(\tau)>C_0\mu^{-A}.
\]
The record may depend on all three constants.
The degree-ten example defeats the requirement of a cyclotomic cofactor yielding a Littlewood polynomial at every record.
It does not establish this negation or preclude such cofactors on smaller records.
The negation itself contains no shrinking-measure requirement.
Neither alternative of G0001 follows from the obstruction.

The mathematical prefixes of C917 v201, C933 v35, C917 v192 and C910 v16 match the digests in R1909, R1890, R1893 and R1668 respectively.
Their independent coverage applies only at the interfaces below.
R562 v1494 covers the finite record comparison under the same external exhaustion.
I accept Smy71, AV09 and Vou96 at the checked statement and applicability depth without a fresh review of their full proofs.
CKT07 and Mus22 supply attribution for the graph and grading arguments, and BDM07, Corollary 3.4, for the auxiliary and constant.
The local comparison invokes neither a toric theorem for a torsion group nor a non-zero-divisor assumption.
The two C345 sparse-polynomial statements serve only as comparisons.
This is a mathematical review without proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v204 statement](../../claims/Yin_C_G0917_v204.md#statement) | Entire record class, exact arithmetic fibers, graph conventions, total measure, binary rank assertions and consequences. |
| [Finding](#finding) | [Binary edges](../../claims/Yin_C_G0917_v204.md#binary-edges) | Common subspace, component order, cutoffs, empty sum, (1)–(4), all quantifiers and arithmetic rank distinction. |
| [Finding](#finding) | [Whole argument](../../claims/Yin_C_G0917_v204.md#proof) | From the first lengths to (11), the fixed example, source interfaces and limits of the method. |
| [Finding](#finding) | [Quadratic relations](../../claims/Yin_C_G0917_v204.md#degree-two) | Zero fiber, isolated pairs, repeated letters, cubic and quartic tests, and zero additional cost. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_G0917_v204.md#comparison) | Group algebra, squarefree products, trees, truncation through n, exact final dimensions and (5)–(6). |
| [Finding](#finding) | [Weight and tails](../../claims/Yin_C_G0917_v204.md#estimates) | Both inputs to (8), signs in (7), three discarded sums, uniform errors, both cutoffs and amplification for fixed weights. |
| [Finding](#finding) | [Simultaneous obstruction](../../claims/Yin_C_G0917_v204.md#littlewood) | Common residue for all permitted shifts and combinations of Littlewood and odd multiples. |
| [Finding](#finding) | [Periods](../../claims/Yin_C_G0917_v204.md#period) | Full quotient order, (9)–(10), Laurent shifts, codimension and minimum length for an odd-coefficient multiple with unrestricted cofactor. |
| [Finding](#finding) | [Chosen family](../../claims/Yin_C_G0917_v204.md#family) | Gcd with multiplicities, finite realization, window intersection, empty family and limits on lifting. |
| [Finding](#finding) | [Necessary bounds](../../claims/Yin_C_G0917_v204.md#necessary) | Count comparison, eventual nonemptiness, both sides of (11) and their compatibility. |
| [Finding](#finding) | [Degree-ten example](../../claims/Yin_C_G0917_v204.md#record) | Record and interval under reported exhaustion, binary product, period 31, multiplicities and unchanged-measure exclusion. |
| [Finding](#finding) | [Logical scope](../../claims/Yin_C_G0917_v204.md#limits) | Common span, minimal number of pairs, weighted identity, both sufficient forms, exact negation and limits for G0001. |
| [Finding](#finding) | [Inputs and attribution](../../claims/Yin_C_G0917_v204.md#provenance) | Roles of earlier findings, exact source uses, comparison statements and the qualification to BDM07. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective for scope comparison only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Normalization, all degrees and the two completion alternatives only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial question, total measure and limits of a conditional obstruction. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 full coefficient requirement and signed-power question as context only. |
| [Finding](#finding) | [C917 v201 decision](../../claims/Yin_C_G0917_v201.md#decision-generator-cost-and-support) | Selected statement, proof, dependency and R1909 coverage used for (8) and the sufficient criterion. |
| [Finding](#finding) | [C917 v201 domain](../../claims/Yin_C_G0917_v201.md#statement) | Monic irreducible unit, nontorsion, total measure and support conventions. |
| [Finding](#finding) | [Expansions](../../claims/Yin_C_G0917_v201.md#fibers) | Signed multisets, zero letter, exact sums, original components and their excess. |
| [Finding](#finding) | [Ordered pairs](../../claims/Yin_C_G0917_v201.md#quotients) | Integral differences, support parameter and both estimates in (3). |
| [Finding](#finding) | [Prescribed graph](../../claims/Yin_C_G0917_v201.md#window) | Zero star, nonzero cutoff, original window and (5)–(6). |
| [Finding](#finding) | [Record class](../../claims/Yin_C_G0917_v201.md#criterion) | Strict drops, thresholds and the two forms of the polynomial upper hypothesis. |
| [Finding](#finding) | [C917 v201 argument](../../claims/Yin_C_G0917_v201.md#proof) | Finite graph comparison, separated-pair estimates and the original weighted implication. |
| [Finding](#finding) | [Component argument](../../claims/Yin_C_G0917_v201.md#generators) | Shared-letter ideal and tree construction within exact fibers. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0917_v201.md#hilbert) | Degreewise rank, annihilator, truncation direction and (7). |
| [Finding](#finding) | [Embedding boxes](../../claims/Yin_C_G0917_v201.md#norm) | Signed multisets, real and complex coordinates, integral norm and (8). |
| [Finding](#finding) | [Separated occurrences](../../claims/Yin_C_G0917_v201.md#zero) | Zero padding, no cancellation, (9), exclusion of proper subsums and endpoint assignments. |
| [Finding](#finding) | [Equation count](../../claims/Yin_C_G0917_v201.md#short) | Normalization, tuple rank, repetitions, constants and component consequence of (10). |
| [Finding](#finding) | [Support recovery](../../claims/Yin_C_G0917_v201.md#support) | Convolution on the ordered support, signs, slack variable and (11). |
| [Finding](#finding) | [Direct overlaps](../../claims/Yin_C_G0917_v201.md#direct) | Connected translates and tree walk at every support size. |
| [Finding](#finding) | [Cross multiplication](../../claims/Yin_C_G0917_v201.md#cross) | One reference pair, both vertex types and componentwise cancellation in (12). |
| [Finding](#finding) | [Pruned walk](../../claims/Yin_C_G0917_v201.md#walk) | Segments, array size and cost, support decoding and the coefficient 16 for the second count. |
| [Finding](#finding) | [Prescribed-edge cost](../../claims/Yin_C_G0917_v201.md#weighted) | Both support ranges and the unweighted estimate following (15). |
| [Finding](#finding) | [Original tails](../../claims/Yin_C_G0917_v201.md#tails) | Divergence in (6) at fixed positive weight for the original count, separately from the new comparison. |
| [Finding](#finding) | [Fixed-class implication](../../claims/Yin_C_G0917_v201.md#domain) | Subsequences, sufficient polynomial bound and its precise negation. |
| [Finding](#finding) | [Earlier source roles](../../claims/Yin_C_G0917_v201.md#provenance) | Graph and series attribution, equation and height inputs, and scope of the record reduction. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment, factorization, even reciprocal unit minima and existence under failure of the gap. |
| [Finding](#finding) | [Quotient setting](../../claims/Yin_C_G0917_v192.md#statement) | Additive order, units and total measure only. |
| [Finding](#finding) | [Integral basis](../../claims/Yin_C_G0917_v192.md#arithmetic) | Power basis, last column, full coefficient rank and integral divisibility only. |
| [Finding](#finding) | [Reciprocal convention](../../claims/Yin_C_G0910_v16.md#statement) | Positive symmetry in even degree only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation coordinates and rank of the column only. |
| [Finding](#finding) | [C244 statement](../../claims/Yin_C_G0244_v1.md#statement) | Nontorsion unit and the dyadic congruence bound. |
| [Finding](#finding) | [C244 retained argument](../../claims/Yin_C_G0244_v1.md#argument) | Norm convention and (8) only. |
| [Finding](#finding) | [Order and norms](../../claims/Yin_C_G0244_v1.md#scalar-congruence-norm-domain) | Equations (1)–(4) with every original embedding and a nonconstant auxiliary. |
| [Finding](#finding) | [Dyadic auxiliary](../../claims/Yin_C_G0244_v1.md#dyadic-log-five-norm-certificate) | Weight nine, degree ten, exact maximum and (8) at exponent q. |
| [Finding](#finding) | [Finite polynomials](../../claims/Yin_C_G0901_v377.md#statement) | Coefficient identification of the degree-eight and degree-ten pair. |
| [Finding](#finding) | [Record identification](../../claims/Yin_C_G0901_v377.md#records) | Catalogue reduction, rational cutoff and the interval for the degree-ten measure only. |
| [Finding](#finding) | [Subplastic reduction](../../claims/Yin_C_G0901_v163.md#rows) | Finite-degree attainment, factorization and reciprocity for the record comparison only. |
| [Finding](#finding) | [Trinomials](../../claims/Yin_C_G0345_v181.md#statement) | Scope of the comparison only. |
| [Finding](#finding) | [Four terms](../../claims/Yin_C_G0345_v229.md#statement) | Exceptional family and coefficient-ratio comparison only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Product, constants, multiplicities, height and measure-one factorization. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the retained source reading. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict subplastic reciprocity and monic normalization. |
| [Finding](#finding) | [Smy71 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Inapplicable endpoint in the coefficient lemma and restrictions on reversal. |
| [Finding](#finding) | [Smy71 original](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, hypotheses and positive reciprocity of the minimal polynomial. |
| [Finding](#finding) | [CKT07](../../literature/pdf/CKT07--arxiv-v1.pdf#page=2) | ArXiv v1, §2, pp. 2–4, Definition 2.1, Proposition 2.2 and Theorems 2.6–2.7 as graph attribution. |
| [Finding](#finding) | [Mus22](../../literature/pdf/Mus22.pdf#page=138) | Fall 2022, pp. 132–133, grading shift, additivity and the regularity hypothesis in Corollary 13.29. |
| [Finding](#finding) | [AV09 edition](../literature/AV09/readme.md#torino) | Author-final manuscript and page mapping. |
| [Finding](#finding) | [AV09 formula](../literature/AV09/Yin_U001.md#av09-located-count) | Tuple count in (1) and repeated powers in (2). |
| [Finding](#finding) | [AV09 inspection](../literature/AV09/Yin_U001.md#torino-recurrence) | Theorem 6.2 in the Torino version only. |
| [Finding](#finding) | [AV09 definition](../../literature/pdf/AV09--Torino.pdf#page=6) | Internal p. 5, footnote 1 at (1.7), nonvanishing left subsums. |
| [Finding](#finding) | [AV09 theorem](../../literature/pdf/AV09--Torino.pdf#page=27) | Internal p. 26, Theorem 6.2 and (6.24), field, coefficients, rank and exponent. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | ArXiv:1211.3110v1 and pagination. |
| [Finding](#finding) | [Vou96 inspection](../literature/Vou96/Yin_U001.md#height) | Total logarithmic measure and Corollary 2 at degree at least two. |
| [Finding](#finding) | [Vou96 original](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Pages 1 and 4, absolute height convention and strict bound in Corollary 2. |
| [Finding](#finding) | [BDM07 inspection](../literature/BDM07/Yin_U001.md#bdm07-u001) | Attribution of the auxiliary and constant only. |
| [Finding](#finding) | [BDM07 conventions](../../literature/pdf/BDM07.pdf#page=2) | Printed p. 348, (1.1)–(1.2), measure, Kronecker and Littlewood inclusion. |
| [Finding](#finding) | [BDM07 theorem](../../literature/pdf/BDM07.pdf#page=5) | Printed pp. 351–352, Theorem 2.4 at two, necessity for g, limits of the converse and the reported test. |
| [Finding](#finding) | [BDM07 converse](../../literature/pdf/BDM07.pdf#page=6) | Printed p. 352, degree of the displayed product and scope of the subsequent discussion. |
| [Finding](#finding) | [BDM07 auxiliary](../../literature/pdf/BDM07.pdf#page=9) | Printed p. 355, Corollary 3.4 and proof, hypotheses and exact auxiliary attribution. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Original scan, section and pagination for the fixed polynomial. |
| [Finding](#finding) | [Leh33 original](../../literature/pdf/Leh33.pdf#page=17) | Section 13, p. 477, coefficients of g and historical search limit. |
| [Finding](#finding) | [MRW08 edition](../literature/MRW08/readme.md#edition) | November 2007 author manuscript and page mapping. |
| [Finding](#finding) | [MRW08 inspection](../literature/MRW08/Yin_U001.md#mrw08-u001) | Primitivity, degree bounds and reported enumeration through the degrees needed. |
| [Finding](#finding) | [MRW08 minima](../../literature/pdf/MRW08--author.pdf#page=3) | Pages 1–3, definition by substitutions, Theorem 1 and the degree-eight and degree-ten rows. |
| [Finding](#finding) | [MRW08 enumeration](../../literature/pdf/MRW08--author.pdf#page=9) | Section 3 and Tables 2–3, distinct search scopes. |
| [Finding](#finding) | [Mos26 edition](../literature/Mos26/readme.md#complete-small-cores) | May 31, 2026 full table, sign convention and reported range. |
| [Finding](#finding) | [Coefficient table](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header and all rows through degree ten, lines 152 and 154–160. |
| [Finding](#finding) | [J194 records](../../computations/programs/Yin_J_G0194/readme.md#records) | Exact comparison of the eight rows and interval for g. |
| [Finding](#finding) | [J194 verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Coefficient choices, cut and interval checks in verify_records only. |
| [Finding](#finding) | [J188 comparisons](../../computations/programs/Yin_J_G0188/readme.md#cut) | Integer bounds after root squaring only. |
| [Finding](#finding) | [Comparison routine](../../computations/programs/Yin_J_G0188/radial_cores.py) | Strict cutoff tests and simultaneous powering of numerator and denominator. |
| [Finding](#finding) | [J187 comparison](../../computations/programs/Yin_J_G0187/readme.md#cut) | Root-squaring convention and use of integer coefficients. |
| [Finding](#finding) | [J187 helper](../../computations/programs/Yin_J_G0187/small_cores.py) | Imports and reciprocal trace recurrence used by J194. |
| [Finding](#finding) | [Catalogue parser](../../computations/programs/Yin_J_G0185/pole_catalogue.py) | Table selection, degree filter interface and coefficient reflection. |
| [Finding](#finding) | [Graeffe routine](../../computations/programs/Yin_J_G0144/pilot.py) | Even and odd coefficient convolution for one root squaring. |
| [Finding](#finding) | [R1909](Yin_R_G1909_v1.md#finding) | Independent coverage of v201, including the two unweighted inputs and original weighted criterion. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict record argument in C933 v35 only. |
| [Finding](#finding) | [R1893](Yin_R_G1893_v1.md#finding) | Independent coverage of the order and last column in C917 v192 only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the rational observation convention in C910 v16. |
| [Finding](#finding) | [R522](Yin_R_G0522_v1.md#current-scalar-dyadic-finding) | Self-review of C244, used only for the order norms and dyadic certificate. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Independent review of the factor and threshold argument in C901 v163. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent finite-record comparison under the cited exhaustion, without the later quotient calculations. |
