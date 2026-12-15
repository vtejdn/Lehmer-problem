---
author: Yin
---

# One marked circle pole and integral traces with a disk correction

<a id="finding"></a>
## Independent finding on C147 v219

At 2026-12-15T20:09 UTC I found the [whole theorem](../../claims/Yin_C_G0147_v219.md#statement) and the [trace consequence](../../claims/Yin_C_G0147_v219.md#traces) supported at their stated scopes.
One finite set meets the positive powers of every admissible marked pole for fixed \(L,B,C\) in (1).
For the units satisfying the trace hypotheses with (11), the corresponding set depends only on \(B\).
The argument uses the degree bound at the marked pole, the sum of absolute normalized torsion residues and the count of all nontorsion poles.
I found no missing transfer or additional hypothesis on the orders, residue fields or relative sizes of the torsion factors.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer explanation or prior verdict on v219.
Before inspection I verified the working file's SHA-256 as `E88D3163463252E50C940E9A01956A27530B3384C6D0BC7400F953CF9CC7E546`.
This finding covers those 32,141 bytes before any assessment append.
I read the assignment, current rules and Task boundaries, then the candidate, the required mathematical arguments and source evidence.
The candidate itself identifies earlier reviews of inputs.
I formed first findings before consulting those verdicts, then checked the relevant decisions, findings, bindings and supplementary source passages against the uses below.
There was no `mathematics/erratum.md` or applicable outstanding item in maintenance.
This is a mathematical review without proof-assistant verification or a decision on any Claim or Task.

### The pole, the factors and the two scales

Failure of the finite-set assertion permits the sequence in the proof because the nonzero algebraic numbers are countable and each selected pole must miss the whole prescribed prefix under every positive power.
A pole is a denominator zero even for an unreduced presentation.
Primitive divisibility over the integers and the circle supremum bound give \(d_n h(\xi_n)\le\log L\), including the leading coefficient of the primitive minimum.
For bounded degree the coefficient bound gives finitely many possibilities, all eventually excluded already at power one.
Thus \(d_n\to\infty\).

Bounded integral lengths fix finitely many coefficient slots on a subsequence.
The eventual exact relations form a saturated lattice and its finitely many generators vanish simultaneously on a tail.
The free quotient gives (2), which separates every fixed finite support eventually.
A fixed Laurent gcd therefore specializes nontrivially.
Normalizing a geometric divisor by its shift and one coefficient and multiplying distinct conjugates would descend a common divisor to the rational ring.
At the two ends the orders of the quotient compare the extreme exponents even if nonzero roots cancel.

For a fixed geometric irreducible divisor and a fixed Laurent polynomial over \(\overline{\mathbb Q}\) coprime to it, every geometric component of the intersection in rank \(s\ge2\) has dimension at most \(s-2\).
For each point of the form \(t^{u_n}\) on a component, BMZ07 with twists one supplies a nontrivial character taking value one at that point.
The character can depend on the point but belongs to a finite set depending only on the component.
At a nontorsion parameter its exponent pairing is zero, eventually impossible by (2).
Rank one uses ordinary coprimality, and rank zero admits no pole.
This excludes common nontorsion zeros uniformly in the parameter for each fixed pair.
It also gives precisely the per-polynomial assertion (3).

For a rational irreducible factor, minimal torsion vanishing blocks have finitely many ratio patterns by Eve99.
If the differences in all blocks span one line, the blocks vanish on a common torsion translate in a primitive coordinate, forcing the cyclotomic case by rational irreducibility.
Otherwise two independent differences give at most the gcd of their two absolute specialized exponents as a root count for the pattern.
Each exponent is eventually nonzero and bounded by that factor's own width.
A gcd comparable to this width infinitely often fixes a reduced signed pair on a subsequence, contradicting (2).
The Euler derivatives of orders zero through the number of terms minus one give a Vandermonde matrix, bounding multiplicities.
Thus for each noncyclotomic factor the torsion multiplicity is \(o(w_n)\), also for bounded widths.
All remaining roots persist and are simple by coprimality after nontorsion specialization and the original pole hypothesis.
Hence \(w_n\le 2Cd_n\) eventually for each noncyclotomic factor.
Additivity gives the same order bound on its geometric factors.
The marked factor occurs just once and specializes simply.
A single primitive direction would already give a power equal to a fixed \(\beta\) or \(\beta^{-1}\), so the remaining case has support differences of rank at least two.

The two bounded-ratio lattices, first for \(d_n\) and later for \(M_n\), are saturated by their definitions after countable diagonal extraction.
Every nonzero difference in the quotient by the slow lattice dominates \(d_n\) in absolute value and has a stabilized sign.
The induced order is additive and independent of the chosen lifts.
Removing monomial units puts each slow factor in \(Y\) and permits a positive orientation for every fast binomial.
The endpoint comparisons now give the numerator range stated after (4).
It follows that each surviving \(Z\) exponent lies between zero and the sum of the fast \(Z\) exponents in this order.

In (5) the second term is regular at the marked pole by (3) and infinite order.
Consequently \(U_I\) cannot be zero modulo \(G\).
Adding \(GJ\) to \(U_I\) subtracts \(J D_{I_0\setminus I}\) from \(R_I\), while division as in (6) adds this product to \(R_I\).
These identities hold with repeated factors counted separately.
The coefficient ring modulo \(G\) is a domain, so the two extreme terms of a product survive, including both ends of a fast binomial.
After dropping coefficients zero modulo \(G\), the interval for \(U'\) therefore shortens by exactly the removed upper exponent.
All exponents in the first fraction have pairings \(O(M_n)\) at the greatest remaining scale, since \(\sum_{i\in I} M_{i,n}\le |I|M_n\) and the slow errors are \(O(d_n)\).
This imposes no such bound on the second fraction.
The empty initial or terminal index set leaves only slow numerator terms in the first fraction.

### Projection and avoidance

For a fixed \(b\) the grid average of its monomial is zero unless \(M_n\mid b\cdot u_n\), in which case it is \(\omega^{(b\cdot u_n)/M_n}\).
Both tests stabilize on a diagonal subsequence since the phase takes finitely many values.
The eventual divisibilities form a subgroup with this phase as a character.
Its finite generating equations hold exactly on the mapped grids on one tail.
Diagonal coordinates give the torsion translates and Haar monomial integrals, including the finite component group when the subgroup is unsaturated.
Finite Fourier approximation gives convergence for every fixed continuous test, with multiplicity before mapping.
The finite coordinates use ordinary finite Fourier sums and the free ones use product Fejér approximation.

Inside \(\Lambda\) the divisible vectors have bounded integral quotients.
Recurrence of a single quotient \(k\) forces \(b=ka\) by (2), giving precisely the equations of \(\mathcal L\) upon projection.
Primitivity makes \(\mathcal L\) connected.
The projected probability has full support there, so compactness gives surjectivity.
The image of the identity component is a closed finite-index subgroup of the connected target group and must equal it.
Thus every component projects onto \(\mathcal L\).
The character matrices have full target rank on the connected tori, also after further projection to the slow variables since \(a\) has a fast part.
This gives the necessary surjective differentials.

Among the factors of \(D_I\), precisely the copies of \(\mathbf X^a-\omega\) vanish identically on a component, by projection, the annihilator \(\mathbb Z a\), primitivity and positive orientation.
An earlier factor may vanish identically as well.
For a nonidentical vanishing condition whose character is nonconstant on the connected fiber group, the forbidden level has empty interior on every translate of that group in the fiber.
If the character kills the connected fiber group, its exponent is in the rational row span of the projection matrix in angular coordinates.
Clearing denominators and using torsion translates gives the powered condition on \(\mathcal L\).
A constant powered character makes the original character constant by connectedness.
Otherwise the exclusion uses \(b\notin\mathbb Z a\).
Only finitely many conditions arise.

Failure of (6) in the full ring implies failure already in the \(\Lambda\) coordinates.
Reduction by \(T^k-\omega Y^{-\gamma}\) works also for negative powers because its constant coefficient is a unit.
Some coefficient of the remainder of degree below \(k\) survives modulo \(G\).
At the slow coordinates of one sufficiently late marked point this coefficient and \(H\) are nonzero by (3).
The angular derivative along the specializing circle is nonzero by simplicity.
For exclusions independent of \(Z'\), the exponent \(k\delta-l\gamma\) cannot vanish, since primitivity would give \(b\in\mathbb Z a\).
The finitely many resulting slow characters are nontorsion at this same point by (2).
Thus all \(k\) possible roots in \(T\) avoid those exclusions, and at least one root leaves a nonzero polynomial in \(Z'\).
The remaining forbidden levels and the zero set of that polynomial have empty interior on the free torus, with just the nonzero constant test when it is a point.
Avoidance on the fiber then gives (7) with nonzero differential.
The chosen point need not be sampled.

On the unit torus \(G^\dagger=\overline G\) pointwise.
Its vanishing along the marked sequence and (3) force association by irreducibility.
The multiplying unit has modulus one, as seen anywhere \(G\ne0\).
A local square root \(q\) of this unit satisfies \(\overline{qG}=qG\) and preserves the nonzero differential at the zero.

### Collisions, limits and division

On the selected neighborhood off \(G=0\), the \(e\) identical factors in the first term each give \(\omega(\exp w-1)\).
This yields exactly (8) at order \(-e\).
In the second term every binomial vanishing on the component gives \(\omega_i(\exp(M_{i,n}w/M_n)-1)\), with a nonzero linear coefficient for each \(n\).
The inverse series of each such factor has scalar coefficients and starts at order \(-1\).
All other denominators there, including \(H\), are bounded away from zero on a smaller closed box meeting \(G=0\).
Only a fixed finite number of orders is needed to extract the coefficient, bounded by the total number of binomials.
Ordinary inversion at nonzero values uses fixed monomials and fixed powers of these denominators, multiplied by scalars depending on \(n\).
This gives a single finite-dimensional space of continuous restrictions for \(g_n\) across the zero of \(G\), even if some ratios \(M_{i,n}/M_n\) diverge.

At order \(-e\) the sum is zero for \(e>1\) by simplicity of the original poles.
For \(e=1\) it is \(M_n r_\zeta(F_n)\) since \(dz/dw=\zeta/M_n\) at zero, including zero contribution at regular points.
The \(M_n\) original roots are distinct torsion points even if some images agree.
Averaging cancels the scale exactly and (1) gives (9) after taking the absolute value of the sum.
No bound on either fraction separately has been used.

Unbounded supremum norms on the closed box would give, after normalization and selection, a uniform limit of norm one in the restricted finite-dimensional space.
For each fixed cutoff away from the zero set the normalized \(f\) tends uniformly to zero on its support.
The normalized right side of (9) tends to zero.
Grid convergence for the fixed limiting test and uniform convergence on its support force the limit to vanish throughout the open box off the zero set by full support.
This set is dense in the closure by the nonzero coordinate derivative, contradicting norm one.
Thus a further subsequence gives a bounded continuous limit \(g\) for the unscaled \(g_n\).

The same argument for fixed cutoffs now gives the integral bound \(B\) for \(\psi|f+g|\).
The cutoff products extend continuously by zero, and the stated distance cutoffs increase to one on the open box off \(G=0\) with each support compactly inside it.
Monotone convergence gives absolute integrability there.
On a smaller box with opposing face signs every parallel segment crosses the zero of the real representative.
Bounded slope and the nonvanishing numerator in (8) give a lower bound for \(|f|\) by a positive constant times reciprocal distance to the crossing along the segment.
Deleting that one point still leaves infinite integral.
Tonelli on nonnegative Borel functions in angular coordinates, or the single segment in dimension one, gives divergence on a component of positive mass.
Bounded \(g\) cannot change this conclusion.
This proves (6) at the chosen scale.
There are only \(|I_0|\) removals, so successive extractions preserve the contradiction sequence and require no uniform choice of box across scales.

### The remaining height argument

At the marked pole, \(z(d/dz)G(z^{u_n})=(\partial_{u_n}G)(z^{u_n})\), giving the sign and normalization in (10).
The support enlarged before collecting the product \(H\partial_{u_n}G\) is fixed and slow.
Every corresponding monomial value has height bounded by \(O(d_n)h(\xi_n)=O(1)\).
The coefficient field \(E_n\) has degree at most the fixed coefficient field degree times \(B\).
It need not be contained in \(\mathbb Q(\xi_n)\).
The relative power basis in \(E_n(\xi_n)\) gives a Vandermonde matrix of full rank on applying the embeddings fixing \(E_n\).
Consequently an invertible row minor computes all expansion coefficients in a maximal independent sublist.
The determinant orders are bounded by the fixed support size, their entries are conjugates of bounded height, and the ratios belong to \(E_n\) by the choice of sublist.
The height inequalities and coefficient finiteness give a finite choice of relation bases, including the choice of independent columns.
Only the resulting fixed basis polynomials on a subsequence are tested by (3).
Their varying linear combination (10) is therefore divisible by \(G\), with no height bound on the residue or the entries of \(u_n\).

The retained \(u_n\) span over \(\mathbb Q\) by (2), hence also after scalar extension.
The classes of the derivatives multiplied by \([H]\) span the line through \([U_\varnothing]\ne0\) since all marked residues are nonzero.
Multiplication by \([H]\) is injective in the domain.
A nonzero derivative divisible by \(G\) has quotient of zero width in every coordinate by support containment and additivity.
A translation carrying the finite support into itself is zero.
Thus the derivative kernel, including the zero derivatives, is exactly the annihilator of the support differences.
Rank one contradicts the remaining case.
Conjugation closes the resulting finite set with no change in the powering exponent.
When every positive power preserves degree, the degrees in that set bound \(d\), and the original measure bound gives finiteness of the poles.

### Arbitrary disk corrections and the scope of the obstruction

The Poisson probabilities and boundary point masses form a measurable kernel preserving \(z^l\) for \(l\ge0\), including mass at \(l=0\).
Averaging against a finite complex measure contracts total variation.
Clearing \(w\) by \(M\) gives bilateral integer traces because \(\alpha\) is a unit.
The shift of their \(d\)-tuples is invertible modulo \(M\) by the two unit end coefficients of \(P\), giving periodic residues even for \(M=1\).

The general lemma in v190 needs no condition on reduction at a prime.
For the atomless part the Cesàro geometric kernel is bounded by one and tends to zero off the diagonal, which has product variation zero.
Dominated convergence against this finite product variation gives the vanishing mean square.
The exceptional indices at each fixed tolerance have density zero by the mean square bound.
The atomic moments are uniformly approximated by finite trigonometric sums.
Their almost periods within the residue period lattice have bounded gaps by compactness, so translates of each bilateral index meet the good nonnegative indices.
Closedness of the integers gives the congruence for the atomic moments alone.
They lie in \(M^{-1}\mathbb Z\), so a uniform almost period of accuracy below \(1/M\) gives an exact period.
For an exact period \(Q\), every bilateral moment of \((z^Q-1)d\beta\) vanishes, where \(\beta\) is the atomic part.
Fourier uniqueness gives support on the \(Q\)-th roots of unity, allowing the empty support.
The retained variation is at most \(B\).
No uniform bound on the period or on \(M\) is needed.

All \(d\) conjugates are distinct and nontorsion, and every conjugate of \(w\) is nonzero.
Thus the displayed sum has exactly \(d\) nontorsion poles, integral Taylor coefficients and value zero at infinity.
In v201 the disk part and reflected exterior terms have combined input variation at most \(2B\).
At radii avoiding the finitely many pole moduli the constant and at most eight positive pieces give the logarithmic mean bound by the square-root mean estimate and concavity.
The interior pole cost is at most \(m(P)\le B\).
One can therefore take
\[
 H_*=B+2\log\big(1+(1+8\sqrt2)\sqrt{2B}\big)
\]
in v201 (2), independently of every torsion field.

The Blaschke cancellation and Poisson majorant yield real coefficient pairs by symmetry of the integral germ.
Their limiting combined squared sum is at most two by the finite partial sums and the denominator constant is at least \(c=e^{-H_*}\).
The product identity passes coefficientwise.
The first nonzero integer coefficient gives separation \(c\).
In v199 rounding at \(c/4\) gives the two entropy bounds from the second and fourth moments and \(v\log(1+1/v)\le1\) for \(v>0\), with deterministic output at zero.
The digit bound precedes the energy tolerance and the shift bound precedes the next threshold.
The sumset has size at most \(3|S|/2\), and the intermediate band contributes at most \(\epsilon |S|\) in squared weights outside it.
Thus (5) of v199 gives a strict entropy deficit without independence of the output coordinates.
The collision costs at most \(c/4\) per coefficient and restoring the two tails costs less than \(c/2\).
Separation gives \(FX+Y=0\) with both integer polynomials nonzero since \(F\ne0\).
Their lengths depend only on \(H_*\).
This establishes the presentation before reduction, without invoking v217's bounded-degree hypothesis for the torsion weights.

At \(1/(\sigma\alpha)\) the normalized residue is \(-\sigma w\), and at \(1/\eta\) it is \(-c_\eta\).
Hence (1) applies with \(C=1\), the given \(B\) and a length bound depending only on \(B\).
Conjugation and inversion give the power conclusion for \(\alpha\), including rational \(w\ne0\) at cost \(d|w|\).
The reciprocals of the poles of \(1/(1-2z^m)\) have degree \(m\) by Eisenstein at two for \(t^m-2\).
This example illustrates the limitation of a power conclusion alone and has no circle pole.

For a strict record in the stated range, minimality excludes a zero root and \(M(P)<2\) forces both end coefficients to have modulus one.
A proper factorization would give a lower-degree positive competitor, so the record is the minimal polynomial of a unit.
If \(L'=\mathbb Q(\alpha^n)\subsetneq K\), extensions of each embedding of \(L'\) give a common modulus on \(\alpha\).
For \(\gamma=N_{K/L'}(\alpha)\) this gives \(m(P)=[L':\mathbb Q(\gamma)]m(\gamma)\), contradicting strict minimality with a lower-degree positive competitor even at equality.
Mixed spectrum supplies the circle conjugate.
Thus on any such sequence of degrees tending to infinity, for every fixed \(B\) only finitely many indices admit **any** \(w,\nu\) satisfying all the bounds and (11).
The exact negation of a uniform bound for these trace representations on a specified family requires, for every \(B\), a member for which no \(w,\nu\) meet all the bounds and (11).
The stronger eventual obstruction here is conditional on the indicated sequence and establishes no existence of that sequence.
The argument uses the full quotient and, for (11), the full minimal polynomial and actual moments.
It assumes no detection from deficient rational linear observations.
Neither alternative of the unrestricted Lehmer contract follows.

### Source and review limits

I found the evidence sufficient for the uses below.
I checked the BMZ07 and Eve99 statements, the lattice and polynomial ring references, the product kernel, the height inequalities and the measure-theory statements at the indicated passages.
I used the existing source inspections for the other conventions and attributions.
I accept the external statements at the stated hypothesis and applicability depth without a new audit of the general source proofs.
R1940's Wiener attribution is now present in v190 and CEF19 is registered.
R1477's normalization attribution is now present in v201 and the short relation precedes that step.

The pre-assessment texts of C934 v14 and C917 v224 reproduce the respective R1950 and R1935 digests.
Omitting only the repeated simple-pole phrase in the opening of v217 and only the later BR10 attribution line in v201 recovers the respective R1962 and R1477 candidate digests in memory.
The current full v199 matches the digest in R1938.
Its pre-assessment text differs from R1473's earlier digest, so I checked the current reasoning through the collision directly and compared only the corresponding arguments.
The earlier reviews supply no verdict on the new division or on (11) in v219.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Marked pole](../../claims/Yin_C_G0147_v219.md#statement) | Definition of normalized residue, all hypotheses in (1), uniform finite set, conjugates and the degree-preserving conclusion. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0147_v219.md#setup) | Enumeration, height, (2), widths with multiplicity, persistence, the marked factor, (3) and the rank-one alternative. |
| [Finding](#finding) | [Exponent scales](../../claims/Yin_C_G0147_v219.md#scales) | Subsequences, slow lattice, orientations, (4)–(6), both numerator updates, ordered extrema and the empty index set. |
| [Finding](#finding) | [Limiting coset](../../claims/Yin_C_G0147_v219.md#grid) | Greatest remaining exponent, saturated intermediate lattice, torsion phases, multiplicities, projected Haar measure, every component and differentials. |
| [Finding](#finding) | [Regular point](../../claims/Yin_C_G0147_v219.md#regular) | Failure of division, current and earlier binomials, powered exclusions, Laurent remainder, all branches, fiber avoidance, (7) and local real phase. |
| [Finding](#finding) | [Laurent coefficients](../../claims/Yin_C_G0147_v219.md#principal) | Local parameter, (8), arbitrary earlier scales, repeated and coincident factors, regular samples, residue normalization and (9). |
| [Finding](#finding) | [Limit and contradiction](../../claims/Yin_C_G0147_v219.md#integral) | Restricted function space, normalized subsequence, fixed cutoffs, monotone limit, transverse divergence and finite repetition of (6). |
| [Finding](#finding) | [Last residue](../../claims/Yin_C_G0147_v219.md#residue) | Euler derivative, (10), enlarged support, relative embeddings, height and degree bounds, fixed relations, derivative rank and finiteness. |
| [Finding](#finding) | [Disk correction](../../claims/Yin_C_G0147_v219.md#traces) | Full implication under (11), complex measures, rational weights, short presentation, conjugates, mixed records and the degree example. |
| [Finding](#finding) | [Sources and scope](../../claims/Yin_C_G0147_v219.md#origin) | Earlier arguments and reviews, change of grid, full arithmetic inputs and limitations for G0001. |
| [Finding](#finding) | [C147 v217 selection](../../claims/Yin_C_G0147_v217.md#decision-short-quotient-residues) | Earlier theorem, selected argument and R1962 with the opening clarification. |
| [Finding](#finding) | [Earlier theorem](../../claims/Yin_C_G0147_v217.md#statement) | All-pole degree hypothesis, simple poles, normalized residues and finite-list conclusion for comparison. |
| [Finding](#finding) | [Laurent presentation](../../claims/Yin_C_G0147_v217.md#limit) | Fixed slots, free quotient, Laurent gcd, geometric coprimality, endpoints and widths under exact noncollision. |
| [Finding](#finding) | [Vanishing blocks](../../claims/Yin_C_G0147_v217.md#point) | Minimal blocks and normalized ratios for fixed complex coefficients only. |
| [Finding](#finding) | [Nontorsion zeros](../../claims/Yin_C_G0147_v217.md#nontorsion) | Gcd estimate using each factor's width, multiplicity, codimension, bounded character and persistence as simple poles. |
| [Finding](#finding) | [Relation spaces](../../claims/Yin_C_G0147_v217.md#planes) | Relative embedding rank, minor ratios and fixed bases with the larger coefficient field checked in v219. |
| [Finding](#finding) | [Derivative rank](../../claims/Yin_C_G0147_v217.md#direction) | Spanning, injective cofactor multiplication, support containment and the primitive direction only. |
| [Finding](#finding) | [Moment comparison](../../claims/Yin_C_G0147_v217.md#moments) | Normalized residues, characteristic and integer lengths before reduction, and the example with the \(m\)-th roots of two. |
| [Finding](#finding) | [Earlier scope](../../claims/Yin_C_G0147_v217.md#origin) | Use of the short pair in v201 and the geometric field convention only. |
| [Finding](#finding) | [Polynomial rings](../../claims/Yin_C_G0934_v13.md#proof) | Laurent localization, rational residuals and geometric intersection only. |
| [Finding](#finding) | [Untwisted character](../../claims/Yin_C_G0345_v236.md#source) | Theorem 4.1 on fixed algebraic components with all twisting factors one. |
| [Finding](#finding) | [Geometric coprimality](../../claims/Yin_C_G0345_v236.md#descent) | Galois normalization, absence of common hypersurfaces and the rank-one exception. |
| [Finding](#finding) | [C934 v14 selection](../../claims/Yin_C_G0934_v14.md#decision-mixed-grids) | Earlier two-limit argument and R1950. |
| [Finding](#finding) | [Rotating grid](../../claims/Yin_C_G0934_v14.md#statement) | Mixed input and the comparison with the earlier grid only. |
| [Finding](#finding) | [Relations and limits](../../claims/Yin_C_G0934_v14.md#limits) | Diagonal lattice reduction, annihilators, finite components, exact inclusion and monomial proof of (8). |
| [Finding](#finding) | [Local real representative](../../claims/Yin_C_G0934_v14.md#integrability) | Square root of the phase and divergence on transverse segments, checked on the new coset. |
| [Finding](#finding) | [Uniform approximation](../../claims/Yin_C_G0934_v7.md#energy) | Fixed finite product kernels, unit mass and concentration only. |
| [Finding](#finding) | [Absolute heights](../../claims/Yin_C_G0933_v4.md#weights) | Extension of fields, scalar height and elementary inequalities before the external inequality. |
| [Finding](#finding) | [Circle measure](../../claims/Yin_C_G0917_v224.md#kernel) | Borel probability kernels for disk points, boundary atoms, moment preservation and variation contraction. |
| [Finding](#finding) | [C147 v190 selection](../../claims/Yin_C_G0147_v190.md#decision-torsion-corrections-for-divided-traces) | The general atomic lemma and the selection of R1464. |
| [Finding](#finding) | [Atomic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | Bilateral residues for arbitrary positive modulus, one-sided integrality, atomless mean square, almost periods and finite torsion support. |
| [Finding](#finding) | [C147 v201 selection](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Choice of transform, meromorphic argument, rounding inputs and R1477. |
| [Finding](#finding) | [Moment hypotheses](../../claims/Yin_C_G0147_v201.md#moments) | Exterior and disk decomposition and the variation convention only. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0147_v201.md#transform) | Admissible radii, reflection, complex variation, half-power mean and logarithmic pole sum. |
| [Finding](#finding) | [Short integer presentation](../../claims/Yin_C_G0147_v201.md#poles) | Hypothesis (2), analytic pair, limiting energy, first surviving coefficient and exact relation before normalization. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Supporting proof of the short pair and earlier review selection. |
| [Finding](#finding) | [Lengths](../../claims/Yin_C_G0147_v199.md#height) | Unreduced pair convention and statement of (2). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Real square-summable pair and first surviving integer coefficient criterion as used in v201. |
| [Finding](#finding) | [Digit entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding, both moment bounds, zero variance and order of choices in (4)–(5). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform cardinality, recursion (6)–(7) and disjoint energy bands. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy, restoration error, nonzero differences and both length bounds. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), all integer competitors, unit and irreducibility conditions and norm contradiction for a degree drop. |
| [Finding](#finding) | [Norm formula](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding multiplicities, unit preservation and the unnormalized identity (17)–(18). |
| [Finding](#finding) | [Mixed spectrum](../../claims/Yin_C_G0917_v225.md#statement) | Definition requiring a unit-circle conjugate for a positive-measure irreducible unit polynomial. |
| [Finding](#finding) | [Observation threshold](../../claims/Yin_C_G0910_v16.md#statement) | Degree-preserving reciprocal domain and the rank limitation as a comparison only. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | Independent reciprocal coefficients and combined rank of rational affine data. |
| [Finding](#finding) | [Subsequent tests](../../claims/Yin_C_G0910_v16.md#filters) | Distinction between a function of deficient data and a calculation on the full polynomial. |
| [Finding](#finding) | [C934 v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Selection of the Laurent factorization proof and R1951 only. |
| [Finding](#finding) | [C345 v236 selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Selected bounded-character input and R562 v236. |
| [Finding](#finding) | [C934 v7 selection](../../claims/Yin_C_G0934_v7.md#decision-finite-quadratic-minima) | Selection containing the product approximation and R1939. |
| [Finding](#finding) | [C933 v4 selection](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Identification of the height conventions and R1818 only. |
| [Finding](#finding) | [C917 v224 selection](../../claims/Yin_C_G0917_v224.md#decision-finite-angle-moments) | Identification of the measure reduction and R1935. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Identification of the record argument and R1890. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Identification of norm descent and the self-review in R515. |
| [Finding](#finding) | [C917 v225 selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Mixed terminology and location of R1940. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rank comparison and R1668 only. |
| [Finding](#finding) | [R1962](Yin_R_G1962_v1.md#finding) | Earlier independent inspection of specialization, both width regimes, relative embeddings, derivative rank and moments in v217. |
| [Finding](#finding) | [R1950](Yin_R_G1950_v1.md#finding) | Independent check of the lattice, character averages, real phase, transverse integral and source locators in C934 v14. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Geometric coprimality after Laurent gcd removal in C934 v13. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent inspection of C345 v236 on geometric components and untwisted specialization. |
| [Finding](#finding) | [Field convention](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Algebraic field of definition and dependence of the bound only on the fixed variety. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Fixed-dimensional product approximation and the limitation of the preliminary Fubini display. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Field extension and scalar height conventions only. |
| [Finding](#finding) | [R1935](Yin_R_G1935_v1.md#finding) | Poisson averaging of complex measures including the zeroth moment. |
| [Finding](#finding) | [R1464](Yin_R_G1464_v1.md#finding) | Independent general atomic reduction in v190, including the bilateral extension. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Mixed convention, scope of periodic residues and applicability of the atomic reduction. |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | Recorded inspection of CEF19, arXiv v6, Theorem 1.1 on p. 1, one-sided moments and endpoint shift. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent transfer through the short relation, transform estimate and scope of the later normalization credit. |
| [Finding](#finding) | [Meromorphic transfer](Yin_R_G1477_v1.md#uniform-length-of-the-exact-relation) | Use of the rounding argument with real limiting pairs and the new separation test. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Corresponding entropy and shift calculations only, subject to the digest qualification above. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Matching full v199 digest and direct check through both nonzero differences. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict record argument and degree preservation from the relative norm. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed norm and embedding calculation in C231 only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rank convention and restriction to processing the same data, for comparison. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Smy08 v2, primitive minimum, Jensen identity, leading coefficient, absolute height and bounded-degree finiteness. |
| [Finding](#finding) | [BMZ07 edition](../literature/BMZ07/readme.md#yins-source-edition) | Published text and printed page correspondence. |
| [Finding](#finding) | [Bounded character](../../literature/pdf/BMZ07.pdf#page=20) | Published Theorem 4.1 on pp. 20–21 and the field convention on p. 2, checked directly. |
| [Finding](#finding) | [Homogeneous equations](../literature/Eve99/Yin_U001.md#eve99-u001) | Nondegeneracy and normalization by a common torsion scalar for fixed nonzero coefficients. |
| [Finding](#finding) | [Eve99](../../literature/pdf/Eve99.pdf#page=2) | Author manuscript pp. 2–3, unnumbered theorem and (2.1), checked directly. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, rational irreducibility and integrality on pp. 3 and 6–7. |
| [Finding](#finding) | [Gauss and factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content and polynomial unique factorization before localization. |
| [Finding](#finding) | [Lattice attribution](../../literature/pdf/Hun74.pdf#page=99) | II.1.6, pp. 73–74, subgroup basis for a finite-rank free abelian group. |
| [Finding](#finding) | [Tao10 edition](../literature/Tao10/readme.md#edition) | Author notes of 28 March 2010 and the retained HTML. |
| [Finding](#finding) | [Fejér kernel](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | Product and convolution in the proof of Proposition 9, with only qualitative convergence used here. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary edition and printed page correspondence. |
| [Finding](#finding) | [Monotone convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Theorem 1.4.44, p. 107, increasing nonnegative measurable cutoff products. |
| [Finding](#finding) | [Dominated convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Theorem 1.4.49, p. 111, geometric kernels bounded by one for the atomless estimate. |
| [Finding](#finding) | [Product measures](../literature/Tao11/Yin_U001.md#fubini) | Both orders for nonnegative Borel functions, independent of the display in Theorem 1.7.21. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, pp. 200–201, nonnegative sections in a finite angular box. |
| [Finding](#finding) | [PM26b edition](../literature/PM26b/readme.md#edition) | Preprint 2612.01833v1 and page correspondence. |
| [Finding](#finding) | [Height inequalities](../../literature/pdf/PM26b.pdf#page=8) | Lemma 2.1 on pp. 8–9, normalized heights under conjugation, powers, inversion, products and sums via differences. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Theorem 4.1, pp. 3–4, for the reciprocal pole example at two. |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | BMZ07, Eve99, Bel17, Hun74, Smy08, Tao10, Tao11, PM26b, Con26d and CEF19, including the registered Wiener citation. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active unrestricted objective and selected contract for scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted degree and limits of a test of one representation. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Two alternatives for the total measure of all nonzero integer polynomials, for scope comparison. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract, for scope only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, single marked pole question and requirement to use the full arithmetic input. |
