---
author: Yin
---

# Independent review of rotation averages and compulsory factors in C147 v269

## Finding

At 2026-12-20T22:02 UTC I found both theorems, the signed logarithm proposition and all supporting estimates in [C147 v269](../../claims/Yin_C_G0147_v269.md#statement) mathematically supported under their stated hypotheses.
I found no proof gap or unresolved source premise.
The first bound is uniform even in the rotation order, while the second uses a fixed order and gives one prime for both classes on each input.

I reviewed for Sheng Yin as a fresh isolated Codex reviewer with no role in developing or repairing the argument.
I inspected the entire 408-line working file before any assessment append, of length 22,652 bytes and SHA-256 `85766C7BC811BB55DD291A2A967F3A57D8FA1167015414DE618AE353E92250FA`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting dependency decisions, prior findings or source assessments.
I then checked the source records and the selected findings against their relationships, exact inputs and bindings.
This is a key-step proof review only and makes no adoption or completion decision.

### Hypotheses and the two measures

Full degree after every power makes the powered conjugates distinct, including after any further rotation order or prime exponent used in the proof.
Inversion permutes each list without fixed points by reciprocity and nontorsion, so each monic minimum is reciprocal.
With multiplicity and leading coefficient retained, \(m(P_i)=2^{i-j}m(F)\), and \(m(P_{j-1})<1\) at every allowed value of \(m(F)\).
Thus the levels are distinct, and the hypotheses of v252 at two and of v254–v255 with \(x=1+X_0\) hold.

The largest admissible cofactor degree is \(\lceil aW\rceil-1\), also for integral \(aW\).
Since \(m(F)\le b<s\), a strict witness exists and bounds every coordinate of \(t\) by its corresponding order divided by \(a\).
This gives finite support, \(T(t)<W\) and \(m(F+t)\le m(G)/a<s\) for each such \(G\), including content and any extra powers of \(F\).
The exceptional set in (1) agrees with v266, with \(F\) excluded.
Its earlier terms have weights \(i+1\ge j/2\) in the first estimate of v252 (4), and its later rotations have measure per degree at least \(1/d\).
These bounds apply before taking separate infima and give \(O(d)\) uniformly.

For the proposition the box of prescriptions lies on a finite support, and \(W-2T(u)\le w\le W\) gives \(w/W\to1\) throughout.
The maximization defining \(V\) has finite value by the uniform competitor, upper semicontinuity and compactness at fixed mass.
The pair identity in v255 has sign \(-E\) and counts each positive frequency once.
Polarization gives the real Fourier scalar product with this sign, extending to signed bounded densities by their positive and negative parts.
Absolute integrability follows from the arclength integral of the absolute logarithmic kernel, also for the mixed integrals.

The contact inequality of v255 applies everywhere, including at the point masses used in (9).
The reflected root measures together with the maximizer have mass \(d+T(v)+w=D\).
The averaged Poisson kernel bound at contact first gives an arc bound and then the sharp \(D\sigma\) domination by convergence in \(L^1\).
This domination controls truncation of both single and pair logarithms on a fixed support, even as coordinates vanish.
Thus the continuity and derivative in v255 apply throughout the box and a minimizer exists, also for empty support.
Differentiation at fixed normalized probability contributes \(-n_Rc\) from the changing mass, giving the derivative in (7).
No uniform lower bound on the mass at the separate prescription \(t=r(s)\) is required.

### The proposition

Averaging against arclength gives \(c\ge m(F+v)\ge1\).
Integration against the maximizing \(\mu\) gives \(I_\mu(F+v)=wc+E(\mu)\).
A decrease at \(v_R>0\) forces \(I_\mu(R)\le n_Rc\), whence \(I_\mu(F)\ge (W-2T(v))c+E(\mu)>0\) eventually.
An increase at \(v_R<2u_R\) gives the opposite inequality, so \(I_\mu(2u-v)\ge c(2T(u)-T(v))\).
A coordinate fixed at zero has zero weight in both sums.
Adding the last inequality to the contact integral and \(I_\mu(F)\), then dividing by two, gives (8) since \(V(v)=wc+E(\mu)/2\).

For inactive \(R\ne F\), every prescribed polynomial \(P\) is coprime to \(R\).
The reflected distance comparison in v255 gives the loss \(n_Pm(R)\) after the \(n_Rm(P)\) term cancels, retaining both leading coefficients in the nonzero integral resultant.
A zero root gives uniform arclength and a circle root gives direct evaluation away from the prescribed zeros.
The potential integral contributes \(I_\mu(R)-wm(R)\) by the reflected representation and bounded density.
The total loss coefficient is therefore \(D\).
The decrease inequality covers active factors, each copy of \(F\) is retained explicitly, and a nonzero integral content contributes \(w\) times its nonnegative log modulus.
This proves (9) with repetitions and arbitrary nonnegative list weights.

In (6) the lower bound resulting from (8) and (9) is
\[
 \tfrac12 V(v)+(\lambda-\tfrac12-q(Z))I_\mu(F)-Dm(Z)-c n(Z).
\]
The coefficient remains nonnegative even at \(\lambda=1,\ q(Z)=1/2\).
Here \(c n(Z)\le V(v)n(Z)/w=o(V(v))\) and \(E(\mu)\le2V(v)\).
After absorbing the small term, \(V(v)/D\) is bounded by a constant times \(1+\sqrt{V(v)/D}\), proving \(V(v)=O(D)\).
Since \(D/W\to1\), this gives \(H(v)=O(1)\).

For \(p_0=T(v)/d=o(X_0)\), both arguments of the minimum defining \(l\) tend to infinity.
Eventually \(1\le l\le\lfloor j/2\rfloor\), \(p_0\le X_0/2\) and \(2^l\le X_0/(1+p_0)\).
The differences of indices in \(I\) lie between one and \(k\) for distinct indices in increasing order.
The other list of v266 consists of rotations at levels \(j+l'-i\ge j\) for \(i\le l'\) in \(I\), omitting \(F\).
Thus \(v\le2u\) and (5) give \(z=T_{\mathcal E(I)}(v)/d=O(1)\).
The arbitrary prescription estimate v266 (4) applies without requiring \(v\) to be a vector of infima.
Its \(K\ge(j/2)\log 2\) gives \(y\le 2X_0H(v)/K+4z=O(1)\), contradicting \(l\le2y(9+2y)\).

### Rotation, powering and the first theorem

The count identity in v254 applies at each fixed \(s>b\).
The strict span has limiting rank per copy \(w_t\), and the floored prescribed sublattice contains all strict witnesses with rank excess \(o(a)\).
The logarithms of its minima are \(O_s(a)\) at fixed data, so removing positive parts in the count costs \(o(a^2)\).
Continuity of the integrated rank handles ties in the closed count.
With the pair factor \(1/2\) in the prescribed covolume, this gives \(C(s)=w_ts-V(t)>0\).
For the maximizing measure \(\eta\) at \(t\), the general contact identity in v255 gives \(E(\eta)/2=w_t(s-c_t)-C(s)\le WC\) and \(0\le c_t<s\le C\).
This use of (11) involves no interchange of the exponent and tower limits.

Each coefficient of the rotation product is a Galois-fixed algebraic integer and hence an integer.
Factoring the \(p\) rotations gives (10) up to a sign of modulus one, with leading multiplier \(\operatorname{lc}(R)^p\), also for constant or nonmonic input.
Substitution of \(X^p\) preserves the coefficient norm, and each rotation preserves it as well.
Hence the powered polynomial has length at most \(\ell(R)^p\).
The average and the powered list preserve weighted degree, with measure multipliers one and \(p\), respectively.
For coprime \(M,p\), raising to the power \(p\) permutes the rotation group, and each \(Mp\)-th root of unity is a unique product of an \(M\)-th and a \(p\)-th root of unity.

The adjoint average projects the Fourier moments onto the multiples of the rotation order and contracts the density norm.
The adjoint root sum has density \(p f(z^p)\) and moments \(p\widehat\mu(k/p)\) at multiples of \(p\), zero elsewhere.
Its energy is \(pE(\mu)\), consistent with twice the normalized lift for \(p=2\) in v262.
The triangle inequality allows \(K_0=2,4,2(1+p)\), respectively, for the three operators in (12), taking the maximum over the fixed prime set in the last case.
Adding \(K_0D\sigma\) makes the signed measure positive, bounds its mass by \(2K_0D\) and leaves its positive-frequency moments unchanged.
The signed pair estimate then bounds the potential term by \(K_0\sqrt{2WC E(\mu)}\).
Subtracting \(K_0D m(B)\ge0\) gives (12), hence (6) since \(W\le D\).
Bounded densities justify every almost everywhere cancellation and allow a nonnegative constant to be dropped from the positive logarithms.

For (13), a contributing irreducible has an algebraic unit root \(\gamma=\zeta\beta\) with \(P_i(\beta)=0\).
The two lists of \(m\)-th powers cover the same conjugacy class with constant fiber sizes in each list.
Monicity after primitive normalization gives \(m(R)/n_R=m(P_i)/d\).
Full degree at exponent \(m2^i\) determines at most one \(\beta\) per \(\gamma\), and then one \(\zeta\) since \(\beta\ne0\).
There are at most \(n_R/d\) copies before division by \(m\), giving (13) after summation.
The same reasoning with the order of any torsion multiplier gives the degree bound \(d\,m(L)\) for the union of rotations at levels at least \(j\).

Failure of a uniform (2) would give \(j\to\infty\) with \(T(t-h)=o(W)\) by (1) and \(d/W\to0\).
The difference \(1-A_M\) cancels the invariant logarithm, including the simultaneous choice of all factors in \(\mathbb Z[X^M]\).
For \(L=F+t-h\), the negative list has degree \(d+T(t-h)=o(W)\), measure at most \(C\) and \(F\)-weight at most \(C/M<1/8\).
The first operator bound is independent of \(M\), and (1) supplies (5) with \(k=\lfloor j/2\rfloor\).
This is precisely the excluded case of the proposition with \(\lambda=1\).

### The two classes of cyclotomic orders

Negating (14) permits simultaneous lower cutoffs tending to infinity on \(j\) and the prime \(p\), with \((N+Z_p)/W\to0\).
Since the averages commute, \((1-A_M)(1-A_p)\) annihilates each omitted \(M\)-invariant logarithm.
The exceptional factors cost \(O(d)\) by (1), so \(T(u)=o(W)\).
A preimage under powering of a primitive \(n\)-th root has order \(pn\) if \(p\mid n\), and order \(n\) or \(pn\) otherwise.
All roots are simple, including for \(n=1\).
This gives the two displayed cyclotomic factorizations, annihilating the terms with order divisible by \(p^2\) and leaving the negative contribution of \(H\) for the remaining multiples of \(p\).
Only surviving terms enter \(H\), so its degree is at most \(W/(p-1)=o(W)\) and its measure is zero.

Expanding the two commuting differences gives exactly (15).
Each side has degree \(2(n(L)+n(H))=o(W)\) and the positive side contains \(F\) with weight at least one.
The subtracted list \(Z\) has \(m(Z)\le2C\) and \(q(Z)\le C/M+C/p<1/2\).
Rotations of \(H\) remain torsion, and the later rotations from \(A_{Mp}L\) cost at most \(Cd\).
For the earlier indices the chosen \(k\to\infty\) gives \(\sum_{r=1}^k 2^r<2\sqrt p\), so their degree contribution is \(O(d)\) by (13).
The second operator bound stays uniform as \(p\) grows.
This verifies (5) and (6) and proves (14) by contradiction.

Finite Euler products dominate the corresponding harmonic sums by unique factorization, and \(-\log(1-1/p)\le2/p\).
Thus the required finite set above the cutoff in (14) exists.
For \(R\mid F(X^p)\) the roots are units and the powered list consists of \(n_R/d\) copies of the roots of \(F\), by transitivity.
Conversely a powered occurrence forces that divisibility.
The normalized measure \(m(F)/(pd)>0\) separates these sets for distinct primes and excludes \(F\) itself.
Hence each \(Q_p/p\) accounts for exactly the contribution of its set to \(m(t)/m(F)\).
By (16) and \(\sum 1/p>4C\) some \(Q_p\le1/4\).

If the lower bound on \(N+Y_p\) failed among those choices, finiteness would give one fixed prime on a subsequence with ratio tending to zero.
Powering permutes the primitive roots for orders prime to \(p\), and commutation with \(A_M\) removes all the initially omitted terms.
Thus (17) has the displayed signs with \(T(u)\le N+Y_p+O(d)=o(W)\).
Each side has degree \(2n(L)=o(W)\), and \(F\) occurs on the positive side with weight at least one.
Powering \(F\) cannot return \(F\) since it preserves degree and multiplies its positive measure by \(p\).
The negative list has measure at most \((1+p)C\) and \(F\)-weight at most \(C/M+Q_p<3/8\).

The later rotations from \(A_M P^{[p]}L\) cost at most \(pCd\).
Any one strict witness \(G\) dominates \(aL\) in its irreducible orders.
Both product operations are multiplicative, and the factor \(G\) in \(J\) keeps \(F^a\) while adding only nonnegative orders.
Consequently \(aM q_i(A_M P^{[p]}L)\le\operatorname{ord}_{P_i}J\).
The degree and log length charges in v252 are bounded by \((1+M)(1+X_0)\) and \((1+Mp)C\), respectively, with the latter charge at least one.
The first estimate in v252 (4) uses prime two for the tower, allows extra copies of \(F\), and requires no smallness condition on the sum of charges.
It gives \(O_{M,p,C,c_2}(j)\) for the weighted sum of earlier orders divided by \(a\).
Dividing by \(j/2\) on the last \(\lfloor j/2\rfloor\) earlier levels and using the order comparison gives \(O(d)\) in degree there.
Together with (1) this verifies (5), and the third operator gives (6) on this fixed prime subsequence.
The contradiction gives a uniform positive lower bound over the eligible choices from the fixed finite set.
Taking the smaller constant with (14) yields (3) for the same prime, including the stated consequence for \(N<\epsilon W/2\).

### Evidence and limits

I found the recorded sources adequate for the mathematical uses and attributions identified below.
I used the retained source inspections at their stated depths without a new examination of the original publications or of foundational proofs.
The centered circle formula applies after removing powers of \(X\), including boundary zeros by the recorded proof and corollary in Hay59.
The resultant product uses the explicit normalization in the JT26 record, with integrality from the Sylvester determinant.
I used the irreducibility of cyclotomic polynomials at statement depth.
The prime reciprocal divergence is proved locally, with the DLMF locator recorded in L17.

The mathematical prefixes of v252, v254, v255 and v262 match the selected independent review digests through lines 521, 432, 400 and 620, respectively.
The first 391 lines of v266 match R2090 after omitting in memory only the empty TeX group at the end of line 54 identified in its [decision](../../claims/Yin_C_G0147_v266.md#decision-degree-beyond-the-power-comparisons).
That group preserves spacing and changes no membership condition.
For the count I used the direct determinant expansion and the [v254 attribution record](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) addressing R2076.
The Vandermonde factor follows from alternation, degree and leading coefficient, independently of the older digest issue recorded in R2077.
I used v261 and v265 only to identify the comparisons in the introduction.
The strategy reference supplies no mathematical premise.

All bounds concern separate infima at the same strict price with no positive lower bound imposed on \(s-b\).
They leave the distribution within each class open and give no existence of short multiples along shrinking records.
They establish neither a uniform gap nor arbitrarily small positive total logarithmic Mahler measures over all nonzero integer polynomials.
The full-chain review required for Task completion is outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted gap or arbitrarily small positive total logarithmic measures and the distinct key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of forced factors in short multiples under the continuing objective. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, unbounded degree and coefficients, multiplicities, leading term and limits of this result. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0147_v269.md#origin) | Introductory scope, direct proof inputs, motivation and distinction from the limiting comparison. |
| [Finding](#finding) | [Theorems 1 and 2](../../claims/Yin_C_G0147_v269.md#statement) | Tower, window, thresholds, exceptional set, (1)–(3), varying and fixed rotation orders and same-prime quantifiers. |
| [Finding](#finding) | [Lists and proposition](../../claims/Yin_C_G0147_v269.md#lists) | Weighted factorization, (4), signed energy, all parameters and simultaneous conditions (5)–(6). |
| [Finding](#finding) | [Proof of the proposition](../../claims/Yin_C_G0147_v269.md#proof) | Both optimizations, boundary derivatives, (7)–(9), absorption and admissibility of every matrix parameter. |
| [Finding](#finding) | [Rotation and powering](../../claims/Yin_C_G0147_v269.md#operators) | Products, constants and zeros, degree, length, measure, commutation, Fourier adjoints, positivity and uniformity in (10)–(12). |
| [Finding](#finding) | [Multiplicity and Theorem 1](../../claims/Yin_C_G0147_v269.md#rotation) | Equal fibers, distinct powers, (13), later rotations and cancellation including arbitrary invariant subweights. |
| [Finding](#finding) | [Orders prime to the chosen prime](../../claims/Yin_C_G0147_v269.md#coprime) | Joint negation of the cutoffs, both cyclotomic cases, (14)–(15), signed contents and the growing earlier range. |
| [Finding](#finding) | [Orders divisible by the chosen prime](../../claims/Yin_C_G0147_v269.md#divisible) | Prime selection, (16)–(17), fixed subsequence, both exceptional lists, integral witness and common constant in (3). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v269.md#scope) | Separate infima at a strict price, allowable orders and the absence of an existence or completion implication. |
| [Finding](#finding) | [v266 tower](../../claims/Yin_C_G0147_v266.md#statement) | Identical full-degree tower and exceptional set, with the upper estimate in (1) at comparable allowances. |
| [Finding](#finding) | [v266 arbitrary prescription](../../claims/Yin_C_G0147_v266.md#matrix) | Finite weights including empty support, both exceptional lists, restrictions on the largest index and all parameters in (4). |
| [Finding](#finding) | [v266 penalties](../../claims/Yin_C_G0147_v266.md#proof) | Positive remaining mass, stationarity and the bounds on the designated integral and exceptional degree. |
| [Finding](#finding) | [v266 factor estimates](../../claims/Yin_C_G0147_v266.md#test) | Resultant loss at earlier levels whether active or absent. |
| [Finding](#finding) | [v266 multiplicities](../../claims/Yin_C_G0147_v266.md#pullback) | Earlier-level occurrence and the row bound for all possible copies of the designated factor. |
| [Finding](#finding) | [v266 matrix estimate](../../claims/Yin_C_G0147_v266.md#gram) | Real scalar product, diagonal and reflected entries, constant nine and the upper bound on the auxiliary parameter in (4). |
| [Finding](#finding) | [v266 exceptional degree](../../claims/Yin_C_G0147_v266.md#threshold) | The upper bound in (1) on the two exceptional lists for every witness and then for the infima. |
| [Finding](#finding) | [v255 hypotheses](../../claims/Yin_C_G0147_v255.md#statement) | Reciprocal minimum of positive measure and the definitions of the strict multiplicities and mass. |
| [Finding](#finding) | [v255 actual optimizer](../../claims/Yin_C_G0147_v255.md#two-sided) | Identification of the actual measure, charge and density in (5) at a strict threshold. |
| [Finding](#finding) | [v255 pair kernel](../../claims/Yin_C_G0147_v255.md#energy) | Identity (6), positive-frequency normalization and polarization on bounded densities. |
| [Finding](#finding) | [v255 maximum](../../claims/Yin_C_G0147_v255.md#proof) | Arbitrary prescription, positive mass, unique maximizer and contact variation in (7)–(8). |
| [Finding](#finding) | [v255 domination](../../claims/Yin_C_G0147_v255.md#density) | Reflected probabilities, pointwise inequality, support contact and sharp density bound for every admissible prescription. |
| [Finding](#finding) | [v255 variations](../../claims/Yin_C_G0147_v255.md#derivative) | Continuity, right derivative at zero, two-sided derivative at positive weights and energy at the actual infima. |
| [Finding](#finding) | [v255 inactive factors](../../claims/Yin_C_G0147_v255.md#complement) | Poisson evaluation and reflected distance loss for coprime factors only, with the active case in v269 checked separately. |
| [Finding](#finding) | [v254 strict lattice](../../claims/Yin_C_G0147_v254.md#statement) | Exact ceiling, witness class, normalized orders and support at a common price. |
| [Finding](#finding) | [v254 covolume](../../claims/Yin_C_G0147_v254.md#energy) | Mass and pair factor in (2) and the limiting strict rank for positive slack. |
| [Finding](#finding) | [v254 count](../../claims/Yin_C_G0147_v254.md#count) | Positive count and attainment at the separate infima in (4) for each fixed input. |
| [Finding](#finding) | [v254 dimension](../../claims/Yin_C_G0147_v254.md#proof) | Products of finitely many witnesses and shifts before the limit in the exponent. |
| [Finding](#finding) | [v254 minima](../../claims/Yin_C_G0147_v254.md#lattice) | Count estimates in the actual span and integration of the strict ranks. |
| [Finding](#finding) | [v254 determinant](../../claims/Yin_C_G0147_v254.md#vandermonde) | Integral of the squared modulus of the evaluation determinant, logarithmic errors, truncation and regularization for the prescribed mass. |
| [Finding](#finding) | [v254 prescribed sublattice](../../claims/Yin_C_G0147_v254.md#maximum) | Floor powers, rank difference, loss on dropping positive parts and strict versus closed counts. |
| [Finding](#finding) | [v252 dyadic estimate](../../claims/Yin_C_G0147_v252.md#statement) | First bound in (4) at two, using the same exponent and allowing extra copies of the designated polynomial. |
| [Finding](#finding) | [v252 mixed resultants](../../claims/Yin_C_G0147_v252.md#proof) | Depth transport and valuation (7) at the earlier levels. |
| [Finding](#finding) | [v252 cancellation](../../claims/Yin_C_G0147_v252.md#branches) | Primitive cancellation and the integrated upper estimate used for the unequal powers. |
| [Finding](#finding) | [v252 unequal powers](../../claims/Yin_C_G0147_v252.md#multiplicities) | Both telescoping sums, the unconditional logarithmic factor and distinction from the extra hypothesis for the exponent bound. |
| [Finding](#finding) | [v262 dyadic comparison](../../claims/Yin_C_G0147_v262.md#maps) | Normalized two-branch lift in (11) and (13) compared with the directly computed unnormalized adjoint in v269. |
| [Finding](#finding) | [v265 images](../../claims/Yin_C_G0147_v265.md#images) | Comparison of images of a single measure as motivation only. |
| [Finding](#finding) | [v261 limiting vector](../../claims/Yin_C_G0147_v261.md#least) | Identification of the limiting infima for comparison only, without invoking the endpoint theorem. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the first preprint for probability Haar measure and the total one-variable logarithm, excluding the height identification. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, printed pages 1–4, centered (1.2) and the boundary-zero argument despite the defective theorem display. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions in the first preprint and the explicit root product in the record, including nonmonic inputs. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | April 2017 notes, pages 3 and 6–7, primitive roots, degree and integrality with irreducibility accepted as stated without its proof. |
| [Finding](#finding) | [Prime reciprocal sum](../../ledger/Yin_L_G0017_v1.md#discriminant-divergence) | Recorded DLMF 27.11.E8 attribution and finite-product proof of divergence only. |
| [Finding](#finding) | [R2090](Yin_R_G2090_v1.md#finding) | v266 arbitrary prescriptions, matrix constants and exceptional degree, allowing only the documented spacing difference. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | v255 equilibrium, density, variations and inactive factors, including its independent check of the count input. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | v254 strict rank and positive variational count with the separate attribution follow-up addressed in the selected decision. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | v252 depth and unequal-power estimates, including the recorded verification of the integrated Sylvester bound. |
| [Finding](#finding) | [R2086](Yin_R_G2086_v1.md#finding) | v262 normalized dyadic calculation only. |
| [Finding](#finding) | [R2089](Yin_R_G2089_v1.md#finding) | Identification of the reviewed v265 image comparison for provenance alone. |
| [Finding](#finding) | [R2084](Yin_R_G2084_v1.md#finding) | Identification of the reviewed v261 limiting statement for comparison alone. |
