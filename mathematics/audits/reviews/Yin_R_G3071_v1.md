---
author: Yin
---

# Independent review of the modular equations and simultaneous cusp estimates in C1013 v1

## Finding

At 2026-12-31T07:49 UTC I independently reviewed the entire working [C1013 v1](../../claims/Yin_C_G1013_v1.md#statement) for Sheng Yin as a separate Codex delegate with no part in developing the proof.
The SHA-256 of the complete file was `2913D2999E6AB3EBD9BCDF5F4DB84C840AFFFC1CE43D896AF2C5525BC5C4C97C`.
The assignment identified the Task, the earlier adoptions and the requested checks.
I formed my initial findings from the fixed mathematical text, the relevant mathematical sections of the cited inputs and the original source passages, with assessment histories excluded.
I then compared the applicable decisions, the cited R2437 finding and the source records with those findings.
I used no development dialogue, author defense or earlier review of this candidate.

**The argument establishes (1) through (6) with the stated quantifiers, including the uniform estimates over the choices of \(k,T\).**
I found no unresolved mathematical or source gap in the stated intermediate results.
The last implication requires decay of the integral on the complementary region for the same choices of exponents.
I give no Task verdict.

### The surface and the expansions

Pairing inverses leaves the product of \(1,-1\), and pairing opposite representatives gives \((-1)^n(n!)^2\).
Thus the required square roots exist, and multiplication by \(k\) on residues modulo sign is a fixed-point-free involution.
In the published Str23, pp. 96–97, (1.2) and (1.3) use the upper right congruence and the marking \(\tau/p\).
Multiplication by \(c'\tau+d'\) sends the transformed marking to the point given by the first row divided by \(p\) in the basis \((\tau,1)\).
Negation identifies the two signs.
In Remark 2.14, p. 104, inversion exchanges the markings up to this sign and interchanges the cusps at zero and infinity.

I checked Mil97 version 1.31, Remark 2.11, Theorem 2.12(a), Proposition 2.16 and the quotient construction on pp. 31–37.
The congruence kernel gives finite index, and the connected upper half-plane has dense image in the compactified quotient.
All nonzero rows occur by lifted elementary column additions, and equality of rows up to sign is exactly equality of effective cosets by multiplication by the inverse of the second matrix.
At \(\sigma\infty\) the translation period must be computed in \(\sigma^{-1}\Gamma\sigma\) with the central sign included.
For \(a\ne0\) the first coordinate excludes the negative sign and \(b+ma=b\) first recurs at \(m=p\).
For \(a=0\) every row is already fixed.
The \(n\) orbits of each type account for \(np+n=(p^2-1)/2\) cosets.
This gives \(t\) and \(q=t^p\) in the respective charts.
The boundary maps preserve height, and translating to the row \((a,0)\) changes only the real part of the underlying parameter.

Mil97 pp. 42 and 44 give the zero count on a translated parallelogram avoiding the divisor on its boundary and the absolutely convergent derivative series.
On compact parameter sets the lattice norm is uniformly comparable to the Euclidean norm of the coefficients, which justifies normal convergence of the tails even with the varying marked argument.
The triple pole and the three forced half-period zeros exhaust the divisor.
Every argument used in a ratio has order \(p\ge5\), and the scale factors of weight \(-3\) cancel.
Shifting the theta product twice gives \(\Theta_q(q^2v^2)=q^{-1}v^{-4}\Theta_q(v^2)\).
This verifies periodicity of \(D_q\), and inversion gives oddness.
Its divisor agrees with that of the derivative, so the quotient is constant in the elliptic variable by compactness.

For \(1\le u\le n\), the exponents \(u,2u,p-u,p-2u\) are positive.
Thus the factors and their inverses after the initial power are integral series with constant term one, even when the exponents \(c_s\) have either sign.
Replacing a residue by its negative contributes just the displayed sign in (7).
At width one the limiting rational function \(R\) is finite and nonzero at all the indicated roots.
This verifies every order, the rational expansion criterion of Str23 p. 97 at infinity and the absence of other zeros or poles.
The opposite orders are paired by \(a\mapsto d(ka)\), and \(A_a\ne0\) gives the asserted positive degree with \(D_f\le Np\).

### The field degree, the integral product and the measure

I checked Mil97 pp. 18–20, Proposition 1.12(a), Corollary 1.13 and Propositions 1.14 and 1.16.
In a chart with \(h-x_0=v^j\), the product over all \(j\) roots is invariant under their cyclic permutation, has finite principal part and gives multiplicity \(j\) when the second function is regular there.
The same reasoning uses \(1/h\) at infinity.
This gives rational coefficients on the sphere.
By Theorem 1.20 and Corollaries 1.21–1.22 on pp. 21–22, both divisors in the evaluation argument lie strictly above degree \(2g_0-2\).
Their dimensions differ by \(D_h\), so the kernel calculation gives a function separating an entire regular fiber.
It separates nearby fibers as well.
A relation of smaller degree would specialize to zero at too many distinct values, while multiplying the interpolation coefficients by the discriminant clears the differences and leaves symmetric meromorphic expressions.
The same local argument extends them across exceptional values.
This proves the exact field degree used for both the fiber product and the width formula.

The coefficients of \(Q\) have possible poles only at zero and infinity.
At every zero of \(f\) the first coefficients of \(X^mt^i\) are units at the successive distinct degrees \(jm+i\).
The resulting recursive expansion converges formally and proves freeness over \(\mathbb Z[[X]]\).
Inverting \(X\) makes \(t\) invertible.
After scalar extension each inverse branch has positive order and the distinct leading coefficients give a nonsingular Vandermonde matrix.
Thus multiplication by \(g\) has precisely the local product as characteristic polynomial, including for negative orders of \(g\).
All zeros of \(f\) together give integral Laurent coefficients, and repeating this for \(g^{-1}\) gives the inverse of the constant coefficient since the two degree signs cancel.

Each monic irreducible factor over \(\mathbb C(X)\) gives a meromorphic expression in \(f,g\) vanishing over infinitely many base values, hence vanishing identically.
All such factors therefore equal the same minimal polynomial.
The tower law gives \(Q=F^e\) and \(e\deg_Y F=D_f\).
Outside the discriminant and critical values, each distinct root has exactly \(e\) preimages.
At exceptional nonzero finite values the local product still gives (2) with the multiplicities of \(f\).
Successive coefficients of the monic power determine those of \(F\) over \(\mathbb Q[X^{\pm1}]\).
Clearing a maximal prime denominator would give a nonzero reduction whose \(e\)-th power vanishes in a domain, which is impossible even for primes dividing \(e\).
This implements the primitive product argument of Hun74, Lemma III.6.11, pp. 162–163.
The constant coefficient is a signed Laurent monomial since its power is a unit.
Monic division gives the substitution kernel, and localization in \(Y\) preserves the generator since its constant coefficient is nonzero.
Irreducibility over \(\mathbb C(X)\) and monicity give absolute irreducibility and uniqueness with the prescribed normalization.
For \(c=0\) one indeed gets \(Y-1\) and \(e=D_f\).

Den09 arXiv v1, Section 1, pp. 1–2 supplies Haar probability and logarithmic integrability for nonzero Laurent polynomials.
For every phase the monic fiber polynomial has nonzero constant coefficient, as required at the center in Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2).
The logarithmic singularities at boundary zeros are integrable and give zero correction.
Adding the interior corrections to the logarithm of the modulus of the constant coefficient gives the logarithm of the absolute leading coefficient and the positive root terms, with multiplicities.
Local inverse branches give Borel measurability off a finite set.
Multiplication of the marking by \(k\) is invertible up to sign and sends \(H_s\) to \(-1/H_s\).
It exchanges the integrated positive and negative parts over \(x\mapsto-1/x\), proving the factor \(1/(2e)\) in (3).
The induced Laurent automorphism preserves the kernel, so exponent negation agrees with translation of the support and yields central symmetry.

