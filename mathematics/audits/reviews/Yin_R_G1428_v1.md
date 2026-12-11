---
author: Yin
---

# Review of integer moment extension and the bounded-norm Pisot return gap

<a id="finding"></a>
## Internal periods and positivity on each specialized root group

At 2026-12-11T09:57 an agent for Yin independently reviewed all four sections of G0147 v174, the translate theorem in both cited formulations, and the interfaces used for the Pisot application.
The reviewer took no part in developing the proof and received the fixed argument and source locators without proof-development discussion, author explanations or a previous finding on v174.
The integer moment assertion gives constants depending only on the mass bound, and the return assertion gives a qualitative gap uniform in the delay and sign at bounded absolute seed norm.

A test of the consecutive-window assumption is the probability assigning equal mass to the phases \(\pm\pi/L\).
Its moments at \(1\) and \(L\) approach \(1\) and equal \(-1\), respectively, although an exact probability with first moment one has every moment one.
At indices nearest \(L/3\), however, its moments approach \(1/2\).
Thus this obstruction for sparse observations fails the uniform hypothesis already on the short interval.
In the proof the ability to select a witness anywhere in each bounded multiple of the interval is essential both for local subgroup closure and for the final equality of whole windows.

Failure of the moment statement at one \(B\) permits the simultaneous choices \(C=i\) and \(\delta=1/i\).
In the local ultraproduct group \(\Gamma\), every finite tuple and all its differences lie within a single ordinary multiple of \(L=[L_i]\).
Hence the integer values stabilize along the ultrafilter at each element, independently of the extension beyond the supplied windows.
The limiting Gram forms are positive for all complex coefficients since the entry errors tend to zero on each finite tuple.
This gives a positive Fourier–Stieltjes measure of mass \(e(0)\le B\) on the compact dual of the discrete group \(\Gamma\), without a countability condition.
The zero function has the zero measure as its realization.

Sanders's Corollary 12.4 and the definition of a representation in Section 12 apply to locally compact abelian groups, including this discrete group.
They express the integer transform as a finite integer combination of coset indicators, so its level sets belong to the coset ring.
Schreiber's Section 1.2 on printed page 805 states precisely that the Boolean algebra of translates of a coset-ring set contains finitely many cosets generating that set.
Daws's Definition 3.1 and Theorem 3.2 on page 4 give another proof interface for arbitrary groups.
In an abelian group the two-sided translates in Daws's theorem are single translates, and translating a subgroup's finite relative-ring expression yields the expression for each needed coset.
Finite Boolean operations, including complement relative to \(\Gamma\), preserve traces of internal sets.
Intersections that survive the expansion of the level indicators are cosets of intersections of subgroups.
Translating such a coset by an actual element of it gives a subgroup which is itself the trace of an internal set.
The full-group term can be treated this way as well.
This use of the translate theorem resolves the issue that a coset initially supplied by an idempotent theorem need not itself have a given internal description.

For a nonzero subgroup with representatives \(A_i\), a positive \(h\in H\) supplies an ordinary bounded multiple of \(L\) in which to select the least positive member \(p_i\) of \(A_i\).
Then \([p_i]\in H\).
For any fixed enlarged window, closure under differences of all pairs in \(A_i\) within that window holds simultaneously on an ultrafilter-large set.
Selecting a pair witnessing each failure would otherwise yield two elements of \(H\) whose difference is outside \(H\).
The same observation supplies zero and negation.
In each ordinary interval, successive subtraction from a positive member gives an \(A_i\)-remainder between zero and \(p_i-1\), where minimality forces zero.
Starting from zero, successive differences with \(-p_i\) give all multiples up to the window bound.
All inputs to these ordinary inductions stay in the enlarged window.
This proves the local divisibility criterion even for \(p_i=o(L_i)\), when the number of steps can be unbounded along the ultrafilter.
For \(H=\{0\}\) the term is a singleton.
Choosing representatives for the finitely many offsets and periods now gives an integer function \(b_i\) on each ordinary copy of \(\mathbb Z\).
For each fixed window multiple one discrepant index per failing window would contradict the identity for its class in \(\Gamma\).

