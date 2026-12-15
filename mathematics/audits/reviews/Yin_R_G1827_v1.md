---
author: Yin
---

# Independent review of collective transport and the first nonzero commutator

<a id="finding"></a>
## Whole-proof finding for G0926 v31

At 2026-12-15T08:17 UTC I found the [complete claim](../../claims/Yin_C_G0926_v31.md#statement) mathematically supported, including (1)–(12), the limits and the stated scope of the example.
The spectral estimate implies nilpotence under the strict threshold.
Whether a first nonzero nilpotent commutator occurs for genuine companions with \(\mu,\delta\to0\) remains open.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working-file SHA-256 `03B452A1F48FAB7F48C087CD2F93B83E954DCD3715287DAAFF1AA7A05AB22B57`.
This finding covers lines 1–437 before any decision append.
I read the assignment, current rules, contracts and allocation, then the candidate and the necessary mathematical and source inputs.
The candidate identifies earlier reviews and the Grayson source correction, which the source unit also mentions.
I formed my own findings before consulting the earlier project review texts and comparing their bindings.
I then cross-checked the cited passages in the retained editions.
There was no project erratum file.
I make no Claim or Task decision.

### Quotient costs and the simultaneous refinement

Integrality and idempotence give \(L=L_R\oplus L_K\).
Projecting \(L_K\) onto \(R^\perp\) identifies it with the quotient lattice, and the graph lift has Gram matrix \(I+D^*D\).
The positive singular values of \(F\) have squares given by \(I+DD^*\) on \(R\).
Their product therefore gives both the volume ratio and the maximum exterior norm in (6), with degree zero covering \(F=0\).
On \(U/W\) the lattice in \(X/W\) is exactly \(L_X/L_W\) because \(W\subseteq X\).
Its log covolume is \(l(X)-l(W)\).
The induced map in orthogonal representatives is a compression, so every exterior norm is bounded by the corresponding ambient norm.
This proves (7) even for a zero quotient.
For a singular value \(t>0\) of \(D\), the squared singular values of the involution block have sum \(2+4t^2\) and product one.
The larger singular value is \(\sqrt{1+t^2}+t\), and the unpaired directions have singular value one.
Taking the largest block and using \(1+\|D\|^2\le\det(I+D^*D)\) proves (8) when \(D\ne0\).
When \(D=0\) the involution is orthogonal and has norm one on a nonzero space.

For an automorphism the sum of log singular values is zero, so its inverse has the same total expansion.
The map carries each primitive lattice onto the primitive lattice of its image.
The two wedge bounds thus control the absolute log volume change by \(\mathcal E(A)\), giving the factor two for both \(\Phi_p\) and conjugation of one splitting.
The complementary sample has parameter \(1-p\), giving the stated mean cut formula.
Conditionally on \(T\), independent child bits replace the common bit by the four weights \(q^2,pq,pq,p^2\), where \(q=1-p\).
Subtracting the old expectation leaves \(pq\) times the quotient angle cost before doubling, also when a child vanishes.
The remaining splits have nonnegative increments with the updated outside samples, so any designated first split gives the lower bound.

For the upper bound each crossed sample uses distinct independent bits for all nonzero children.
Only the two marginal laws enter the expectation.
In the notation of (9), adjoining \(W\) preserves the indicated sums and intersections because \(W,a,b,c,d\) are in direct sum.
After removal of \(W\) the four intersections are \(0,bc,a,d\) and the sums are \(ad,abcd,abc,bcd\), respectively.
Adding the four submodular inequalities cancels \(h(a),h(d),h(abc),h(bcd)\) and gives
\[
 h(ad)+h(bc)-h(ab)-h(cd)\le h(ac)+h(bd)-h(abcd).
\]
The right side is the angle cost on \(U/W\) since \(ac,bd\) represent precisely the range and kernel there.
The left side averages to the full increment with its factor two already included.
This proves the upper bound \(\Delta(F)\) regardless of the number of atoms, with zero increment at both endpoints.

### The two windows and the spectrum

The unit equation makes both directions integral, and normality gives \(\mathcal E(A)=\mu\) by summing the positive log moduli with multiplicity.
Each \(\alpha^h\) with \(h\ge1\) generates the full field, so any nonzero rational invariant space for \(A^h\) contains the field multiplied by one of its nonzero elements.
This rules out a finite nontrivial permuted decomposition.
If every positive lag commuted, conjugation would give pairwise commutativity at all integer indices.
Products of the idempotents and their complements give integral direct summands, with each strict refinement increasing their number up to \(d\).
The stabilized decomposition would refine the splitting of \(E_0\) and be permuted by the shift.
Thus the least \(n\) exists.

Every smaller lag commutes, so the two endpoints preserve each middle atom and \(A\) carries the entire first window to the second, also for \(n=1\).
Transport once and refine by \(E_0\) once to obtain \(2\mu+\delta\).
Dividing (3) by \(2p(1-p)\) gives the stated varying-bias limit uniformly in the chosen atom.

At \(p=1/2\) the factor is \(1/2\), so for each \(B\) some \(T\) costs at most \(2\delta+4\mu\) for \(E_n\).
The same quotient costs at most \(\delta\) for \(E_0\).
Both maps preserve \(B+T\) and \(T\), so the induced commutator equals \([J_0,J_n]/4\), of norm at most \(e^s/2\).
The map \(Qb=b+T\) is bijective by the direct sum and intertwines \(C|_B\) with this commutator.
Similarity suffices for the eigenvalue bound without a uniform inverse norm or a common \(T\) across atoms.
The characteristic polynomial on the whole lattice is integral.
If \(s<\log 2\), removing the zero roots would leave a nonzero integer constant term of modulus below one whenever any roots remained.
Hence all roots vanish and triangularization gives nilpotence.
At the stated \(1/100\) thresholds the two exponential bounds are at most \(100/99\) and \(50/47\), strictly below \(1+(1/5)^2/2\) and \(1+(2/5)^2/2\), respectively.
The tangent integral is \(2/3>3/5\), proving strictness.

### The lower bound on a supporting atom

I checked the parts of v1 needed for (11).
Projection after quotienting by the intersection contracts volume, and saturating the sum only decreases it, giving submodularity with the required sign.
Primitive minima exist by discreteness of integral wedges of bounded norm.
Closure of minimizers under sums and intersections gives uniqueness at a vertex rank, and comparison at increasing supporting slopes gives nested minimizers.
Lifting through a polygon segment proves semistability of that piece.
Initial and terminal polygon rises bound sublattices below and primitive quotients above, respectively.
Dualizing a quotient gives the saturated dual sublattice, so the decomposable wedge bounds hold with opposite slope signs.

The adapted bases for the two flags count each upward position once per cut crossed.
At exterior degree equal to the number of positive increases, only their full set maximizes the increase.
Triangular factors cannot raise weight and preserve it only within the original blocks.
Thus the maximal component is rank one with decomposable block factors.
Its integral minors and primitive factor generators leave an integer scalar of absolute value at least one.
Changing to orthogonal lifts preserves this component, so the primal and dual wedge estimates bound its norm below by the exponential of the sum of positive increases.
Every nonzero proper vertex subspace is crossed by irreducibility, giving \(\lambda_b-\lambda_1\le\mu\), trivially also for one segment.

The proof of v27 (4) uses only this bound and the volume comparison for a positive-rank integral map.
Its kernel is primitive and its image satisfies the sublattice bound even without saturation.
Consequently (11) applies without reciprocity or a smallness threshold on \(\mu\).
For \(C|_B\ne0\), \(CP_B\) is nonzero and integral on the original lattice.
Orthogonal representatives give \(\|Q\|\le1\) and recover \(Q^{-1}\) by applying \(P_B\), since \(P_B\) kills \(T\).
Thus \(e^{-\mu}\le\|CP_B\|\le e^s\|P_B\|^2/2\), giving (5) by \(\|P_B\|\le e^{\Delta(P_B)}\).
No slope bound on a random quotient enters.

### Example and logical scope

The triangular change of basis has determinant one.
A nonzero exterior coefficient involving \(v\) survives uniquely in the corresponding \(u\) coordinate, and in its absence the wedge already has integral orthonormal coordinates.
This proves semistability in every rank.
The middle costs are \(\tfrac12\log(1+k^{-2})\) individually while the cost of \(P_B\) is \(\tfrac12\log(1+k^2)\).
Both endpoints are integral rank-two idempotents, \(F\) is orthogonal and the only nonzero commutator action on the orthonormal basis is \(u\mapsto y\).
It has norm one and square zero.

Only \(B\) splits under \(G\).
Its quotient shear has size \((1+k^{-2}M)^{-1/2}\) with \(M\) binomial of parameters \(k^4,q\).
Integrating the generating function gives \((1-p^{m+1})/(q(m+1))\) for the mean reciprocal of \(1+M\) when \(q>0\).
The logarithm in (12) is bounded by \(k^2/(1+M)\), so multiplying the mean bound by \(pq\) leaves \(pk^2(1-p^{m+1})/(m+1)\).
This gives the extra factor \(1/2\) at \(p=1/2\), and the increment vanishes at \(p=1\).
The bound \(k^2/(k^4+1)\) tends to zero independently of \(p\).
Division by \(2pq\) gives the conditional limit for each fixed interior bias, without uniformity up to \(p=1\).
At \(p=1\) all lines are selected and the conditional cost equals the ambient \(\tfrac12\log 2\).
The middle projections have rank one, and their costs tend to zero while \(\Delta(G)\) stays fixed.
Rank alone prevents a single sequence of conjugates.
Independently, the conjugation estimate rules out carrying the last middle projection to \(G\) by automorphisms of vanishing total expansion.

Thus semistability, small costs of the individual middle projections and the first endpoint, and a uniformly small second refinement increment together fail to force commutativity.
The power-basis last column recovers every coefficient below the monic term and detects any genuine denominator.
On the reciprocal perturbations the disjoint pairs and central coordinate give rank \(d/2\).
This verifies the observation requirement while leaving existence of a small-cost splitting unresolved.
Along actual inputs with both parameters tending to zero, \(s\to0\) and some supporting atom must cost at least \(\tfrac12\log2-o(1)\).
Since every admissible companion excludes a permuted nontrivial decomposition, the exact negation of uniform rigidity requires such companions and nontrivial integral idempotents with \(0<\mu<\epsilon\) and \(\delta<\epsilon\) for every \(\epsilon>0\).
That would itself give a sequence answering the common question.
The example supplies no such sequence, and the sufficient approach still needs splittings on a subsequence of every hypothetical shrinking family in the relevant class.
Neither alternative of G0001 is established.

### Attribution and prior evidence

I checked the cited passages at statement and application depth.
In FH24, Faßbender and Halwaß identify the blocks with \(t=\tan\psi_j\), giving \(\sec\psi_j\) and \(\tan(\pi/4+\psi_j/2)\) for the two relevant singular values.
Complexification preserves them.
In both versions of CC23, Chandrasekaran and Chekuri discuss the limitation of Gomory–Hu trees for a different minimax objective.
This is a comparison only.
The block calculations and the four submodular inequalities are proved locally.
I found no missing mathematical premise in these citations.

I checked the Gra84 conventions and the direction of Theorem 1.12(ii) against the retained scan.
Lemma 1.15 uses finite fibres, consistent with the correction in R1491.
The exterior lattice determines saturation and index, which need not determine the subgroup uniquely.
Tay92, Theorem 5.2, supplies the common basis interpretation after refinement to maximal flags.
The quantitative crossing estimate is proved in v1.
I compared R1491, R1807 and R1668 only at the interfaces below.
No external paper was audited in full and no priority claim is made.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v31.md#statement) | Entire claim, hypotheses, (1)–(5), asymptotics and the example at its stated generality. |
| [Finding](#finding) | [Angle cost](../../claims/Yin_C_G0926_v31.md#angle-cost) | Lattices, log covolumes, degree zero and induced idempotents. |
| [Finding](#finding) | [Bernoulli unions](../../claims/Yin_C_G0926_v31.md#bernoulli) | Integral decompositions, bias, complementary cuts, both inequalities in (1) and the precise sample in (2). |
| [Finding](#finding) | [Companion](../../claims/Yin_C_G0926_v31.md#companion) | Normal unit, all positive powers, least lag, (3)–(5), thresholds and comparison class. |
| [Finding](#finding) | [Metric](../../claims/Yin_C_G0926_v31.md#metric) | Quotient lattices, induced maps, exterior compression, (6)–(8) and degenerate cases. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_G0926_v31.md#transport) | Both directions, single conjugation, one split, vanishing children and successive refinements. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0926_v31.md#crossing) | Independent bits within each marginal, all four submodular inequalities, (9), expectation and endpoints. |
| [Finding](#finding) | [Windows](../../claims/Yin_C_G0926_v31.md#window) | Irreducibility, stabilization, integral products, translation, (3) and varying bias. |
| [Finding](#finding) | [Nilpotence](../../claims/Yin_C_G0926_v31.md#nilpotence) | Choice of quotient for each atom, (10), similarity, integral polynomial and strict constants. |
| [Finding](#finding) | [Supporting atom](../../claims/Yin_C_G0926_v31.md#atom) | Extension of (11) to every stated unit, original lattice, inverse quotient norm and (5). |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0926_v31.md#example) | Every rank, all projections, commutator, quotient, binomial average, (12), bias limits and conjugacy obstruction. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v31.md#scope) | Mathematical provenance, full coefficient observation, exact negation, missing splitting and Task limits. |
| [Finding](#finding) | [Expansion and slopes](../../claims/Yin_C_G0926_v1.md#statement) | Metric conventions, semistability, singular values, total measure and (1)–(2) of v1. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Primitive quotients, (3) of v1, minima, nested vertices, extreme slopes and primal and dual decomposable wedges. |
| [Finding](#finding) | [Simultaneous crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Two flags, weights, integral rank-one component, orthogonal lifts and norm bound for all cuts. |
| [Finding](#finding) | [Earlier companion setting](../../claims/Yin_C_G0926_v27.md#statement) | Normal metric and reciprocal unit hypotheses for comparison with v31. |
| [Finding](#finding) | [Integrality](../../claims/Yin_C_G0926_v27.md#integrality) | Only (4) and its proof for nonzero integral maps, including nonsaturated images. |
| [Finding](#finding) | [Reciprocal setting](../../claims/Yin_C_G0910_v16.md#statement) | Fixed even degree and reciprocal convention only. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Perturbation basis and rational affine rank for the full column only. |
| [Finding](#finding) | [Grayson conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Euclidean case, slope sign, quotient, lower polygon and semistability. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15, saturation and index. |
| [Finding](#finding) | [Gra84 edition](../literature/Gra84/readme.md#edition) | Journal scan and mapping of printed pp. 605–610 to PDF pp. 7–12. |
| [Finding](#finding) | [Gra84](../../literature/pdf/Gra84.pdf#page=7) | Section 1, Lemma 1.8, Definitions 1.9–1.10, Theorem 1.12(ii), Lemma 1.15 and polygon conventions through Definition 1.23. |
| [Finding](#finding) | [Tay92](../../literature/pdf/Tay92--april2021.pdf#page=38) | April 2021 edition, pp. 28–30, chambers and Theorem 5.2 for the two flags only. |
| [Finding](#finding) | [Singular-value attribution](../../claims/Yin_C_G0926_v31.md#metric) | FH24, [arXiv:2403.05214v1, Lemma 2.2 and Theorem 2.3, pp. 3–4](https://arxiv.org/pdf/2403.05214v1#page=3) and [Section 3, pp. 5–7](https://arxiv.org/pdf/2403.05214v1#page=5), idempotent and involution blocks only. |
| [Finding](#finding) | [Partition comparison](../../claims/Yin_C_G0926_v31.md#scope) | CC23, [journal PDF pp. 5–6](https://chekuri.cs.illinois.edu/papers/minmax-symsubmod-journal.pdf#page=5) and [SODA PDF p. 4](https://chekuri.cs.illinois.edu/papers/minmax-symsubmod-soda.pdf#page=4), Gomory–Hu discussion only. |
| [Finding](#finding) | [FH24](../../literature/pdf/FH24.pdf#page=3) | Local v1, pp. 3–7, singular-value formulas for the stated blocks. |
| [Finding](#finding) | [CC23 editions](../literature/CC23/readme.md#editions) | Journal and preliminary passage locations. |
| [Finding](#finding) | [CC23 journal](../../literature/pdf/CC23.pdf#page=5) | PDF pp. 5–6, distinction between terminal cuts and minimax partitioning. |
| [Finding](#finding) | [CC23 preliminary](../../literature/pdf/CC23--soda.pdf#page=4) | PDF p. 4, same comparison. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent v1 evidence on the filtration, crossing estimate and two-flag attribution. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Superseding check of Gra84, printed p. 608, in the same hash-identified scan. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent check of v27 (4) and its v1 inputs at the original scope. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent check of the reciprocal observation space and full rank only. |
| [Finding](#finding) | [v1 decision](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selection of the filtration and crossing evidence including the source correction. |
| [Finding](#finding) | [v27 decision](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Identification of the selected integrality argument and R1807. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the observation statement and R1668. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives for comparison. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, full polynomial domain and both completion criteria for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 full arithmetic observation and objective only. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Route context only. |
