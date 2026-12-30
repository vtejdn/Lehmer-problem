---
author: Yin
---

# Finiteness of pencils for one record and the exclusion of a nonreal rotation

## Finding

**I find no unresolved mathematical gap in the [finite list assertion](../../claims/Yin_C_G0995_v2.md#statement), the [separate exclusion](../../claims/Yin_C_G0995_v2.md#rotation) or the examples and limitations at the reviewed revision.**
The list depends on the fixed record and the bounds \(D,M,B\).
The input restriction on two torsion products is essential to the argument that bounds the number of factors.

At 2026-12-30T10:01 UTC I completed this review for Sheng Yin, the human record author.
I worked as an isolated Codex reviewer in a fresh context and took no part in proof development or repair.
I received the fixed file, its digest, the mathematical scope, startup facts and review instructions.
I checked the entire working version of `mathematics/claims/Yin_C_G0995_v2.md` with SHA-256 `872E53D888F8EB2EB4E4C53B5B3C03C0F2D12FBA8908FB35723483E5F14F559F`.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld and without prior verdicts, proposer dialogue or defenses.
I then compared the fixed input decisions, review evidence, source inspections and example locators at the uses below.
This finding covers that digest alone and gives no Task verdict.

### Orbits over the permitted fields

The strict minimum includes all integer competitors of the same degree.
The hypotheses on \(P\), the ceiling one and the threshold in \(D\) match C995 v1.
Since every pair of columns is independent, a relation has three nonzero coefficients and is unique up to scale.
Two entries sharing a root would force the third to vanish there, contrary to the gcd hypothesis.
This works over the algebraic closure since the minimal polynomial of a common root over \(K\) would divide all three entries.
In particular at most one shift is positive.

In (1) the equality \(\mathbb Q(a^p)=\mathbb Q(a)\) and \(\eta\in K\) put \(a\) in \(K(x)\).
The subgroup of exponents represented on the line in \(K(a)\) is \(t_a^{-1}\mathbb Z\) with \(t_a\mid Q\) by C995 v1.
Thus the least \(m>0\) with \(x^m\in K(a)\) satisfies \(q\mid mt_a\) and equals \(f=q/\gcd(q,t_a)\).
All roots of unity belong to \(K\), so the group over \(K(a)\) acts by the full subgroup \(\mu_f\) of order \(f\).
The factors over that fiber multiply to \(1-x^{-f}X^f\).
For \(g=q/f\) the fixed \(\delta_{a,g}\) lies in \(K(a)\), and \((x^{-f}\delta_{a,g}^{p})^g=\eta^{-1}\).
Every embedding fixing \(K\) therefore transports the same phase and gives exactly the factors in (4).

Reversing a normalized polynomial after removing its initial monomial makes every inverse root integral.
The factor \(1-X/x\) contributes \(\log^+|x^{-1}|\), including its leading coefficient.
Equal extension counts over a number field of definition give the mean \(h(x^{-1})=h(x)\), also after normalized common division by invariant root multiplicities.
Each orbit copy costs \(e_a f p\mu/(qd)=e_a p\mu/(dg)\).
This proves (5) with repeated orbits counted and gives the stated stronger estimate by summing the last weight bound of C995 v1.
Zero and torsion roots cost zero.

The bound \(\sum p\le MdQ/\mu\) and \(g\mid Q\) leave finitely many choices of \(a,g,p\) since \(Q\) depends only on \(P\).
The images of the fixed radicals belong to a finite set of rational conjugates even when \(K\) varies.
Each product uses at most \(e_a\le d\) images, so one number field \(L\) contains all its possible coefficients.
The argument needs no bound on the degrees of the phases or on \(q\).

The supported alternating factors survive over \(E\) by perfection and over \(K\) because the coset action has degree at most \(D\) and \(b!/2>D!\) at the stated threshold.
This also covers nonnormal \(K/E\).
Each substituted orbit consequently meets at least five labels.
The signed basis has no relations, and the oriented model has precisely the independent half sums on disjoint blocks.
A relation on at most four labels omits a position in every block and must vanish coefficient by coefficient.
Changing representatives or taking nonzero rational multiples preserves this independence.

### The torsion products and common division

For a polynomial with \(t\) nonzero terms the torsion rows lie in the kernel of its coefficient functional.
The rank zero case and the monomial case have empty torsion sets.
For positive rank \(r<t\) the invertible block of \(r\) columns uniquely solves for the possible row coordinates.
The remaining determinants test membership in the span, which is equivalent to vanishing at a torsion point.
Each determinant has a nonzero coefficient at its additional column's distinct exponent.
Its uncollected terms have rational signs and torsion multipliers, even for arbitrary complex coefficients of the original polynomial.

I checked the order argument in C345 v204 with repeated terms.
For \(p^a\) exactly dividing the order of the normalized ratio group, minimality makes the occupied constant class sum nonzero and another class must occur.
The relative cyclotomic degree \(p\) excludes \(a>1\), and degree \(p-1\) for \(a=1\) forces all \(p\) classes to occur.
Thus the primes up to \(s!\) suffice for the determinant blocks.
A consistent choice satisfying the signed sums gives every prescribed cancellation.
If all exponent differences were zero the determinant would vanish identically.
Otherwise the common kernel is the group of roots of unity of order dividing the positive gcd, and any solution is torsion.
Intersections preserve this description, so the bounded unions recover the exact sets.

For \(t\ge2\) a positive exponent survives every Euler derivative.
Triangularity at nonzero points identifies the layers, and the Vandermonde determinant on the distinct exponents rules out multiplicity \(t\).
Inclusion–exclusion counts a point once per layer even for coincident grids.
The product for \(y_0\mu_k\) has constant term one and equals \(1-y_0^{-k}X^k\).
This gives a signed binomial expression with a bound depending only on sparsity.

Multiplication by \(D_1D_2\) leaves at most \(B\) binomial factors and \(R_0\) orbit factors in each of the first two products.
Their relation bounds the third support by \(S\), irrespective of which two entries have nontorsion roots.
The third torsion divisor is exactly \(D_1D_2U_3\) with multiplicities.
Clearing its expression gives (6), where each copy from \(D_3\) takes one index and occurs in both first entries.
This proves the bound in (7) even for \(B=0\).
Every pair has normalized gcd \(W\), so deleting a subset with equal products divides \(W\) by that product and leaves the original triple and shifts intact.
The decreasing index count guarantees termination.

### Varying the actual factors

Substituting \(T^m\) for \(T\) is injective on the relation field.
Scaling \(X\) as in the proof leaves the chosen factor fixed and moves each root \(z\) to \(zT^{e_j}\) with \(e_j=m(v_i/h_i-v_j/h_j)\), including negative exponents.
The initial monomials acquire only Laurent units in \(T\).
At two roots \(\alpha,\beta\) on different labels, elimination of the same two nonzero coefficients gives (9).
The four evaluations are nonzero at \(T=1\).
The resulting Laurent identity can be used at every \(T_0\ne0\) regardless of poles or zeros of the relation coefficients.

For a moving nontorsion factor of \(B'\), choose \(\eta\) on a third label and \(\eta T_0^e=\alpha\).
Then \(B'(\alpha,T_0)=0\).
A root \(zT^f\) contributing at \(\beta\) in \(B'\) would have class \([\beta]-(f/e)([\alpha]-[\eta])\) at \(T=1\).
For \(f\ne0\) this uses three independent classes and cannot lie on their individual lines, on a fourth line or at zero in the quotient.
For \(f=0\) it requires the actual shared root \(\beta\).
A root contributing at \(\alpha\) in \(C'\) would have class \((1-f/e)[\alpha]+(f/e)[\eta]\).
The only possibilities are \(f=0\), giving \(z=\alpha\), and \(f=e\), giving \(z=\eta\), both forbidden by pairwise coprimality before clearing.
The right side of (9) is therefore nonzero at \(T_0\).
Exchanging the other entries and then fixing a factor of a second entry compares all nontorsion indices, including two in the same entry.

With their common slope removed, choose \(zT_0^e=\alpha\) for any moving torsion root with \(e\ne0\).
The equality \([T_0]=[\alpha]/e\) rules out every torsion contribution at \(\beta\) and forces \(f=e\) at \(\alpha\).
The actual equality there forces the same \(z\).
The stationary nontorsion roots cannot contribute and each occurrence has a simple zero in \(T\) since \(e\ne0\).
Orders in (9) therefore compare exactly the multiplicities of \((z,e)\) in the two other entries, counting shared indices on each side.
A second nontorsion entry supplies another pair of testing roots in the same coordinates.
It follows that for each nonzero \(e\) the entire collection of binomials at that exponent has identical root multisets in all three entries.
Their constant terms are one, so any nonempty collection of this kind would contradict the deletion step.
This proves (8) on the actual algebraic roots.

### Bounding the parameters and recovering the triple

Grouping the uncollected relation by its actual powers of \(X\) retains every coefficient cancellation.
An integral vector in the kernel of the differences gives one common power of \(T\) per group, with each shift contributing \(T^{w_\ell}\).
Clearing denominators handles the rational kernel.
By (8) the factor coordinates are \(\lambda h_j\).
After adjoining the needed root of \(T\), invertible scaling in \(X\) reduces the remaining relation coefficients to \(c_\ell T^{w_\ell-\lambda s_\ell}\).
Rank two persists under field extension, and uniqueness forces a common exponent since every \(c_\ell\) is nonzero.
A zero shift with its omitted coordinate set to zero fixes that exponent at zero.
This also covers three zero shifts.
Thus the kernel is exactly \(\mathbb Q u\).
The signed minors of \(l-1\) independent rows give a nonzero integer multiple of the primitive \(u/N\) by Bézout's identity.
Their determinant expansion gives the claimed \((l-1)!\,d^{l-1}\) bound since entries have absolute value at most \(d\) and \(l\le n+1\).

The rotation by \(\omega\) fixes the first phase at one and preserves the deletion test by inverse rotation.
The scalars \(\omega^{-s_\ell}\) remove the initial monomial phases.
Thus the variable minors have coefficients in the fixed \(L\) even though a pencil relation may have arbitrary complex coefficients.
Expansion gives at most \(6(d+1)^{3n}\) terms and phase exponents at most \(3d\).
Each minimal vanishing block after collection has nonzero coefficients in \(L\) and all quotients of its torsion monomials have height zero.
C904 v271 (2) bounds the field of ratios for each block, including degree one over \(L\) for two terms.
Combining two terms in the descent preserves minimality, and the discarded quotient is already in the enlarged field.
The absolute degree bound follows by the tower law and gives finitely many roots of unity by the integral coefficient bounds.

A rational null direction of the phase differences would preserve all the vanishing blocks after clearing denominators.
Identically zero minors impose no further condition.
Every pair has a nonzero minor at \(T=1\), so over \(\mathbb C(T)\) the rank stays two and the relation has full support.
Equation (8) with \(v_1=0\) forces the direction to vanish.
An invertible submatrix of size \(n-1\) therefore exists, and the bounded entries give finitely many adjugates and nonzero determinants.
The corresponding powers of each phase take finitely many values, with finite fibers even for negative determinants.
This argument needs no bound on the number of row indices available in the coefficient matrix.

These bounds give finitely many \(Q_\ell\) jointly, including the choices of index incidences and the position of a possible positive shift.
A zero shift permits \(V(0)=1\).
The Bézout identity for the quotients survives \(Y=X^N\), so the normalized gcd is both \(V(X^N)\) and \(W(\omega X)\).
Cancelling identifies each coefficient of \(L_\ell\) with the corresponding coefficient of \(F_\ell\) in degree \(Nj\) multiplied by \(\omega^{Nj-s_\ell}\).
This gives integrality in the same \(K\) and first nonzero coefficient one.
Injectivity and nonzero column scalings preserve rank and pair independence.
The image of a root is \(\omega^{-N}x^N\), and \(\rho=\omega^{-N}\) gives (3) after normalization by the multiplier \(\omega^{s_\ell}\).
At each common embedding the scalars are unimodular, substitution preserves the leading coefficient, and the \(N\) preimages split the logarithmic contribution equally for each nonzero root.
Zero roots contribute zero.
The bound (2) is needed on the input only.

### Rotation and examples

For (10) the full degree of every power excludes torsion quotients of different powered conjugates.
The powered polynomial is integral by Galois invariance and reciprocal by inverse pairing.
A torsion stabilizer of its substituted root set must have \(r\)-th power one, and every such rotation acts.
The real independent \(A,C'\) give a conjugation invariant pencil.
A common nontorsion root of \(B'\) and its conjugate would give the forbidden quotient \(\zeta^2\ne1\).
They form a basis, so \(X^bV\) divides every member and is constant.
Now \(A\in\mathbb C[X^s]\) gives \(\mu_s\subseteq\mu_r\) on the nontorsion set, and \(a+\deg U+rd\le sd\) forces \(r=s,\ a=0,\ U=1\).

Reversal at degree \(sd\) exchanges the two basis lines with multipliers \(\zeta^d,\zeta^{-d}\) and fixes \(A\).
The positive and negative eigenspaces each have dimension one.
The nonzero primitive roots of \(C'\) persist under reversal even for \(c>0\).
Two independent members with such a shared root would contradict the gcd hypothesis.
Thus \(C'\) must span the negative eigenspace and vanish at one, contrary to \(\Phi_m(1)\ne0\).
The argument uses the same rational \(V\) in both conjugates and leaves an independently rotated cofactor outside its scope.

For the quartic the trace discriminant is \(13\), and the quadratic over the trace field has negative discriminant at the inner real place.
This gives degree four, and the unique exterior conjugate has singleton fiber under every power, giving full degree by separability and conjugation.
The even part is \(\Phi_{12}(Z)\), and a root of order \(h\) above it satisfies \(h/\gcd(h,2^k)=12\), hence \(h=12\cdot2^k\).
The substitution preserves simplicity at these nonzero roots.
The sign pair is coprime by the exclusion of quotient \(-1\).
Clearing \(1+Z^2\) inserts a shared binomial, and the half difference \(Z(1+Z^2)\) has initial order \(2^k\).
For the degree-ten example the even part factors as stated and its zeros have \(t=X^2\) satisfying \(t^2=1\) or \(t^3=1\).
The odd part divided by \(X\) takes values \(-1,3\) at \(1,-1\) and equals \(-t^2\) for \(t^3=1\).
This gives coprimality, and the sign at one and the leading term give a real root above one.
Each example starts from a fixed polynomial of positive measure.

### Input evidence and limits

I find the recorded source evidence sufficient for these uses.
The versions of C995 v1 and C904 v271 before the addition of their assessments match the hashes recorded by R2840 and R2177 respectively.
I used those reviews for the specific inputs they checked, including the uniform field range and the degree of the entire ratio field.
The local proof in C345 v204 supplies the rational order bound, with attribution to Mann's Theorem 1 through Eve99, page 3, as checked in R562 v204.
I used the local source inspections for the conventions and the accepted height inputs below.
I did not re-audit the original papers or the upstream classification proofs.

Along shrinking records the bounded mean in C995 v1 excludes surviving mixed radicals by its growing lower bound and the torsion intersection with the exceptional field.
The wider solvable extension still permits the exception \((KB_0)^{\mathrm{sol}}\).
Torsion roots cost zero in the mean, so this implication gives no bound on the lengths of the two presentations in (2).
The present proof uses no lower bound for a maximum over embeddings from C978 v8.
The list can vary with \(P\), and the existence of a third line of small positive combined cost along shrinking records remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0995_v2.md#origin) | I separated the question about actual conjugates from the motivation and the unused three-line gap. |
| [Finding](#finding) | [Finite list](../../claims/Yin_C_G0995_v2.md#statement) | I checked all field and record quantifiers, normalization, the two possibly different pairs of entries and both common parameters in (1)–(3). |
| [Finding](#finding) | [Orbit products](../../claims/Yin_C_G0995_v2.md#orbits) | I checked pairwise coprimality, the full fibers, phases, costs, finite choices and independence on four labels. |
| [Finding](#finding) | [Torsion grids](../../claims/Yin_C_G0995_v2.md#grids) | I checked the elimination of complex coefficients, exact sets, multiplicities and signed binomial count. |
| [Finding](#finding) | [Common clearing](../../claims/Yin_C_G0995_v2.md#clearing) | I checked the third support bound, repeated denominators, shared indices and termination of deletion. |
| [Finding](#finding) | [Parameter identity](../../claims/Yin_C_G0995_v2.md#deformation) | I checked the change of coordinates, elimination, specializations and all possible nontorsion collisions. |
| [Finding](#finding) | [Torsion multiplicities](../../claims/Yin_C_G0995_v2.md#torsion) | I compared the orders for each moving root and exponent from two entries and checked the deletion implication. |
| [Finding](#finding) | [Exponents and shifts](../../claims/Yin_C_G0995_v2.md#exponents) | I checked the kernel in every shift case, the rank and the primitive determinant bound. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G0995_v2.md#phases) | I checked the fixed coefficient field, minor bounds, vanishing blocks, full rank and finite phase choices. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0995_v2.md#descent) | I checked the gcd, recovery of the original triple, common substitution, field, integrality, rank and measure. |
| [Finding](#finding) | [Nonreal rotation](../../claims/Yin_C_G0995_v2.md#rotation) | I checked the exact stabilizer, conjugate basis, cofactor restriction, degrees and reversal on the pencil. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0995_v2.md#boundary) | I checked the quartic and degree-ten identities, degree retention for the quartic, coprimality and the initial shift. |
| [Finding](#finding) | [Range](../../claims/Yin_C_G0995_v2.md#limits) | I checked the exceptional field, unbounded padding, fixed positive examples and dependence on the record. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted degree and coefficient quantifiers solely to delimit this intermediate result. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the degree ceiling including ties and the norm argument for preservation under powers. |
| [Finding](#finding) | [Relative obstruction](../../claims/Yin_C_G0995_v1.md#statement) | I checked the base fields, positive record measure, lines and exceptions used for the shrinking-record comparison. |
| [Finding](#finding) | [Line parameters](../../claims/Yin_C_G0995_v1.md#scale) | I checked the two choices of Q, the divisor property and the exact degree and height in (6). |
| [Finding](#finding) | [Surviving roots](../../claims/Yin_C_G0995_v1.md#polynomial) | I checked the bounded-mean consequence and its restriction to the stated radicals and extensions. |
| [Finding](#finding) | [Field actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked survival of the supported permutations over the cyclotomic union and a possibly nonnormal extension of bounded degree. |
| [Finding](#finding) | [Class relations](../../claims/Yin_C_G0995_v1.md#classes) | I checked the signed and oriented kernels and the torsion intersection with the exceptional field. |
| [Finding](#finding) | [Relative heights](../../claims/Yin_C_G0995_v1.md#heights) | I checked the field comparisons in (8) and (9) behind the scope comparison and stronger weight estimate. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0995_v1.md#differences) | I checked how the common oriented denominator is independent of the chosen pair and of K. |
| [Finding](#finding) | [One line](../../claims/Yin_C_G0995_v1.md#powers) | I checked the represented exponents, presence of the base root and cyclic fiber calculation. |
| [Finding](#finding) | [Embedding costs](../../claims/Yin_C_G0995_v1.md#cost) | I checked normalized division, the leading term, extension counts, (14)–(15) and the stronger weight bound. |
| [Finding](#finding) | [Adopted relative estimates](../../claims/Yin_C_G0995_v1.md#decision-relative-orbits) | I matched the selected statement, arguments and R2840 to the uses in v2. |
| [Finding](#finding) | [Representatives](../../claims/Yin_C_G0901_v84.md#modules) | I checked independence in the signed case and the complete half relations in the oriented case. |
| [Finding](#finding) | [Rational grids](../../claims/Yin_C_G0345_v330.md#cosets) | I checked the exact simultaneous power equations and intersections used after eliminating complex coefficients. |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | I checked the Euler derivatives, Vandermonde bound and inclusion–exclusion with repeated sets. |
| [Finding](#finding) | [Rational order bound](../../claims/Yin_C_G0345_v204.md#orders) | I checked the local proof for minimal rational relations, including repeated roots, and its attribution. |
| [Finding](#finding) | [Relative degree bound](../../claims/Yin_C_G0904_v271.md#statement) | I checked (2) over a number field for torsion quotients of height zero with nonzero coefficients. |
| [Finding](#finding) | [Angular means](../../claims/Yin_C_G0904_v271.md#phases) | I checked the embedding average and finite-place sign in the rank estimate specialized to roots of unity. |
| [Finding](#finding) | [Rank estimate](../../claims/Yin_C_G0904_v271.md#rank) | I checked the phase Gram matrix and true relations giving the degree threshold in the torsion case. |
| [Finding](#finding) | [Successive quotients](../../claims/Yin_C_G0904_v271.md#descent) | I checked the threshold, preservation of minimality and the tower product ending at two terms. |
| [Finding](#finding) | [Adopted degree bound](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I matched the selected proof of (2) and the scope of R2177. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0901_v208.md#example) | I matched the first trace equation and polynomial only. |
| [Finding](#finding) | [Degree-ten polynomial](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | I matched the coefficients and value at one without using the prime test or a classification. |
| [Finding](#finding) | [Normalization comparison](../../claims/Yin_C_G0978_v8.md#statement) | I distinguished its common maximum from the sum of embedding means in v2. |
| [Finding](#finding) | [Normalized factors](../../claims/Yin_C_G0978_v8.md#scope) | I checked the reversal and normalized common division used in C995 v1. |
| [Finding](#finding) | [Alternating actions](../../claims/Yin_C_G0345_v270.md#statement) | I matched the supported action and the block hypothesis at ceiling one with trivial torsion compression. |
| [Finding](#finding) | [Whole blocks](../../claims/Yin_C_G0345_v270.md#rank) | I checked why omitting a label in every block leaves independent classes. |
| [Finding](#finding) | [Signed lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the alternatives for even flips and pure lifts on oriented halves. |
| [Finding](#finding) | [Half products](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and measure comparison forcing torsion by strictness. |
| [Finding](#finding) | [Pure permutations](../../claims/Yin_C_G0904_v281.md#action) | I checked how fourth powers and even flips produce pure three-cycles. |
| [Finding](#finding) | [Block size](../../claims/Yin_C_G0901_v150.md#statement) | I matched the general bound (2) to inverse pairs and growing block size. |
| [Finding](#finding) | [Place weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked the inversion and field-extension conventions behind the height computations. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the version 2 conventions on pages 322–327 for natural logarithms, leading coefficient, zero roots and absolute height. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold on published page 169 for the shrinking-record context. |
| [Finding](#finding) | [AD07](../literature/AD07/Yin_U001.md#rational-base) | I checked the quadratic base and the degree denominator in the ESI Theorem 1.3 consequence used for the stronger estimate. |
| [Finding](#finding) | [Del09](../literature/Del09/Yin_U001.md#del09-u001) | I checked the relative degree and fixed ranks in published Theorem 1.6 behind the comparison with C995 v1. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic-zero separability and conjugate counts used in the embedding argument. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I matched its reviewed text, relationship and bindings for the actions, denominators, single-line costs and surviving roots. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I matched its reviewed text, relationship and bindings for the rank estimate and degree descent. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked its coverage of strict decreases and the norm descent. |
| [Finding](#finding) | [R562 v1144](Yin_R_G0562_v1144.md#finding) | I checked its coverage of both representative models and the half products. |
| [Finding](#finding) | [R562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | I checked its coverage of the rational grids and multiplicity layers. |
| [Finding](#finding) | [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | I checked its evidence for the order proof and the secondary attribution on page 3 of Eve99. |