### The matrix, widths and edge roots

The four residues for each \(s\) give \(\|\gamma\|_2=2\|x\|_2\) and contribute \(-2B_a(x)\) in (8) after summation.
The second difference has masses \(2,-1,-1\) at \(0,n,-n\), giving the stated negative nonconstant Fourier coefficients.
The equal vectors from \(j=\pm1\) have combined multiplier of magnitude \(2|\widehat d(1)|\).
The remaining absolute mass is \(\widehat d(0)-2|\widehat d(1)|\).
Hence the lower multiplier is at least \((4/\pi^2-1/4)p\).
Using \(\|V\|_2=2\sqrt p\|x\|_2\) and \(\|2B(x)\|_2=4\|Mx\|_2\) over all residues gives (9) in both directions.
In particular \(A,B\) are independent whenever \(c_1=0\) and \(c\ne0\).

For primitive \(u\) the exponent determinant is \(-1\) and the \(V\)-exponent is the scalar product with \(u\).
The paired orders of \(h\) give exactly one absolute determinant per pair in its degree.
Independence makes \(h\) nonconstant, allowing localization in \(Z\), and the shifted equation is coprime to \(V\).
Its \(V\)-degree equals the field degree over \(\mathbb C(h)\), so dividing by \(e\) and using continuity gives the full width in (4).
The difference polygon has the support function of (10).
Its exposed segments come precisely from the parallel order vectors, with lengths \(2\|w_a\|_2/e\) before halving by central symmetry.
This gives each partial width, both edges per line and the perimeter.

