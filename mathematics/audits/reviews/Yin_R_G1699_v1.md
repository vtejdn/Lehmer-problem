---
author: Yin
---

# Box ranks on ordinary and even signed permutation orbits

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T08:35 UTC I reviewed for Yin the entire [C930 v4 candidate](../../claims/Yin_C_G0930_v4.md#statement), lines 5–227, SHA-256 `20B0ABE7223AC6FE5241CBBBFCEF3FAF716C1398223E2EEAA7E8E36DF70FFA3C`.
I was outside proof development and received the fixed input and review questions without proposer discussion, development notes or a prior verdict.
I formed initial findings from the proof, its actual mathematical premises, the source passages and the native computation before reading the cited findings of R1696 and R562 (v270 and v274).

**I recommend acceptance of the stated ranks, integral changes of basis and qualifications.**
I found no unresolved mathematical premise.
The source qualifications below concern formulas in the comparison literature that the candidate does not invoke.
This finding makes no assessment selection and covers no later proof, proof-assistant verification or Task completion.

### The two decompositions and leading terms (lines 14–23 and 65–146)

In the ordinary case \(w^{-1}\rho\) has entries \(\rho_{w(i)}\), so a negative difference means \(w(i)>w(i+1)\), and the last entry is positive.
Sorting \(\lambda+\epsilon\rho\) breaks equal exponents by increasing index.
For \(t=w^{-1}\lambda\), subtracting the mandatory descents from \(t_i-t_{i+1}\) and retaining \(t_b\) gives exactly the nonnegative \(n_i\) in (2).
Conversely these inequalities force that same sorting permutation for all sufficiently small positive \(\epsilon\).
The exponent of \(X_{w(k)}\) in \(B_w\) counts descents at positions at least \(k\).
The orbit of \(\omega_i\) consists of the \(\binom bi\) indicators of \(i\)-subsets, including a single vector for \(i=b\).
Thus \(A_i=e_i(X)\), and the largest coordinate of the proposed leading exponent is \(\sum_i(\delta_i+n_i)\).

In type \(D\) the last two coordinates are recovered as
\[
 t_{b-1}=(m_++m_-)/2,\qquad t_b=(m_+-m_-)/2.
\]
Adding the preceding consecutive differences recovers every other entry.
Hence nonnegative integral coordinates in this basis give precisely the dominant lattice points, including negative \(t_b\), and
\[
 2\|t\|_\infty=2t_1=2\sum_{i=1}^{b-2}m_i+m_++m_- .
\]
For \(w e_i=\eta_i e_{\pi(i)}\), the entries of \(w^{-1}\rho\) are \(\eta_i\rho_{\pi(i)}\).
The plus test uses the sum of the last two entries and the minus test subtracts the last from the penultimate.
Perturbation avoids every zero and every equality of absolute values for small positive \(\epsilon\), even at multiple zeros or opposite ties, because both \(\rho_i-\rho_k\) and \(\rho_i+\rho_k\) are nonzero for \(i\ne k\).
Sort by decreasing modulus, take signs making the first \(b-1\) entries positive and force \(\prod_i\eta_i=1\) by the last sign.
For each wall the strict perturbed inequality is equivalent, for small \(\epsilon\), to \(m_i(t)\ge\delta_i(w)\) by integrality and nonvanishing of the perturbing functional.
This proves both directions and uniqueness in (2) also on the walls.

The signed integer orbit of weight \(i\le b-2\) has \(2^i\binom bi\) distinct points.
Any signs on its support extend to even parity using a zero coordinate.
The two spin orbits have \(2^{b-1}\) points each, with even minus count for \(\omega_+\) and odd for \(\omega_-\).
For strictly dominant \(q\) with distinct nonzero moduli the ordinary maximum pairs a prefix with the largest entries.
The signed integer maximum takes the largest moduli and matches their signs, which are positive on that prefix.
For spin, a mismatch at \(k\) costs \(|q_k|\) in scalar product.
When parity requires a mismatch the unique cheapest one is at \(b\), so the winning signs are exactly those of the specified \(\omega_\pm\) for either sign of \(q_b\).
Continuity gives the weak inequalities at every dominant vector.

Index the individual orbit-sum factors of (3) by \(\ell\), write \(i_\ell\) for their types and \(\gamma_\ell\) for the chosen orbit points, and put \(p=wd_w+\epsilon\rho\).
The squared norm to compare is
\[
 \|p\|^2+\sum_\ell\|\omega_{i_\ell}\|^2+
 2\sum_\ell\langle w^{-1}p,w^{-1}\gamma_\ell\rangle+
 2\sum_{\ell<k}\langle\gamma_\ell,\gamma_k\rangle .
\]
The mandatory inequalities make \(w^{-1}p\) strictly dominant with distinct nonzero moduli for small positive \(\epsilon\).
Each summand involving a single orbit point paired with the perturbed exponent attains its unique maximum at \(\gamma_\ell=w\omega_{i_\ell}\).
Moving one member of a pair to its dominant weight bounds their scalar product by \(\langle\omega_{i_\ell},\omega_{i_k}\rangle\), attained simultaneously by the same choices.
Thus even for repeated factors there is just one maximizing selection, with coefficient one.
Subtracting the common \(\epsilon^2\|\rho\|^2\) compares the constant and then the linear coefficient in \(\epsilon\).
A tie in both with a competing selection would contradict strictness.
This verifies the order in both straightening calculations.

Ordinary terms have nonnegative entries bounded by \(h+\sum_i n_i\).
In the signed box the translated exponents satisfy \(|2\lambda_k|\le j\) and \(2\lambda_k\equiv j\bmod 2\) at every position.
All doubled coordinates have the same parity, and a spin factor toggles it everywhere.
The triangle inequality bounds each doubled modulus by \(h+\sum_i c_i n_i\), whose parity is exactly that common parity.
This gives (4) and keeps every summand inside the box.
By (2) each box exponent labels exactly one leading term.
With the order transported back by translation the integral matrix is unitriangular, hence has integral inverse.
This is a basis of the polynomial columns before evaluation.

### Arithmetic invariant coordinates (lines 201–216)

The signed integer support just computed gives \(A_i=e_i(T)\) without a stabilizer multiplier.
For \(C_i\), after choosing the \(r\) linear locations in \(\prod_a(1+T_a Z+Z^2)\), precisely \(\binom{b-r}{(i-r)/2}\) choices of quadratic locations remain when \(i-r\) is even.
The term \(r=i\) has coefficient one.
For instance \(C_2=A_2+b\).
Solving successively expresses \(A_i\) as \(C_i\) plus an integral linear combination of individual \(C_r\) for \(0<r<i\) and possibly a constant.
In either direction every nonconstant replacement costs two and a constant loses two.
Products preserve the bound and residue in (4), also after multiplication by the unchanged spin factors and \(B_w\).
The two substitutions are inverse over the integers on each allowed box.

### Evaluation, independence and all counts (lines 25–49 and 148–189)

Ordinary distinctness gives \(b!\) tuples.
Distinctness of the entire signed reciprocal list recovers both the permutation and every inversion from the tuple, giving \(2^{b-1}b!\) tuples.
In a square-root extension the lift is unambiguous once the initial \(r_i\) are chosen.
Evaluating at the transformed lift transports exponents by the inverse signed permutation, so each orbit sum is constant.
At a row with lifted entries \(r'_i\), translation to centered exponents multiplies the row by \(\prod_i(r'_i)^{-j}\).
If the inputs are algebraic units then \(r_i\) and \(r_i^{-1}\) are integral over the algebraic integers by their monic quadratic equations.
The multiplier is then a unit in the enlarged number field.
No Galois compatibility of the square roots is assumed.
Extension of scalars preserves the original ranks by the minor criterion.

