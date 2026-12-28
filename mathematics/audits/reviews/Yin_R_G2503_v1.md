---
author: Yin
---

# Independent review of sparse displacements and return costs in C933 v206

## Finding

At 2026-12-28T12:10 UTC I found no mathematical gap in [C933 v206](../../claims/Yin_C_G0933_v206.md#statement), including (1)–(15) and the concluding ranges of divergence.
The necessary bound (2) holds for every law of finite moment at the stated parameters.
The divergence argument concerns the specified uniform choices with \(K\ge2\).
It leaves open the existence of other laws above the threshold.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in developing or repairing the proof.
I received the assigned candidate, digest, scope and startup facts and checked all 393 lines before assessment, 25,470 bytes with SHA-256 `284C3F4EE1727562CB2501C86106CC1030B2A6F6D652DEDD58692390F92816DA`.
I formed and reported my first findings from the candidate and the mathematical passages of its inputs before consulting their decisions, earlier findings or source records.
I used no development dialogue, draft, strategy or author defense.

### Integral differences and contacts

Irreducibility and positive measure exclude real neutral roots, and the unit norm gives nonempty expanding and contracting groups.
The Vandermonde map sends a conjugate pair to two real dimensions and intertwines the real shift with the diagonal action in both directions.
Traces of integral powers give \(R\subset\Lambda\), and both lattices have full rank.
Clearing the finite index and taking norms gives the product lower bound \(m^{-d}\) on nonzero differences in \(\Lambda\).
Rescaling a box therefore gives the stated packing bound, including the minimum volume required for a nonzero label.

For the translated count, the half-sized multiplier body has volume independent of the ratios of the radii and strictly above the covolume after increasing the constant.
Every coordinate of a nonzero multiplier is nonzero.
Multiplication by it sends the power basis to a basis of a finite-index sublattice whose cells have diameter \(O_P(W^{-1/d})\) in the rescaled coordinates.
The relative volume of the boundary layer is of this order even for complex disks.
Summing the coset bounds replaces the sublattice covolume by the covolume of \(R\), uniformly in the center.

With the same law on every increasing window, v202 (10) applies by monotonicity of the moment.
Its summable sequence bounds the expected fraction of noncontacts by \(O(k^{-3/2})\) after summing over the \(d\) shifted phases.
Consequently these fractions tend to zero almost surely on both tails.
For a nonzero label, the product of its coordinate bounds is \(O_P(e^{\mu n}\delta^d)\), giving (3) and \(n\gg_P\log N\).
For equal labels, transport the difference of the starting lifts forward on \(S,C\) and that of the ending lifts backward on \(U\).
The resulting \(O_P(\delta)\) phase bound gives both parts of (4), since loss of intersection length is at most the translation distance even at \(b=1/2\).

For (5) the perturbed starting and ending lifts remain in the centered chart.
A common torus point would determine both lifts and hence the same label.
The boxes therefore inject disjointly, and the sum of the phase perturbations is bounded by geometric series and \(n(a/n)\) on the neutral group.
Their volumes supply \(n^{-s}e^{-\mu n}\) up to constants, canceling the exponential loss in the integral of the weight.
Assigning each sample to its first selected label gives disjoint classes whose Cartesian squares are disjoint, as required in (6).
For the first bad event the number of starts and the cost allowance contribute \(O(N^d)\), leaving \(N^d\delta^d=k^{3d}\) before the exponential tail.
For the second, \(N^{-1}\) pays for all starts and (5) leaves only \(O(n^s)\) before that tail.
The errors in (4) are absorbed uniformly at each fixed positive tolerance.
Both square roots are summable, so countably many tolerances give the simultaneous bounds (7).
The coefficients \(1,d-1\) cancel the logarithms exactly and leave \(dt-(d-1)\tau>0\) for \(t>\tau\).

If all consecutive late contacts on both tails had zero difference, the endpoint estimate would hold between them.
In each dyadic overlap the finer scale has contacts and its tolerance is eventually smaller.
Thus the covered intervals extend to both infinities with phases tending to zero.
The exact real recurrence then holds on each tail and excludes the neutral modes there, giving exponential decay.
In v199 the absolutely summable lift gives an integral Laurent polynomial after applying \(P\) to the shift.
Evaluation at a circle root forces divisibility by \(P\), and monicity of \(P\) gives integral coefficients in the Laurent quotient, forcing the centered phases to vanish.
This proves the assertion for nonzero samples.

### Random corrections and the upper bound

The inverse power sums over \(U\) cannot vanish at all sufficiently late times by invertibility of the corresponding Vandermonde matrix.
A sufficiently small nonzero sum has an integral multiple in the required interval.
The uniformly small later expanding terms preserve the separation at time zero.
The count in (8) is uniform in the past because \(W=e^{\mu(n-g)}e^{\mu g}\eta^s\) and the last two factors together lie between \(e^{\mu g_0}\) and \(e^{\mu(g_0+1)}\).
This also permits \(K=1\).
The choices are measurable on the countable lattice.

Subtracting each completed term changes phases by integers and leaves neutral residual at most \(\eta\) until the next correction.
The gaps have order \(N\) and the correction lengths have order \(k\) for fixed parameters.
The external tails in (9) are summable by \(\sum_k e^{-h'\sqrt{n_k}}<\infty\) and \(\sum_k N\eta<\infty\).
Only intervals from the same stage can overlap, with probability \(O(n/N)\) and length \(O(n)\).
This proves (1) for every fixed width.
An atom would contribute its squared mass times its entire clipped displacement sum, contradicting the circle-root exclusion and the separation at zero.

The triangular overlap \(H_b\) has absolutely summable nonnegative Fourier coefficients.
The same holds after exponentiation at nonnegative intensity, so phases from arbitrary offsets can only decrease the constant term relative to zero offsets.
Haar invariance gives (10) also at negative starting times.
After deleting one block, the stable expression on the right differs on the lattice by at most \(O_P(\eta+\eta_{k-1})\) per site.
The thickened boxes have volume comparable with \(e^{-\mu(l+r)}\).
At a common point the admissible original coordinates have product of radii \(e^{-\mu l}e^{\mu(n-r)}\eta^s=e^{\mu g}\eta^s\).
Its upper bound controls multiplicity and its lower bound controls normalization by the number of choices.
The two geometric sums bound total phase errors also when one side is empty.
Filling in the missing directions costs at most \(O_P(n^s)\) in density on each side, since \(V\) has fixed nonzero Jacobian and bounded multiplicity modulo one on bounded boxes.
These facts give (12), and each site occurs in \(K-1\) factors so Hölder gives the exponent \(t\) in (13).

Conditioning on the second sample leaves the first sample's starting time at each stage uniform given its past.
The replacement error on overlapping stages is summable by (9), uniformly in the later choices, so each bounding factor depends only on the past and present of the first sample.
The logarithm of the excess bound has leading coefficient \((K-1)sq_b(u)/\mu-1\) on \(\log N\), strictly negative under (11).
Finite iteration followed by monotone convergence is valid.
For \(K=1\) the coefficient is \(st/\mu-1\) with the direct bound.
For \(t<\mu\) one first fixes \(K\) with \(u<\mu\), then v202 (1) gives \(q_b(u)\to0\) at fixed \(P\).
The same law works at all sufficiently small widths, with no uniform bound on the moment asserted.

### Coincidences and the endpoint

For \(K\ge2\), reducing the expanding radii on the left or the contracting radii on the right leaves \(W'=e^{\mu(n-g-L)}e^{\mu g}\eta^s\ge e^{\mu\sqrt n}\), including \(K=2\).
In the original box the resulting cells have relative boundary loss \(O_P((W')^{-1/d})\).
The modified radii also cancel the phase growth up to \(L\) steps from the appropriate end, so replacing a lattice value by its cell integral incurs \(o(1)\) error after normalization at fixed \(b\).
For the right side this comparison uses the stable expression throughout each cell and the integer identity only at its lattice point.
On an interval or disk the growing real linear form averages the periodic function to \(1-b\) by integrating along parallel chords, uniformly in the offset.
Only bounded end segments at any fixed accuracy and \(O(\sqrt n)\) middle sites remain, giving (15) uniformly in the past.

Since \(\eta_{k-1}/\eta_k\) is bounded, one enlarged neutral box covers every history after the first stage.
The number of possible pairs \((\ell,z)\) is therefore \(O_P(NW)\).
Coincidence in one stage suffices for the lower bound on \(J\), with total error \(O_{P,b,t}(n(\eta_{k-1}+e^{-hN}))=o(1)\).
Cauchy–Schwarz bounds the sum of squared weighted probabilities below by the square of \(\mathbb E e^{tF_z/2}\) divided by the number of possibilities.
Jensen and (15) leave \((t(1-b)-\mu)n+(s-1)\log N+o(\log N)\) in the logarithm.
The second term still diverges at equality in (14) since \(s\ge2\).
Using \(n/\log N\to Ks/\mu\) gives the stated wider strict range and, for \(t=\mu\), the width condition \(b<(s-1)/(Ks)\) at each fixed \(K\ge2\).
For fixed \(c>1\) the condition \(c(1-b)\ge1\) eventually works for every such finite \(K\), even if chosen separately at each input.

### Inputs and scope

I checked the selected decisions and independent findings below after my initial calculation.
The preassessment texts of v136, v199 and v202 match the digests in their cited reviews.
I checked the fixed-input pressure argument through the residue spans, expansion loss and block cover in v202, with the length limit before decreasing the width.
For the shrinking comparison I used the accepted v136 critical estimate at its stated scope.
Convexity for the positive Fourier mixture in v199 gives \(p_b(\mu)\le p_P(\mu)=o(\mu)\).
Bounded degrees and bounded measure would allow only finitely many integer coefficient lists, so \(d\to\infty\).
Dividing (2) by \(d\mu\) in numerator and denominator leaves a numerator tending to zero and a denominator tending to \(c-1>0\), after taking the scale limit for each input.

I found the source evidence adequate for the uses here.
Fukshansky's *Geometric Number Theory*, §1.3, printed pages 10–11, gives the unit-lattice statements in Theorems 1.3.1–1.3.2 and the full-rank formulation in the paragraph on Problem 1.13.
I checked these passages and the strict volume argument for the compact symmetric product of intervals and disks.
The source and the multiplier argument in C345 v580 identify the method, with the translated estimate proved locally.
I did not re-audit the equality case of the volume criterion, the full proof chain of v136, unrelated conclusions of the inputs or the development history.
This finding concerns the intermediate Claim and makes no adoption or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sparse displacements](../../claims/Yin_C_G0933_v206.md#statement) | All hypotheses, (1)–(2), both tails, law and width quantifiers, shrinking comparison and order of limits. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0933_v206.md#coordinates) | Two lattices, norm separation, packing and uniform translated counts. |
| [Finding](#finding) | [Contacts](../../claims/Yin_C_G0933_v206.md#contacts) | Contact density, labels, both counts, (3)–(7), uniform exceptions and consecutive contacts. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0933_v206.md#construction) | Initial separation, conditional choices, (8)–(9), summability and absence of atoms for every positive integer K. |
| [Finding](#finding) | [Moment](../../claims/Yin_C_G0933_v206.md#moment) | Arbitrary offsets, deletion, multiplicity, (10)–(13), conditional iteration and both sufficient ranges. |
| [Finding](#finding) | [Coincidences](../../claims/Yin_C_G0933_v206.md#diagonal) | Both cell estimates, uniformity of (15), (14) including equality and the wider strict divergence range. |
| [Finding](#finding) | [Fixed pressure](../../claims/Yin_C_G0933_v202.md#statement) | Companion action, phases, kernel, Fourier positivity, supremum and fixed-input limit in (1). |
| [Finding](#finding) | [Residue spans](../../claims/Yin_C_G0933_v202.md#span) | Powers, progression spans and the positive-density implication. |
| [Finding](#finding) | [Expansion loss](../../claims/Yin_C_G0933_v202.md#loss) | Cyclic dimension average in (2). |
| [Finding](#finding) | [Cover](../../claims/Yin_C_G0933_v202.md#cover) | Block diameter, transport of constraints and covering cost in (3)–(5). |
| [Finding](#finding) | [Pressure limit](../../claims/Yin_C_G0933_v202.md#conclusion) | Concatenation, (6) and width choice at fixed input. |
| [Finding](#finding) | [Coupling](../../claims/Yin_C_G0933_v202.md#coupling) | Exclusions, intensity, overlap and moment in (7) on increasing windows. |
| [Finding](#finding) | [Thin laws](../../claims/Yin_C_G0933_v202.md#thin) | Pairwise summability in (10) for a constant sequence of laws and the atom argument. |
| [Finding](#finding) | [v202 decision](../../claims/Yin_C_G0933_v202.md#decision-fine-exclusions) | Adoption of the fixed-input limit and restrictions on laws. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G0933_v199.md#statement) | Haar normalization, single-frequency pressure and clipping convention. |
| [Finding](#finding) | [Fourier mixture](../../claims/Yin_C_G0933_v199.md#information) | Weights, harmonic averaging and (3). |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0933_v199.md#translation) | Divisibility and exclusion of summable displacements for irreducible inputs with a circle root. |
| [Finding](#finding) | [v199 decision](../../claims/Yin_C_G0933_v199.md#decision-random-exclusions) | Adoption of the mixture and translation arguments. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | First conclusion of (1) along shrinking monic inputs. |
| [Finding](#finding) | [Length limit](../../claims/Yin_C_G0933_v136.md#limits) | Final order of choices for the critical comparison. |
| [Finding](#finding) | [v136 decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Adopted scope and independent evidence for (1). |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G0345_v580.md#multipliers) | Constant-volume body and overlapping translates in the embedding space. |
| [Finding](#finding) | [v580 decision](../../claims/Yin_C_G0345_v580.md#decision-weighted-neutral-returns-reviewed) | Selected multiplier argument. |
| [Finding](#finding) | [R2499](Yin_R_G2499_v1.md#finding) | Independent finding and bindings for v202 (1), (7) and (10). |
| [Finding](#finding) | [R2492](Yin_R_G2492_v1.md#finding) | Independent evidence for v199 (3) and translation obstruction. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent evidence and quantifiers for v136 (1). |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Second independent finding and binding for v136 (1). |
| [Finding](#finding) | [R562 v717](Yin_R_G0562_v717.md#finding) | Prior independent coverage of the embedding volume calculation. |
| [Finding](#finding) | [Fuk19 edition](../literature/Fuk19/readme.md#edition) | Edition and locator of the volume criterion. |
| [Finding](#finding) | [Blichfeldt](../../literature/pdf/Fuk19.pdf#page=14) | Printed page 10, Theorem 1.3.1 and strict volume argument. |
| [Finding](#finding) | [Minkowski](../../literature/pdf/Fuk19.pdf#page=15) | Printed page 11, Theorem 1.3.2 and full-rank formulation by Problem 1.13. |