With the positive-exponent moment convention a coset term has density \(\overline{\chi(g)}\) against Haar probability on \(H^\perp\).
For two subgroups the common support of the underlying Haar probabilities is their annihilator intersection.
Its index in \(H^\perp\) is infinite precisely when \(H'/(H\cap H')\) is infinite, by restriction and extension of characters.
If either index is infinite the intersection is null for the corresponding Haar measure, which suffices for mutual singularity even for nested supports.
Finite sums from different commensurability classes therefore remain mutually singular in total variation.
The positive measure with transform \(e\) is their sum by Fourier uniqueness, so restriction to disjoint carriers shows each class sum is positive, allowing zero.
Each nonzero local congruence subgroup is infinite since it contains the distinct standard multiples of its positive period.
Thus the singleton class has a continuous, everywhere nonnegative density against full Haar on \(\widehat\Gamma\).

For commensurable periods \(p,p'\), finite order of the class of \(p\) modulo the intersection gives \(p'_i\mid kp_i\) with ordinary \(k>0\) on a large set, and there is a reverse divisibility with another ordinary constant.
Writing \(p_i/p'_i\) in lowest terms shows that both its numerator and denominator range over fixed finite divisor sets.
There is therefore a fixed ratio on a large set.
Conversely a fixed rational ratio bounds both indices by reducing ordinary multipliers modulo the corresponding fixed integers.
For the least common multiple \(l_i\) in a finite class this gives constant \(t_j=l_i/p_{j,i}\) and \(l_i=O(L_i)\).
Divisibility then identifies \(H_{p_j}/H_l\) as the cyclic group of order \(t_j\), including all its residue classes.
On \(H_l^\perp\) the sum of its \(t_j\) characters equals \(t_j\) on \(H_{p_j}^\perp\) and zero on its complement.
Thus the class density has the required probability normalization, and positivity of the measure implies pointwise nonnegativity of this continuous density on all of \(H_l^\perp\).

For the finite offset and period list, the relation lattice in \(\Gamma/H_l\) is a subgroup of a finite-rank free abelian group and has finitely many generators.
Each generator specializes to an exact divisibility by \(l_i\) on a large set.
Intersecting these finitely many sets makes every point \(v^{l_i}=1\) obey all the abstract relations at once.
Its phase tuple thus defines a character of the generated subgroup and extends to \(\Gamma/H_l\) by divisibility of the circle.
Consequently the ordinary density evaluates the abstract density at an actual point of its domain.
Additional ordinary relations restrict the set of evaluations and preserve nonnegativity, including at zeros.
For the singleton class ordinary equality replaces divisibility and the test point ranges over the entire circle.
The argument requires no bound on the offset divided by the period.
It also needs no singularity between different classes after specialization, since the measures being added on the ordinary circle are individually positive already.
Orthogonality gives exactly one contribution from the \(t_j\)-term character sum when the test index is congruent to \(g_{j,i}\) modulo \(p_{j,i}\), and zero otherwise.
The resulting positive measure therefore represents \(b_i\) and matches all integer moments on \([-L_i,L_i]\) on a large set, contradicting the counterexample assumption.

For the return application, v173 supplies a genuinely indefinite block at its first index \(N_i\), with the residual integer moments uniformly close to moments of positive measures on every fixed multiple of that same index.
Its comparison uses a positive extension of the preceding semidefinite block, which exists also when that block is singular.
The kernel estimate and removal of the fixed torsion atoms leave positive restrictions whose masses tend to the finite mean of the continuous density.
Choosing \(B\) above that mean fixes \(C,\delta\) before taking \(i\) large.
The moment theorem then gives an exact Gram representation on indices \(0,\ldots,N_i\), including their two endpoints, contradicting indefiniteness.
The fixed-norm sign reduction handles the opposite sign, and each linear seed is fixed by its positive norm.
For a reciprocal nonlinear Pisot minimum the sole inverse root and the absence of further exterior conjugates force a quadratic of constant one and integral trace at least three.
The previously established absolute gap covers every delay at least two.
Taking a minimum over finitely many norms gives the assertion for \(1\le q\le Q\), and convergence of returns at a fixed pure derived function gives its local stability.
The argument supplies neither numerical constants nor uniform control as the norm bound tends to infinity.
Boyd's general delay-one representation of Salem numbers supplies no bounded-norm premise, and the proof makes no representation claim for general reciprocal integer polynomials.
The two translate theorems and Sanders's representation theorem were checked at statement and application depth, without re-auditing their original combinatorial proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Moment extension and bounded-norm gap](../../claims/Yin_C_G0147_v174.md#gap) | Both complete statements, quantifier order in the moment window, fixed-norm and all-delay uniformity, bounded seed intervals and local stability. |
| [Finding](#finding) | [The local group and its periods](../../claims/Yin_C_G0147_v174.md#local-group) | Arbitrary window witnesses, positive definiteness, translate recovery, elementwise versus simultaneous closure, least positive period and ordinary finite induction. |
| [Finding](#finding) | [Positive specialization](../../claims/Yin_C_G0147_v174.md#positive-components) | Commensurability, singular and nested components, simultaneous divisibilities, normalized class densities, extension of phase tuples and positivity at every ordinary point. |
| [Finding](#finding) | [Application to the first indefinite block](../../claims/Yin_C_G0147_v174.md#returns) | Index and mass normalization, quantifiers, exceptional seeds, both signs, all delays, local stability and limitations on the Lehmer implication. |
| [Finding](#finding) | [Integer Fourier–Stieltjes representation](../literature/San20/Yin_U001.md#fourier-stieltjes) | The general locally compact abelian statement of Corollary 12.4 and its finite coset expression, applied to a possibly uncountable discrete abelian group. |
| [Finding](#finding) | [Schreiber's translate lemma](../literature/Sch70/Yin_U001.md#translate-algebra) | Section 1.2 on printed page 805, in both directions needed for internal cosets. |
| [Finding](#finding) | [Daws's group formulation](../literature/Daw22/Yin_U001.md#internal-subgroups) | Definition 3.1 and Theorem 3.2 on page 4, with two-sided translates specialized to ordinary translates in an abelian group. |
| [Finding](#finding) | [First indefinite index](../../claims/Yin_C_G0147_v173.md#index) | A negative eigenvalue of the full inclusive block and approximation on all its fixed multiples by bounded positive measures. |
| [Finding](#finding) | [Comparison on an arbitrary positive prefix](../../claims/Yin_C_G0147_v173.md#comparison) | Scale and error estimates, treatment of an atom at one and positive restrictions with the correct residual mass. |
| [Finding](#finding) | [Realization of the preceding block](../../claims/Yin_C_G0147_v173.md#threshold) | Singular or nonsingular Toeplitz Gram realization through \(N_i-1\) and extension by a unitary shift. |
| [Finding](#finding) | [Fixed-norm compactness and signs](../../claims/Yin_C_G0147_v157.md#density) | Nonlinear nonreciprocal reduction, fixed limiting torsion part and continuous density. |
| [Finding](#finding) | [Uniform higher-delay gap](../../claims/Yin_C_G0345_v30.md#statement) | All positive Pisot seeds and both signs at every delay at least two. |
| [Finding](#finding) | [First-return stability](../../claims/Yin_C_G0147_v160.md#stability) | Convergence of matched measures to one at any fixed pure derived quotient of that norm. |
| [Finding](#finding) | [Delay-one representations](../literature/Smy15/Yin_U002.md#closedness-and-delay-one) | Scope of the comparison with Salem numbers, without any bound on the representing seed norm. |
