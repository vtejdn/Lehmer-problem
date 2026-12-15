---
author: Yin
---

# Independent review of separation and density for short integral lifts

<a id="finding"></a>
## Whole-proof finding for G0926 v28

At 2026-12-15T07:54 UTC I found the [fixed candidate](../../claims/Yin_C_G0926_v28.md#statement) mathematically supported throughout its stated scope.
I checked the working-file SHA-256 `0D865EB03DA100BF8615191F1FBFBD693F46C0CE0620994EA6D3809C7A069B67` before reading the proof.
This finding covers lines 1–361 before any assessment append, including (1)–(8), all five rows, the auxiliary comparisons and the limits of the proposed test.
It makes no Claim or Task decision.

I reviewed for Yin as a separate agent outside proof development, with no collaborator dialogue, defense or repair role.
I read the assignment, rules, contracts and current allocation, then the candidate, its necessary mathematical inputs and source evidence.
The candidate identifies earlier reviews and the source material flags a correction concerning Grayson.
I formed my own mathematical findings before reading the dependency decisions and earlier project reviews, then compared their exact bindings and checked the two-metric example against the earlier degree-ten input.
There was no project erratum file at review time.

### Normal coordinates and integral maps

The monic power basis gives the full residue ring for every \(q\), even with zero divisors or repeated residue roots.
The constant coefficient gives \(A^{-1}\) over the integers and reciprocity makes \(J\) an involution of the order.
Positive measure excludes cyclotomic inputs and odd degree would force the root \(-1\), so \(d\ge2\) is even.
Distinct eigenlines of \(A\) are orthogonal in the Hermitian complexification, with equal weights on conjugate lines by reality.
A conjugate pair contributes two real dimensions, and common rescaling makes the product of the weights one without changing operator norms.
The covolume then agrees with that for unit weights since the coordinate scale factors have product one.
The unit weights give (4) at \(1\) and make the permutation induced by \(J\) isometric.
Reciprocity gives \(0<g\le\mu\) and both power norms \(e^t\) for either sign of \(h\).

I checked the slope bound of v1 in each metric for the original irreducible \(A\).
Bounded integral exterior vectors give attained primitive minima by saturation.
Orthogonal projection and saturation give submodularity of log volume.
For \(c\) strictly between adjacent slopes all minimizers of log volume minus \(c\) times rank have the vertex rank, so closure under sums gives uniqueness.
For \(c<c'\) comparing the respective minimizers \(U,W\) with their intersection and sum gives \((c'-c)\dim(U/(U\cap W))\le0\), hence nesting.
Subtracting the preceding vertex ordinate gives semistability of each segment quotient.
For the whole lattice the first slope bounds sublattice slopes below, and subtracting a primitive kernel ordinate bounds quotient slopes above by the last slope.

For the simultaneous bound, complements in the intersections of the flag and its inverse image split both flags over \(\mathbb Q\).
Each upward permutation position contributes the sum of the jumps it crosses, and the number crossing a cut is the rank of the map across that cut.
At exterior degree equal to the number of positive increases, only the selection of all positive positions attains their sum.
The triangular factors can only lower weights, with equality requiring every factor to remain in its block.
Thus the maximal component is rank one and decomposable in each block, even if other count vectors have equal weight.
Its integral minors leave a nonzero integer scalar after primitive generators are taken on the rational factor lines.
Orthogonal lifts preserve this component since the changes are triangular with identity diagonal blocks.
The primal wedge estimate follows by saturation and the dual one by applying the quotient bound to the annihilator kernel.
Their product bounds the norm of the orthogonal compression below by the exponential of the sum of increases.
Normality bounds the exterior norm above by \(e^\mu\), and irreducibility forces each cut to occur, giving spread at most \(\mu\), also for a single segment.