I checked the application of C954 v1 (15) and (16) with no parameter variables.
The integral absolutely irreducible equation has two-dimensional support, excluding a factor in a single primitive character.
In the edge substitution the shear at every nonzero edge root is invertible, giving the coprimality required for (8), and Jensen in the remaining variable gives the required majorization.
In that comparison, the diagonal estimate gives \(S\ge1/M\) and the nearest point comparison bounds the density by \(4M\) in the notation of C954.
The reflected factors and the resultant cancel the leading logarithm and leave \(M S/4\ge1/4\), giving the constant in (8).
The shorter boundary path has at most \(L\) steps and some increment at least the full width divided by \(L\), proving (11).
For the necessary relative width condition, positive face widths in integral directions suffice by homogeneity and continuity.
The selected relative-width decision and the independent R2437 bindings cover these uses.
With LF endings and one final newline, the part of C954 v1 before its assessment history has the final SHA-256 recorded in R2437.

I checked both disk comparisons against Sha23, Princeton notes of 14 May 2023, Corollary 7.44 on pp. 83–84 with the order convention of Theorem 7.43 on p. 81.
For an edge the transformed polynomial is holomorphic on each closed disk and beyond, and the perturbation is strictly smaller than the boundary minimum for sufficiently small nonzero \(V\).
This works at a root of any multiplicity.
The inverse monomial map and (2) lift the resulting torus zeros.
A compactness limit has \(V=0\) and \(U=\xi\ne0\), forcing a width \(p\) cusp and order zero for \(U\).
Its leading sign gives \(\xi=\pm1\), and equal endpoint moduli propagate from the monic vertex around the polygon.

### The quadratic character

For \(p\equiv5\bmod8\), the shear to \(fg\) preserves the field, the absolute logarithm over the circle and the number of lines.
The character is even and changes sign under multiplication by \(k\).
Pairing and permuting the residues gives \(-\chi(a)C_p\), and (9) on the two sign lists of equal norm yields \(|C_p|\asymp p^{3/2}\).
Two distinct indices for the same positive difference \(v\) would have sum congruent to \(-v\) by the quadratic congruence, impossible in the interval from \(1\) to \(p-1-2v\).
The two consecutive residues from \((k-1)^{-1}\) cannot be opposites, so their distances from zero differ by one.
Consequently the positive orders yield distinct absolute slopes.
For each fixed prime and sufficiently small nonzero \(X\), the order-one cusp supplies a single branch separated in modulus from all branches at the other zeros.
The generic multiplicity therefore forces \(e=1\).
At \(p=5\) this agrees with \(c=0\) and \(D_f=1\).

