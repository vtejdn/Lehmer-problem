---
author: Yin
---

# Signed dyadic translates and common pair relations in C933 v39

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T17:13 UTC I found the full [statement and proof of C933 v39](../../claims/Yin_C_G0933_v39.md#statement) mathematically supported.
This includes (1)–(4), the intermediate estimates (5)–(15), the overlapping relations and the applications to transpositions and restriction fibers.
The conductor tends to infinity at each fixed admissible polynomial before the measure tends to zero.
Under (3) the proportion of labels in pair relations valid across the whole vertex support tends to zero in this order of limits.
This obstruction supplies neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue, proposer discussion or defenses.
I received the task context, fixed path, digest and requested scope.
Before reading the candidate I verified SHA-256 `9D7126FB927D1B3E5FE0D835C04993FCCB72D328EF43A8FF97CC11AF55ACC814`.
This finding covers the 25,142 working bytes through line 425 before any decision append.
I read the applicable rules and task boundaries, then inspected the candidate, mathematical inputs and source passages.
I formed my first findings before consulting prior project verdicts and then compared the relevant decisions, findings and bindings with the uses below.
There was no `mathematics/erratum.md`.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Full observation and the circle comparison

Every embedding of the power field extends to the original field, and equality of degrees makes the extension unique.
Thus each powered conjugate occurs once.
Irreducibility and positive measure exclude torsion, so the inverse pairs are distinct and no evaluation on the grid vanishes.
The pairs give constant term one and the monic integral trace expansion by the recurrence for \(z^i+z^{-i}\) with the constant basis element included.
The root product gives \(m(F_e)=e\mu\) without any smallness condition.
Translation by one makes \(z^{N/2}+1\) Eisenstein at two since it reduces to \(z^{N/2}\) and has constant term two.
The nonreal primitive root has degree two over its real trace field, which therefore has degree \(D\) and embeddings indexed by odd residues modulo sign, including at \(N=8\).
As \(g<D\), the exact coordinates of \(Q_1(t_N)\) recover the entire polynomial at its original degree.
The rank in C910 v16 (2) is \(\min(g,\varphi(N)/2)=g\) with no prefix.
There is no inference of injectivity from the weights alone.

The distinct measures of \(F_4,F_8\) separate these irreducibles.
A common zero after the same substitution would map to a common zero before it.
Both degrees of the first reduced quotient equal \(dh\) and both degrees of the second equal \(dj\), unchanged on inversion.
For unequal indices this rules out either equality needed for a constant product, whose value at zero must be one.
For equal indices and a half turn, uniqueness of the reduced denominator normalized at zero would force \(F_4(-z)=F_4(z)\) or \(F_4(-z)=F_8(z)\).
In the first case opposite fourth powers give equal eighth powers of distinct conjugates.
The second case contradicts \(4\mu\ne8\mu\).
This use of the opposite-root argument needs no finite-grid stabilizer hypothesis.

All substituted roots are nonzero and nontorsion.
Thus some such zero or pole survives cancellation.
For either sign the two integer polynomials before cancellation have constant terms one and measure sum \(2(8+4)\mu=24\mu\), since both covering maps with their rotations preserve circle probability.
Common factors do not change this choice of the input sum.
For empty corrections C147 v211 excludes \(1+\|\log|\mathcal R|\|_1\le B\) with precisely \(L=\log(1/(24\mu))\).
The exclusion precedes centering and is uniform in both substitution degrees.
Twice the signed sum is \(\log|\mathcal R|\) almost everywhere, giving (5).

I checked this stronger intermediate conclusion through the contradiction in v211.
A finite product of the binomials would have only torsion zeros and poles in \(\mathbb C^\times\), so v210 has enough occupied indices and its first moment parameter satisfies \(1+\|\log|\mathcal R|\|_1\le B<L\) under the contrary hypothesis.
Writing \(X=L^{1/4}\), the two sieve cutoffs control the same interior list.
The additive energy extraction and small-shift smoothing have logarithmic covering cost \(O(\sqrt L+L/(\log L)^3)=o(L)\).
Rounding gives a nonzero periodic function on the interior interval, with period the gcd of the lifted shifts and progression length \(J\ge e^{L/40}\).
In the recovery identity all multiples of the squarefree order \(d'\) contribute together as \((d')^{-1}\Delta_{d'}u\).
The other complete periods cancel, and the long progression errors are uniform even at primes shared with the period.
The entropy bound controls the exceptional primes, leaving a contribution at least \(1/(2d')\) for each retained order.
The separated kernel sum costs \(1+O(e^{4X}/J)\).
Consequently the lower bound of order \(X/\log L\) contradicts the upper bound \(O(X/(\log L)^2)\) before any choice of center.

### Uniform passage to the odd grid

The \(2D=N/2\) odd residues count each trace twice.
Multiplying the root differences against \(z^{N/2}+1\) yields the absolute nonzero integer resultant in (6), bounded above by \(2^{2g}\exp(jN\mu/2)\).
Division of the logarithm by \(2D\) gives the stated interval for each \(\ell_j\).
Nonnegativity bounds the absolute difference by the larger upper bound, giving \(|\bar w|\le4\mu+(g/(2D))\log2\).
In the identity for \(\log\cosh w_b\) the subtracted average is nonnegative, and each circle product is bounded by \(2^d e^{8\mu}\).
Hence \(0\le H\le d\log2+8\mu\).

The negative parts of the two logarithms dominate their truncation errors even with circle zeros.
For fixed \(P,K\) the continuous truncations have convergent midpoint means.
Dropping the nonnegative untruncated means leaves \((8+4)\mu/2+\eta_K\) in (8).
Every odd multiplier permutes this grid, so the error for both terms together has upper limit at most \(12\mu+2\eta_K\), also for a moving minimizing pair of multiplier and sign.

The half-open intervals give a strict residual bound, and invertibility of \(a\) excludes a zero residual.
Since \(v_2(h_0)<v_2(N)\), the congruence gives \(v_2(j_0)=v_2(h_0)\).
After division both indices are odd and the reduced denominator \(q\) divides the removed power of two.
This gives \(q(h+|j|)\le M+N/M\le3\sqrt N\) and permits reindexing by \(h\).
For \(q=1,2\) the phase is constant on odd residues.
Evenness absorbs a negative \(j\) since twice the phase is integral.
At zero phase \(h=|j|\) would make \(a\) the identity modulo signs.
The midpoint errors are bounded by \(2\omega_K(3/\sqrt N)\), and restoring both circle logarithm differences costs at most \(2\eta_K\).

For \(q\ge4\) the even shift \(q/2\) permutes the odd residues before quotienting by signs.
The two displacements differ from zero and a half turn respectively by at most \(3/(2\sqrt N)\), since the reduced numerator is odd.
Subtraction cancels the first term up to continuity error and leaves the absolute antipodal difference for either sign.
The second argument again visits every odd residue since \(ah\) is odd.
The mean of the sum of the two absolute values in (11) is \(2S_K\), so (5) at \((h,j,\tau,\varepsilon)=(1,1,1/2,-1)\) leaves at least \((B-1)/4-\eta_K\) in the lower limit for this case.
For \(B>1\) both cases give the common weaker bound \((B-1)/4-2\eta_K\) uniformly.
Removing the grid truncations gives \(\liminf_N A_N\ge(B-1)/4-12\mu-4\eta_K\).
Now \(\eta_K\to0\) by integrability, giving the first inequality in (1).
The second requires \(3B/16\ge1/4+12\mu\), eventually true with an absolute threshold.

### Degree and energy on the constrained support

Changing the Walsh convention multiplies each coefficient by \((-1)^{|T|}\) and leaves the energy unchanged because v37 already uses \(2z_a-1\) in the exponent.
On the allowed vertices the extension product equals \(x_{[k]}\), which cancels the same factor in \(h\).
Off those vertices it vanishes.
In the extension of \(x_Su_T\) the pairs contributing even degrees recover \(S\) and the unpaired variables recover \(T\).
The top degree \(2|S|+k-|S|+|T|\) occurs with a nonzero coefficient and cannot cancel across inputs.
This proves (12) with no product assumption on \(h\).

The largest active unpaired size \(t\) bounds every slice degree, so all strict supersets of the chosen \(T\) vanish on every slice.
Integral interpolation in the bits gives a factor \(2^{m-t}\) in each unnormalized transform, since a bit monomial on \(I\) has every coefficient divisible by \(2^{m-|I|}\).
Thus \(f\) is integral and nonzero.
Repeating this on the paired signs gives \(2^{k-l}\) as a lower bound for the absolute coefficient at \(S\).
The joint coefficient at \((S,T)\) is this signed coefficient times \(2^{m-t}\), so \(t+l\le R(c)-k\).
The choices are common to all embeddings.

Under the normalized exponential weights the sign means are \(\tanh p_i\) and the standard deviations are \(1/\cosh p_i\).
Only supersets contribute after substitution into the centered product basis.
At a maximal index \(J\) the remaining coefficient is the unnormalized transform times \(2^{-n}\prod_{i\in J}(\cosh p_i)^{-1}\).
Squaring and restoring \(2^n\prod_i\cosh p_i\) gives (14), also trivially for a zero coefficient.
The first application contributes \(2^{m-2t}\) times \(f(x)^2\) and a product independent of \(x\).
Summing before taking logs avoids any logarithm of a zero slice, and permutation of each unpaired label yields (15).

A fixed nonzero integer entry of \(f\) gives \(E_f\ge-2k|\bar w|\) since \(\mathbb E_b W_i(b)=(1+\sigma_i)\bar w\).
The second coefficient estimate instead contributes \((k-2l)\log2+\sum_i H_i-2\sum_{i\in S}H_i\).
After averaging the bounds the penalty \(l\log2+\sum_{i\in S}H_i\) is at most \(2l(H+\log2)\) by \(\cosh(v\pm w)\le2\cosh v\cosh w\).
Now \(m-2t-2l\ge D-2R(c)\) and \(H+\log2>0\).
For each pair the multiplier \(a_i'/a_i\) is nonidentity, so \(H_i+\log2\ge\mathbb E_b|W_i(b)|\ge A_N\).
This proves both inequalities in (2) for every eligible level and measure, including \(k=0\) or \(m=0\) by the one-vertex empty cube convention.

### Limits and arithmetic implications

Under (3) the possible loss from \(D-2R(c)\) is bounded by \((D-2r_D)(H+\log2)\).
After division by \(D\) this tends to zero since \(0\le D-2r_D<2D^{2/3}+2\) and \(P\) is fixed.
The upper bound on \((k(c)/D)(A_N/2-|\bar w|)\) thus tends to \(\log2+\mu\), while \(A_N/2-|\bar w|\) has lower limit at least \(B/32-4\mu>0\) for sufficiently small \(\mu\).
The positive lower bound permits division on a tail uniformly over arrays.
The possible matching sizes form a finite set and the empty family contributes zero.
This gives (4), whose right side tends to zero as \(\mu\to0^+\).

Equality up to a fixed sign on the nonempty support is transitive.
Each class of size \(s\ge2\) supplies exactly \(\lfloor s/2\rfloor\) disjoint pairs and contains at most three times that many labels.
This controls the union even across overlapping constraints or restrictions from a common allowed set.
Antisymmetry forces the array to vanish at every fixed vertex of the corresponding transposition.
In one restriction step the opposite lifts multiply the two trace values to \((-1)^g Q_{2e}\) at the lower trace by the full power identity.
Iteration at \(e=4,8\) removes all signs in absolute value and gives the sum over the \(t\) lifts with no averaging factor.
Translation permutes the fibers through restriction, and a common sign on a fiber gives \(t/2\) pairs even if the sign varies with the vertex.
This identity needs no reconstruction at the lower conductor.
Pairings varying from vertex to vertex without common relations are outside the bound.

The strict minima include same-degree competitors.
The bounded-degree coefficient bound gives attainment, and below the strict Smy71 threshold the irreducible monic minimizers at small strict decreases are reciprocal.
A degree drop upon powering would give a lower-degree norm with positive total measure at most the record value because all extensions of a given embedding have the same modulus on the original root.
Thus genuine shrinking records of the indicated class would themselves witness the small-measure alternative.
The negation of v37 (9) requires one such sequence with only finitely many indices admitting unbounded successful levels.
Equivalently, for each sufficiently late record there must be a cutoff beyond which every dyadic level fails at least one test for every nonzero integer array, with the failed test allowed to vary.
With the distance test added, the earlier individual norm bound would require \(12(1-g/D)\mu D\log2\le7\mu D+g\log2\), impossible on a fixed-input tail since \(12\log2>7\).
Its fixed-input cutoffs supply no sequence.
The present obstruction uses only degree and energy and cannot rule out all choices or decide G0001.

### Source completeness and reuse

I found adequate provenance for the uses checked here.
I read Den09 v1, Section 1, p. 1 for probability and integrability, excluding its normalized-height sentence, and Smy08 v2, printed p. 322 for the total root product and Jensen identity including boundary zeros.
EPF26, PDF p. 8 identifies Dirichlet's method, with the strict residual proved locally.
I checked the May 2021 ODo14 passages below.
Proposition 8.13 treats identical laws and Exercises 8.24–8.25(b) address distinct biases.
The computation in (14) proves the needed version directly.

The v211 proof matches the 27,339-byte variant in R1527.
I reuse its checked inputs and the v210 review with their stated analytic and Sanders source limits.
Omitting only the definition label and adjacent spacing in v210 reproduces the working digest in R1526.
The current v208 and San20 unit match the updated inputs in R1517.
The proof bodies of C910 v16 and C933 v8, v9, v11 and v35–v37 match the respective findings below.
For C917 v42 I used the text identified in R1571 and checked the field calculation directly.
Removing only the added `ODo14` key and its separator from the v38 body reproduces the R1902 digest.
I used the earlier reviews only for their identified inputs.
The exact signed grid limit in v37 and the individual norm argument in v38 retain their recorded higher \(abc\) scope.
Neither that input nor square-class independence enters (1)–(4).
I did not re-audit the underlying external proofs or replay external verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed candidate](../../claims/Yin_C_G0933_v39.md) | Entire working revision identified above, including the opening comparison and the stated limits. |
| [Finding](#finding) | [Trace quotients](../../claims/Yin_C_G0933_v39.md#statement) | All hypotheses, power fields, normalization, rank, (1) and the full statement including the array subsection. |
| [Finding](#finding) | [Pair relations](../../claims/Yin_C_G0933_v39.md#pairs) | Common support, disjoint pairs, (2) at every level, (3), the maximum, (4) and the overlapping union. |
| [Finding](#finding) | [Circle comparison](../../claims/Yin_C_G0933_v39.md#proof) | Both signs and phases, unequal degrees, half turns, surviving divisor, measure sum and (5). |
| [Finding](#finding) | [Primitive grid](../../claims/Yin_C_G0933_v39.md#grid) | Resultant (6), means (7), truncation (8) and the two-term loss uniform in the multiplier. |
| [Finding](#finding) | [Odd multiplier](../../claims/Yin_C_G0933_v39.md#multipliers) | Strict approximation, common power of two, (9), reindexing, exceptional classes and (10). |
| [Finding](#finding) | [Half turn](../../claims/Yin_C_G0933_v39.md#displacement) | Permutation of odd residues, odd numerator, both signs in (11), uniform minimum and successive limits in (1). |
| [Finding](#finding) | [Walsh degree](../../claims/Yin_C_G0933_v39.md#degree) | Sign factor, unique monomials, (12), both integral transforms, common choices and (13). |
| [Finding](#finding) | [Weighted estimates](../../claims/Yin_C_G0933_v39.md#energy) | Arbitrary real biases, zero slices, empty cubes, (14)–(15), averaging and both inequalities in (2). |
| [Finding](#finding) | [Pairing bound](../../claims/Yin_C_G0933_v39.md#consequence) | Floor, eventual positivity, uniform maximum, (4), class sizes, common supports, transpositions and all dyadic fibers. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v39.md#scope) | Dependencies, attributions, two tests versus three, exact negation and limits for the Task. |
| [Finding](#finding) | [Trace conventions](../../claims/Yin_C_G0933_v36.md#arithmetic) | Full degrees, total measures, retained original polynomial and the earlier finite bound for comparison. |
| [Finding](#finding) | [Opposite roots](../../claims/Yin_C_G0933_v36.md#separation) | Evenness of the fourth power polynomial contradicts degree preservation at eight. |
| [Finding](#finding) | [Power traces](../../claims/Yin_C_G0933_v8.md#powers) | Inverse pairs, multiplicity one and triangular integral trace conversion only. |
| [Finding](#finding) | [Real trace field](../../claims/Yin_C_G0933_v9.md#proof) | Degree, inverse pairs and embeddings for every allowed conductor. |
| [Finding](#finding) | [Cyclotomic degree](../../claims/Yin_C_G0917_v42.md#field) | Half-conductor \(N/2\), translated polynomial and real subfield only. |
| [Finding](#finding) | [Original rank](../../claims/Yin_C_G0910_v16.md#rank) | Formula (2) with empty prefix, a single primitive orbit and joint trace coordinates. |
| [Finding](#finding) | [Moment hypotheses](../../claims/Yin_C_G0147_v211.md#statement) | Integer inputs with constant terms one, unreduced measure sum, empty corrections and a surviving nontorsion divisor. |
| [Finding](#finding) | [Uncentered hypothesis](../../claims/Yin_C_G0147_v211.md#inputs) | The exact threshold in (2), formal list and hypotheses for (3) at measure sum \(24\mu\). |
| [Finding](#finding) | [Extraction](../../claims/Yin_C_G0147_v211.md#energy) | Energy, subset size, sampling and finite algebra norm in the uncentered contradiction. |
| [Finding](#finding) | [Local regularity](../../claims/Yin_C_G0147_v211.md#smoothing) | Covering cost, scales and cardinality in (5)–(8) with the recorded source qualifications. |
| [Finding](#finding) | [Period](../../claims/Yin_C_G0147_v211.md#period) | Lifted gcd, nonzero rounding, progression errors and support size in (9)–(12). |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | All multiples in (14), uniform tail and progression costs, shared prime divisors and (13). |
| [Finding](#finding) | [Period divisors](../../claims/Yin_C_G0147_v211.md#fibers) | Conditional entropy, orthogonal projections and the lower bound (18). |
| [Finding](#finding) | [Contradiction](../../claims/Yin_C_G0147_v211.md#summation) | Reciprocal mass, separated kernels and exclusion of (2) before centering. |
| [Finding](#finding) | [Moment constant](../../claims/Yin_C_G0147_v211.md#conclusion) | Uniform exclusion at the start of this section, distinct from the final centered constant. |
| [Finding](#finding) | [Smooth prefix](../../claims/Yin_C_G0147_v210.md#statement) | Actual quotient, interior count, two cutoffs and uniform (1)–(3) with R1526 and R1527 coverage. |
| [Finding](#finding) | [Analytic setup](../../claims/Yin_C_G0147_v210.md#analytic) | Reflection, primitive and localized coefficient bounds used by the prefix. |
| [Finding](#finding) | [Hardy estimates](../../claims/Yin_C_G0147_v210.md#hardy) | Both exponent triples and germ agreement, retaining the reviewed Pau16 input. |
| [Finding](#finding) | [Prefix norms](../../claims/Yin_C_G0147_v210.md#prefix) | Absorption, cutoff and exceptional set with the reviewed PRW22 multiplier. |
| [Finding](#finding) | [Occupancy](../../claims/Yin_C_G0147_v210.md#occupancy) | One-sided damping, blocks and six halvings producing the interior count. |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G0147_v210.md#witnesses) | Interior taper and individual witnesses for the two sieves. |
| [Finding](#finding) | [Interior errors](../../claims/Yin_C_G0147_v210.md#sieve) | Full prime powers and uniform errors on occupied and unoccupied interior indices. |
| [Finding](#finding) | [Formal coordinates](../../claims/Yin_C_G0147_v198.md#gap) | Recursive integral expansion and the implication of finite support only. |
| [Finding](#finding) | [Small doubling](../../claims/Yin_C_G0147_v208.md#energy) | Graph and minimal growth estimates through (3) without the exterior gap. |
| [Finding](#finding) | [Finite sampling](../../claims/Yin_C_G0147_v208.md#transfer) | Riemann sums for a fixed trigonometric polynomial only. |
| [Finding](#finding) | [Prime sum](../../claims/Yin_C_G0147_v134.md#divisibility) | Partial summation with leading coefficient one. |
| [Finding](#finding) | [Ramanujan sums](../../claims/Yin_C_G0147_v151.md#prime-towers) | Primitive orbit convention and squarefree specialization only. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0288_v1.md#argument) | Chain rule and conditioning in (5) for finite coordinates with a coset label. |
| [Finding](#finding) | [Array normalization](../../claims/Yin_C_G0933_v37.md#statement) | All labels, unnormalized transform, sign conversion, distance and energy. |
| [Finding](#finding) | [Integral divisibility](../../claims/Yin_C_G0933_v37.md#degree) | Subset interpolation, equality of degrees and both uses of divisibility. |
| [Finding](#finding) | [Truncation comparison](../../claims/Yin_C_G0933_v37.md#tails) | Continuous truncation and grid averaging only, with the exact limit (11) unused. |
| [Finding](#finding) | [Degree cutoff](../../claims/Yin_C_G0933_v37.md#abundance) | Definition of \(r_D\) only. |
| [Finding](#finding) | [Full selection](../../claims/Yin_C_G0933_v37.md#criterion) | All three tests of (9), order of quantifiers and exact negation. |
| [Finding](#finding) | [Selection implication](../../claims/Yin_C_G0933_v37.md#records) | Fixed-record comparison, strict numerical contradiction and absence of an existence conclusion. |
| [Finding](#finding) | [Earlier input limits](../../claims/Yin_C_G0933_v37.md#inputs) | Scope of the signed limit and the distinction from finite bounds. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0933_v38.md#statement) | Definitions and agreement of the three tests with v37. |
| [Finding](#finding) | [Biased basis](../../claims/Yin_C_G0933_v38.md#proof) | Single maximal coefficient in (12) before averaging and sign conversion in (14). |
| [Finding](#finding) | [Finite norm](../../claims/Yin_C_G0933_v38.md#trace) | Paired resultant, upper bounds on the signed means and on the log cosh average. |
| [Finding](#finding) | [Individual comparison](../../claims/Yin_C_G0933_v38.md#common) | The hypotheses of (11) for comparison only. |
| [Finding](#finding) | [Individual exclusion](../../claims/Yin_C_G0933_v38.md#threshold) | The fixed-input threshold from degree and distance together with (11). |
| [Finding](#finding) | [Earlier logical limits](../../claims/Yin_C_G0933_v38.md#scope) | The distinction between cutoffs and existence of a shrinking sequence. |
| [Finding](#finding) | [Earlier source limits](../../claims/Yin_C_G0933_v38.md#inputs) | Dependence of the individual comparison on independence, separate from the finite estimates. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0933_v11.md#norm) | Opposite lifts, sign in (9) and iteration at exponents four and eight. |
| [Finding](#finding) | [Power conventions](../../claims/Yin_C_G0933_v35.md#statement) | Dyadic conductors, all-power degree and trace notation for the fiber sum. |
| [Finding](#finding) | [Restriction fibers](../../claims/Yin_C_G0933_v35.md#repowering) | Sum of the logarithms over each fiber with no division by its size. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), all competitors, attainment, reciprocity threshold and norm descent. |
| [Finding](#finding) | [Den09 conventions](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, integrability of the logarithm and the restriction to nonzero polynomials. |
| [Finding](#finding) | [Smy08 conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, Jensen identity and circle zeros without degree normalization. |
| [Finding](#finding) | [EPF26 provenance](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Undated DISOPT lecture, one-dimensional approximation method only. |
| [Finding](#finding) | [Den09 v1](../../literature/pdf/Den09.pdf#page=1) | Section 1, probability integral and integrability, excluding the height sentence. |
| [Finding](#finding) | [Smy08 v2](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2) and the displayed Jensen identity. |
| [Finding](#finding) | [EPF26](../../literature/pdf/EPF26.pdf#page=8) | Dirichlet statement at \(Q=M\) for attribution, with strictness obtained locally. |
| [Finding](#finding) | [ODo14 edition](../../literature/pdf/ODo14--arxiv-v1.pdf#page=1) | Ryan O'Donnell, May 2021 arXiv v1. |
| [Finding](#finding) | [Identical laws](../../literature/pdf/ODo14--arxiv-v1.pdf#page=210) | Proposition 8.13 and its product orthogonality proof. |
| [Finding](#finding) | [Single sign](../../literature/pdf/ODo14--arxiv-v1.pdf#page=220) | Definition 8.39, negative-sign probability, centering and standard deviation. |
| [Finding](#finding) | [Basis change](../../literature/pdf/ODo14--arxiv-v1.pdf#page=221) | Definition 8.40 and substitution (8.5). |
| [Finding](#finding) | [Unequal biases](../../literature/pdf/ODo14--arxiv-v1.pdf#page=237) | Exercise 8.24 with interior coordinate probabilities. |
| [Finding](#finding) | [Biased coefficient](../../literature/pdf/ODo14--arxiv-v1.pdf#page=238) | Exercise 8.25(b), derivative at the means with the standard deviation factors. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion, Theorem 4.1 at two for the translated polynomial. |
| [Finding](#finding) | [Fourier normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Probability on the finite group and counting on its dual. |
| [Finding](#finding) | [Sanders inputs](../literature/San20/Yin_U001.md#local-regularity) | V5 Propositions 7.1 and 8.1 and Lemmas 3.8 and 4.2 with the source qualifications in R1527. |
| [Finding](#finding) | [Prime estimate](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one and exponent three in partial summation. |
| [Finding](#finding) | [Record comparison](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on p. 169 for the small monic irreducible minimizers. |
| [Finding](#finding) | [Earlier external scope](../literature/Ope26u/readme.md#edition) | Family 383, relative Theorem B, solution revision for the v37 and v38 comparison only. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Three terms over equal fields in the earlier results only. |
| [Finding](#finding) | [Height convention](../literature/Ope26u/Yin_U001.md#normalization) | One degree normalization in the earlier input, distinct from total logarithmic measure. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded acceptance and limits only, without a new verification. |
| [Finding](#finding) | [Bibliographic keys](../../literature/references.bib) | Identification of the cited editions and registration of the earlier attribution items. |
| [Finding](#finding) | [R1527](Yin_R_G1527_v1.md#finding) | The matching v211 working variant, uncentered contradiction, analytic inputs and Sanders qualifications. |
| [Finding](#finding) | [R1526](Yin_R_G1526_v1.md#finding) | Reviewed working variant of v210, quantitative prefix bounds, source scope and interior uniformity. |
| [Finding](#finding) | [R1516](Yin_R_G1516_v1.md#finding) | Earlier v208 extraction and the identified internal qualifications on Sanders's estimates. |
| [Finding](#finding) | [R1517](Yin_R_G1517_v1.md#finding) | Updated v208 and San20 inputs, extraction and sampling scope. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Formal expansion and finite product consequence in v198 only. |
| [Finding](#finding) | [R1387](Yin_R_G1387_v1.md#finding) | Reciprocal prime estimate in v134 only. |
| [Finding](#finding) | [R1405](Yin_R_G1405_v1.md#finding) | Primitive sums in v151 only. |
| [Finding](#finding) | [R545](Yin_R_G0545_v1.md#f-g289) | C288 entropy chain and conditioning only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rank and joint coordinates in C910 v16 (2). |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier C917 v42 field calculation only, excluding the separate application qualification. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Updated v42 input and the field calculation, with the smaller conductor checked directly. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Full powers and first trace argument of C933 v8. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Degree and conjugate pairs in v9 including the bottom conductor. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Sign and iteration of v11 (9). |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Fiber sum and strict-record reduction of v35. |
| [Finding](#finding) | [R1891](Yin_R_G1891_v1.md#finding) | Power assumptions, opposite roots and Mahler source qualification in v36. |
| [Finding](#finding) | [R1896](Yin_R_G1896_v1.md#finding) | Integer interpolation, truncation scope and precise selection in v37. |
| [Finding](#finding) | [R1902](Yin_R_G1902_v1.md#finding) | Weighted coefficient, finite root product, source scope and separate individual exclusion in v38. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active assignment only. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure and comparison with the unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both alternatives, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 observation and individual-array requirements as context only. |
| [Finding](#finding) | [Code question](../../strategies/Yin_S_G0020.md#codes) | Context for simultaneous choices only. |
