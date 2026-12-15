---
author: Yin
---

# Degree and height from one normalized residue in C147 v220

<a id="finding"></a>
## Independent finding

At 2026-12-15T20:28 UTC I found [the theorem](../../claims/Yin_C_G0147_v220.md#statement) and [all its applications](../../claims/Yin_C_G0147_v220.md#applications) mathematically supported under the stated hypotheses.
In both cases the same \(C(B)\) gives the two height bounds in (1) and an integer \(1\le m\le Cd\) with \([L(\xi^m):L]\le C\).
The index conclusion (2) uses preservation of the degree by every positive power.
There are two attribution follow-ups for results proved locally, detailed below.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, a development summary or an author defense.
Before inspecting the candidate I verified the SHA-256 of the 24,319 working-file bytes as `E2DA01B731F2ECF96E2005EC54BBCC4726DB16EC31ACC9AB8A36D81805FBCF71`.
The finding covers that revision before any assessment append.
I read the assignment, applicable rules and Task boundaries, then the candidate, mathematical inputs and source evidence.
The candidate identifies earlier reviews of dependencies.
I formed my first findings before consulting those verdicts, then checked the applicable decisions, findings, bindings and further source passages.
I found no project erratum file or relevant outstanding objection in maintenance.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### The two reductions to (8)

At a simple pole of a reduced fraction \(P/Q\) the normalized residue is \(P(\xi)/(\xi Q'(\xi))\ne0\), so \(L\subseteq\mathbb Q(\xi)\).
Even an unreduced \(V\) vanishes there.
Gauss's lemma for the primitive minimum, multiplicativity and the circle supremum bound give \(d h(\xi)\le m(V)\le\log B\), including the leading coefficient for a nonintegral pole.

In the first case, cross-multiplication uses two nonzero polynomials of degrees at most \(D\le Bd\).
Disjoint interval components contribute separately, and within a component a nonzero polynomial times one of the reduced pair cannot vanish alone.
Translating the terms down by the least exponent preserves the fraction and bounds the largest exponent by \((2B-1)D\).
Only this part of v158 is used, so neither a unit assumption nor a comparison of the two reduced degrees is necessary.

In either case bounded integer lengths fix the coefficient lists after extraction.
Diagonal stabilization of the countably many exact relations gives a saturated subgroup with finitely many generators killed together on a tail.
The free quotient gives (3), preserving an \(O(d_n)\) bound whenever the original exponents had it.
Distinct terms of each fixed finite support stay distinct eventually.
A common geometric factor of rational Laurent polynomials would descend by multiplying its distinct normalized conjugates.
Thus reduction of the fixed pair is legitimate and leaves geometric coprimality.

For each fixed \(J\) coprime to the marked irreducible \(G\), a common nontorsion zero after specialization is impossible eventually.
In dimension one this is coprimality, and in higher dimension every component of the intersection over \(\overline{\mathbb Q}\) has codimension at least two.
BMZ07, Theorem 4.1 with all twists one, gives a nonzero character from a finite set for the finitely many fixed components.
Its value one at \(\xi_n^{u_n}\) forces an exact relation by infinite order, contradicting (3).
This is eventual avoidance for each fixed polynomial, which suffices for all uses below.
The numerator and all other factors are consequently nonzero at the marked point on a tail, and simplicity forces multiplicity one both before and after specialization.
The Euler derivative \(z(d/dz)\) at the zero contributes the factor \(\xi_n\) in the normalization, giving precisely (8).

### The circle case before the last field argument of v219

I checked the change from v219's escaping sequence to arbitrary degrees and arbitrary marked residue fields.
For each noncyclotomic rational denominator factor the torsion patterns are finite by Eve99 applied to minimal vanishing blocks.
If the differences within the blocks span one line, vanishing on a torsion translate forces a cyclotomic factor in a primitive monomial.
Otherwise two independent differences have specialized exponents of size at most the factor's own width.
A gcd comparable to the width on a subsequence would fix a reduced pair and violate (3).
The gcd bounds the number of roots for the pattern, and the Vandermonde matrix of Euler derivatives bounds multiplicities by the term count.
Thus the torsion multiplicity is \(o(\text{width})\), eventually zero on bounded widths.
The other roots survive as simple poles, so each width is eventually at most \(2Bd_n\).
Widths add, giving the required bound on geometric factors too.

The lattice of characters with pairings \(O(d_n)\) is saturated after taking extended limits of the pairings divided by \(d_n\).
Every nonzero class modulo it has stabilized sign and dominates \(d_n\) in absolute value.
Regularity at both ends bounds the first numerator between the extreme exponents of the denominator in the resulting order.
In (5) of v219 the second term is regular at the marked pole.
Modulo \(G\) the coefficient ring is a domain, so extrema add and each division in v219 (6) shortens the upper end by the removed exponent, counting repetitions.
For empty \(I\) only slow variables remain.
This also covers an initially empty fast list.

At each greatest remaining scale \(M_n\) the actual grid averages a monomial to zero unless \(M_n\mid b\cdot u_n\), in which case the value is \(\omega^{(b\cdot u_n)/M_n}\).
Both tests stabilize on a subsequence, and finite generators put all grids on the limiting coset on a common tail.
The monomial integrals and finite Fourier approximation give Haar convergence with multiplicities.
Inside the lattice of pairings \(O(M_n)\), bounded integral quotients and (3) force the divisible vectors to be exactly \(\mathbb Z a\).
Primitivity makes the projected coset connected.
The image of the identity component is closed of finite index in the target group, hence equals it.
Every component therefore projects onto that coset and submersively onto the slow torus, since \(a\) has a fast part.

If division fails, reduction modulo \(T^k-\omega Y^{-\gamma}\) leaves a coefficient nonzero modulo \(G\).
At one sufficiently late marked circle point this coefficient and \(H\) survive, and simplicity gives a nonzero angular derivative of \(G\).
At least one of the \(k\) distinct roots leaves a nonzero numerator in the free variables.
A character constant on the identity component of the fiber group descends after a positive power, up to a torsion scalar.
If the descended character is constant, the original one is constant on the connected component and any nonidentically vanishing binomial is safe there.
For a nonconstant descended character with no free exponent the resulting exclusion would make the nonzero slow character \(k\delta-l\gamma\) torsion, impossible by (3) and infinite order.
Here a zero vector would make the original projected character a multiple of \(a\) by primitivity.
The other nonconstant levels are avoidable on the free torus or in the fiber.
Identically vanishing earlier factors remain allowed.
This works for \(G\) associated to one character minus a fixed nontorsion value and for a single slow coordinate.
The conjugate reciprocal of \(G\) vanishes along the same marked sequence, so avoidance implies association and a local square root of the unit makes \(G\) real without losing the differential.

On the chosen neighborhood off \(G=0\) the only factors of the current list vanishing on the component are the \(e\) copies of the chosen binomial, by primitivity and positive orientation.
At order \(-e\) in \(z=\zeta\exp(w/M_n)\) the first term gives v219 (8) since each identical factor gives \(\omega(e^w-1)\).
The earlier binomials vanishing on the component have inverse expansions starting at order \(-1\) with scalar coefficients.
Even unbounded ratios of scales only change these scalars.
The bounded number of orders needed from all other factors gives a fixed finite-dimensional space of continuous functions across the zero of \(G\).
The sum of the coefficients vanishes for \(e>1\) and equals \(M_n r_\zeta(F_n)\) for \(e=1\), including zero at regular samples.
Averaging over the original \(M_n\) distinct torsion roots cancels this scale and bounds the cutoff average of the absolute sum by \(B\) for each cutoff in v219 (9).

Unbounded norms of the continuous terms on the closed box would give a normalized uniform limit of norm one.
Testing with fixed cutoffs off \(G=0\) forces this limit to vanish there by Haar convergence and full support, hence everywhere by density.
Thus an unscaled subsequence converges uniformly.
The cutoff products extend continuously by zero and increasing cutoffs give absolute integrability off \(G=0\) by monotone convergence.
Each transverse segment in the smaller box gives a divergent reciprocal-distance integral by bounded slope and the nonvanishing numerator.
Tonelli gives divergence on the box, also immediate for a single segment.
A bounded continuous term cannot cancel it.
Finitely many such divisions give the slow fraction and v219 (10).
The proof uses neither escape of the degrees nor the bounded-degree step following that identity.

### Moving fields and heights

For any row, its conjugates span a Galois-invariant space.
With the pivot columns fixed, projection onto them is an isomorphism on this space.
The rows mapping to the standard basis vectors are therefore fixed by every automorphism over \(\mathbb Q\) and have rational entries.
Their minor ratios have bounded height because the minors have bounded order and the conjugate entries have bounded absolute height.
This gives a finite set of rational normalized bases even as the degrees grow.
Conjugation preserves annihilation of a rational vector, so a nonzero annihilating row would give one of finitely many nonzero integer relations on \(u_n\).
Condition (3) eventually excludes them all for the fixed height bound.

For independent \(c_j\) a proper row space would have a nontrivial rational kernel, contrary to independence.
Inverting a full minor expresses each \(v_j\) as a sum of \(s\) bounded-height multiples of conjugates of the same sum, proving (4).
For (5) all finite places see integral multipliers, and each archimedean place costs at most one factor \(s\max_j |v_j|\) besides the individual height factors.
The normalized embedding weights sum to one at infinity, giving coefficient one on the logarithm.
Zero coordinates cause no loss.

Extending a basis of the saturated support lattice gives an invertible integral change, preserving (3) and \(O(d_n)\).
A unit removed from \(G\) enters \(H\) since the differentiated unit term contains \(G\).
After translation the nonzero specialized polynomial has degree its width, at most a fixed multiple of \(\|v_n\|_\infty\) and at least \([E(\xi_n):E]\ge d_n/[E:\mathbb Q]\).
Thus (9) holds also at bounded degrees.
The heights in (10) are bounded by (7), the slow exponents and the fixed Laurent expressions with nonzero denominator.
Subtracting the image under any automorphism fixing \(L_n\) gives coefficients of height bounded independently of both \(n\) and that automorphism.
The finite exclusion above applies simultaneously, so each \(c_{j,n}\) lies in \(L_n\) itself, even if the automorphism moves the fixed coefficients.

A recurring rank defect would likewise give a recurring proper rational row space and a fixed nonzero rational kernel vector \(b\).
After cancelling \(H/A\), avoidance forces \(G\mid\partial_bG\), also in the smaller Laurent ring by comparing the extra monomials.
For a nonzero derivative, support containment and additivity of widths force a monomial quotient with zero shift.
Both this case and a zero derivative force a constant dot product on the support, hence \(b=0\).
Consequently (4) and (5) apply to (10) in dimension \(r\).
With (9) and inversion invariance they give \(r^{-1}\log d_n-O(1)\le h(w_n)\le\log d_n+O(1)\).

### Generic finiteness and the powered coordinate

The same width argument over \(\overline{\mathbb Q}\) proves independence of the \(D_jG\) modulo \(G\), hence of their ratios \(q_j\) with common denominator \(D_1G\).
If \(x_i\) is transcendental over \(L_0\), completing it by coordinates to a transcendence basis leaves a finite separable extension of \(E=L_0(T)(x_i)\).
The prescribed derivative on each algebraic generator kills its minimal relation and is unique since the minimal polynomial is separable.
Extension to the normal closure therefore commutes with the automorphisms over \(E\).
Differentiating \(G=0\) gives \(\sum_j q_j\,\delta x_j/x_j=0\).
All \(q_j\) belong to the constant field of the chosen derivative on \(E\).
The sum over the \(l\) embeddings over \(E\) consequently replaces each logarithmic derivative by that of the norm, with no division by the degree.
Its coefficient at \(x_i^{-1}\) is the integral order at zero, including for a pole.
The \(i\)-th norm is \(x_i^l\), so the coefficient identity is a nontrivial integer relation, a contradiction.
For \(r=1\) the coordinate is already algebraic over \(\overline{\mathbb Q}\).

The cleared identity (6) of v220 holds modulo \(G\) and both \(D_1G\) and the cleared leading coefficient are nonzero there.
Avoidance therefore permits specialization on a tail.
Here \(E\) now denotes the fixed number field of the coefficients in (6) and (8).
The ratios \(c_{j,n}/c_{1,n}\) lie in \(L_n\), while the fixed equation has coefficients over \(EL_n\) after specialization.
The degree over \(L_n\) is at most \(k[EL_n:L_n]\le k[E:\mathbb Q]\).
By (3) the first exponent is eventually nonzero, and inversion gives a positive exponent bounded by \(C'd_n\) without changing the field.
A single enlarged constant gives both (12) and (13) on this subsequence.
The original violating indices tend to infinity and every inequality in (1) weakens with \(C\ge1\), so the subsequence contradicts the assumed failure of uniformity.
Under degree preservation the powered field over \(L_n\) equals the entire pole field, giving both inequalities in (2).

### Short pairs, examples and traces

I checked v199 (2) with the pair interchanged for \(Q/P\).
The common Poisson majorant gives real series of combined squared coefficient sum at most two, and the first surviving integer coefficient gives separation \(c=e^{-H}\).
The second and fourth moment estimates give the two rounding bounds, using \(v\log(1+1/v)\le1\) for \(v>0\) and a deterministic output at zero.
The alphabet is chosen before the energy tolerance, and each sumset cardinality bound precedes the next threshold.
One disjoint band costs at most \(\epsilon\) in energy.
The output entropy on the enlarged shifts and their complement is strictly below the input entropy by v199 (5).
A collision costs at most \(c/4\) and restoring both tails costs less than \(c/2\) per coefficient.
Separation forces an exact relation with both differences nonzero.
Thus the lengths are uniformly bounded before reduction.
Since \(Q(\xi)\ne0\) and \(P\) is irreducible and separable, the reduced pair has the required pole and degree bound.

For \(1/(1-2z^d)\), inversion gives roots of \(X^d-2\), of degree \(d\) by monic Eisenstein at two.
The normalized residue is \(-1/d\), of height \(\log d\), with rational field and unbounded original index.
The same criterion applies to \(X^d-2X-2\) for \(d\ge2\).
A positive root above one exists by the signs at one and at large positive arguments.
Equality in the triangle inequality at that modulus forces every root of the same modulus to equal it, giving degree preservation by separability.
The length five bounds the pair height with \(Q=1\).
Substitution gives \(1/w=2((d-1)\xi+d)\), so the residue generates the pole field.
Since \(h(\xi+1)\le(\log 5)/d+\log 2\), the identity \(1/(2w)-1=(d-1)(\xi+1)\) gives \(\log(d-1)\le h(w)+O(1)\), as needed.

For (14), averaging the Poisson probabilities and boundary point masses preserves every nonnegative moment and contracts variation.
Clearing \(a\) by an integer \(M>0\) gives bilateral integer traces periodic modulo \(M\) by the unit recurrence.
The bounded geometric kernels off the diagonal give vanishing Cesàro mean square for the atomless part by dominated convergence against the finite product variation.
The summable atoms have relatively dense almost periods within the residue period lattice by finite approximation and compactness.
Translations of each bilateral index therefore meet the good nonnegative indices at every tolerance.
Closedness of the integers gives the congruence for the atoms alone, and spacing \(1/M\) turns a sufficiently accurate almost period into an exact one.
Fourier uniqueness gives finite torsion support, with no bound required on the period.

The resulting sum of simple fractions has integral Taylor coefficients, vanishes at infinity and has exactly \(d\) nontorsion poles since the conjugates of \(\alpha\) are distinct and every conjugate of \(a\) is nonzero.
The torsion poles have total absolute normalized residue at most \(H_0\).
At radii increasing to one off the pole moduli, v201's reflected kernels and the positive-real-part square root estimate apply with variation at most \(2H_0\).
The pole sum is at most \(m(\alpha)\le H_0\).
The Blaschke and Poisson factors give real coefficient pairs with denominator constant bounded below and combined energy at most two.
The finite coefficient identities survive diagonal extraction.
The first surviving integer coefficient and the preceding collision argument supply the short integer pair, hence rationality, without any bound on the degrees of the weights.
For \(\nu=0\) the trace sum itself has reduced denominator degree \(d\) and smaller numerator degree.
Otherwise the circle conjugate gives the required marked pole.
The normalized residue at \(1/(\sigma\alpha)\) is \(-\sigma a\), so conjugation and inversion transfer the conclusions back to \(\alpha,a\).
Averaging \(-\log|\sigma a|\) over all \(d\) embeddings gives a lower bound for \(h(1/a)\), and AM–GM gives \(\log(d/H_0)\), including repeated images of \(a\).

In the positive example I read total positivity of the algebraic number \(\beta\) as strict positivity of **all** its conjugates, as in C904 v31.
Positivity only at the real places of a field with complex places would not justify the variation estimate.
The irreducible monic reciprocal lift has constant one and positive measure, so \(\alpha\) is a nontorsion unit and the relative extension over \(\mathbb Q(t)\) has degree two.
The relative trace of \(\alpha^j\) is the polynomial in \(t\) from the stated recurrence, including \(2\) at \(j=0\).
For any such polynomial \(J\), the coefficient of degree \(g-1\) of the stated remainder is \(\sum_i\beta_i J(t_i)\) by interpolation at the distinct roots.
Monic division makes it integral, also when \(g=1\).
Each embedding occurs twice, giving variation \(2\operatorname{Tr}(\beta)\le2A_0\) with no trace-one restriction.
The elements with only real conjugates form a subfield by extension of embeddings.
Under degree preservation this subfield contains \(\mathbb Q(a)\) for totally real \(a\), so its index is bounded as asserted.

### Source completeness and limits

I verified the cited convention in [Fas11, p. 1](https://arxiv.org/pdf/1102.1659#page=1) and the projective formula in [Example 1, p. 4](https://arxiv.org/pdf/1102.1659#page=4).
Theorem 1 there concerns the ambient logarithmic Hessian.
I used no generic-finiteness theorem from it.
[Con26k, Theorem 4.1, p. 4](https://kconrad.math.uconn.edu/blurbs/galoistheory/separable2.pdf#page=4) matches unique extension at each separable adjunction.
For (7) the relevant content statement is Hun74, III.6.11, p. 162, also used in the Laurent setup of v217.
It applies without monicity.
The monic Eisenstein citation in the examples has exactly the required scope.

Two established steps in the candidate have complete local proofs and warrant attribution at their own scope.

<a id="subspace-source"></a>
[Keith Conrad, Galois Descent, Theorem 3.2, pp. 9–10](https://kconrad.math.uconn.edu/blurbs/galoistheory/galoisdescent.pdf#page=9) identifies invariant subspaces with those spanned by fixed vectors.
For each row one can work in the finite Galois closure of its entries over \(\mathbb Q\) with the coordinatewise action.
This identifies the rational descent in the first linear observation.
The bounded heights of the normalized rows and the simultaneous finite exclusion are additional calculations in v220.

<a id="differential-source"></a>
[Samit Dasgupta, arXiv:2303.02037v1, Lemma 3.9 (23), pp. 17–18](https://arxiv.org/pdf/2303.02037#page=17) gives the characteristic-zero injectivity for logarithmic differentials modulo exact differentials used in the proof of Ax's theorem.
In the notation of that lemma take \(L=K_0,\ K=L_0\).
The differential of \(G=0\) gives \(\sum_j q_j\,dx_j/x_j=0\) over \(L_0\).
Since the \(q_j\) are independent over \(\mathbb Q\), this is the special case where each logarithmic differential must vanish.
This identifies the implication checked by the norm and order calculation above.
The lemma supplies no residue-field estimate or specialization of (6).

I checked these statements and their applicability for attribution only.
Both works were absent from the bibliography at review time and need registration and corresponding citations in the claim.
The [Dasgupta article](https://doi.org/10.2140/ent.2023.2.93) is in Essential Number Theory 2 (2023), 93–138.
The Conrad note is the undated 19-page author PDF.
I make no priority claim.
I inspected the BMZ07, Eve99, Hun74, PM26b and Tao11 passages indicated below and used the cited source records for the other conventions.
I accept the external inputs at statement and applicability depth without an independent audit of their full original proofs.

The first 32,141 bytes of v219 match R1964's reviewed digest.
Its earlier review does not itself cover the changes of hypotheses in v220.
The current full v199 matches the digest recorded in R1938.
I relied on R1473 only for corresponding reasoning in view of the earlier digest discrepancy and checked the current proof of (2) directly.
The Galois argument here needs no bound on the degrees of the fields in (11) and uses no higher \(abc\) inequality.

The negation of (1) would require a fixed \(B\) and for each \(C\ge1\) an admissible input violating a height bound or failing the degree bound for every integer \(1\le m\le Cd\).
Failure of an asserted uniform supply of representations on a given family would instead require, for each proposed budget, a family member admitting no such representation within it.
These are different questions.
The full rational function and pole or the actual orbit and corrected moments supply the arithmetic input.
C910 v16 concerns deficient rational affine observations and their subsequent processing.
It gives no rank classification of the nonlinear residue-field assignment.
Neither the restrictions proved here nor failure of a proposed representation establishes either alternative of the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Marked pole](../../claims/Yin_C_G0147_v220.md#statement) | All hypotheses, both alternatives, simultaneous uniformity in (1), index in (2), sharpness and the stated applications. |
| [Finding](#finding) | [Moving coefficients](../../claims/Yin_C_G0147_v220.md#relations) | Eventual exclusion under (3), rational row normalization, unbounded conjugate degrees and both height estimates (4)–(5). |
| [Finding](#finding) | [Logarithmic Gauss map](../../claims/Yin_C_G0147_v220.md#gauss) | Derivative independence, separable extension, norm identity, order at zero, rank one, cleared equation (6) and exceptional sets. |
| [Finding](#finding) | [Reduction to (8)](../../claims/Yin_C_G0147_v220.md#localization) | Countersequence, primitive height (7), interval and grid cases, bounded degrees, rank one, arbitrary residue fields and fixed-polynomial avoidance. |
| [Finding](#finding) | [Recovery over the residue field](../../claims/Yin_C_G0147_v220.md#coordinates) | Lattice change, (9)–(13), simultaneous descent, independence, specialization, inversion, uniform constant and power preservation. |
| [Finding](#finding) | [Pairs and traces](../../claims/Yin_C_G0147_v220.md#applications) | Pair estimate, degree-preserving sharp family, (14)–(15) with and without disk correction, totally real index and positive trace example. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v220.md#origin) | Dependence on the earlier reduction, distinction from deficient observations and limits for G0001. |
| [Finding](#finding) | [C147 v219 selection](../../claims/Yin_C_G0147_v219.md#decision-one-circle-pole) | Selected proof and R1964, with the original marked degree restriction. |
| [Finding](#finding) | [Circle pole hypotheses](../../claims/Yin_C_G0147_v219.md#statement) | Simplicity, regularity, normalized residue, variation and count in (1), excluding the marked degree bound in the present use. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0147_v219.md#setup) | From (2) to (3), factor widths and persistence, allowing bounded degrees and retaining the one-direction case. |
| [Finding](#finding) | [Slow variables](../../claims/Yin_C_G0147_v219.md#scales) | Saturated lattice, endpoint control, ordered extrema, (4)–(6), both numerator changes and the empty list. |
| [Finding](#finding) | [Largest remaining scale](../../claims/Yin_C_G0147_v219.md#grid) | Subgroup, stabilized phases, multiplicity, Haar limit, connected projection and surjective differential. |
| [Finding](#finding) | [Regular point](../../claims/Yin_C_G0147_v219.md#regular) | Remainder on the coset, all branch and fiber exclusions, local real phase and transversality including a single slow coordinate. |
| [Finding](#finding) | [Coincident grid poles](../../claims/Yin_C_G0147_v219.md#principal) | Coefficient at order \(-e\), earlier factors, finite-dimensional continuous terms and the normalized sum (9). |
| [Finding](#finding) | [Limit and division](../../claims/Yin_C_G0147_v219.md#integral) | Uniform compactness on the box, cutoffs, divergence on transverse segments and finite removal. |
| [Finding](#finding) | [Last residue](../../claims/Yin_C_G0147_v219.md#residue) | Slow fraction, regular remainder and Euler identity (10) only, stopping before the bounded-degree argument. |
| [Finding](#finding) | [Trace reduction](../../claims/Yin_C_G0147_v219.md#traces) | Disk measure through the short rational presentation and identification of all residues, omitting the final application of the earlier theorem. |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_G0147_v219.md#origin) | Full quotient and orbit inputs and role of the remaining factors in the second term. |
| [Finding](#finding) | [C147 v217 selection](../../claims/Yin_C_G0147_v217.md#decision-short-quotient-residues) | Supporting proof, opening simple-pole clarification and R1962. |
| [Finding](#finding) | [Short quotient](../../claims/Yin_C_G0147_v217.md#statement) | Length and normalized residue conventions, and the all-pole hypothesis for comparison. |
| [Finding](#finding) | [Fixed Laurent pair](../../claims/Yin_C_G0147_v217.md#limit) | Diagonal choice, saturated relations, surviving terms, rational gcd, geometric coprimality and width. |
| [Finding](#finding) | [Torsion patterns](../../claims/Yin_C_G0147_v217.md#point) | Nondegeneracy of minimal blocks and normalization of their ratios. |
| [Finding](#finding) | [Common zeros](../../claims/Yin_C_G0147_v217.md#nontorsion) | Factorwise gcd count including bounded width, multiplicity, codimension, bounded character and persistence. |
| [Finding](#finding) | [Earlier field restriction](../../claims/Yin_C_G0147_v217.md#planes) | Minor heights and the bounded field degrees required for the former finiteness argument, for comparison. |
| [Finding](#finding) | [Width argument](../../claims/Yin_C_G0147_v217.md#direction) | Support containment, zero translation, derivative kernel and rank-one factorization. |
| [Finding](#finding) | [Power example](../../claims/Yin_C_G0147_v217.md#moments) | Pre-reduction length argument and the reciprocal roots of two with their weights. |
| [Finding](#finding) | [C147 v158 selection](../../claims/Yin_C_G0147_v158.md#decision-implicit-power-equations) | Location of the interval argument and R1412. |
| [Finding](#finding) | [Earlier domain](../../claims/Yin_C_G0147_v158.md#bounds) | Maximum reduced degree convention and extra unit hypotheses on the later estimates. |
| [Finding](#finding) | [Interval compression](../../claims/Yin_C_G0147_v158.md#linear) | Disjoint supports, two surviving sides and the span of one component, before the orbit estimate. |
| [Finding](#finding) | [C933 v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Place formulas and R1818 only. |
| [Finding](#finding) | [Height conventions](../../claims/Yin_C_G0933_v4.md#weights) | Field enlargement, both complex embeddings, zero coordinates, inversion and product estimates before (5). |
| [Finding](#finding) | [C345 v236 selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Use of the bounded character theorem and selection of R562 v236. |
| [Finding](#finding) | [Untwisted points](../../claims/Yin_C_G0345_v236.md#source) | Fixed geometric components defined over the algebraic numbers and the exact relation from the bounded character. |
| [Finding](#finding) | [Geometric intersection](../../claims/Yin_C_G0345_v236.md#descent) | Normalized conjugate factors and codimension, including the one-variable exception. |
| [Finding](#finding) | [C934 v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Identification of Laurent factorization and R1951 only. |
| [Finding](#finding) | [Laurent reduction](../../claims/Yin_C_G0934_v13.md#proof) | Unique factorization after localization and the geometric coprimality argument. |
| [Finding](#finding) | [C934 v14 selection](../../claims/Yin_C_G0934_v14.md#decision-mixed-grids) | Location of the two limiting arguments and R1950. |
| [Finding](#finding) | [Lattice limits](../../claims/Yin_C_G0934_v14.md#limits) | Diagonal bases, finite components, exact inclusion, character averages and approximation. |
| [Finding](#finding) | [Local phase](../../claims/Yin_C_G0934_v14.md#integrability) | Real representative and transverse reciprocal singularity only. |
| [Finding](#finding) | [C934 v7 selection](../../claims/Yin_C_G0934_v7.md#decision-finite-quadratic-minima) | Identification of the product approximation and R1939 only. |
| [Finding](#finding) | [Continuous tests](../../claims/Yin_C_G0934_v7.md#energy) | Unit mass and concentration of finite products of Fejér kernels. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Current proof of (2) and the scope of its adopted R1473. |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Probability arclength, joint integral, nonzero integer pair and unreduced short lengths in (2). |
| [Finding](#finding) | [Analytic pair](../../claims/Yin_C_G0147_v199.md#separation) | Common majorant, circle zeros, real coefficients, energy two and first surviving integer coefficient. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Moment comparisons, zero variance and parameter order in (4)–(5). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform cardinality, recursive thresholds and the intermediate band. |
| [Finding](#finding) | [Exact pair](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit, both discarded tails, nonzero differences and final length bound. |
| [Finding](#finding) | [C147 v201 selection](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Radial calculation and exact relation in the proof reviewed by R1477. |
| [Finding](#finding) | [Moment conditions](../../claims/Yin_C_G0147_v201.md#moments) | Disk and exterior terms and total variation convention. |
| [Finding](#finding) | [Logarithmic mean](../../claims/Yin_C_G0147_v201.md#transform) | Reflection, at most eight positive pieces, square root estimate and interior pole cost. |
| [Finding](#finding) | [Integral germ](../../claims/Yin_C_G0147_v201.md#poles) | Radii in (2), analytic factors, limits and short integer relation before denominator normalization. |
| [Finding](#finding) | [C147 v190 selection](../../claims/Yin_C_G0147_v190.md#decision-torsion-corrections-for-divided-traces) | General atomic step and R1464. |
| [Finding](#finding) | [Periodic correction](../../claims/Yin_C_G0147_v190.md#atomic) | Arbitrary modulus, mean square, positive-density translates, bilateral integrality and finite torsion support. |
| [Finding](#finding) | [C917 v224 selection](../../claims/Yin_C_G0917_v224.md#decision-finite-angle-moments) | Location of the disk reduction and R1935. |
| [Finding](#finding) | [Circle measure](../../claims/Yin_C_G0917_v224.md#kernel) | Poisson probabilities and boundary point masses through variation contraction and equality of all nonnegative moments. |
| [Finding](#finding) | [C904 v31 selection](../../claims/Yin_C_G0904_v31.md#decision-weighted-trace-descent) | Source of the interpolation calculation and R562 v1650. |
| [Finding](#finding) | [Positive weights](../../claims/Yin_C_G0904_v31.md#statement) | All conjugate images in (2) and distinction from the trace-one condition. |
| [Finding](#finding) | [Trace dual](../../claims/Yin_C_G0904_v31.md#arithmetic) | Largest totally real subfield, power order and interpolation for the leading remainder coefficient. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank comparison and R1668 only. |
| [Finding](#finding) | [Rank threshold](../../claims/Yin_C_G0910_v16.md#statement) | Perturbation at a degree-preserving reciprocal input, for scope only. |
| [Finding](#finding) | [Observation model](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine data on the independent reciprocal coefficients. |
| [Finding](#finding) | [Subsequent processing](../../claims/Yin_C_G0910_v16.md#filters) | Tests determined by the same data and limits on nonlinear applications. |
| [Finding](#finding) | [Row reduction comparison](../../claims/Yin_C_G0928_v8.md#weights) | Earlier fixed-subspace argument by uniqueness of reduced echelon form, for comparison only. |
| [Finding](#finding) | [R1964](Yin_R_G1964_v1.md#finding) | Independent check of the matching v219 prefix, covering the original grid division and trace reduction with the original hypotheses. |
| [Finding](#finding) | [R1962](Yin_R_G1962_v1.md#finding) | Specialization, both width regimes, derivative argument and normalization of the power example in v217. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Interval identity and span only. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Place and scalar height conventions in C933 v4. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Codimension over the algebraic closure, componentwise character bound and one-variable case. |
| [Finding](#finding) | [BMZ07 field check](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Published field convention and dependence on the fixed variety. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Rational descent of a common geometric divisor. |
| [Finding](#finding) | [R1950](Yin_R_G1950_v1.md#finding) | Exact versus modular relations, projection limits and transverse nonintegrability. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Finite product approximation in C934 v7 only. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Corresponding separation, entropy, shifts and collision reasoning subject to the digest qualification above. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Matching full digest and independent check of the current pair argument through the exact relation. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Radial majorization, reflection and transfer of the v199 collision before normalization. |
| [Finding](#finding) | [R1935](Yin_R_G1935_v1.md#finding) | Disk averaging including the zeroth moment. |
| [Finding](#finding) | [R1464](Yin_R_G1464_v1.md#finding) | Atomic reduction and bilateral congruence in v190. |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | CEF19, Theorem 1.1 in arXiv v6, atomless one-sided case and endpoint change. |
| [Finding](#finding) | [R562 v1650](Yin_R_G0562_v1650.md#weighted-descent) | Embedding multiplicities and interpolation for the power order in C904 v31. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rank convention and tests using only the retained data, for comparison. |
| [Finding](#finding) | [R1677](Yin_R_G1677_v1.md#finding) | Rational invariant flags by normalized rows, for comparison only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive logarithmic measure, absolute height, field independence, rational values and the circle integral. |
| [Finding](#finding) | [PM26b edition](../literature/PM26b/readme.md#edition) | Preprint 2612.01833v1 and page correspondence. |
| [Finding](#finding) | [PM26b](../../literature/pdf/PM26b.pdf#page=8) | Lemma 2.1, pp. 8–9, normalized places, conjugation, powers, inversion, products and differences, including sums by changing sign. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content of products, primitive factors over the fraction field and unique factorization. |
| [Finding](#finding) | [BMZ07 edition](../literature/BMZ07/readme.md#yins-source-edition) | Published version and printed page correspondence. |
| [Finding](#finding) | [BMZ07 field](../../literature/pdf/BMZ07.pdf#page=2) | Algebraic numbers as the field of definition. |
| [Finding](#finding) | [BMZ07 theorem](../../literature/pdf/BMZ07.pdf#page=20) | Theorem 4.1 on pp. 20–21, ambient dimension at least two, codimension at least two, bounded character with twists one. |
| [Finding](#finding) | [Minimal blocks](../literature/Eve99/Yin_U001.md#eve99-u001) | Complex coefficients and proportionality convention for nondegenerate torsion solutions. |
| [Finding](#finding) | [Eve99](../../literature/pdf/Eve99.pdf#page=2) | Author manuscript pp. 1–3, (1.1), unnumbered theorem and (2.1) through the homogeneous equivalence. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic polynomial of a primitive root and rational irreducibility on pp. 6–7. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary edition and page correspondence. |
| [Finding](#finding) | [Monotone convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Theorem 1.4.44, p. 107, increasing nonnegative cutoff products. |
| [Finding](#finding) | [Dominated convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Theorem 1.4.49, p. 111, geometric kernels bounded by one against the finite product variation. |
| [Finding](#finding) | [Product measures](../literature/Tao11/Yin_U001.md#fubini) | Both orders for nonnegative Borel functions, independent of the repeated order in the later Fubini display. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative integrand on the product of angular intervals. |
| [Finding](#finding) | [Monic Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1, pp. 3–4, at two for the reciprocal pole example and for the degree-preserving family. |
| [Finding](#finding) | [Total positivity](../literature/Tom26/Yin_U001.md#positive) | All conjugates real and strictly positive, terminology only. |
| [Finding](#finding) | [Source identifications](../../literature/references.bib) | Existing keys for the cited works, including Fas11, Con26k and CEF19, and the two unregistered references identified above. |
| [Finding](#finding) | [Fas11](../../claims/Yin_C_G0147_v220.md#gauss) | [Page 1](https://arxiv.org/pdf/1102.1659#page=1) and [Example 1 on p. 4](https://arxiv.org/pdf/1102.1659#page=4) for the logarithmic Gauss map, distinct from the ambient Hessian in Theorem 1. |
| [Finding](#finding) | [Con26k](../../claims/Yin_C_G0147_v220.md#gauss) | [Theorem 4.1, p. 4](https://kconrad.math.uconn.edu/blurbs/galoistheory/separable2.pdf#page=4) for a single separable algebraic adjunction. |
| [Finding](#finding) | [Subspace attribution](#subspace-source) | [Conrad, Theorem 3.2, pp. 9–10](https://kconrad.math.uconn.edu/blurbs/galoistheory/galoisdescent.pdf#page=9) for the rational spanning property of invariant row spaces. |
| [Finding](#finding) | [Differential attribution](#differential-source) | [Dasgupta, Lemma 3.9 (23), pp. 17–18](https://arxiv.org/pdf/2303.02037#page=17) for the logarithmic differential implication in characteristic zero. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selection and scope of the active individual Task. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive convention, unrestricted positive total measure and limits of a representation test. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Gap or arbitrarily small positive total logarithmic measures for all nonzero integer polynomials. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract for scope only. |
| [Finding](#finding) | [Research scope](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, residue field question and full arithmetic observation requirement only. |