The interval argument gives a nonzero vector \((r,s)\) of length \(O(\sqrt p)\).
Its orthogonal partner \((s,-r)\) has equal length and satisfies the same congruence since \(ks=-r\bmod p\).
Rounding in their real basis costs \(O(\sqrt p)\) independently of the chosen fixed \(L\), which suffices for the prescribed tolerance and eventually puts both coordinates in \([1,n]\).
On the compact disk in the left half-plane the two arguments stay away from zero and the unit circle, and \(q\) tends uniformly to zero.
At \(x=2-\sqrt3\), the identities \(1+x^2=4x\) and \((1-x)^2=2x\) give the value \(-1\).
The positive magnitude \(x(1+x^2)/(1-x)^4\) has strictly positive derivative there.
Holomorphy on a neighborhood and the two strict boundary error bounds thus give a crossing for every phase on one fixed arc.
In (13), doubling permutes residue pairs, and the absolute logarithmic errors sum to at most \(5\sum_{j\ge1}j^{-2}/s_0\) by nonnegative summation.
Each index occurs once in the character product.
Since \(s_0\asymp p^{-1/2}\), this error is \(O(\sqrt p)\) against a main term of magnitude \(\gg p\).
The height is \(\gg\sqrt p\), and integrating even one crossing per phase with \(e=1\) proves (5).

### Simultaneous cancellation and the number of choices

At width one the factors left after removing \(R\) have logarithmic error \(O(|q|)\) uniformly even for phases close to \(1\) or \(-1\).
The derivative of the limiting logarithm has magnitude at least two, so the separation \(2\pi/p\) excludes crossings, including at the cusps.
At width \(p\) the cusp itself is a zero or pole of \(f\).
Every translated chart above the height threshold has \(-\log|t|\ge2\pi/h\).
The initial exponents are bounded below by \(l(u)\) and the tails have step \(p\), giving both estimates in (14).
A crossing forces \(|a-b|\ll h\log p\).
If both indices were far from the two ends as specified in the proof, the error \(O(p^{-6\pi})\) would contradict the lower bound \(2\pi/h\).
This gives the two squares.
For each sign the squared distance between distinct pairs vanishes modulo \(p\), so packing at separation \(\sqrt p\) gives (15).

The paired permutation deletes \(O(J_0)\) coordinates per relevant row, giving a total loss \(O(p^{13/15}\log^2p)\) including the first coordinate.
Each remaining order constraint costs at most \(O(p^3)\) choices of its integer value when grouping.
Subtracting a single fixed member preserves cardinality and leaves at most \(p\) possibilities per coordinate.
The orders vanish exactly and the remaining unit factors start beyond \(J_0\).
The sum of absolute exponents is \(O(p^2)\), and \(J_0/h\ge p^{1/15}\), giving the full exponential rate in (6).
The fiber bound with multiplicities costs at most \(D_f/(2e)\).

For each of \(O(p^4)\) slopes, any \(r=\lceil p^{19/20}\rceil\) chosen rows have rank \(r\) on the full coordinate space by (9).
Solving for pivot coordinates bounds the count even with the deletions and order constraints dropped.
The binomial factor is at most \((\exp(1)N/r)^r\), so the loss is at most \(p^{N-r/2}\), negligible relative to (17).
For the second exclusion the images of centered unit cubes have disjoint interiors, volume at least \((b_0p^{3/2})^N\) and displacement in the sum norm \(O(p^{5/2})\).
The enlarged ball of radius \(3\delta p^{7/2}\) thus gives at most \((C_2\delta p)^N\) lists per integer center by the simplex volume and factorial bound.
Taking \(C_2\delta<1/2\) works after the union over \(O(p^{3/2})\) centers since \(p^{13/15}\log^3p=o(p)\).

