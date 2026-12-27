---
author: Yin
---

# Independent review of individual factors on monomial sections in C345 v997

## Finding

At 2026-12-27T15:52 UTC I found no mathematical gap in the [statement and proof of C345 v997](../../claims/Yin_C_G0345_v997.md#statement), including the estimate for general algebraic points, the radial limits and the exceptions.
The Lawton citation points to an earlier heading in the cited unit.
The full specialization statement is available there and supports the use below.
The result concerns a fixed rationally irreducible equation, positive limiting width and the specified untwisted directions.
It supplies no uniform positive lower bound for the relative degree of a nontorsion factor.
This finding gives no Task verdict.

Sheng Yin is the human record author.
I reviewed the entire working file as an isolated Codex delegate outside proof development.
Its SHA-256 was `EEFFFE5143FAD81A18EBC973A33192CF367875744084D7177462A56039B4576F`.
I received the fixed input, the mathematical scope and points to test.
I first read the candidate and the cited mathematical sections of the fixed Claims with assessment histories and selectors excluded.
After forming my own findings I checked the relevant selected decisions, the source records, the earlier bounded-character inspection and the source passages specified below.
I used no development dialogue, author defense or prior verdict on this candidate.

### Scope, places and genericity

The finitely many nonzero support differences in (1) exclude all collisions on a tail.
Translation by the negative of a minimizing exponent preserves the torus equation and subtracts \(t\min\ell\) on the original support from the scaled logarithmic integral.
Continuity of the extrema of a finite set gives \(W_i/N_i\to w>0\).
The shifted specialization has the original coefficient content and nonzero endpoints.
For \(r=1\) even a bounded sequence of nonzero exponents is allowed.
After orientation the limiting direction is \(1\), the width is the ordinary integral span, and each powered point is a root of the fixed irreducible univariate equation.

At radius \(\exp(t/N_i)\) each linear factor contributes \(\max(t,X_i)/N_i\) to the logarithmic mean, including equality of the two arguments.
With ordinary complex modulus the complex weight is \(2/d_i\) in the root field, so the infinite part is the mean over all embeddings.
The positive parts of the finite-place logarithms sum with weights to \(\log a_i/d_i\), and inversion gives \(\log|Q_i(0)|/d_i\) from the primitive reversal.
The product formula gives both \(\sum_v n_v|s_v|=2N_i h(\beta_i)\) and \(Y_{i,-}-Y_{i,+}=t\).
Since \(\lambda_v=s_v v_i/N_i\), these identities verify all three lines of (6), including the signs and the finite terms for nonunits.

A common geometric hypersurface would give a common irreducible Laurent factor over the algebraic numbers.
The coordinate minima and leading coefficient fix its unit ambiguity compatibly with conjugation.
Its distinct conjugates have a rational nonunit product dividing both equations, and each quotient is invariant under conjugation by uniqueness of division.
Rational irreducibility then forces \(H\mid G\).
For \(r=1\) this rules out every common torus point.
For \(r\ge2\) it leaves a finite collection of geometric components of dimension at most \(r-2\) for each fixed \(G\).
I checked the field convention on p. 2 and Theorem 4.1 on pp. 20–21 of the published BMZ07.
Each such component qualifies over the field of algebraic numbers, even if it lies in a coset.
The bound depends only on that component, and all twists can be set to one.
Thus a common point gives \(\beta_i^{b\cdot v_i}=1\) for one of finitely many nonzero \(b\).
Infinite order and (1) exclude these points eventually, without requiring the chosen points to move between components of \(H\).

The extreme forms in any direction multiply without cancellation of the whole product.
For a multiple supported in \(A\), comparison of both extrema in every coordinate forces the multiplier to have only exponent zero.
Thus every nonempty proper subsum survives eventually, including both sides of any moving largest gap.
Outside the local unit disk the low part bounds the shifted high part by \(B_H^{\delta_v}|\beta_i|_v^{-b_i}\), and inside or on the boundary integrality gives the asserted bound with the infinite-place factor.
The nonzero high part and the product formula give
\[
 N_i h(\beta_i)\le (|A|-1)(N_i/W_i)\log B_H.
\]
This bounds all coordinate heights and sends \(e_i\) to zero.

### Relations and multiplicity

The full set of embedding rows is stable under the Galois group of a normal closure, even when some rows repeat.
For fixed pivots the unique basis matrix restricting to the identity there is rational.
At every finite place a minor is bounded by the product of the maxima of one and the entry moduli over the chosen rows, allowing all columns in \(B\).
The infinite places cost at most an additional factor \(p!\).
Conjugacy and extension invariance of height give the bound \(\log(p!)+p\sum_{a\in B}h(x_i^a)\), uniform for fixed \(B\) by the coordinate height bound, including negative powers.
A nonzero ratio of minors costs at most twice this bound by the product formula, and a zero numerator causes no difficulty.
The reduced rational entries therefore have bounded numerators and denominators.

There are only finitely many ranks, ordered pivot choices and normalized matrices.
Their kernels descend to rational spaces and contain the prescribed multiples.
If larger kernels occurred infinitely often, one recurring rational space would provide a fixed rational equation outside the multiples, contradicting genericity.
This proves eventual equality separately on each box and controls relations whose coefficients vary with the index.
For \(B=A\) a repeated nonzero root \(\beta_i\) satisfies \(\left.z\frac{d}{dz}H(z^{v_i})\right|_{z=\beta_i}=0\), since the removed monomial is invertible there.
The derivative relation would be a scalar multiple of \(H\), making all projected exponents equal.
Choosing repeated roots on any offending subsequence gives the same contradiction.

### Boxes and the integral lattice

A signed permutation brings a coordinate of modulus one to \(u_r=1\) and preserves the simultaneous pairings and error norms.
Each transverse index then gives exactly \(L\) integers in the half-open longitudinal interval.
For a strip \([c,c+w)\) the count is the ceiling at its upper endpoint minus the ceiling at its lower endpoint after subtracting \(u'\cdot a'\).
Because \(w=u'\cdot b'+b_r\) for a support point \(b\), the two rounding errors are translates by the integral vector \(b'\).
After cancellation each remaining sum is between zero and \(C\Delta/S\), so their difference has absolute value at most \(C\Delta/S\).
This handles equality at both boundaries and requires no rationality or equidistribution of \(u'\).

The zero exponent places \(E\) inside \(B\).
Taking the coordinate extrema and the two longitudinal extrema cuts out exactly the intervals in the proof.
At most \(C\Delta/S\) transverse indices and hence at most \(LC\Delta/S\) points are lost beyond the high strip.
Writing \(p=|B_+|+b_0\) gives the bounds on \(p/C\).
In particular
\[
 P-kw\le L(p-wC)+wp,\qquad
 kw-P\le L(wC-|B_+|)-wb_0,
\]
which imply (8).
Also \(|a_r|\le L+\|a'\|_1\) gives the stated \(D_B\).
When \(r=1\) one has \(C=1\), \(\Delta=b_0=0\), \(p=w\) and \(k=L-w\).

Additivity of extrema applies to all defining inequalities for \(B\), including the strict upper bounds.
It forces every exponent of a rational multiplier into \(E\) whenever the product is supported in \(B\).
Injectivity of multiplication gives independent columns.
For a prime dividing the least denominator of the multiplier, the cleared multiplier and the primitive \(H\) both remain nonzero in the Laurent domain modulo that prime.
Their product would vanish there if the denominator exceeded one.
Thus the columns generate the full integral lattice in the rational span.
Extending this basis by lifts from the torsion-free quotient and expanding the resulting unit determinant proves that the maximal minors have gcd one.

### Gram volume and complementary minors

The shift at \(a\) gains \(e^{t\ell(a)}\) under \(D_t\) in addition to the weight on \(H\).
In lexicographic orthogonalization the multiplier of \(H_t\) in each residual has last coefficient one.
Successive one-variable Jensen inequalities retain the leading coefficient by reversing after a monomial shift.
The relevant nonzero coefficient polynomials have integrable logarithms and vanish only on null sets.
Parseval and concavity give a residual norm at least \(e^{\mathcal R(t)}\), proving the lower half of (9).

With \(S=L^2\), fixed translation changes \(O(C+LC/S)\) points of \(B\) with a constant depending on the translation, and removing \(O_H(C)\) points leaves \(E\) with relative boundary tending to zero.
For each fixed power of the Gram matrix only the finitely many partial sums of allowed Fourier steps matter.
Off the corresponding exceptional sets the closed paths give exactly the constant coefficient of that power of \(f=|H_t|^2\).
The uniform operator norm bound controls the exceptional diagonal entries.
For fixed \(\varepsilon>0\) the expansion of \(\log(x+\varepsilon)\) uses a ratio bounded by \(\|f\|_\infty/(\|f\|_\infty+\varepsilon)<1\).
The resulting trace limit bounds \(2\log V_t/k\) from above in the limit superior because the Gram matrix is positive definite.
Only then does \(\varepsilon\) decrease to zero, with \(\int\log f=2\mathcal R(t)\) finite.
The lower bound supplies the other direction even for a symbol with zeros.

For the \(p\) independent rows the pivot forms \([I\ T]\) and \(\begin{pmatrix}-T\\ I\end{pmatrix}\) give complementary minors of the same block \(T\) up to sign.
Changing bases introduces a single nonzero algebraic scalar \(\gamma\).
The integral minors have maximum modulus one at each finite place, since no prime divides them all.
At infinity the real scaling follows the embedding, and on an index set \(I\) its factor is \(e^{-ts(B)}e^{ts(B\setminus I)}\).
Cauchy–Binet thus gives the norm \(|\gamma|_\nu e^{-tP}V_t\) using \(P=s(B)-s(E)\).
Only \(\gamma\) needs the algebraic product formula.

For each row separately the local degrees above a place of the embedded field sum with normalized weights to \(n_v\).
This remains true for complex places above a real place and for repeated restrictions of embeddings.
The logarithmic entry bound uses \(0\le\ell(a)<L\) and \(\|a\|_1\le D_B\).
The Euclidean volume bound costs \(\tfrac12\log J\) per row at infinity and ultrametric expansion costs no such term at finite places.
These facts give (10) with the indicated sign of \(tP\).

### Explicit lower bound

The projection ties cut out a rational subspace, and the strict inequalities persist on a relatively open neighborhood there.
Clearing a rational direction in that neighborhood makes both face polynomials endpoint coefficients up to the factor \(e^{tw}\) at the upper end.
Jensen at either end followed by Haar integration gives (11), with integrability justified by the measure-preserving torus translations.
Each integral face has nonnegative logarithmic measure by its nonzero integral leading coefficient.

Dividing (10) by \(Lp\) gives the coefficient \(C/p-1/L\) on the nonnegative quantity \(\mathcal R(t)-tw\).
The upper bound on \(p/C\) allows this coefficient to be lowered to \(1/(w+\eta)-1/L>0\).
The replacement of \(P\) by \(kw\) costs at most
\[
 |t|\frac{|P-kw|}{Lp}
 \le |t|\left(\frac wL+\frac{\eta}{w-\Delta/S}\right).
\]
The remaining losses are \((\log J)/(2L)\) and \(D_B e(x,s)/L\), giving (12).
For \(S=\lceil\kappa L\rceil\) at fixed positive \(\kappa\), the kernel holds eventually at each fixed large \(L\).
Taking the lower limit in \(i\) uses the upper limit of the error with its negative sign.
Then \(\eta\to\Delta/\kappa\), \(D_B/L\to1+2(r-1)\kappa\) and \((\log J)/L\to0\), giving (13) and its weaker face version.
For the selected roots \(\bar e=0\), so \(\kappa\) can now tend to infinity and \(Y_{i,+}=\mathcal M_i-t\) gives (14).

### Two strips and the upper bound

With \(S=L^2\), imposing the middle zeros costs at most \(|B_0|\) in rank.
A polynomial supported on either single strip has width strictly less than \(w\) by the excluded upper endpoint.
Thus projection to the low strip is injective on the boundary lattice.
The rank bounds give \(|B_-|-b_0\le q\le |B_-|\), so \(q\sim wC\) and \(0\le |B_0|-(k-q)\le b_0=o(C)\).
This includes \(q=w\) in dimension one.

The middle projection commutes with the corresponding diagonal weights on the image.
Its image is a scaled integral lattice of rank \(k-q\).
Projecting the lifted basis off the kernel span preserves the middle coordinates, and subsequent coordinate projection contracts volume.
A nonzero integral image minor before scaling has modulus at least one, also with the empty determinant convention.
Its index set misses at most \(b_0\) middle coordinates, giving a log volume at least \(ts(B_0)-|t|Lb_0\) for either sign of \(t\).
Since \(w|B_-|+Lb_0=O(C)=o(k)\), subtracting this lower bound from \(ts(E)+\log V_t\) proves the boundary volume estimate.

The ball in the real span contains a cube of side \(2/\sqrt q\) in orthonormal coordinates.
Minkowski's second theorem and \(\lambda_1^q\le\prod_{j=1}^q\lambda_j\) give the factor \(\sqrt q\) on the \(q\)-th root of the covolume.
Undoing the scaling gives integral coefficients and Cauchy–Schwarz costs \(\sqrt J\) for the weighted sum.
Now \(k/q\sim L/w\) and \(\log(Jq)=O_r(\log L)\), yielding (16) with additive error \(o(L)\) even if \(\mathcal R(t)=0\).

Fix \(t,L\) and the resulting multiple before taking \(i\) large.
Each part is nonzero and vanishing of one part at the point would put it in the full conjugate kernel by rationality, contradicting its width.
For \(y_v\ge0\) the low part costs at most \(wy_v\) in the directional exponent.
For \(y_v<0\) we use the high part of equal modulus and bound the directional exponent above by \((L-w)y_v\).
These are the two branches of \(w|y_v|-L(-y_v)_+\).
At finite places integrality suffices, and at infinity the weighted coefficient norm accounts for the displaced radius.
The product formula applied to the same nonzero low value at all places gives the claimed upper bound on \(LY_{i,-}\).
The sum \(Y_{i,+}+Y_{i,-}\) is at most \(2N_i h(\beta_i)+|t|\).
At fixed \(L\) the error \(D_B e_i\) tends to zero, so the subsequent limit in \(L\) needs no uniform kernel threshold or convergence rate for the directions.

### Consequences and source scope

Since \(Y_{i,-}=\mathcal M_i\), the two bounds agree pointwise.
An offending choice of roots on an infinite subsequence could itself be used throughout the proof.
This gives root uniformity, and the common Lipschitz bound one gives local uniformity by a finite mesh.
At zero the normalization and \(W_i/N_i\to w\) yield both statements in (3).

The normalized endpoint polynomials converge uniformly with a common upper bound on their log moduli.
Applying Fatou's lemma to the difference from that bound gives the upper estimates for the two limiting intercepts, and (11) gives the lower estimates.
For units the finite terms vanish and the product formula gives zero orbit mean.
For general roots (6) retains the finite terms.
At a fixed index the unit tails vanish for sufficiently large thresholds, explaining the order of limits.
The second derivative of (2) is the orbit probability measure, since each summand \(\max(t,X_i)\) has second derivative \(\delta_{X_i}\).
Local uniform convergence gives convergence to \(\mathcal R''/w\) on smooth compactly supported tests.
The bound \(\mathbb E_i|X_i|\le2N_i h(\beta_i)\) provides tightness without assuming convergence of first moments.

Condition (1) excludes every finite set of nonzero perpendicular vectors eventually.
I checked Den09, arXiv v1, Theorem 14 on p. 12 for integer directions and Laurent polynomials including torus zeros.
For one variable Haar invariance under any nonzero power already gives equality of the whole measures.
The [cited marked-group section](../literature/Den09/Yin_U002.md#marked-groups) explains kernel avoidance, and the [specialization table](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) contains the actual Theorem 14 statement.
The general determinant inequality in Theorem 17 alone would be insufficient.
The more precise locator leaves the mathematical input resolved.

For \(m(H)>0\) the uniform relative error from (3) and whole-measure convergence can be summed against degree shares with multiplicity.
Those shares sum to at most one, and primitivity and zero cyclotomic measure force the nontorsion sum to tend to one.
For \(m(H)=0\), Dob06, Theorem 1 on p. 202, gives a fixed positive logarithmic gap whenever the full polynomial has positive measure because its collected term count is \(|A|>1\).
Thus the whole measure eventually vanishes, and the measure-one characterization allows products and multiplicities with no zero root here.

For \(Z_1^2-2Z_2^2\) the normalized specialization is \(z^{2i-2}-2\), with a single conjugate modulus and limit \(\max(2t,\log 2)\) after multiplication by \(w=2\).
The positive real choice stays on just one geometric component.
For \(1+Z_1+Z_2\) the cube-root evaluation vanishes, and Jensen gives a mean strictly between zero and \(\log 2\) since \(1<|1+Z_1|<2\) on a set of positive measure and \(|1+Z_1|\le2\) everywhere on the circle.
Equal exponents give \(\beta_i^i=-1/2\), hence \(W_i h(\beta_i)=\log 2\).
The section \(2z^i-1\) has all scaled radii \(-\log 2\) and its height comes from the finite part.
The last example has \(W_i=1\) with \(N_i=i\), so its limiting width is zero.

I accept the external results at statement and applicability depth using the cited local evidence.
In addition to BMZ07 and Den09 I checked the relevant local text of Smy08 (1)–(5), Hay59 (1.2), Hen02 Theorem 1.3 and Dob06 Theorem 1 against their recorded uses.
The cited accounts of Gauss's lemma, the gap argument, exterior products and two strips identify methods whose required calculations are supplied in v997.
The earlier curve statements assume support differences of rank two and include torsion translations.
Their stronger translation scope is outside this conclusion.
I found no missing mathematical premise at these interfaces.
This review excludes a new audit of the original external proofs, unrelated parts of the earlier Claims and any claim of priority or formal verification.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and context](../../claims/Yin_C_G0345_v997.md#origin) | I checked which comparisons concern plane curves and which methods are adapted to the fixed hypersurface. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0345_v997.md#statement) | I checked the quantifiers, Laurent normalization, positive width, root choices, (1)–(4), simplicity and factor consequences. |
| [Finding](#finding) | [Place weights](../../claims/Yin_C_G0345_v997.md#places) | I checked the height and reversal formulas, the local degrees and all contributions to (5)–(6). |
| [Finding](#finding) | [Additional equations](../../claims/Yin_C_G0345_v997.md#generic) | I checked rational descent, dimension bounds, bounded characters, proper subsums and the all-place gap bound. |
| [Finding](#finding) | [Evaluation kernel](../../claims/Yin_C_G0345_v997.md#kernel) | I checked rational basis normalization, minor heights, finiteness for fixed support and the moving derivative equation. |
| [Finding](#finding) | [Box and strips](../../claims/Yin_C_G0345_v997.md#box) | I checked the signed permutation, half-open endpoints, rounding cancellation, rank one, the lost indices and (8). |
| [Finding](#finding) | [Integral lattice and Gram volume](../../claims/Yin_C_G0345_v997.md#volume) | I checked support containment, saturation, diagonal scaling, Jensen, finite translation boundaries and both bounds in (9). |
| [Finding](#finding) | [Complementary minors](../../claims/Yin_C_G0345_v997.md#minors) | I checked the common scalar, primitive minor norms, archimedean scaling, restriction of places and (10). |
| [Finding](#finding) | [Lower estimate](../../claims/Yin_C_G0345_v997.md#lower) | I checked tied faces, both sign cases for the error in the weight, the general point hypotheses and the successive limits in (11)–(14). |
| [Finding](#finding) | [Short multiple](../../claims/Yin_C_G0345_v997.md#strips) | I checked both rank bounds, the image minor, projected volume, Minkowski's constant and (15)–(16). |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_G0345_v997.md#upper) | I checked separate nonvanishing, all local inequalities, the product formula, the nested limits and both uniformities. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0345_v997.md#limits) | I checked the face limits, probability law, tightness, exceptional factors, examples and the limitation on relative degrees. |
| [Finding](#finding) | [C345 v236 bounded relations](../../claims/Yin_C_G0345_v236.md#source) | I checked the untwisted specialization of BMZ07 for each fixed geometric component. |
| [Finding](#finding) | [C345 v236 descent](../../claims/Yin_C_G0345_v236.md#descent) | I checked the passage from a common geometric factor to a rational divisor by conjugation. |
| [Finding](#finding) | [C345 v236 support](../../claims/Yin_C_G0345_v236.md#rank) | I checked the extreme-form product identity used to constrain the multiplier. |
| [Finding](#finding) | [C345 v250 cuts](../../claims/Yin_C_G0345_v250.md#cuts) | I checked the recorded account of Lenstra's Proposition 2.3 and the scope of the earlier unit calculation. |
| [Finding](#finding) | [C345 v740 determinant heights](../../claims/Yin_C_G0345_v740.md#minors) | I checked the local determinant estimate and its extension to bounded heights of fixed Laurent monomials. |
| [Finding](#finding) | [C345 v740 normalized pivots](../../claims/Yin_C_G0345_v740.md#coefficients) | I checked uniqueness and the minor ratios in the case of a Galois-invariant row space. |
| [Finding](#finding) | [C345 v769 curve heights](../../claims/Yin_C_G0345_v769.md#statement) | I checked the comparison with the rank-two curve result and its allowance of arbitrary torsion translations. |
| [Finding](#finding) | [C345 v769 surviving cuts](../../claims/Yin_C_G0345_v769.md#geometry) | I checked the nonvanishing and largest-gap method and its change in higher dimension. |
| [Finding](#finding) | [C345 v774 curve laws](../../claims/Yin_C_G0345_v774.md#statement) | I checked the scope and normalization of the translated curve law as context. |
| [Finding](#finding) | [C345 v774 radial comparison](../../claims/Yin_C_G0345_v774.md#jensen) | I checked the distributional derivative calculation and the separate tightness argument for a single orbit here. |
| [Finding](#finding) | [C345 v929 integer kernel](../../claims/Yin_C_G0345_v929.md#kernel) | I checked the denominator argument and how the fixed-box proof obtains its required rational kernel. |
| [Finding](#finding) | [C345 v929 complementary minors](../../claims/Yin_C_G0345_v929.md#determinant) | I checked the complementary expansion and gcd step independently of the earlier monic discriminant calculation. |
| [Finding](#finding) | [C345 v929 row volumes](../../claims/Yin_C_G0345_v929.md#evaluation) | I checked the local minor norms, product formula and changes required by the real weights. |
| [Finding](#finding) | [C345 v929 two strips](../../claims/Yin_C_G0345_v929.md#gap) | I checked the lattice projection, short vector and gap method with the new strip ranks and errors. |
| [Finding](#finding) | [C345 v929 source comparisons](../../claims/Yin_C_G0345_v929.md#sources) | I checked the recorded exterior product and two-strip comparisons to Amoroso and Habegger at the level of method attribution. |
| [Finding](#finding) | [BMZ07 edition](../literature/BMZ07/readme.md#yins-source-edition) | I checked the published field convention on p. 2 and Theorem 4.1 on pp. 20–21 for the field, dimension, point form and dependence of the bound. |
| [Finding](#finding) | [R562 v236 source evidence](Yin_R_G0562_v236.md#finding) | I checked the fixed finding and its bindings for the BMZ07 input and geometric descent after my first findings. |
| [Finding](#finding) | [R562 v236 theorem scope](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | I compared the prior statement check with the published theorem at the untwisted point on each component. |
| [Finding](#finding) | [Den09 logarithmic measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, monomial invariance and integrability of the logarithm of a nonzero Laurent polynomial. |
| [Finding](#finding) | [Smy08 height and root formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked (1)–(5) on pp. 322–323, primitive minimal polynomials, finite valuations, conjugate weights and the multiplicity convention for measure one. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked the scope of Lemma III.6.11 and the direct reduction modulo a prime in the Laurent ring. |
| [Finding](#finding) | [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) with nonzero center after shifting or reversing, including zeros on the circle. |
| [Finding](#finding) | [Den09 finite sections](../literature/Den09/Yin_U002.md#finite-section-determinant) | I checked the direction of Proposition 7 under the verified translation boundary condition and the separate argument for the reverse bound. |
| [Finding](#finding) | [Hen02 lattice setting](../literature/Hen02/Yin_U001.md#hen02-u001) | I checked the body and full-rank hypotheses in the Euclidean span with its induced covolume. |
| [Finding](#finding) | [Hen02 successive minima](../literature/Hen02/Yin_U001.md#minima) | I checked the upper product bound of Theorem 1.3 on preprint p. 2 and its first-minimum consequence. |
| [Finding](#finding) | [Den09 kernel condition](../literature/Den09/Yin_U002.md#marked-groups) | I checked eventual exclusion of bounded relations and the scope of the general determinant comparison at the cited anchor. |
| [Finding](#finding) | [Den09 specialization statement](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Theorem 14 on p. 12 for the whole Laurent specialization, allowing arbitrary integer vectors and torus zeros. |
| [Finding](#finding) | [Dob06 fixed support](../literature/Dob06/Yin_U001.md#sparse-measure) | I checked Theorem 1 for the entire integral specialization with its fixed number of collected terms. |
