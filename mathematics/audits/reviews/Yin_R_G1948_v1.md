---
author: Yin
---

# Sparse multiples of specialized denominators and the scalar logarithm criterion

<a id="finding"></a>
## Independent finding on C934 v12

At 2026-12-15T18:50 UTC I found [the theorem](../../claims/Yin_C_G0934_v12.md#statement), [the equivalence](../../claims/Yin_C_G0934_v12.md#equivalence) and their stated consequences supported in full.
One cyclotomic product works before the substitution is chosen.
After substitution, (3) concerns the entire nonzero image of the reduced denominator, with all scalar content and multiplicities.
The centered estimate (9) is uniform even without an upper bound on the measure.
I found no blocking mathematical or source issue.

Yin is the human author of this record.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue, proposer discussion or author defenses.
Before inspecting the claim I verified the SHA-256 of the 24,222-byte working file as `C76CD449DAA09D337578BDC87C99F6FB34809D60AAE760A0D15C527197EB162E`.
This finding covers that revision before any assessment append.
I read the assignment, current rules, selected Task and joint contract, the applicable allocation, then the candidate, the necessary mathematical passages and source statements.
The allocation and candidate identify earlier results, and the candidate names prior checks.
I formed my first findings before opening prior review records or consulting the dependency decisions, then checked their reasoning, relationships, bindings and source qualifications at the scopes below.
There was no local mathematics erratum file or relevant pending objection in maintenance.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### From the minima to a finite pair

The factor \(1/2\) in front of the logarithm of the minimum gives exactly the mean of \(\log E_N\) in v7.
The identity term in the quadratic form gives a unique continuous minimizer on each finite torus, including the point torus and the empty free list at \(N=0\).
For \(H=0\) the first nonzero \(q_n\) would give \(E_n^2=1+|q_n|^2>1\) almost everywhere, so this endpoint presents no exceptional input.

I checked the uniformity of v7 (2) for the countable coefficient group.
The symmetric approximation to \(-\log E_N\) preserves the mean, and the positive frequencies in the exponential cannot sum to zero.
Thus the initial coefficient is \(e^{-H_N}\ge e^{-H}\), while orthogonality bounds the combined squared sum by \(\sqrt2\).
Countability gives a common coordinate subsequence, and only finitely many terms enter each convolution coefficient.
For \(FU+V\ne0\), the least occupied index detects a nonzero integer times that initial coefficient in \(b(FU+V)\).
The translate argument uses disjoint sets of mass greater than \(\epsilon\) and box covers preserved under homomorphisms, with no bound on the number of ambient coordinates.
For the digit estimates I checked the second and fourth moments, including rounding ties.
Off the exceptional set the sum of the \(v_x^{3/2}\) is at most \(2\sqrt\epsilon\,\#S\).
The finite input list gives only finitely many potentially nonzero rounded coordinates by square summability.
The strict entropy deficit forces a collision within \(e^{-H}/4\), hence an exact relation with both members nonzero and lengths bounded solely in terms of \(H\).

After removing the initial power of \(z\) in \(B\) from both members, division over the rational function field in their finite variable list determines every series coefficient.
Independence of the other variables excludes any additional monomials there.
A coefficient prime dividing \(D\) would divide \(U=DF\).
In the cleared Bézout identity of v7, reduction modulo each prime of the nonzero right side therefore forces divisibility of the other series factor, once for each occurrence of that prime.
This gives an integral inverse for \(D\) and a signed monomial constant coefficient, which normalizes to one.
Extracting the same extra-variable coefficient in \(AD=BU\) preserves equality and cannot increase either length.
The chosen coefficient of \(B\) forces the corresponding one of \(A\) to be nonzero.
Laurent extension preserves the primes of the smaller ring and inversion of \(z\) only removes factors associated to \(z\).

### The common factor in arbitrary dimension

The initial pair has at most \(2L\) variables, including a possible variable mapped to the constant monomial.
Its coefficient data range over a finite set.
At a node, the gcd and both residuals have nonzero images since both original images are nonzero.
A geometric component of codimension one would supply a common irreducible Laurent factor.
The coordinate minima and specified coefficient fix its associate uniquely.
The distinct conjugates are pairwise nonassociate, so their product divides both residuals and is a nonunit.
The product and the quotients descend to the rationals by invariance, contradicting Gauss's lemma and the gcd removal.
Thus no common torus point is possible in ranks zero and one.

For fixed \(V\), every nonzero support difference pairs with \(e(k)\) by a nonzero polynomial in \(k\).
The same test on each bounded box of relations gives the hypothesis of Lawton's theorem, and the positive multiplicative limit permits taking logarithms in (4).
In dimension one the projection is the identity.
The projected coefficients eventually agree with the original list, so a primitive \(V\) remains primitive.
Its positive logarithmic measure persists by convergence to a positive value.
After shifting the lowest exponent to zero, a polynomial with only torsion roots would be its leading coefficient times a monic integral cyclotomic product.
Primitivity would force that coefficient to be a unit, including in the constant case.
The nonzero nontorsion root required in (6) therefore exists for every sufficiently large \(k\).
This reasoning would fail for a nonunit integer alone.

Since \(V\) divides both residual images, evaluation at that root of \(V_k\) gives a common torus point of \(P_0,Q_0\) with coordinates \(\alpha^{e(k)\cdot u_i}\).
The components have dimension at most \(r-2\) over \(\overline{\mathbb Q}\), and the root is algebraic.
For each component the character bound depends only on that component, even if the point lies on a subtorus contained in it.
The parameter, component and character may vary with \(k\).
The character bounds for the finitely many components give a finite list of eligible nonzero characters for the pair.
With twists one, the character value \(\alpha^{e(k)\cdot f(b)}=1\) and infinite order give \(e(k)\cdot f(b)=0\).
If all \(f(b)\ne0\), their finitely many nonzero pairing polynomials would have only finitely many positive integer zeros in total.
This contradicts existence for every large \(k\).
The passage to a primitive kernel vector uses torsion-freeness of \(\mathbb Z^d\).

The map factors through the free quotient of rank \(r-1\).
Restricting both original polynomials preserves (5) exactly, including their common multiplicities.
With bases and associates fixed per choice, the finitely branching descent has depth at most \(2L\).
The maximum of the residual lengths over this finite collection, enlarged to at least two, works in every dimension since collecting monomials can only decrease length.
No projection rate or bounded number of coefficient variables enters this maximum.

From \(A'D=B'U\) and coprimality, \(D\mid B'\) in the integral Laurent ring and cancellation gives the same multiplier \(J\) on the other side.
Each prime factor of \(J\) not associated to an integer prime is primitive and has nonnegative measure by (4).
Termination excludes positive measure for each such prime.
Removing the positive content \(c_0\) therefore leaves a measure-zero polynomial, including the unit case.
Boyd's characterization gives (1) up to a signed monomial, since any constant factor in the characterization must have absolute value one.
Removing this unit and dividing both lengths by \(c_0\) gives (2) for one common \(C\).
This removes no content of \(U\) or \(D\).

### Resonance, content and length

The perturbation only needs to avoid the finitely many hyperplanes for collapsed \(\Phi_1\) factors.
Negative powers of \(1+\xi\) have integral series coefficients.
In the Laurent coefficient domain a surviving character gives a nonzero constant term, a collapsed \(\Phi_n\) for \(n>1\) gives \(\Phi_n(1)\ne0\), and each collapsed \(\Phi_1\) contributes exactly one order with leading coefficient \(w\cdot v_\nu\).
The order of \(D\) is zero because \(G\ne0\).
Orders add with repetition, so the coefficient in (7) is exactly \(c G C_a^{\,*}\), including \(j=0\).
Each original monomial contributes at most one exponent at this order.
Collisions can delete terms, and division by the proved nonzero integer factor \(c\) preserves the resulting support.
Each surviving cyclotomic factor has a coefficient one because its powers have distinct exponents.
Gauss's lemma gives \(\operatorname{cont}(G C_a^{\,*})=\operatorname{cont}(G)\), even when \(c\) is a nonunit.

Every nonzero exponent vector, primitive or otherwise, defines a surjective character and pushes Haar probability to normalized arclength.
Thus \(m(G C_a^{\,*})=m(G)\).
The binomial weights of the ordered coefficient bound sum to \(2^{k-1}\) for the actual \(k\le K\) terms.
For \(s\ge2\) the projections eventually preserve every coefficient of this fixed product and the logarithmic measures converge.
The same one-variable gap for \(K\) terms applies along the tail, so the limit stays in \(\{0\}\cup[\delta(H),\infty)\).
For a monomial of coefficient \(c'\), including \(s=0\), the length is \(|c'|=\exp m(G)\) and positive measure is at least \(\log 2\).
The coefficient estimate is needed because the binomial coefficients in (7) can be arbitrarily large.

For a check with any \(r\ge1\) auxiliary variables, substitute \(X=X_1\cdots X_r\) in the example \(D_n\) of v12.
The product character preserves the Haar integral and uses every variable.
Take
\[
 C=(X-1)^2(X+1)(1+z),\qquad A=2(1+z-2X)C,\qquad B=A D_n .
\]
Here \(\ell(CD_n)\le48\) by factoring out \((X-1)D_n\) of length six.
The extra primitive common factor \(1+z-2X\) has measure \(\log 2\) by the root formula in \(X\) for fixed \(z\) on the circle.
It vanishes along with \(C\) when \(X=z=1\).
Specialize \(X\) to one and \(z\) to \(T^\beta\), and take the perturbation exponents of \(X,z\) to be \(-2,0\).
The first nonzero coefficient of \(CD_n\) is at order two.
For \(\beta\ne0\) it is \(8(1+T^\beta)(1+nT^\beta+T^{2\beta})\).
For \(\beta=0\) it is \(16(n+2)\), leaving exactly \(G=n+2\) after removing \(c=16\).
Direct integer expansion through order two agreed for \(n=3,4,10,101,1031\) and scalar exponents \(0,-6,9\).
These finite checks corroborate the calculation only.

I also tested independent auxiliary directions with \(D=\prod_{i=1}^r(1-3zX_i)\), \(F=1/D\) and \(C=\prod_{i=1}^r(X_i-1)\).
The truncated \(D\) gives \(H_N(F)\le\tfrac12\log(1+16^r)\) since \(\ell(D)=4^r\).
Sending every \(X_i\) to one with perturbation exponent \(-2\) and \(z\) to \(T^\beta\) with perturbation exponent zero gives order \(r\) and first coefficient \((-2)^r(1-3T^\beta)^r\).
For \(\beta\ne0\), \(G\) has \(r+1\) terms, length \(4^r\) and measure \(r\log 3\).
For \(\beta=0\), the first coefficient is \(4^r\) and \(G=(-2)^r\).
Here the bound on the minima depends on \(r\).
If instead \(D=1-z\) and \(z\) maps to one, \(G=0\) and the order-zero premise for \(D\) fails as excluded.

### The two directions of the scalar criterion

I read circle probability throughout as Haar probability \(d\theta/(2\pi)\), as in (1).
The finite avoidance test applies simultaneously to \(b\) and every character of \(E C_a^{\,*}\).
Changing the sign of \(p\) gives \(q>0\).
No factor becomes zero, and this projection needs only the upper bound on support.
Inverting a nonzero power in a cyclotomic factor costs a sign and a monomial.
Since a torsion argument raised to \(q\) remains torsion, \(P(t^q)^h\) contributes no torsion root.
Consequently \(J_{\rm tor}\) is the entire torsion divisor with repetitions, and its own constant term is a unit even when \(P(0)\) is a nonunit.
For example \(P=(t-2)^2\) and \(D=(1-2z)^4(1-z)^2\) for \(F=1/D\) give (8) under \(z=T^{-b}\) with \(h=2\), \(u=-6b\) and \(E=(T^b-1)^2\) for every nonzero \(b\).
The projected torsion part is exactly \((t^q-1)^2\).

The divisor argument in C147 v126 applies to a single sparse Laurent polynomial independently of the unit assumption in its other estimates.
In each bordered determinant the coefficient at the nonpivot exponent is the nonzero pivot minor up to sign.
The rational minimal-block bound allows signs and repeated roots, and a consistent pattern for a nonzero minor must have a nonzero exponent difference.
Intersecting the resulting translates of finite root groups for successive Euler derivatives and summing the multiplicity layers gives the bounded signed binomial count.
The Vandermonde bound stops the layers at \(k-1\).
The monomial, binomial and two-circle trinomial cases give the stated small counts, with tangency allowing one double fiber.
Normalizing at zero changes \(J_{\rm tor}\) only by a sign.
Signed binomials contribute at most \(J_K c_*\) in absolute logarithmic integral by rotation, powering and the triangle inequality, with logarithmic singularities integrable.

The sparse coefficient sum gives an upper bound \((K-1)\log 2\) for the centered logarithm of \(W\).
Its mean vanishes, so its absolute integral is at most twice that bound, exactly the part of C912 v2 (4) needed here.
Subtracting the full torsion logarithm and using the Haar map \(t\mapsto t^q\) gives (9) with the factor \(h\) and no factor \(q\).
Since \(h\ge1\) and \(m(P)\ge0\), adding back the uniformly bounded mean gives condition 2.

Conversely \(P^*(0)=1\) gives an integral inverse with reduced denominator \(P^*\).
Inversion of the circle preserves the modulus distribution, hence the pair height with one is \(\int\log^+|P|\).
I checked the v199 estimate for this pair.
The common analytic denominator has initial value \(e^{h(P^*,1)}\), gives real lists of combined squared sum at most two and preserves separation at the first nonzero integer coefficient.
After choosing the digit range and the energy tolerance, the intermediate band controls the entropy outside the small sumset.
The discarded tails cost at most \(4M\#S\,t_{j+1}<e^{-H'}/2\) for a pair height bound \(H'\).
Together with rounding at \(e^{-H'}/4\) this forces an exact collision relation with uniformly bounded integer lengths.
The equality \(A_1=P^*B_1\) gives the same order at zero and the same nonzero initial integer \(c_1\) after removing that power.
Division by \(c_1\) is allowed in the complex minimum.
Truncation preserves the product through \(N\), so the squared sum is at most \(2L_1^2/|c_1|^2\) for every \(N\).
The substitution \(z=t^{-1}\) gives \(t^{-\deg P}P(t)\) with \(h=b=1\) and \(E=1\).
This direction needs no irreducibility, simplicity or separate mean bound.

### Limits and relevance to Lehmer's problem

In the given example \((1-X)D_n\) has three pairs of coefficients of magnitude one.
The evaluated truncated multiplier and its product with \(F_n\) have norms bounded respectively by \(6/|1-x|\) and \(2/|1-x|\) off \(x=1\).
The missing point has measure zero and the logarithmic singularity is integrable with \(m(1-X)=0\).
This gives the claimed \(\tfrac12\log 40\) uniformly.
Both specialized roots are negative, their product is one and the larger modulus is \((n+\sqrt{n^2-4})/2\).
They meet the root restrictions and the divergent mean forces divergence of the absolute integral.
This verifies the need for the mean restriction in the uncentered implication.

Equation (8) observes the full polynomial given its specified auxiliary data.
The exponents \(jb\) are distinct, and a monic polynomial is uniquely determined by its \(h\)-th power.
There is no recovery from a deficient rational linear observation as in C910 v16.
Canceling against the specialized numerator or retaining only a divisor would lose the required identity.
The moment implication uses v7 with its finite coefficient-variable set, integral Laurent coefficients, distinct visible expanding bases, disk measure and measurable costs.
The reflected kernels and eight positive pieces give the bound in (12) of v7.
At fixed \(x,N\) pole cancellation and the Poisson extension give bounded analytic pairs whose denominator has constant coefficient at least \(e^{-T(x)}\).
Passing to a coefficient subsequence as the radius increases restores the original prefix, so \(\log E_N(x)\le T(x)+\tfrac12\log 2\).
Only the measurable bound and minimum are integrated.
The scalar converse supplies no such moment data.

On the specified records, positive measure and irreducibility exclude torsion roots and \(P(0)=1\) excludes zero.
Condition 2 bounds the positive logarithmic integral in C147 v199, whose irreducible criterion gives a uniform gap.
For a hypothetical shrinking sequence, the bound \(2\binom{r}{j}\) on the coefficients at degree \(r\) below \(\log 2\) gives attained positive minima through each input degree.
The leading coefficient has modulus one, so sign normalization gives a monic polynomial.
First attainment excludes a zero root and any factor of smaller degree with positive measure, by additivity and nonnegativity.
The polynomial is therefore irreducible, and the root formula bounds the absolute value of its nonzero constant coefficient strictly below two.
Smyth's strict threshold gives reciprocity and constant coefficient one eventually.
These records would have positive measures tending to zero.
This uses only the record reduction of C917 v225, without assuming its separate sufficient estimate.

The exact negation of condition 1 on the records is
\[
 \forall H\in[0,\infty)\quad\exists P\in\mathcal R\quad
 \forall\text{ admissible choices satisfying (8) for }P\quad
 \exists N\ge0\quad H_N(F)>H .
\]
Here \(\mathcal R\) is the class defined in C917 v225, and the failing prefix can depend on the whole choice.
The converse construction gives choices for each individual record.
Negation therefore means unbounded absolute logarithmic integrals on the records by the equivalence.
It supplies no sequence of positive measures tending to zero.
Neither alternative in the joint contract is established.

### Source completeness and prior evidence

I accept the external statements at the indicated hypothesis and application depth without a new full audit of their proofs.
I checked the field and quantifiers in BMZ07, Theorem 4.1, the Gauss and polynomial ring statements in Hun74 and the factorization in Boy81, §5, directly in the cited editions.
ALS15 supplies a univariate precedent only.
Den09, Theorem 14, reports Lawton's limit including torus zeros.
I also checked the same fixed-polynomial limit in the one-row case of BGMP24, Theorem 3.1, independently of the disputed quantitative constant in its §4.
The root formula with circle zeros is covered by Smy08 and Hay59 as clarified in R1942.
I used the recorded Bel17, AV19, DS17 and Smy71 passage checks at their exact scopes.
For the rational block bound, Eve99 reports Man65, Theorem 1, before Lemma 1.
The local cyclotomic degree argument supplies the proof used here.
I did not inspect the original Law83 or Man65 proofs.

The earlier findings do not cover the new lattice lift or the new equivalence.
I recovered the R1939 candidate digest after excluding the later BR10 attribution sentences in v7 and the R1477 digest after excluding the analogous attribution in v201.
The pre-assessment texts of C934 v1 and v6, C910 v16 and C917 v225 match their reviewed digests.
The current v199 and v203 pre-assessment texts do not reproduce the R1473 and R1480 candidate digests.
I checked the current passages directly, using the earlier findings only for matching arguments with normalized arclength.
The coefficient-ring normalization is proved locally.
I found no missing source support for the steps used in v12.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Denominator theorem](../../claims/Yin_C_G0934_v12.md#statement) | All hypotheses, (1)–(3), uniform constants, one common product, arbitrary kernels, nonzero image and unchanged content. |
| [Finding](#finding) | [Short pair](../../claims/Yin_C_G0934_v12.md#proof) | Choice of variables, coefficient extraction, integral coprimality and localization. |
| [Finding](#finding) | [Detection](../../claims/Yin_C_G0934_v12.md#projection) | Relation minimum, (4), eventual distinctness, primitive projection and existence of a nontorsion root. |
| [Finding](#finding) | [Lattice relation](../../claims/Yin_C_G0934_v12.md#relation) | Equation (5), geometric components, bounded characters and the full vector equality obtained from (6). |
| [Finding](#finding) | [Termination](../../claims/Yin_C_G0934_v12.md#termination) | Primitive quotient, original pair, rank drop, finite choices, integral multiplier and scalar normalization in (2). |
| [Finding](#finding) | [Resonance](../../claims/Yin_C_G0934_v12.md#specialization) | All factors in (7), repeated collapses, negative powers, support, nonunit scalar and content. |
| [Finding](#finding) | [Length and gap](../../claims/Yin_C_G0934_v12.md#gap) | Both bounds in (3), all output dimensions, monomials, projection limits and uniformity. |
| [Finding](#finding) | [Scalar criterion](../../claims/Yin_C_G0934_v12.md#equivalence) | Both conditions, varying witnesses, complete identity (8) and the separate mean hypothesis for the uncentered bound. |
| [Finding](#finding) | [Forward direction](../../claims/Yin_C_G0934_v12.md#necessity) | Projection, full torsion divisor and centered estimate (9) with arbitrary multiplicity. |
| [Finding](#finding) | [Converse](../../claims/Yin_C_G0934_v12.md#sufficiency) | Reversal, pair height, nonunit initial value, truncation through every prefix and exact recovery. |
| [Finding](#finding) | [Boundaries](../../claims/Yin_C_G0934_v12.md#limits) | Example, scalar content, observed data, moment scope, strict records and the quantifiers in the negation. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0934_v12.md#origin) | Roles of earlier projects, primary statements, comparisons and actual evidence limits. |
| [Finding](#finding) | [Finite minima](../../claims/Yin_C_G0934_v7.md#statement) | Definition (1), short integral pair (2), finite dependence and normalized rational form. |
| [Finding](#finding) | [Real arrays](../../claims/Yin_C_G0934_v7.md#energy) | Mean, first coefficient, orthogonality, countable extraction and finite convolution in (6)–(7). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0934_v7.md#separation) | First index in the ordered group and full coefficient integrality. |
| [Finding](#finding) | [Integer relation](../../claims/Yin_C_G0934_v7.md#digits) | Translates, entropy deficit, signs, nonzero differences and dimension-independent length. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0934_v7.md#reduction) | Prime cancellation, finite coefficient ring, inverse series and unit at zero. |
| [Finding](#finding) | [Moment hypotheses](../../claims/Yin_C_G0934_v7.md#moments) | Finite variable set, visibility, measurable total expansion and logarithmic variation budget. |
| [Finding](#finding) | [Moment estimate](../../claims/Yin_C_G0934_v7.md#transform) | Meromorphic germ, (12), coefficient limits and integration through the bound on the minima only. |
| [Finding](#finding) | [Earlier scope](../../claims/Yin_C_G0934_v7.md#origin) | Distinction between the finite minimum and auxiliary moment input. |
| [Finding](#finding) | [Minima selection](../../claims/Yin_C_G0934_v7.md#decision-finite-quadratic-minima) | Selected arguments and R1939 with the subsequent attribution. |
| [Finding](#finding) | [Laurent logarithms](../../claims/Yin_C_G0934_v1.md#scalar) | Null sets and logarithmic integrability on each finite torus. |
| [Finding](#finding) | [Laurent factors](../../claims/Yin_C_G0934_v1.md#identity) | Unique factorization, units and inversion of variables only. |
| [Finding](#finding) | [Factorization selection](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | The scalar passages and R1932 only. |
| [Finding](#finding) | [Scalar quotient convention](../../claims/Yin_C_G0147_v154.md#ratios) | Integer length before cancellation and the scope of the earlier claim. |
| [Finding](#finding) | [Scalar descent](../../claims/Yin_C_G0147_v154.md#descent) | Geometric coprimality, original pair, finite branching and the monicity qualification in the earlier corollary. |
| [Finding](#finding) | [Quotient selection](../../claims/Yin_C_G0147_v154.md#decision-short-power-quotients) | The descent passage and R1408. |
| [Finding](#finding) | [Character input](../../claims/Yin_C_G0345_v236.md#source) | The untwisted bounded character for each geometric component and the ALS15 comparison. |
| [Finding](#finding) | [Lattice precedent](../../claims/Yin_C_G0345_v236.md#descent) | Galois products, quotient by a primitive vector and finite branching only. |
| [Finding](#finding) | [Character selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Source scope and R562 v236 only. |
| [Finding](#finding) | [Earlier specialization](../../claims/Yin_C_G0934_v6.md#statement) | Hermitian determinant hypotheses and complete nonzero image for comparison. |
| [Finding](#finding) | [First coefficient precedent](../../claims/Yin_C_G0934_v6.md#resonance) | Multiplication of initial coefficients, repeated factors, support and scalars in (13)–(17). |
| [Finding](#finding) | [Precedent sources](../../claims/Yin_C_G0934_v6.md#sources) | Lawton, Boyd and the earlier Jensen locator. |
| [Finding](#finding) | [Earlier selection](../../claims/Yin_C_G0934_v6.md#decision-bounded-independent-cost) | The resonance argument and scope of R1942. |
| [Finding](#finding) | [Binomial counts](../../claims/Yin_C_G0147_v126.md#coefficient) | Nondecreasing constants and distinction from the separate unit-polynomial application. |
| [Finding](#finding) | [Entire torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Nonzero minors, exact cosets, signed factors, full multiplicities and all small supports. |
| [Finding](#finding) | [Divisor selection](../../claims/Yin_C_G0147_v126.md#decision-cyclotomic-free-sparse-corrections) | The selected divisor proof and R1379. |
| [Finding](#finding) | [Rational relation](../../claims/Yin_C_G0262_v2.md#statement) | Minimal rational subsums with signs and repeated roots only. |
| [Finding](#finding) | [Ratio orders](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Prime-power and squarefree grouping for every minimal block. |
| [Finding](#finding) | [Block selection](../../claims/Yin_C_G0262_v2.md#decision-complete-retained-adoption) | Local proof and the self-reviewed finding in R532. |
| [Finding](#finding) | [Rational cosets](../../claims/Yin_C_G0345_v330.md#cosets) | Normalized patterns and exact intersections of finite root groups. |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | Euler derivatives, Vandermonde bound and inclusion–exclusion. |
| [Finding](#finding) | [Layer selection](../../claims/Yin_C_G0345_v330.md#decision-bounded-energy-band-dips-reviewed) | The two torsion passages and R562 v330 only. |
| [Finding](#finding) | [Support convention](../../claims/Yin_C_G0912_v2.md#sparse-quotients) | Number of terms for one nonzero complex Laurent polynomial. |
| [Finding](#finding) | [Centered estimate](../../claims/Yin_C_G0912_v2.md#centered-logs) | The coefficient sum and both signs in (4) only, independently of any power-orbit assumptions. |
| [Finding](#finding) | [Centered selection](../../claims/Yin_C_G0912_v2.md#decision-sparse-quotient-cost) | Selected centered estimate and R1140. |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Equations (1)–(2) for the reversal and one, with normalized arclength. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant, circle roots, real coefficients, energy and separation at the initial integer. |
| [Finding](#finding) | [Digit estimates](../../claims/Yin_C_G0147_v199.md#entropy) | Second and fourth moments, rounding and the order of choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform sumset size and the low-energy intermediate band. |
| [Finding](#finding) | [Pair construction](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy, discarded tails, exact identity and both length bounds. |
| [Finding](#finding) | [Irreducible criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Positive logarithmic integral, torsion completion and uniform gap on the specified records. |
| [Finding](#finding) | [Pair selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | The current pair proof, criterion and scope of R1473. |
| [Finding](#finding) | [Quantitative convention](../../claims/Yin_C_G0147_v203.md#estimate) | Normalized arclength and length estimate only. |
| [Finding](#finding) | [Translate selection](../../claims/Yin_C_G0147_v203.md#shifts) | Disjoint masses, box growth, termination and simultaneous translation. |
| [Finding](#finding) | [Full-list rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Both bounds in (3) and their use for the group argument in v7. |
| [Finding](#finding) | [Rounding selection](../../claims/Yin_C_G0147_v203.md#decision-quantitative-pair) | Current normalization and R1480. |
| [Finding](#finding) | [Scalar moment premise](../../claims/Yin_C_G0147_v201.md#moments) | Weighted expansion, disk variation and domain of the earlier estimate. |
| [Finding](#finding) | [Radial argument](../../claims/Yin_C_G0147_v201.md#poles) | Blaschke and Poisson factors, coefficient passage and normalization attribution. |
| [Finding](#finding) | [Reflected kernels](../../claims/Yin_C_G0147_v201.md#transform) | Exact poles, positive measures and half-power bound before arithmetic is used. |
| [Finding](#finding) | [Moment selection](../../claims/Yin_C_G0147_v201.md#decision-total-expansion) | Selected radial estimates and R1477. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses and scope of the reciprocal degree-preserving obstruction. |
| [Finding](#finding) | [Linear observations](../../claims/Yin_C_G0910_v16.md#observations) | Aggregate rational rank, for comparison with full recovery in (8). |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | R1668 and the observation boundary only. |
| [Finding](#finding) | [Record convention](../../claims/Yin_C_G0901_v80.md#statement) | Minimum through the given degree and first attainment only. |
| [Finding](#finding) | [Record convention selection](../../claims/Yin_C_G0901_v80.md#decision-constituent-degree-records) | Definition in the selected statement only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0917_v225.md#criterion) | Class of records and reduction from arbitrary shrinking positive total measures. |
| [Finding](#finding) | [Other sufficient test](../../claims/Yin_C_G0917_v225.md#limits) | Distinction between the earlier negation of (13) and negating condition 1 here. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Record reduction and R1940 only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure, integrability and Laurent shifts. |
| [Finding](#finding) | [Root formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities, constants, circle roots and total measure. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with boundary zeros after removing powers at zero. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Definition, integrality, irreducibility, degrees and values at one, pp. 3 and 6–8. |
| [Finding](#finding) | [Lawton coverage](../literature/Den09/Yin_U002.md#den09-u002) | Preprint edition and statement-level coverage. |
| [Finding](#finding) | [Lawton limit](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Relation norm and the fixed Laurent polynomial limit with zeros. |
| [Finding](#finding) | [Den09](../../literature/pdf/Den09.pdf#page=12) | Direct reading of Theorem 14 in arXiv:0905.0604v1 as a restatement of Law83. |
| [Finding](#finding) | [BGMP24 qualification](../literature/BGMP24/Yin_U001.md#bgmp24-u001) | Edition and the distinct objection to the later quantitative constant. |
| [Finding](#finding) | [BGMP24 conventions](../../literature/pdf/BGMP24.pdf#page=9) | Published pp. 1413–1415, matrix orientation, relation norm and Haar logarithm. |
| [Finding](#finding) | [BGMP24 qualitative theorem](../../literature/pdf/BGMP24.pdf#page=11) | Theorem 3.1, p. 1416, and the limit passage on p. 1419 for fixed column count and one row. |
| [Finding](#finding) | [BMZ07](../../literature/pdf/BMZ07.pdf#page=20) | Published Theorem 4.1, pp. 20–21, field, dimension, point, twists and dependence of the bound. |
| [Finding](#finding) | [ALS15](../../literature/pdf/ALS15--author.pdf#page=15) | Author edition dated 17 March 2014, Algorithm 4.2 and Theorem 4.3, pp. 15–16, for comparison. |
| [Finding](#finding) | [Hun74 content](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–13, pp. 162–164, content, primitive products and passage to the fraction field. |
| [Finding](#finding) | [Hun74 factorization](../../literature/pdf/Hun74.pdf#page=190) | III.6.14, p. 164, polynomial unique factorization before localization. |
| [Finding](#finding) | [Bézout identity](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 over the coefficient fraction field. |
| [Finding](#finding) | [Boy81](../../literature/pdf/Boy81--published.pdf#page=7) | Published §5, p. 459, integral measure-one factorization up to sign and Laurent units. |
| [Finding](#finding) | [Ordered coefficients](../literature/AV19/Yin_U001.md#av19-u001) | Preprint Theorem 1.1 and Corollary 1.1, p. 2, arbitrary integer frequencies and multiplicative measure. |
| [Finding](#finding) | [Support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Preprint v2, Theorem 2, p. 2, one-variable consequence for at most K terms, with monomials handled directly. |
| [Finding](#finding) | [Complex comparison](../literature/Eve99/Yin_U001.md#eve99-u001) | Nondegenerate solutions up to proportionality as comparison in the divisor argument. |
| [Finding](#finding) | [Mann attribution](../../literature/pdf/Eve99.pdf#page=3) | Manuscript pp. 2–3, equation (2.1) and the account of Man65 before Lemma 1. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition and scope of the existing primary-source inspection. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, algebraic integer other than zero or one, strict threshold and exact reciprocity. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities for the selected statements and attributions. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Independent review of v7 through the short pair and normalization, and the moment estimate. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent logarithmic integrability and factorization checks for v1. |
| [Finding](#finding) | [R1942](Yin_R_G1942_v1.md#finding) | Independent review of the v6 specialization argument, including scalar factors. |
| [Finding](#finding) | [R1942 source check](Yin_R_G1942_v1.md#source-completeness-and-scope) | Lawton and Boyd statements and the corrected scope of the Jensen citation. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Independent scalar descent review, including the primitive monic restriction. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent character and geometric coprimality checks. |
| [Finding](#finding) | [Character scope](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Field of definition, component uniformity and untwisted specialization. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Independent review of the complete torsion divisor for complex sparse factors. |
| [Finding](#finding) | [R532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Self-review of the local rational subsum argument only. |
| [Finding](#finding) | [R562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | Independent checks of the rational block bound, cosets and multiplicities. |
| [Finding](#finding) | [R1140](Yin_R_G1140_v1.md#finding) | Independent check of both signs of the centered logarithm in (4). |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Matching pair and irreducible criterion arguments, subject to the digest qualification above. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Matching shifts, digit entropy estimates and normalized arclength qualification. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent pole cancellation and reflected transform estimates in v201. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the rank comparison on its stated inputs. |
| [Finding](#finding) | [R562 v1139](Yin_R_G0562_v1139.md#finding) | Earlier strict-record convention only. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Independent check of the record reduction, without adoption of (13) as a hypothesis. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted problem only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive reduction and criteria for either alternative. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both alternatives, without a completion review. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the common contract only. |
| [Finding](#finding) | [Route context](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC allocation for independent variables and complete arithmetic observation. |