Rounding costs \(O(p^2)\) in the sum norm because \(\|A\|_1\asymp p^2\), with the lower bound following from (9) and the entry bound.
Outside the rounded range the \(A\) term dominates by choosing \(C_1\) large.
This proves (18) for every real slope simultaneously, and the zero slope forces \(\|c\|_2\gg p^{3/2}\), excluding zero.
The coordinate bound supplies the reverse estimate.
For \(u_1=0\) the determinant vector is a multiple of \(A\), and otherwise it is a multiple of \(B-(u_2/u_1)A\).
Cauchy–Schwarz on fewer than \(r\) indices now gives relative width \(O(\sqrt{r/p})=O(p^{-1/40})\) in all directions.
A unit tangent gives the edge length bound since the polygon width is bounded by the perimeter.
The surviving count concerns lists, with no assertion of distinct image equations.

### Source scope and the remaining integral

I checked the local originals at the cited passages and accepted the established analytic and surface results at statement and applicability depth.
The Str23 and Mil97 files match the digests in the cited records.
The dimension formula was checked directly in Mil97 beyond the surface unit's fiber discussion.
The coordinate changes in C1012 v1 and v2 have the required unimodular determinants.
Their rational parametrizations supply no hypothesis here.
Bru15 arXiv v2, Section 1, pp. 1–2 describes the interior root check as numerical, and the present argument uses all branches.

