---
author: Yin
---

# Independent review of the first irreducible window of integral idempotents

<a id="finding"></a>
## Whole-proof finding for C926 v34

At 2026-12-15T08:31 UTC I found the [entire statement](../../claims/Yin_C_G0926_v34.md#statement) supported, including (1)–(6) and the stated limits of the comparison.
The first failure of triangularization for consecutive windows is at length \(p\).
The shortest word whose trace distinguishes the union from the diagonal model has length \(p-1\).
The examples have divergent total logarithmic Mahler measure.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working-file SHA-256 `DB0F87ED6018BE179F74F3DBD95C5346196C00E755B2634716A60C0F353F344A`.
The input comprises lines 1–245 before any decision append.
I read the assignment and applicable rules, the selected Task and allocation, the candidate, the contracts and the necessary mathematical and source passages.
I formed my findings before consulting the dependency assessments and earlier project review findings.
I then compared their actual bindings at the interfaces below.
No project erratum file was present.
This finding covers this proof alone and makes no Claim or Task decision.

### Arithmetic and the action

The primitive product stays nonzero modulo every prime, so clearing denominators in a rational factorization of the monic translate gives monic integral factors after adjusting signs.
Their reductions would be positive powers of \(X\) modulo \(p\), contradicting the constant term \(-p\).
The power basis gives \(L\cap\mathbb Q=\mathbb Z\), and multiplying the displayed inverse by \(\alpha\) gives one.
A rational positive power would thus be a rational integral unit, impossible at the real conjugate greater than one.
Primality of the field degree leaves degree \(p\) for every positive power.

Evaluation at the distinct roots identifies the complexification with all of \(\mathbb C^p\).
On the real form conjugate pairs contribute twice the real part to the inner product.
The diagonal adjoint has entries \(\overline\beta\), so \(A\) is normal and the inner product with \(1\) is the field trace, with \(\|1\|^2=p\).
This gives the rank-one orthogonal projection \(E\).

The series \(-zH_\pm'(z)/(pH_\pm(z))\) have numerators \((r+1)z^{r+1}+z^p\) and \(-rz^r+z^p\) over \(H_+\) and \(H_-\), respectively.
Since \(2(r+1)>p\) and \(3r\ge p\), the only additional term below degree \(p\) comes from \((-rz^r)(-pz^r)=prz^{2r}\).
Together with \(t_0=1\) this verifies (3), integrality on the power basis and hence integrality of all conjugates.
The integral splitting for \(E\) is orthogonal, so the two covolumes multiply and \(\delta=0\).
Translation by \(A^{-a}\) is a simultaneous similarity for every integer \(a\).
It need not preserve orthogonality.

In (4) the entry from column \(j\) to row \(i\) is \(t_{j-i}\).
For \(r\ge2\) no opposite pair occurs among the three nonzero differences.
The trace of a pair is \(t_{j-i}t_{i-j}\), and vanishing of one product forces the square of the other to vanish.
Both products vanish at every positive lag below \(r\), while \(E_rE_0v_0=-rv_r\) and \(E_0E_r=0\).

### Cycles, flags and traces

The increments \(r,-(r+1)\) give one permutation cycle because \(\gcd(r,2r+1)=1\).
Only \(0\) has another successor, namely \(2r\), bypassing \(r\).
The return path from \(2r\) to \(0\) is forced, so the only simple cycles have lengths \(p,p-1\) and both use both endpoints.
Removing either endpoint projection deletes its incoming arrows, including every possible return to that endpoint.
Listing sinks first among the other vertices and placing the omitted vertex last accommodates its surviving outgoing arrows.
This makes each retained matrix upper triangular and also covers shorter consecutive windows by inclusion.
Restricting either diagonal list to the middle gives each of the \(p-2\) unit tuples once and the zero tuple twice.

The permutation cycle directly excludes proper nonzero invariant coordinate subspaces.
Here the functionals separate all vectors because a dependence would give a polynomial of degree at most \(p-1\) vanishing on all \(p\) distinct inverse roots.
A nonzero invariant space therefore contains some \(v_i\), and action around the permutation cycle yields the entire basis.
Hence the union has no proper nonzero invariant subspace over \(\mathbb C\), and the only nonzero subquotient invariant in the stated sense is \(V/0\).

In application order each transition contributes \(t_{i_k-i_{k+1}}\), including the closing transition from the ordinary rank-one trace.
No further factor of \(p\) enters (5).
The empty word has trace \(p\) and a nonempty single-letter power has trace one.
After deleting stationary steps a nonzero mixed trace requires a closed walk containing a simple cycle.
This proves (2) even with repetitions.
The word in (6) visits the permutation orbit in positions \(0,2,3,\ldots,p-1\) before returning to \(0\).
It replaces two factors \(-r\) by one \(pr\), leaving \(r-1\) factors \(-r\) and \(r\) factors \(r+1\).
For \(p=5\) the order \(0,4,1,3\) gives \(10\cdot3\cdot(-2)\cdot3=-180\).
Swapping the first two applications introduces \(E_0E_{2r}=0\).
Triangular idempotents matching lengths one and two have disjoint singleton diagonal supports, so every mixed trace vanishes.
Taking \(p-1\) above any fixed cutoff defeats that trace test on the idempotents alone.

### Limits and comparison

Outside the unit circle division by \(|\beta|^r\) bounds \(|\beta|^{r+1}\) by \(p+1\).
Inside it the reciprocal equation bounds \(|\beta|^{-r}\) by the same quantity.
The circle lower bound \(p-2>0\) excludes equality of a root modulus with one.
Factoring the absolute product over the \(N\)-th roots of unity counts each difference once.
With \(p\) fixed, each \(N\)-th root of \(|\beta^N-1|\) tends to \(\max(1,|\beta|)\), so the finite product gives the monic \(M(P)\).
Only then does \(p\) grow.
Thus \(\log(p+1)/r\to0\) controls both \(\log\|A\|\) and \(\log\|A^{-1}\|\).
The sum of the positive log singular values counts both members of each expanding complex pair and lies between \(\log(p-2)\) and \(\log(p+2)\).

The companion's last column recovers all coefficients below the leading one.
On reciprocal perturbations of degree \(2g\) its \(g-1\) disjoint pairs and central coordinate give rank \(g\).
The examples themselves are odd-degree and nonreciprocal.
The trace comparison is confined to words in the idempotents of one window and does not cover words involving \(A\).
The construction disproves the proposed common-flag inference from the two windows, their matching character multisets, square-zero commutators and bounded-length trace agreement, even as the individual log moduli tend uniformly to zero.

In the class of v31 every positive power generates the full field, so no nontrivial rational decomposition can be permuted by \(A\).
Indeed a power would fix each summand, and any such summand containing a nonzero vector would contain all its field multiples.
Consequently the exact negation of uniform rigidity requires, for every \(\epsilon>0\), an actual admissible companion with \(0<\mu<\epsilon\) and a nontrivial integral idempotent with \(\delta<\epsilon\).
Angle cost is nonnegative by the volume formula in v31.
Such a sequence would itself realize the small-measure alternative of the common contract.
The present family leaves both this rigidity question and the existence of inexpensive splittings along hypothetical shrinking sequences unresolved.
It establishes neither alternative of G0001.

### Sources and prior coverage

I checked Con26d's monic Gauss and Eisenstein arguments, Mas12's general Newton identity before the finite-field exercise and the finite matrix interpretation of MOR15b, Lemma 2.1.
In the latter, a nondegenerate cyclic product corresponds to a closed walk after removing stationary steps.
The local ordering uses only the coordinate zero pattern and puts a nonzero off-diagonal row before its column.
No orthogonality of the power basis in the given metric or infinite-dimensional ordering result is needed.
All three citations supply attribution for locally proved steps.

I checked Den09, Example 19, (6), as a comparison at statement and application depth.
The normal kernels \(N\mathbb Z\) have index \(N\) and eventually omit each nonzero integer.
The geometric series converges in \(\ell^1(\mathbb Z)\) since \(2/p<1\), and the monomial factor is invertible.
The cyclic shift gives the same absolute determinant with exponent \(1/N\) in the limit formula.
The finite product calculation in v34 uses no determinant approximation theorem.
I did not audit the external works in full.

R1491 confirms the metric and multiplicity conventions, and its source correction concerns a separate filtration argument.
R1827 covers the companion hypotheses, angle cost and rigidity comparison.
R1668 covers the reciprocal observation space and rank convention.
The proof here uses no slope, commutator or perturbation estimate from those arguments.
I found no circular reliance or unresolved necessary premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v34.md#statement) | Every prime \(p=2r+1\ge5\), all integer translates, the metric, (1), the three assertions including (2), and the sharp lengths. |
| [Finding](#finding) | [Companion and metric](../../claims/Yin_C_G0926_v34.md#proof) | Irreducibility, integral inverse, all positive powers, embedding coordinates, adjoint and projection. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0926_v34.md#moments) | Both root lists, (3) and (4), integrality, covolumes, translated action, pair traces and first lag. |
| [Finding](#finding) | [Cycles](../../claims/Yin_C_G0926_v34.md#cycles) | Complete arrow list, both orderings, overlap multiplicities, separating functionals, irreducibility and invariant subquotients. |
| [Finding](#finding) | [Traces](../../claims/Yin_C_G0926_v34.md#traces) | Application order, (5) and (6), empty and repeated words, transposition, triangular comparison and arbitrary fixed cutoffs. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0926_v34.md#measure) | Root bounds, circle product, fixed-degree limit, both operator norms and divergent total expansion. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v34.md#scope) | Source roles, finite quotients, coefficient recovery, precise failed implication, rigidity negation and remaining obligations. |
| [Finding](#finding) | [Metric conventions](../../claims/Yin_C_G0926_v1.md#statement) | Covolumes, normal lattice automorphisms, exterior degree zero and total expansion with multiplicities. |
| [Finding](#finding) | [Angle cost](../../claims/Yin_C_G0926_v31.md#angle-cost) | Integral idempotents and the log covolume difference. |
| [Finding](#finding) | [Normal companion](../../claims/Yin_C_G0926_v31.md#companion) | Unit, power degrees, normal metric, conjugation, positive total measure and nontrivial idempotent. |
| [Finding](#finding) | [Cost formula](../../claims/Yin_C_G0926_v31.md#metric) | Nonnegativity in (6) only. |
| [Finding](#finding) | [Power action](../../claims/Yin_C_G0926_v31.md#window) | Exclusion of a nontrivial permuted rational decomposition only. |
| [Finding](#finding) | [Rigidity](../../claims/Yin_C_G0926_v31.md#scope) | Quantifiers of uniform rigidity and the separate splitting requirement. |
| [Finding](#finding) | [Reciprocity](../../claims/Yin_C_G0910_v16.md#statement) | Fixed even degree and reciprocal convention only. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Perturbation basis and rational affine rank of the full column. |
| [Finding](#finding) | [Con26d inspection](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic statement and scope of the attribution. |
| [Finding](#finding) | [Con26d](../../literature/pdf/Con26d--author.pdf#page=2) | Undated author notes, Theorems 2.1 and 4.1 and their arguments, pp. 2–4. |
| [Finding](#finding) | [Mas12 inspection](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Power sums and elementary symmetric coefficient signs. |
| [Finding](#finding) | [Mas12](../../literature/pdf/Mas12.pdf#page=2) | Spring 2012, Problem 7(a), p. 2, general identity through degree \(p\). |
| [Finding](#finding) | [MOR15b](../../literature/pdf/MOR15b.pdf#page=5) | Journal of Operator Theory 74 (2015), §2 matrix conventions and Lemma 2.1, pp. 374–376, finite zero pattern only. |
| [Finding](#finding) | [Den09 kernels](../literature/Den09/Yin_U002.md#marked-groups) | Eventual exclusion of nonidentity elements and quotient pushforward. |
| [Finding](#finding) | [Den09 specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Example 19 for finite-index normal subgroups and invertible inputs. |
| [Finding](#finding) | [Den09](../../literature/pdf/Den09.pdf#page=15) | arXiv:0905.0604v1, Example 19, (6), p. 15, absolute determinant and exponent for comparison. |
| [Finding](#finding) | [v1 selection](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Identification of the metric evidence and its separate source correction. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent coverage of normality and expansion with both conjugate entries. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | The finite-fibre correction affects a separate attribution only. |
| [Finding](#finding) | [v31 selection](../../claims/Yin_C_G0926_v31.md#decision-first-commutator) | Identification of the companion, cost and rigidity evidence. |
| [Finding](#finding) | [R1827](Yin_R_G1827_v1.md#finding) | Independent coverage of the v31 definitions, cost sign, power action and exact negation. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the applicable observation and rank evidence. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the reciprocal perturbation basis and injectivity at full rank. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, full polynomial domain and both completion criteria. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 full coefficient observation requirement only. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Route context only. |