For a nonzero integral \(D\) the rank-\(k\) image is torsion-free, hence the kernel is primitive.
The induced isomorphism from the orthogonal quotient has volume factor at most \(\|D\|_{s\to a}^k\).
The target image has slope at least \(\lambda_a-\mu\) even without saturation, while the source quotient has slope at most \(\lambda_s+\mu\).
This gives (5), and directly comparing the two extremes in one polygon gives the sharper \(e^{-\mu}\) there.

The positive and negative parts of the signed log moduli each have total magnitude \(\mu\).
Counting both members of each complex pair gives \(\log\det R=2|h|\mu\) and \(\log\det M=|h|\mu\), including negative \(h\).
These real diagonal rescalings preserve normality of \(A\) even when \(T\) has repeated eigenvalues.
The source \(\|R\cdot\|\) raises its mean slope by \(2u\), and the target \(\|R^{-1}\cdot\|\) lowers its mean by \(2u\).
The source substitution therefore gives exactly \(\|R^{-1}DR^{-1}\|\) with lower bound \(e^{-2\mu-4u}\).
Changing only the target by \(M^{-1}\) gives \(e^{-2\mu-u}\).
Integrality applies to \(D\) before these changes.

### The two binary defects

For \(U=I+2W\) the identity \(D_1=(W+W^2)U^{-1}\) proves integrality using the lattice inverse.
The contractions at the two ends of the respective terms bound its transformed norm by \(e^\eta/2\).
Under (1) even \(e^{2\eta}/2<e^{-2\mu-4u}\).
Thus \(U^2=I\) and conjugation gives \(V^2=I\).
Writing \(V=I+2W'\) gives \(D_2=WW'-W'W\) integrally.
Before assuming commutation, the involutions give
\[
 UV=T^{-1}B^2T^{-1},\qquad VU=V^{-1}U^{-1}=TB^{-2}T.
\]
Both powers at the ends of each product contract after the two changes, so the transformed commutator divided by four has norm at most \(e^{2\eta}/2\).
This proves its vanishing by (6) without moving a power through \(B\).

In the original metric \(VU=BT^{-2}B\).
For a unit eigenvector \(v\) at modulus \(e^t\), complexification preserves the real norm bounds and \(T^{-1}Bv=B^{-1}Tv\) has norm at least \(e^{t-\eta}\).
Cauchy–Schwarz in the normal eigenbasis gives \(\|T^{-1}w\|^2\le\|w\|\|T^{-2}w\|\).
Taking \(w=Bv\) and using the lower stretch \(e^{-\eta}\) of \(B\) gives \(\|BT^{-2}Bv\|\ge e^{2t-4\eta}\).
The equal product \(T^{-1}B^2T^{-1}\) on \(v\) costs at most \(e^te^{2\eta}e^{-t}\), proving \(t\le3\eta\).
This uses the eigenvector step of v27 after establishing its two identities afresh, without requiring the earlier \(t+\eta<(\log2-\mu)/2\).

### Larger moduli and pairs

The full congruence makes \((T-B)/q\) integral.
Both \(M^{-1}T\) and \(M^{-1}\) contract, so (2) forces this map to vanish by (5), using only the forward norm.
For an arbitrary short lift \(C\) in the uniform range, the integral commutator divided by \(q\) has norm below \(e^{-\mu}\) since \(2e^{g+\epsilon+\mu}\le2e^{0.03}<3\).
Commutation on the power basis makes \(C\) multiplication by \(C(1)\).
Conjugation by \(J\) permutes the multiplier eigenvalues, preserving the norm in any normal metric and reversing the residue exponent.
For \(CJCJ\) at zero and subsequently \(C_i^{-1}C_j\) in the window, (2) applies with \(\eta=2\epsilon\) since \(u\le0.1\) and \(2e^{0.14}<3\).
The first application gives \(C^{-1}=JCJ\) integrally, hence \(F_\epsilon=S_\epsilon\), and the second gives \(b=2\epsilon/g\).
For a multiplier \(b\), evaluation at \(1\) gives \(\alpha^h-b\in qL\).
If nonzero it has absolute norm at least \(q^d\), while the product of the embedding bounds is at most \((1+e^\eta)^de^{|h|\mu}\).
This verifies the separate strict criterion \((1+e^\eta)e^u<q\).

For binary automorphisms \(C_i^{-1}C_j\) and its inverse cost at most \(2\epsilon\) in log norm, giving \(b=6\epsilon/g\).
With a fixed pair of metrics both composites act on the same source, so the same estimate holds.
A single \(A^h\) is isometric into the metric pulled back by \(A^{-h}\).
As a check, v27's degree-ten example has \(0<\mu<\log(4/3)\), so for \(h=1\) and \(\eta=0\) the numerical premise \(4u+2\mu=(12/5)\mu<\log2\) holds since \(4^{12}<32\cdot3^{12}\).
The two-metric isometry then has \(t>0\), confirming the single-lift restriction.

For opposite forward lifts \(Z=C_{-i}C_i\equiv I\bmod 2\), so the integral \((Z^2-I)/4\) has norm at most \((e^{0.04}+1)/4<e^{-0.01}\).
Thus \(ZC_{-i}\) is an integral left inverse of \(C_i\), hence its inverse, of cost at most \(3\epsilon\).
The paired costs are now at most \(4\epsilon\), and \(4u+2\mu+8\epsilon\le0.50<\log2\) covers both binary applications.
This gives \(12\epsilon/g\) on the intersection and also on all of \(F_\epsilon\) when the isometry \(J\) supplies the opposite lifts.

### Single forward lift and the full period

If \(By\ne\pm\alpha^hy\), the two nonzero elements of \(2L\) give the factor \(4^d\) in the absolute norm of their product.
The expanding factors contribute \(e^{2|h|\mu}\), and inserting the weights leaves the other product unchanged.
Arithmetic–geometric mean on its \(d\) factors gives the displayed bound in the candidate.
At the endpoints the bracket is at most
\[
 \frac54\left(1+\frac{25}{24}\right)\frac{36}{25}\frac{50}{49}
 =\frac{15}{4}<4.
\]
Thus the sign conclusion holds throughout the stated ball.

The case \(h=0\) is immediate.
For either sign of nonzero \(h\) the first crossing of \((6/5)\sqrt d\) costs at most a factor \(e^g\le e^{0.01}\) from the previous vector.
At that index \(k\) the sign conclusion and the forward norm bound give \(f(k+|h|)-f(k)\le\eta\).
Differentiation gives twice the stated variance for \(f''\), so the preceding secant from \(0\) to \(k\) bounds the next slope below.
Since \(k<2d\) and \(\log(12/11)>1/12\), this gives (7).

Without a crossing, the \(d\) translated relations use signs only through \(2d-1\).
Each signed polynomial has degree \(d\), vanishes at \(\beta\) and has constant coefficient \(s_n\), hence equals \(s_nP\).
The leading term identifies the two sign blocks and all supported translations preserve the first block modulo \(d\).
A common divisor \(m>1\) of the positive support would force \(\deg(\alpha^m)\le d/m\).
Thus the translations generate the whole group, and the basis multiplied by \(x\ne0\) gives \(B=\pm T\).
Equation (8) then yields \(|h|\le(4/\log2)d\eta\le24d\eta\).
This single-lift reasoning needs no isometry of \(J\).
For the pair \(C_jJC_iJ\) the isometry gives \(\eta=2\epsilon\le1/50\) and the reduction is \(A^{j-i}\), proving \(b=48d\epsilon\).

At \(h=r\le H\), the identity lift with zero cost would force \(rg=0\) by (1) or (2).
Thus each interval of \(H+1\) integers maps injectively, and the extreme hits of \(D\) enclose at most \(1+\lfloor b\rfloor\) integers.
Summing over the \(r\) starts counts each class \(H+1\) times, and \(H+1>d/(10\mu)\) gives (3), including \(\epsilon=0\).
For \(b=c\epsilon/g\) the bound is at most \((40/\log2)\mu(g+c\epsilon)\) with \(c=6,2,12,12\), respectively.
The final row gives \(10\mu(48\epsilon+1/d)\le480\mu(\epsilon+g)\).
Consequently \(480/\log2\) bounds the proposed ratio uniformly over all five rows and all allowed metrics and moduli.
Since \(g\le\mu\), the densities vanish as \(\mu\to0^+\) even for varying \(\epsilon\) in the prescribed closed interval.

The integral companion column recovers every free coefficient, of rank \(d/2\) on the reciprocal perturbations.
A residue column alone would lose this information.
For unrestricted binary forward lifts, neither the inverse bound nor an opposite lift in the same metric is given, and the direct strict comparison fails at \(q=2\) even at zero cost.
The stronger density bound for that remaining set is unresolved here.

On any given shrinking sequence, absence of an eventual uniform bound over choices would allow successively later terms and choices with ratio exceeding each successive integer.
Conversely an eventual uniform bound excludes every divergent subsequence of choices.
Thus negating the proposed universal subsequence assertion requires an actual degree-preserving shrinking sequence with that bound.
The uniform estimate supplies no such sequence and gives no positive lower bound for all integer polynomials.
Neither alternative of G0001 follows.

### Source scope and earlier evidence

I checked Dimitrov's Theorem 1 on page 1 of arXiv:1912.12545v1 directly and accept it at statement and applicability depth without reviewing its proof.
For this monic integral irreducible noncyclotomic \(P\) of degree \(d>1\) it gives house at least \(2^{1/(4d)}\), exactly (8) after taking logs.
I found no unresolved source requirement for the reviewed argument.
I checked Grayson's slope conventions and the finite-to-one assertion on printed p. 608, and Taylor's common apartment theorem for the refined rational flags.
These identify locally justified steps.
The earlier independent findings cover the v1 slope proof with its source correction, v10 normal coordinates, v27 lift comparisons and example, and the v16 observation convention at the scopes bound below.
They supply no verdict on the new metric changes or the resulting estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v28.md#statement) | Entire setting, normalization, (1)–(4), period, all five sets, hypotheses and constants. |
| [Finding](#finding) | [Metrics](../../claims/Yin_C_G0926_v28.md#metrics) | (5)–(6), both polygons, kernel and image volumes, signed exponents, determinant and mean shifts. |
| [Finding](#finding) | [Binary lifts](../../claims/Yin_C_G0926_v28.md#binary) | Both integral defects, involutions before commutation, strict thresholds and the original-metric bound in (1). |
| [Finding](#finding) | [Larger moduli](../../claims/Yin_C_G0926_v28.md#larger) | (2), target change, centralizer, inverse, second row and separate field norm criterion. |
| [Finding](#finding) | [Binary pairs](../../claims/Yin_C_G0926_v28.md#pairs) | First, third and fourth rows, fixed pair of metrics, single-lift restriction and inverse costs. |
| [Finding](#finding) | [Forward lift](../../claims/Yin_C_G0926_v28.md#vectors) | (7)–(8), weighted norm, first crossing, sign propagation, house theorem and fifth row. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0926_v28.md#count) | Strict period bound, floor, multiplicities, (3), absolute constants and uniform limits. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v28.md#scope) | Mathematical comparison with v27, integral observation, remaining case, exact negation and Task limits. |
| [Finding](#finding) | [v1 statement](../../claims/Yin_C_G0926_v1.md#statement) | Normality, singular expansion and (1)–(2) for the original lattice automorphism. |
| [Finding](#finding) | [v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Saturation, primitive minima, submodularity, quotient slopes and primal and dual wedge estimates. |
| [Finding](#finding) | [v1 crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Simultaneous crossing ranks, maximal component, integral scalar, orthogonal lifts and norm. |
| [Finding](#finding) | [v10 metrics](../../claims/Yin_C_G0926_v10.md#metrics) | Embedding coordinate convention and real structure for a monogenic order. |
| [Finding](#finding) | [v10 trace](../../claims/Yin_C_G0926_v10.md#trace) | Normal diagonal metrics, conjugate weights and real multiplicities only. |
| [Finding](#finding) | [v27 statement](../../claims/Yin_C_G0926_v27.md#statement) | Full quotient, period, normal power norms and definitions of the two short sets. |
| [Finding](#finding) | [v27 integrality](../../claims/Yin_C_G0926_v27.md#integrality) | Single-metric (4), binary square and commutator divisibility. |
| [Finding](#finding) | [v27 separation](../../claims/Yin_C_G0926_v27.md#separation) | Earlier threshold, (7) and the eigenvector estimate after the two identities. |
| [Finding](#finding) | [v27 tests](../../claims/Yin_C_G0926_v27.md#tests) | Subsequence quantifiers and distinction from a fixed cutoff only. |
| [Finding](#finding) | [v27 degree ten](../../claims/Yin_C_G0926_v27.md#lehmer) | Check of the single-lift metric restriction using irreducibility, reciprocity and the strict measure range only. |
| [Finding](#finding) | [Monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | Recorded Theorem 2.1, pp. 2–3, for the auxiliary degree-ten example's trace polynomial. |
| [Finding](#finding) | [Reciprocal setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal sign and even-degree convention only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and affine rank for the full integral companion column. |
| [Finding](#finding) | [House input](../literature/Smy08/Yin_U001.md#smy08-house) | House normalization and recorded Dim19 statement and edition limits. |
| [Finding](#finding) | [Dim19](../../literature/pdf/Dim19.pdf#page=1) | Theorem 1 of v1, exact primary statement and applicability to (8), the constant-sign branch and all density limits. |
| [Finding](#finding) | [Gra84 conventions](../literature/Gra84/Yin_U001.md#gra84-u001) | Euclidean quotient metric, sign of slope, lower polygon and semistability. |
| [Finding](#finding) | [Finite fibres](../literature/Gra84/Yin_U001.md#finite-fibres) | Lemma 1.15, saturation and index in the exterior lattice. |
| [Finding](#finding) | [Gra84 scan](../../literature/pdf/Gra84.pdf#page=7) | Printed pp. 605–610, lattice conventions, submodularity, filtration and distinction from the isometry case. |
| [Finding](#finding) | [Gra84 p. 608](../../literature/pdf/Gra84.pdf#page=10) | Direct visual check of the finite-to-one assignment in Lemma 1.15. |
| [Finding](#finding) | [Tay92](../../literature/pdf/Tay92--april2021.pdf#page=36) | April 2021 edition, pp. 28–31, Theorem 5.2 on p. 30, common basis for the refined flags. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities and editions of Dim19, Gra84 and Tay92 only. |
| [Finding](#finding) | [v1 selection](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Selected arguments and review including the source correction for the slope bound only. |
| [Finding](#finding) | [v10 selection](../../claims/Yin_C_G0926_v10.md#decision-canonical-trace-volume) | Selected trace argument and review at the normal-coordinate interface. |
| [Finding](#finding) | [v27 selection](../../claims/Yin_C_G0926_v27.md#decision-short-lift-density) | Selected lift comparisons, tests, degree-ten input and applicable review. |
| [Finding](#finding) | [v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation convention and applicable review only. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent v1 polygon, wedge and crossing checks and two-flag attribution only. |
| [Finding](#finding) | [R1491 correction](Yin_R_G1491_v1.md#source-recheck) | Independent correction of the Lemma 1.15 attribution in the same scan. |
| [Finding](#finding) | [R1620](Yin_R_G1620_v1.md#finding) | Independent v10 normal coordinates and conjugate rescalings only. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent v27 integral norm, separation, quantifiers, observation and degree-ten example at the uses above. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent check of the rational observation convention only. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Current individual objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives for comparison only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, polynomial domain and both completion criteria for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 full arithmetic observation and scope requirements only. |
| [Finding](#finding) | [Power comparison](../../strategies/Yin_S_G0016.md#threshold) | Context of the density test at the December 15 allocation only. |