For each tuple \(u\), choose \(k=k(v)\) with \(u_k\ne v_k\) for each other tuple \(v\).
The product of \((X_k-v_k)/(u_k-v_k)\) over these \(v\) evaluates to its coordinate vector.
All its monomials lie in a sufficiently large ordinary box or, in type \(D\), in the centered box with even \(j\) at least twice their largest individual degree.
Straightening there and evaluating expresses each coordinate vector in the span of the same unrestricted \(B_w\), since the invariant factors specialize to scalars.
These \(|W|\) columns therefore form a basis over the evaluation field.

At fixed \(j\) only directions with \(h(w)\le j\) occur.
They occur without factors in the ordinary case and for even signed slack.
For odd signed slack one needs an odd number of spin factors.
Expanding \(\prod_i(r_i+r_i^{-1})\) counts both mask classes positively, while \(\prod_i(r_i-r_i^{-1})\) weights a mask by \((-1)^{\#\text{ inversions}}\), giving \(S_++S_-\) and \(S_+-S_-\), respectively.
Each product is nonzero since the factors are \((y_i\pm1)/r_i\).
At least one \(S_\pm\) is nonzero and a single such factor suffices, including slack one.
The other spin value can be discarded, and the argument requires no spin value to be a unit.
It proves the cumulative rank over the field, without identifying a saturated lattice of evaluated columns.

Counting (2) with an ordinary slack variable gives \(b+1\) geometric factors of step one.
In (4) the two spin variables have step one, while the other \(b-2\) variables and the unused width have step two.
Consequently the exact cost polynomials are
\[
 A_{\rm ord}=(1-z)^{b+1}S_b(z),\qquad
 A_D=(1-z)^2(1-z^2)^{b-1}S_b(z)=(1+z)^{b-1}A_{\rm ord}.
\]
Cumulative counts divide each by \(1-z\), proving (1) with ordinary summation ending at \(\min(b,K-1)\).
Both constant coefficients are one.
The first two nonconstant coefficients of the multipliers of \(S_b(z)\) in (1) are \(-b,\binom b2\) and \(-1,-(b-1)\), giving exactly the four displayed values at widths two and three.
The cost bounds \(b-1\) and \(2b-2\) ensure saturation at the full orbit sizes by widths \(b\) and \(2b-1\).

For \(h\ge1\) the zero-shift term in either exact count is \((h+1)^b\).
The remaining absolute contribution is bounded in the ordinary case by
\(h^b\sum_{i=1}^{h}\binom{b+1}{i}\le(e-1)(b+1)^h h^b\).
Here \(\binom nr\le n^r/r!\) for \(n\ge1\).
In the signed case the shifts are \(a+2r\) with \(0\le a\le2\), \(1\le a+2r\le h\).
The bound is \(4h^b\sum_{r=0}^{\lfloor h/2\rfloor}\binom{b-1}{r}\le4e(b+1)^{\lfloor h/2\rfloor}h^b\), using zero for out-of-range binomials.
These imply the stated fixed-\(h\) estimate.
On a Cartesian product the row and exponent sets both factor, so reducing each evaluation matrix to its identity block and zeros gives the product of ranks.
A union of layers carries no such multiplication rule.

### Restriction and orbit comparisons (lines 191–199 and 225–227)

The only earlier proof step needed for the rank theorem is [C930 v1, lines 81–101](../../claims/Yin_C_G0930_v1.md#parity).
In the expansion of \(|f(U_\pi)|^2\), each pair of matrix entries specifies two source words and their images.
For \(b>K^2\) a repeated ordered pair of source letters allows a transposition fixing both words.
Right composition preserves the two entries and reverses the sign, proving the signed sum vanishes term by term in this expansion.
If \(f\) kills the even operators, the sum of squared moduli over the odd ones is zero.
Complex linear separation puts every odd operator in the even span.
The matrices are integral, so consistency descends to \(\mathbb Q\) by elimination and transfers to every characteristic-zero field.
One denominator at \(K^2+1\) suffices by tensoring with identities and multiplying by even operators.
For \(K=1\) the row is simply constant.
Apply the relation to the tensor of power lists, fixing an even subset of **input** entries to invert first in the signed case.
Permutation carries these subsets bijectively to the allowed output masks, hence summing the spans proves the restriction in both cases.
This uses no arithmetic hypotheses of the larger v1 claim and gives no reduction argument at divisors of the denominator.
I compared this check with [R1696](Yin_R_G1696_v1.md#finding).
The first 237 lines of v1 still have its inspected SHA-256 `34B0B4143105F96E8E584E174270279BEAE606EBAEE7B996A26B29D4AF2EF6F5` after the assessment was appended.

For [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) I checked only the action comparison under its reciprocal unit, bounded positive measure, no torsion quotient and sufficiently large degree hypotheses.
The torsion-quotient classes are singletons and the labels are inverse pairs, since a torsion product would give a torsion quotient with the inverse.
The [block result](../../claims/Yin_C_G0345_v270.md#partition) gives \(b\ge9\) and independent alternating actions on the labels.
In the orientation case the kernel signs are constant per block.
The cube of a lift of a supported three-cycle lies in the sign kernel of exponent dividing two.
The fourth power projects to that cycle and fixes roots outside the three pairs.
The supported lift is unique since a nontrivial kernel element cannot be supported on just three pairs.
For the supported lifts of \((1\,2\,i),(1\,2\,j)\) with distinct \(i,j\ge3\), the square of their product lies in the kernel on at most four pairs and is trivial.
Its sign at 1 is \(a_j b_i c_i=a_j a_i\) in the notation of [the lift calculation](../../claims/Yin_C_G0345_v274.md#cycles).
Thus the common transport from 1 to 2 and the transports from 2 to each \(i\) give pure alternating permutations on each half.
A half stabilizer permutes the selected roots and cannot invert one into the opposite half.
The [index-two inclusion](../../claims/Yin_C_G0345_v274.md#fields) follows from the two selections exchanged by the block stabilizer.
By transitivity on blocks and Galois correspondence the two fixed fields have degrees \(u\) and \(2u\) over \(\mathbb Q\).
In the other alternative a nonconstant kernel sign commuted with a three-cycle meeting both signs supplies a double flip and conjugation gives the even masks.
Neither alternative by itself promises all odd permutations.
Additional cosets must be accounted for as layers, with no assertion of additive rank.
I checked these interfaces against [R562 v270](Yin_R_G0562_v270.md#finding) and [v274](Yin_R_G0562_v274.md#finding).
The upstream classification and height estimates are outside this comparison.
Neither the [individual](../../tasks/Yin_T_G0001_v1.md#contract) nor the [common](../../tasks/Yin_T_G0002_v1.md#contract) unrestricted Mahler question is decided by these ranks.

### Source completeness (lines 51–63)

I checked the cited arXiv editions directly at the passages below for identification and comparison, including the displayed signs and indices.
The candidate gives independent local arguments for the filtration and ranks.
The three references suffice at the stated uses, with the following limits on importing formulas from their proofs.

* [ABR05, math/0112073v2, §§3.1–3.4, pp. 14–19](https://arxiv.org/pdf/math/0112073v2#page=14) uses the same permutation, increasing tie break and tail descent counts.
  The conjugate of the residual partition in Claim 3.1 and §3.2 has \(n_i\) parts equal to \(i\), giving exactly the elementary product in (3).
  Corollary 3.4 and Lemma 3.5 give leading support and integral straightening in their order.
  The norm order used here was checked separately.
* [Ram03, math/0401329v2, (1.5), (1.14)–(1.15), Theorem 1.17, pp. 4–7](https://arxiv.org/pdf/math/0401329v2#page=7) uses the full weight lattice and an irreducible reflection action.
  The roots \(e_i\pm e_k\) for \(i<k\) have squared length two and integral pairings impose exactly \(\Lambda\).
  The even sign characters on the coordinate axes are distinct, and permutations act transitively on the axes, giving irreducibility.
  Writing \(\alpha_i\) for the simple root of \(m_i\), the negative test is \(\langle\rho,w\alpha_i\rangle<0\).
  This means \(s_i w^{-1}<w^{-1}\), since the simple reflection reverses its own positive root and permutes the others.
  Thus Ram's exponent indexed by \(w^{-1}\) is \(wd_w\), with no negation.
  The freeness statement identifies the basis.
  The determinant equality with \(\prod_{\alpha>0}(1-X^\alpha)^{|W|/2}\) in part (b) of the proof sketch cannot be used literally.
  With \(N=|W|/2\) and \(\varrho=\sum_i\omega_i\), each determinant term has pairing with \(\rho\) at most \(N\langle\rho,\varrho\rangle\) by the weight maximum, since left multiplication by each simple reflection pairs indices with and without that descent.
  The printed root product reaches \(2N\langle\rho,\varrho\rangle\) since the positive roots sum to \(2\varrho\).
  This discrepancy does not enter (2)–(5).
* [Sze26, 2602.15017v1, Theorem 2.1 (7), p. 4](https://arxiv.org/pdf/2602.15017v1#page=4) at \(\alpha=(1^b), q=1\) also identifies the ordinary Eulerian series in (5).
  [Theorem 3.2, pp. 6–7](https://arxiv.org/pdf/2602.15017v1#page=6) indeed treats a particular free orbit in the general fiber.
  In the normalized equations \(e_1=\cdots=e_{b-1}=0,\ e_b=1\), the roots satisfy \(t^b=(-1)^{b-1}\).
  The unscaled roots of unity printed on p. 7 have product \((-1)^{b-1}\), so even \(b\) requires a common scale \(c\) with \(c^b=-1\).
  [Example 5.6, pp. 16–17](https://arxiv.org/pdf/2602.15017v1#page=16) gives the bidegree \((\mathrm{des},\mathrm{maj})\) from the descent prefixes.
  Their ordinary factors use \(u_{\sigma(j)}\) for \(1\le j\le i\).
  Repeating the printed \(u_{\sigma(i)}\) instead would give the same \(u_3^2\) for \(1324\) and \(2314\).
  Neither displayed slip is imported into v4.

These are checks of specific source passages, without a full external proof audit or a priority claim.

### Native computation and replay (lines 218–224)

I inspected all 137 lines of [J207 verify.py](../../computations/programs/Yin_J_G0207/verify.py), SHA-256 `6137ED1381428BF5B1CD53BB8004DF7A2AEDFDCF184BDBBE8257E39F30196DD1`, and the [59-line entrance](../../computations/programs/Yin_J_G0207/readme.md), SHA-256 `D3ED2C73866DEED72C1CAF90ACDEEAB32456F80DB78A56F5C846FFDA6BEE61A2`.
I ran `python -B mathematics/computations/programs/Yin_J_G0207/verify.py` from the repository root with Python 3.13.15.
It exited zero and reproduced all ten rows.
There are no external data, random inputs or saved output required.

The permutations of \((b,\ldots,1)\) enumerate \(w^{-1}\rho\) with the even masks in type \(D\).
Ascents give negative differences, with weights two on the first \(b-2\) signed differences and one on the final difference and sum.
The ordinary cumulative tests cover widths \(1,\ldots,b\), and the signed exact coefficient tests cover \(0,\ldots,2b+1\), beyond maximum cost \(2b-2\).
They run once per \(b\) over the integers.
I obtained the following exact counts in increasing cost order.

| \(b\) | Ordinary | Even signed |
| --- | --- | --- |
| 4 | 1, 11, 11, 1 | 1, 14, 47, 68, 47, 14, 1 |
| 5 | 1, 26, 66, 26, 1 | 1, 30, 176, 450, 606, 450, 176, 30, 1 |

The program tests primality by trial division.
For the nodes \(2,3,5,7,11\) the inverses are \(51,34,81,29,46\) modulo 101 and \(52,69,62,59,75\) modulo 103.
Each inverse list and its node list are disjoint and have distinct entries, also for the length-four prefixes.
The nodes start in increasing order, so inversion parity before masking is the underlying permutation parity.
Successive power lists enumerate precisely the \(K^b\) columns.
The three matrices have \(b!,2^{b-1}b!,2^{b-2}b!\) input rows.
Each stored pivot is normalized at its first nonzero residue and has zero earlier residues.
Subtracting the current residue times that pivot kills the column modulo the prime and leaves earlier columns unchanged.
Deferred reduction in Python integers is exact, so the pivot counts compute the ranks independently of the expected table.

I also recomputed all ranks in memory by inverting input subsets first, testing permutation parity by cycle count and eliminating on the transposed matrices by modular cross multiplication.
In this check the entries were reduced modulo the prime after each elimination, so the products of residues fit in signed 64-bit integers.
The two primes gave identical triples in both calculations.

| \((b,K)\) | Ordinary | Even inversions | Even inversions and even permutations |
| --- | --- | --- | --- |
| \((4,2)\) | 12 | 15 | 15 |
| \((4,3)\) | 23 | 62 | 62 |
| \((4,4)\) | 24 | 130 | 96 |
| \((5,2)\) | 27 | 31 | 31 |
| \((5,3)\) | 93 | 207 | 207 |

Only \((5,2)\) invokes the strict threshold in the program.
At \((4,4)\) even in characteristic zero the restricted row count is only \(96<130\).
At \((4,3)\) omitting the even slack factor from the box count would divide the correct cumulative series by \(1-z^2\), adding its constant term to give \(63\) in place of \(62\).
The retained program tests the corrected count.
As a separate finite check I expanded (3) in memory for all box exponents at \(b=4,\ 0\le j\le4\) and \(b=5,\ 0\le j\le3\), using \(\rho=(b,\ldots,1)\), doubled signed exponents and both signed invariant choices.
The supports stayed inside the boxes and every prescribed leading coefficient was one.
These controls supply no general assertion about reduced ranks, elementary divisors or Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C930 v4 statement](../../claims/Yin_C_G0930_v4.md#statement) | Entire claim, (1), integral basis changes, restrictions, values, exact costs, asymptotics and block products. |
| [Finding](#finding) | [Orbits](../../claims/Yin_C_G0930_v4.md#orbits) | Field, distinctness, masks, permutation groups, exponent range and rank convention. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0930_v4.md#sources) | All three cited editions, basis identification, indexing, grading and particular orbit with the stated source limits. |
| [Finding](#finding) | [Chambers](../../claims/Yin_C_G0930_v4.md#chambers) | Lattices, signs, mandatory coordinates, uniqueness and costs in (2). |
| [Finding](#finding) | [Basis](../../claims/Yin_C_G0930_v4.md#basis) | Both straightening calculations in (3), orbit multiplicities, leading terms, box support, (4) and integral inverses. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0930_v4.md#evaluation) | Coherent lifts, units, independence, spin signs, parity, (5) and recovery of (1). |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0930_v4.md#restriction) | Strict threshold, rational operator identity, inverted subsets and prime limitation. |
| [Finding](#finding) | [Invariants](../../claims/Yin_C_G0930_v4.md#invariants) | Elementary sums, paired coefficient formula and inverse on each filtered box. |
| [Finding](#finding) | [Checks](../../claims/Yin_C_G0930_v4.md#checks) | Finite comparisons, correction, orientation, layers and limits. |
| [Finding](#finding) | [C930 v1 parity](../../claims/Yin_C_G0930_v1.md#parity) | Identity (2), even span and common denominator on a single block. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Comparison of even masks and the action on a single oriented selection only. |
| [Finding](#finding) | [Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Localized signs and pure permutations on the two halves. |
| [Finding](#finding) | [Selection fields](../../claims/Yin_C_G0345_v274.md#fields) | Block and half stabilizer indices for the comparison only. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Scope of the independent alternating factors in the orientation comparison. |
| [Finding](#finding) | [J207 entrance](../../computations/programs/Yin_J_G0207/readme.md) | Whole computation description, input parameters, files, command and finite limits. |
| [Finding](#finding) | [J207 results](../../computations/programs/Yin_J_G0207/readme.md#results-and-limits) | All ten rank triples, omitted slack and restricted rank loss. |
| [Finding](#finding) | [J207 native program](../../computations/programs/Yin_J_G0207/verify.py) | Entire inspected program and actual replay at the SHA-256 above, including both chamber tests and three matrix spaces. |
