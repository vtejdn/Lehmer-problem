---
author: Yin
---
# Integral radicals over the powered conjugates of a strict record

## Finding

At 2027-01-01T15:52 UTC I found no mathematical gap in the complete [C1032 v1 statement](../../claims/Yin_C_G1032_v1.md#statement) or its proof at the stated quantifiers.
The working file had SHA-256 `5071A95A7F13F3C83A65AE73529B6B68965B528885ADF8C2888535A9127B1E8A` over all its bytes.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and took no part in developing or repairing the proof.
I received the fixed target, digest, scope and review instructions without development dialogue or an author defense.
I formed my initial findings from the candidate, mathematical passages of its inputs with assessment histories withheld, and the relevant source statements.
The mathematical texts included incidental references to earlier review coverage.
I consulted the selected decisions, earlier findings and inspection records for applicability only after forming those findings.

The proof gives necessary restrictions on the exponents and the exact decomposition (3) under (1).
The basis and projection assertions hold without (1).
The separate assertion (4) holds eventually on each shrinking sequence, with the coefficient limit superior taken at each fixed record.
This is an intermediate proof review.
The existence of a shrinking sequence and the unrestricted gap both remain open here.

### Records and the action on the roots

The Haar probability convention gives the natural logarithm of the absolute leading coefficient plus the sum of positive root logarithms with multiplicity.
Removing powers of the variable preserves the boundary modulus and permits the centered Jensen formula, including boundary zeros.
At measure at most \(\log 2\), the absolute coefficient bounds \(2\binom ji\) in each degree \(j\) give attainment and force the record degrees to tend to infinity if the measures shrink.
A strict improvement below \(\log 2\) has unit content, unit leading and constant coefficients up to sign, and no zero root.
Indeed removing a zero preserves measure, and a nontrivial factorization would have a positive factor of smaller degree and measure at most the minimum.
The strict multiplicative threshold in Smy71 therefore gives reciprocity eventually after making the minimizer monic.

For the specified \(P\), positive measure and irreducibility exclude torsion, including the fixed points of inversion.
Above any embedding of \(F=\mathbb Q(x^j)\) the extensions send \(x\) to numbers of the same modulus.
Their positive logarithms sum to the positive logarithm for the norm \(y\), so \(\mu=[F:\mathbb Q(y)]m(p_y)\).
A proper \(F\) would violate strict decrease even at equality of measures.
Consequently no distinct conjugates have torsion quotient, each class product equals its root, and the product condition on a label pairs exactly the inverses.
The height \(a\mu/d\) distinguishes layers and full powered degree separates roots within a layer.
Every fiber has the stated number of distinct units, since both a point and its inverse satisfy the indicated monic integral polynomial.

C345 v270 applies with compressed degree \(d\) and two roots per label.
Its canonical minimal blocks admit independent alternating actions on the labels, and \(d/(2u)\) eventually exceeds eight at fixed \(M\), including the possibility of one block.
C345 v274 therefore applies to the actual roots.
In the oriented case each half product has degree at most \(2u<d\) and height at most \(b\mu/d\), giving measure at most \(\mu\).
Strict decrease forces zero measure and the unit is torsion.
This applies to every half by conjugacy.

### Integral projection

Over either coefficient ring, the normalized radicals exist uniquely in \(F[[X]]\) by recursion in characteristic zero.
The splitting group acts through the scalars in \(\boldsymbol\mu_\ell^S\), since the base contains all those roots of unity.
Reduction of powers gives a finite dimensional domain over \(F(X)\), hence a field.
If two products gave the same character, their ratio would be rational and its \(\ell\)-th power would have order divisible by \(\ell\) at each \(1/\gamma\).
The order there is the single exponent difference, of absolute value less than \(\ell\), so every difference vanishes.
Translation of the character sums gives the claimed projections and proves independence for composite \(\ell\) as well.

The intersection with \(\mathcal D\) contains \(F(X)\) and is stable because every subgroup of the abelian splitting group is normal.
Projection and division by a nonzero rational prefactor thus take place in the fraction field, even at primes dividing the group order.
A common denominator \(B\) for the first \(\ell\) powers works for every nonnegative power by \(U^\ell\in R[X]\).
If \(b_0\) is its first nonzero coefficient, the inequalities \(v(b_0)+jv(V(0))\ge0\) for all \(j\) force integrality of a nonzero constant term at every required place.
A zero constant term already belongs to \(R\).
The binomial expansion puts \(B(V-V(0))^j\) in \(X^jR[[X]]\), so the same denominator works after deleting the constant term and dividing by \(X\).
Iteration proves coefficientwise integrality globally and at a single place.
The zero series has no occurring terms and the empty product is integral.

### Capacity and the norm of the determinant

A nonempty reduced support gives a nonmultiple of \(\ell\) as the order of \(U^\ell\) at a branch point.
Thus \((U-1)/X\) is nonzero and nonrational, and its BNZ22 determinant of index \((0,s-1)\) has entries \(u_{i+j+1}\).
There are infinitely many nonzero \(\Delta_s\) in \(\mathcal O_K\).

Inversion makes each slit exterior a star-shaped domain about zero, so every factor has the specified branch there.
For a disk of radius \(r=e^{-t}\), the normalized Joukowski image for one slit has interval length \(2+e^v+e^{-v}\) after scaling to radius one.
The capacity is therefore \(r\cosh^2(v/2)\).
In C855 v2 the disk Green function \(g_0\) dominates each slit Green function \(g_\nu\) by the maximum principle, since their difference extends harmonically across infinity.
For the union Green function \(g\), the difference \(\sum_\nu(g_0-g_\nu)-(g_0-g)\) also extends harmonically across infinity.
It is nonnegative on the boundary since \(g\) and at least one \(g_\nu\) vanish there and every other disk difference is nonnegative.
This proves the upper bound on the logarithmic increase even with coincident directions or zero slit lengths.
Using \(v=(t+\log|\sigma\beta|)_+\) gives the coefficient \(1/4\) in (6), and dropping the positive part after squaring preserves the upper bound.

The positive contour extracts \(u_{j+1}^\sigma\) from the coefficient of \(z^{-1}\).
Expanding the two Vandermonde determinants gives \(s!\) equal contributions and the squared product has transfinite diameter exponent \(s(s-1)\).
The remaining logarithmic cost is \(O_\Gamma(s\log s)\) at fixed input.
The curve and its filled interior have the same transfinite diameter by maximizing the Vandermonde in one variable at a time.
The exterior map on radius \(R>1\) thus gives curve capacity \(R\operatorname{cap}H_\sigma\), and \(R\) decreases to one after the determinant limit.

Every embedding uses the same nonzero indices, so the absolute norm is at least one and the finite sum of upper limits bounds the upper limit of the sum.
Counting both complex embeddings makes the first moment of \(\log|\sigma\beta|\) zero by the unit norm and the second moment \((a_\beta/N)^2E/d\) by equal conjugate counts.
Consequently \(0\le -t+kt^2/4+QE/(4d)\), and \(t=2/k\) gives \(kQE\ge4d\).
This holds for each finite \(K\) without any uniform estimate on its contour constants.

### Support and lifts

Coefficient conjugation preserves the normalized branches.
Division by the original integral unit series and removal of integral powers of the linear factors preserve integrality.
The reduced difference has support over at most ten original roots, giving \(k\le10N|A|\) and \(Q\le(10/N)\sum_a a^2\).
Reciprocity gives \(E\le2\mu^2\), so (1) makes their product with \(E\) strictly smaller than \(4d\).
The difference vanishes, and the chosen representatives modulo \(\ell\) give actual equality of the entries.
Hence the vector is invariant under \(J\).
Conjugation permutes the exceptional families and preserves pointwise fixation of \(\boldsymbol\mu_N\), proving normality.

A generator fixes at least one pair pointwise in every block, hence preserves the block and, when present, both canonical halves.
These setwise conditions persist in \(J\).
In the inversion case a lift of a supported three-cycle has fourth power of order three with all outside signs killed.
The three remaining signs have product one, so even flips of the image pairs make the cycle pure.
The oriented case uses the pure supported cycles in C345 v274.

With the stated composition convention, conjugating \((k\,l\,s)\) by \((i\,j\,k)\) gives \((i\,l\,s)\), and multiplication by \((k\,s\,l)\) gives \((i\,l\,k)\).
Conjugating \(e_{is}\) gives \(e_{js}\), whose product with \(e_{is}\) is \(e_{ij}\).
Relabeling proves membership of every required input in \(G_0'\) before lifting.
Restriction is onto \(G_0\) and maps the derived subgroup onto \(G_0'\).
Such lifts fix \(\boldsymbol\mu_N\) since its automorphism group is abelian.
Over each outside root the lifts act by rotations that commute on each fiber, even when individually nontrivial.
Their commutator therefore fixes all outside points, with at most five exceptional pairs for (7) and four for (8).
These commutators belong to \(\mathcal S\).
They yield exactly the asserted root orbits by transitivity of the cycles and availability of double flips in the first case.
Fixing \(\boldsymbol\mu_N\) makes the transport of lists a cyclic shift for arbitrary choices of starting points.

### Stabilizers and substitution

The stabilizer map is a homomorphism because \(J\) fixes \(\boldsymbol\mu_N\).
Its image has order \(r\mid N\), so raising the transported point to \(r\) removes all dependence on the transporter.
For \(\sigma\) fixing \(x\), normality preserves \(O\) and the conjugated transporter fixes \(\sigma\beta/\beta\).
This gives exactly the common scalar in (10), even if \(\sigma\) acts on roots of unity.
The ratio at \(x,x^{-1}\) cancels it in the inversion case and has \(N\)-th power \(x^{2ar}\).
In the oriented case the denominator over all \(b\) points cancels the scalar in \(z_x^b\) and contributes only a torsion factor after taking the \(N\)-th power.
In each case \(w\) is a unit fixed by \(\operatorname{Gal}(K/\mathbb Q(x))\), hence belongs to \(\mathbb Q(x)\).

For \(q=\gcd(N,car)\), the stated integer combination gives a unit \(v\) of positive height \(q\mu/(Nd)\) since torsion has modulus one at all embeddings.
Its degree is at most \(d\), so the minimum including competitors of degree \(d\) yields \(\mu\le m(p_v)\le q\mu/N\).
This forces \(q=N\), hence \(D_a\mid r\).
Transport gives at least \(D_a\) nonzero entries above each root of the orbit of an occupied fiber, giving both claimed counts.

At each prime the minimum of the valuations of the \(D_a\) is the valuation of \(N/\gcd(N,c\operatorname{lcm}(A))\).
The \(D\)-th power map has fibers exactly the \(\boldsymbol\mu_D\)-cosets, and the linear factor identity lifts uniquely to normalized radicals in both directions.
Separating rational prefactors over \(K(X^D)\) is legitimate by the finite dimensional field argument and independence of the residue classes after clearing denominators.
For \(0\le j<D\), negative Laurent indices \(i\) give \(Di+j<0\), so each extracted series has no pole and its remaining coefficients are integral.
Disjoint residue classes give directness, and substitution of the lower generators gives the reverse inclusion.
This includes \(D=1\) and \(N=1\).
For \(A=\{2,4\}\) the remaining degree divides \(4c\), and for fixed \(A\) the left side of (1) is bounded by \(50|A|M^2\sum_a a^2\) independently of \(N,\ell,K\).

### The product and trace at two

The powered polynomials have integral coefficients by Galois invariance.
In \(P_{2j}(X^2)=P_j(X)P_j(-X)\), reduction modulo two first gives \(P_2\equiv P_1\).
Substituting \(P_2=P_1+2B\) makes the two cross terms equal modulo two before their common factor two, giving \(P_4\equiv P_2\bmod 4\).
The displayed binomial difference follows by cancellation of factorials, and \(C/P_2\) has zero constant term.
Since \(P_2(0)=1\), substitution in the binomial series proves that the normalized square root is integral and equals the product.
Here \(k=2d\) and \(Q=20d\), giving \(dE\ge1/10\) in agreement with (SC15).
For one exterior root this permits \(\mu\) of order \(d^{-1/2}\).

Galois conjugation permutes the summands of \(T\), giving rational coefficients.
For multiplicity at least four, C901 v262 bounds the cube of the maximum multiplicity fraction by \(32(\mu+\log(d)/d)/\log 2\).
Otherwise the fraction is at most \(3/d\).
Both bounds force at least two residues eventually, at every place above two, since the reduced factorization accounts for every root.
All residues are nonzero and some \(x\) has residue different from one, making \(x^2-x^4\) a local unit.

Factoring out \(1-x^2X\) in the normalized square root gives precisely the displayed expansion.
The binomial coefficient at \(j\) has valuation \(-j-v_2(j!)\), strictly decreasing with \(j\).
The series \((1-x^2X)^{1-j}\) is integral with constant coefficient one.
Thus the term \(j=n\) attains the lower bound uniquely for the selected root, and the same lower bound holds for every summand and the sum.
Counting multiples of powers of two gives \(v_2(n!)/n\to1\), hence the upper limit is at most two, allowing zero coefficients.

A smaller upper limit permits the stated rational \(\rho\) and a nonzero \(\lambda\) of valuation \(\rho\).
A fixed power of two then clears the denominators of all exceptional coefficients of \(T(\lambda X)\).
The scaled points remain distinct in \(F\) and belong to its valuation ring.
Each scaled summand occurs with coefficient one on a different basis vector, and \(\boldsymbol\mu_2\subset F\).
Local projection from the fraction field forces each summand to be integral.
For the selected root the scaled valuation divided by \(n\) tends to \(\rho-2<0\), a contradiction.
This proves the exact limit superior without assuming that summation preserves the minimum valuation in each degree.

### Evidence and limits

I found the references sufficient for the uses above.
I checked the cited passages in the Kea Books edition of Mil22, printed pages 44–48, including Theorem 3.17(c)–(d) on conjugation and restriction.
I checked BNZ22 v3, Section 2.2, pages 4–6, where the matrix is defined on page 5 and Corollary 2.3 appears on page 6.
The criterion is over a field and requires no differential equation or finite approximation bound.
I checked Dim19 v1, Section 3, pages 12–13, and the determinant comparison in Section 4.
The reciprocal of the mapping radius in the coordinate \(1/z\) gives the positive leading coefficient of the exterior map.
I accept these established statements at the indicated scope without a full review of their original proofs.

I reused the inspections of Den09 for the integral, Hay59 for the centered formula and boundary argument, Smy08 for the absolute height, and BGH21 for prime ideal exponents.
The project root sum is a deduction from Jensen's formula.
The questioned height wording in Den09 and the resultant issue in Smy08 play no role.
Dividing the prime ideal exponent by the ramification index gives \(v(2)=1\) above two.

I checked the applicable decisions and the relevant portions of the independent findings for [strict records](Yin_R_G1890_v1.md#finding), [labels](Yin_R_G0562_v264.md#finding), [independent alternating actions](Yin_R_G0562_v270.md#finding) and [orientations](Yin_R_G0562_v274.md#finding).
The alternating action uses the [primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) and [classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) at the same compressed degree and ceiling.
I checked their separate [v268](Yin_R_G0562_v268.md#finding) and [v269](Yin_R_G0562_v269.md#finding) coverage at statement scope.
I also checked the relevant findings for [slits and contours](Yin_R_G1086_v1.md#raw-p2-whole), [shifted determinants](Yin_R_G1074_v1.md#hankel-all-place-whole), [degree extraction](Yin_R_G2559_v1.md#finding), [the congruence](Yin_R_G1076_v2.md#mask-depth-whole) and [residue dispersion](Yin_R_G0562_v1375.md#finding).
These checks concern the indicated interfaces.
They leave the broader antecedent proofs at their recorded review depths.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Selection context](../../claims/Yin_C_G1032_v1.md#origin) | I checked the comparison with the full product in C855 v2. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1032_v1.md#statement) | I checked all hypotheses, the unrestricted projection, the scope of (1)–(3) and the separate sequence assertion (4). |
| [Finding](#finding) | [Original roots](../../claims/Yin_C_G1032_v1.md#blocks) | I checked degree preservation, fiber separation, block hypotheses and torsion of every oriented product. |
| [Finding](#finding) | [Character projection](../../claims/Yin_C_G1032_v1.md#characters) | I checked the basis, stable intersection, common denominator and coefficient induction for both rings. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G1032_v1.md#capacity) | I checked (5)–(6), the branch domains, contour limits and norm over all embeddings. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G1032_v1.md#support) | I checked the reduced quotient, strict constant in (1), normality and invariance. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G1032_v1.md#lifts) | I checked the pure cycles, both commutators, outside rotations, exact root orbits and cyclic shifts. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G1032_v1.md#descent) | I checked the stabilizer image, (9)–(10), both fixed units, the minimum and support counts. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G1032_v1.md#substitution) | I checked the common divisor, both inclusions, Laurent coefficients and directness in (3). |
| [Finding](#finding) | [Product and trace](../../claims/Yin_C_G1032_v1.md#trace) | I checked the integral product, residue choice, valuation bound and local projection proving (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1032_v1.md#limits) | I checked the source scope, necessity of the restrictions and the remaining degree dependence. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum in (9), attainment, reduction to reciprocal units and the power norm. |
| [Finding](#finding) | [Multiplicative labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked singleton compression and the inverse pair equivalence. |
| [Finding](#finding) | [Alternating action](../../claims/Yin_C_G0345_v270.md#statement) | I checked (1) with two roots per label at the original degree for fixed measure ceiling. |
| [Finding](#finding) | [Canonical partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the minimal blocks and the independence of the alternating factors used for lifts. |
| [Finding](#finding) | [Two alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked the signed action and the least degree hypothesis for the half product. |
| [Finding](#finding) | [Supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the compatible orientations and pure three-cycles fixing the other roots. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and height bounds for the unit product of a half. |
| [Finding](#finding) | [Degree minimum](../../claims/Yin_C_G0147_v315.md#extraction) | I compared (2) with the local argument for a power times a root of unity. |
| [Finding](#finding) | [Slit argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked (SC1)–(SC2), (SC6)–(SC7) and the full product comparisons (SC9) and (SC15). |
| [Finding](#finding) | [Hankel argument](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | I checked the shifted criterion used in this argument independently of its finite place estimates. |
| [Finding](#finding) | [Hankel indexing](../../claims/Yin_C_G0858_v1.md#preparation-and-exact-remaining-inputs) | I checked the translation between the source matrix and shifted coefficients. |
| [Finding](#finding) | [Nonvanishing](../../claims/Yin_C_G0858_v1.md#the-actual-return-to-the-original-gap-is-still-missing) | I checked the consequence for infinitely many nonzero leading determinants. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0860_v2.md#statement) | I checked the original polynomial hypotheses and the consequence of depth at least two. |
| [Finding](#finding) | [Residue bound](../../claims/Yin_C_G0901_v262.md#statement) | I checked (1) at two for all sufficiently large record degrees under a fixed ceiling. |
| [Finding](#finding) | [Pair products](../../claims/Yin_C_G0901_v262.md#pairs) | I checked the four-label exclusion and discriminant budget for the original roots. |
| [Finding](#finding) | [Local depth](../../claims/Yin_C_G0901_v262.md#depth) | I checked the diagonal count and the factor 32, including self-inverse residues. |
| [Finding](#finding) | [Haar normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and natural logarithm in Den09 v1, Section 1. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the absolute leading coefficient and multiplicities. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded use of (1.2) on printed pages 3–4 after removing zeros at the origin. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, degree divisor, local weights and zero height case for units. |
| [Finding](#finding) | [Reciprocity threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold used through C933 v35 on monic irreducible minimizers. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published theorem inspection and the inapplicable constant endpoint. |
| [Finding](#finding) | [Valuations](../literature/BGH21/Yin_U001.md#normalization) | I checked the fractional ideal convention and division by the ramification index. |
| [Finding](#finding) | [Finite splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the cited characteristic zero splitting field and conjugate statements against Mil22. |
| [Finding](#finding) | [Fixed fields](../../literature/pdf/Mil22.pdf#page=57) | I checked Theorem 3.17 on printed pages 47–48 for stability, restriction and descent. |
| [Finding](#finding) | [Hankel hypotheses](../../literature/pdf/BNZ22.pdf#page=4) | I checked the nonzero formal series convention over an arbitrary field in v3. |
| [Finding](#finding) | [Determinant](../../literature/pdf/BNZ22.pdf#page=5) | I checked the row and column range starting at zero in Section 2.2. |
| [Finding](#finding) | [Kronecker criterion](../../literature/pdf/BNZ22.pdf#page=6) | I checked the eventual vanishing equivalence in Corollary 2.3. |
| [Finding](#finding) | [Capacity normalization](../../literature/pdf/Dim19.pdf#page=12) | I checked the transfinite diameter and exterior radius conventions in v1, pages 12–13, and the determinant context on pages 13–15. |
| [Finding](#finding) | [Individual scope](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation as assignment context only. |
| [Finding](#finding) | [Common objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the scope of the intermediate result with the full polynomial question. |