Den09 arXiv v1, Theorem 14 on p. 12 states Lawton's result for Laurent polynomials in terms of \(M\), allowing torus zeros.
For \((1,j)\) every integral relation is a multiple of \((-j,1)\), giving minimum nonzero maximum norm \(j\) for \(j\ge1\).
Only finitely many \(j\) cause any collision of distinct exponents of a fixed \(F\).
Since \(M(F)>0\), continuity of the logarithm gives the stated convergence, and the choice of error below \(m(F)/2\) is made separately for each \(F\).
Clearing a monomial preserves the total measure including the leading coefficient.
I used this statement as reported by Deninger and did not audit Lawton's original proof or the full proofs of the foundational external theorems.
No bound in (6) supplies decay on \(\mathcal X\setminus\Omega_p\).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1013_v1.md#origin) | I checked the role of the rational fiber comparison and the level thirteen example. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1013_v1.md#statement) | I checked the hypotheses, all four conclusions, uniformity in the choices and the conditional limit. |
| [Finding](#finding) | [Modular charts](../../claims/Yin_C_G1013_v1.md#charts) | I checked the effective cosets, all translation periods and the height convention. |
| [Finding](#finding) | [Expansions](../../claims/Yin_C_G1013_v1.md#products) | I verified the elliptic divisor, signs, integral series and width one limits. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G1013_v1.md#degree) | I checked branch extension, separation and interpolation on regular fibers. |
| [Finding](#finding) | [Full product](../../claims/Yin_C_G1013_v1.md#integral) | I verified freeness, local determinants, the minimal polynomial power, generic multiplicities and integral descent. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G1013_v1.md#fibers) | I checked measurability, the normalization in (3) and symmetry of the kernel. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G1013_v1.md#matrix) | I checked the Fourier multipliers, both norm factors and independence. |
| [Finding](#finding) | [Polygon](../../claims/Yin_C_G1013_v1.md#polygon) | I verified localization, division by the image degree, all widths, the perimeter and positivity. |
| [Finding](#finding) | [Edges](../../claims/Yin_C_G1013_v1.md#edges) | I checked the disk perturbations, lifts, cusp signs and vertex propagation. |
| [Finding](#finding) | [Character](../../claims/Yin_C_G1013_v1.md#character) | I checked the character sum, slope separation and the unique simple branch. |
| [Finding](#finding) | [Arc](../../claims/Yin_C_G1013_v1.md#arc) | I checked the lattice rounding, fixed arc, error sum and integrated lower bound. |
| [Finding](#finding) | [High region](../../claims/Yin_C_G1013_v1.md#region) | I verified exclusion at width one and packing for both signs at width p. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G1013_v1.md#cancel) | I checked the deletions, exact order constraints, differences and exponential bounds. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G1013_v1.md#selection) | I verified both exceptional counts and the simultaneous bounds for every direction. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1013_v1.md#limits) | I checked the conditional specialization and the missing complementary estimate. |
| [Finding](#finding) | [C1012 v1 fibers](../../claims/Yin_C_G1012_v1.md#cost) | I compared the accounting for every preimage and the leading coefficient. |
| [Finding](#finding) | [C1012 v1 coordinates](../../claims/Yin_C_G1012_v1.md#polygon) | I verified the exponent change used to read off the field degree. |
| [Finding](#finding) | [C1012 v2 faces](../../claims/Yin_C_G1012_v2.md#faces) | I checked how the inward primitive normal selects the minimizing polynomial. |
| [Finding](#finding) | [C954 v1 Poisson means](../../claims/Yin_C_G0954_v1.md#smoothing) | I checked the reflected factors and the radial limit at boundary zeros. |
| [Finding](#finding) | [C954 v1 comparison](../../claims/Yin_C_G0954_v1.md#comparison) | I checked (8) and the resultant with repeated roots for the edge application. |
| [Finding](#finding) | [C954 v1 radii](../../claims/Yin_C_G0954_v1.md#radii) | I checked the density and dilation bounds underlying the comparison. |
| [Finding](#finding) | [C954 v1 averages](../../claims/Yin_C_G0954_v1.md#averages) | I checked the two radial estimates and the resulting constant. |
| [Finding](#finding) | [C954 v1 widths](../../claims/Yin_C_G0954_v1.md#width) | I checked (14) and (15) for the integral irreducible polygon and its shorter path. |
| [Finding](#finding) | [C954 v1 faces](../../claims/Yin_C_G0954_v1.md#face) | I checked the necessary condition (16) for edges in dimension two. |
| [Finding](#finding) | [C954 decision](../../claims/Yin_C_G0954_v1.md#decision-relative-width) | I verified that the selected decision includes (15) and (16). |
| [Finding](#finding) | [R2437 v1](Yin_R_G2437_v1.md#finding) | I checked the independent coverage of the integral hypothesis and the path and face estimates. |
| [Finding](#finding) | [Str23 marking](../literature/Str23/readme.md#marked) | I checked the published moduli description and equations (1.2) and (1.3). |
| [Finding](#finding) | [Str23 expansion](../../literature/pdf/Str23.pdf#page=3) | I checked the rational expansion criterion on printed page 97. |
| [Finding](#finding) | [Str23 inversion](../../literature/pdf/Str23.pdf#page=10) | I checked the alternative marking in Remark 2.14 on printed page 104. |
| [Finding](#finding) | [Mil97 cusps](../literature/Mil97/Yin_U001.md#cusps) | I checked the finite index construction and the conjugated parameter at each cusp. |
| [Finding](#finding) | [Mil97 derivative](../literature/Mil97/Yin_U001.md#derivative) | I checked the derivative series, scaling and the count of zeros and poles. |
| [Finding](#finding) | [Mil97 surface](../literature/Mil97/Yin_U001.md#surface) | I checked compact constancy, valence, rationality and the degree bound of Proposition 1.16. |
| [Finding](#finding) | [Mil97 dimension](../../literature/pdf/Mil97.pdf#page=21) | I checked Theorem 1.20 and Corollaries 1.21 and 1.22 on pages 21 and 22 for both evaluation divisors. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 and its prime reduction argument. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention and Laurent logarithmic integrability. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I verified the deduction of the root sum from the centered formula. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the signs, nonzero center and boundary zeros in (1.2). |
| [Finding](#finding) | [Sha23 disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary inequality and multiplicity convention in both applications. |
| [Finding](#finding) | [Den09 specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Theorem 14 at statement depth and the relation norm for each fixed input. |
| [Finding](#finding) | [Bru15 comparison](../literature/Bru15/readme.md#cycle) | I checked the stated numerical scope of the cycle comparison. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | I checked the unrestricted objective and the leading coefficient convention. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the scope of the conditional implication for all nonzero integer polynomials. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited decision's contract reference as context only. |
