---
author: Yin
---

# Independent review of individual factor heights on monomial sections of moving plane curves

<a id="finding"></a>
## The finite bounds and the aligned application hold

At 2026-12-15T06:31 UTC I found the full [statement of C345 v929](../../claims/Yin_C_G0345_v929.md#statement) supported, including (1)–(4), simplicity, uniqueness of the rational component and the cyclotomic degree bound with multiplicities.
The citation to Den09 needs a qualification about the location of the univariate root formula.

I was the separate reviewing agent for Yin, outside all development and repair of this proof.
I received the assignment, Task constraints and fixed input without collaborator dialogue, defenses or prior verdicts.
Before inspection I verified the working file's SHA-256 as `8A5848A8F5FBA869631ACF1B3F5B38AD44A0AEC2E77E4563D779E8AF5BB76AFA`, before any assessment append.
I formed my first findings from the candidate, the mathematical passages it uses and the source evidence before consulting earlier project review conclusions.
I then compared the selected dependency arguments and findings at the scopes below and checked the additional source passages.
This finding covers the mathematical argument through (18) and its stated consequences.
It makes no assessment or Task decision and carries no proof-assistant certification.

### The two volume inequalities

For the proposed rectangles, \(sa+tb<d\le t+Ns\) and \(b\ge s\ge1\) force \(a<N\), and \(d>2st\) excludes a zero root of \(Q\).
Thus the specialization preserves every coefficient coordinate.
For rational \(G\) coprime to \(F\) over \(\mathbb Q(X)\), the Sylvester determinant belongs to the ideal by the adjugate and has degree at most \(sa+tb\) in \(X\).
This also works for \(G\) of \(Y\)-degree zero, when the determinant is \(G^s\).
It cannot vanish at \(L=sa+tb+1\) distinct abscissae.
Rational irreducibility and primitivity in \(Y\) therefore force divisibility for a rational relation.
For a Galois-stable set the remainder equations are rational, so extending scalars preserves the kernel even when \(F\) splits geometrically.
Partial degrees add, giving exactly the \(k\) independent shifts and rank \(r=J-k\).
Clearing a minimal denominator and reducing at a prime dividing it proves integrality of the multiplier by primitivity of \(F\).
The vanishing equations give saturation.

Ordered orthogonalization leaves a monic multiplier of \(P\) at each step because every earlier shift exponent is smaller.
Parseval with probability arclength, concavity and Jensen's formula for the monic multiplier give a residual norm at least \(e^M\), including boundary zeros, proving (6).
In the monic case the added powers are independent modulo the original image, so they add no relations.
The complementary minors of the padded kernel are primitive since its basis extends to an integral basis.
The common proportionality factor of the maximal minors of the integral quotient matrix is consequently a nonzero integer.
Thus the squared-minor identity gives \(V^2\le\det(CC^{\mathsf T})\) even for an image of index greater than one.
The Vandermonde multiplier contributes \(\lvert\operatorname{disc}Q\rvert\) to the Hermitian Gram determinant.
The \(d+k\) powers in each row have exponents at most \(\max(a+Nb,d-1)\), giving exactly the sign and factor \(1/2\) in (7).

For (8) the independent rows have the same kernel over a common number field.
Row reduction to an identity block and expansion along that block give complementary minors up to a common scalar and signs.
The scalar disappears by the product formula with the local degree weights in the claim.
The primitive integral list has finite norms one and Euclidean norm \(V\) at every infinite place.
The row bounds incur \(\sqrt J\) only at infinity, where the weights sum to one.
The remaining local costs sum to \((a+Nb)\sum_i h(\beta_i)\), including finite contributions for nonintegral roots.
Using the orbit of \(Q\) gives (9).
The last column of the full multiplication matrix determines \(Q/\operatorname{lc}(Q)\), hence the primitive minimal polynomial with positive leading coefficient.
The later row choices use this full arithmetic information and require no degree preservation under powers.

### Geometric components, the gap and the errors

Normalization of leading coefficients makes each Galois orbit product rational.
Irreducibility forces one orbit with multiplicity one, so each component has bidegree \((t/g,s/g)\).
Each contains at least \(d/g\) distinct roots of \(Q\) after specialization by transitivity and coverage, even allowing overlap.
The distinct weights of its monomials prevent the weighted Euler derivative from being a scalar multiple of the component.
The resultant with that derivative is nonzero and of degree at most \(2s_0t_0\).
The specialized gcd counts the entire order at zero and the excess multiplicity elsewhere, proving both bounds in (10).
On each component the \(L_0\) least-height roots suffice for divisibility over the algebraic closure.
Their union thus gives rank \(r\) without any requirement that the selected ties be Galois invariant.
The sampling fraction on each component is at most \((sa+tb+g)/(Ns-2st/g)\), bounded by the fraction in (11).
Summing before discarding duplicate rows counts each root at most with its multiplicity in \(P\).
Rational factorization gives total height at most \(M\), including a possible nonnegative content term.

Projection onto the middle rows has integral image of covolume at least one, also in rank zero with empty volume one.
Lifting its basis and projecting orthogonally off the kernel first proves the asserted upper bound \(V\) for the kernel volume.
The rank loss is at most \(A(B-2s)\).
In the resulting span Minkowski's bound for the ball gives a first minimum at most \(\sqrt{q'}V^{1/q'}\).
There are at most \(2As\) coordinates, giving the claimed coefficient sum since \(q\le q'\le2As\) and \(V\ge1\).
If either strip vanished at the specified point, both would vanish on the entire orbit by rationality and \(\alpha\ne0\).
Their \(Y\)-degrees exclude this by (5).
For the nonzero top value the saving at each expanding place is precisely \(N(B-s)-a-N(s-1)=\Delta\).
At other places direct evaluation suffices, with coefficient cost one at all finite places.
This verifies (12).

The floors give \(q\ge(1-2\varepsilon)(d-1)+t(s-1)\) and \(b\ge8s\) throughout the stated closed range.
In particular \(t/N\le2\rho\), \(A-t\ge(d/s)(1-\varepsilon-2\rho)\) and \(B-s\ge b-s\).
The reciprocals in the width estimates are therefore uniformly controlled.
Both \((a+Nb)/(Nb)\) and \(\Delta/(Nb)\) differ from one by \(O(s/b)\), with \(s/b\ll\rho/\varepsilon\).
Using \(r\le d\) in (9) gives (2) and the lower bound on \(Wh\) by direct rearrangement.
For the upper bound in (12), the three factors multiplying \(M\) after rescaling are bounded above by \(1+O(\rho)\), \(1+O(s/b)\) and \(1+O(\varepsilon+\rho)\), respectively.
Here \(g\le st\) and \(1-2\varepsilon\ge1/2\).
The rescaled logarithmic costs on both sides are \(O((\rho/\varepsilon)\log(2d))\) since \(r/q=O(1)\), \(J\le4d^2\) and \(As\le J\).
This proves (1) without division by a possibly zero measure.
A fixed admissible choice gives (3), and \(\sqrt\rho\) is admissible even at \(\rho=1/256\).
For the relative limit with \(M>0\), the proposed square root tends to zero, is at least \(\sqrt\rho\), and bounds the combined relative cost up to an absolute factor.

When \(d\ge c\deg P\), \(\mu=O(1)\) and \(st=O(d/\log(2d))\), we have \(W\le\deg P+t=O(d)\) eventually, so (3) and additivity bound the complementary measure.
For powers of two the monic translate of \(Q_j\) is Eisenstein at two, with constant term \(-2\).
The conjugate factors \(XY-\lambda^{\pm i}\) give rational irreducibility of each \(B_i\).
The two sections have degree fractions \(1/j\) and \(1/2\) and complementary logarithms \((j-1)\log\lambda\) and \(j\log\lambda\), respectively.
The first has \(W=2j^2\) and the second admits \(B_1\) as a proper relation on the orbit.
Both lose degree under the \(j\)-th power.

### The aligned family and the degree calculation

In v901 the rounding error in each exponent is at most one.
The bounds on the sum of absolute exponents and the slow degree are \(O(n^{21}\log n)\) and \(O(n^{34})\), respectively.
The two fast degrees differ by \(2n(N-1)\), giving \(\ell=nN+c\), \(D=2n^{61}+O(n^{34})\) and the monomial correction in (13) with the stated sign.
The \(j=1,\ h=1,2\) terms put \(1-X\) in both slow products, but only \(A_n\) has a nonzero linear term.
After cancellation \(A_0,B_0\) have nonzero constant terms and at most one of \(c_\pm\) is positive.
The \(Y^0,Y^n\) coefficients are therefore coprime, and monicity of \(A_0\) also excludes integer content.
The top \(Y\)-degree is \(S\) since \(Y^nV\) has degree \(S-n\).

I checked the required part of v901 directly.
In its notation the maximum of the two moduli in (3) equals \(\lvert G\rvert\max(1,\lvert R\rvert)/\lvert1-R\rvert\).
The positive-real-part sums in (10) give an integrated logarithmic cost at most \(\log D+O(1)\), including boundary poles.
The Fejér polynomial has degree below \(r\), so subtracting an arbitrary constant contributes zero at frequency \(r\).
With \(A=D\), (5) bounds the centered norm \(\|g_t-\log D\|_1\) by \(\log D-m_t(G)+2C_0\).
The resulting (6) passes to radius one by the rational root formula.
Thus the loss in (2) is \(O(\log n)\) since \(D/\ell=O(n)\).
Deleting the fast products costs \(O(n)\) by dilation invariance of the absolute logarithmic integral.
For the slow profile the covariance gives a squared Möbius tail bounded by a constant times \(\sum_{k\ge1} k^{-2}\min(1,k/n^{12})^2=O(n^{-12})\).
Inversion leaves the negative first cosine, giving the positive Fejér weights after the signed rounding.
Truncation and rounding then cost \(O(n^{-5})\) and \(O(n^{-7})\) in the probability \(L^2\) norm.
The positive-part map and the split at \(n^{-1/2}\) give \(H_n=n^{20}(1+O(n^{-1/2}))\), as needed in (14).
For an interior root of modulus \(e^{-s}\), the delay equation excludes \(s>1\) eventually and bounds \(\ell s\) by \(O(n^{21}\log n\log(2/s))\) otherwise.
Splitting at \(n^{-40}\) and using reciprocity of the parent gives the asserted house bound for the full orbit of every factor.

The opposite signs obtained by raising the two fast binomial equations to \(n-1\) and \(n\) exclude a common root over \(\overline{\mathbb Q(X)}\).
Since \(U(X,0)=1\), (13) implies that the resultant with \(U\) is nonzero for every nonconstant divisor \(G\).
Its fiber product includes the leading coefficient of \(G\) to power \(S\) and each root with multiplicity.
Using both expressions for \(U\) at those roots gives the term \(-e\log^+\lvert A_n/B_n\rvert\) in the integrand leading to (16).
The omitted fibers form a null set and the polynomial logarithms are integrable.
The resultant has nonnegative logarithmic measure by integrality.
Applying (16) to the cofactor and the triangle bound to \(F_n\) gives the upper estimate on \(m_2(G)\).
In v161 swap variables and take exponents \((N,1)\) with phase zero.
The width is at most \(T<N\), so exponents do not collide and the cyclic average of each reflected root logarithm costs at most \(\log 2/N\).
A monomial times a polynomial in the base variable has zero comparison cost when the width is zero.
Using the same upper estimate on the cofactor and adding the two specialized measures proves (15) with uniform \(O(n)\) error.
This needs no reverse estimate from v161.

For \(e\ge1\) the main term in (15) is at least of order \(n^{18}\), giving the relative \(O(n^{-17})\) in (17) for every rational component.
A factor depending on \(Y\) alone would have a nonzero root which, on setting \(X\) equal to a root of a nonconstant reduced slow product, must be torsion by the other fast product.
This contradicts (17), so \(u>0\).
The parent is monic with constant term one, making every nontorsion root a unit of degree \(d\ge2\).
Voutier's Corollary 2 and the house bound give \(d\gg n^{39}/\log^5 n\) since \(d\le D\).
Thus \(ue/d\ll n^{36}/d=o(1)\) uniformly before applying (1).
The logarithmic error there is absorbed using (17).
The ratios \(u/(Ne)=O(n^{-25})\) and \(D/(NS)=1+O(n^{-27})\) give (18).
In particular \(h\sim1/(2n^{41})\) uniformly.
Only now is the sharper bound used, with \(n^{38}\le d\le D\) giving comparable logarithms and iterated logarithms.
Voutier's theorem gives \(d\gg n^{41}(\log\log n/\log n)^3\), and the square root in (18) yields the full rate in (4).

### Multiplicities and the remaining alternatives

Two distinct rational components sharing \(Q\) after specialization would force \(Q\) into their nonzero resultant of degree at most \(2TS<d\).
The derivative gcd bound \(2ue<d\) likewise excludes repetition within \(G_N\).
For a repeated plane component the displayed differentiation identity forces \(G\mid H\), since \(G\) has positive \(Y\)-degree.
The constant \(Y\)-coefficient of \(H\) is \(-n\) and its coefficient sum in absolute value is at most \((2S+n)4^n\).
The integral cofactor has nonnegative two-variable measure by iterated Jensen.
Hence \(m_2(G)\ll n\), contradicting (16).
These checks cover all copies outside the cyclotomic gcd.

For torsion roots the entire distinct set is Galois stable.
At widths \(2u,2e\) more than \(4ue\) such roots suffice for (5), and \(2u<N\) ensures the isometry for (6).
Here \(J/k<4\) and every selected height is zero, so (8) would give \(m(G_N)=O(\log n)\), contrary to (17).
The excess multiplicity is at most \(2ue\) per component.
Summation using \(\sum ue\le TS\) and restoration of \(C\) prove the claimed \(O(n^{36})\) with multiplicities.

The uniform comparison makes bounded measure equivalent to \(d=O(n^{41})\) and shrinking positive measure equivalent to \(d=o(n^{41})\) along the selection.
Either case has \(d/\deg G_N=O(n^{-18})\) and leaves \(m(G_N/Q)\gg n^{18}\).
The sufficient count tests follow by averaging, with no assertion of necessity or of window membership at a limiting endpoint.
Let \(d_{\min}(n)\) be the least nontorsion factor degree, defined for all sufficiently large even \(n\) by (14).
The exact negation of a shrinking subsequence from these parents is an eventual bound \(d_{\min}(n)\ge c n^{41}\) for some \(c>0\).
Excluding even a bounded-measure subsequence would require \(d_{\min}(n)/n^{41}\to\infty\).
Neither exclusion follows here.
A shrinking selection would meet the small-measure alternative of the joint contract.
Failure of this construction would leave G0001 open, and the proof establishes neither irreducibility of \(F_n\) nor a first entry into a dyadic window.

### Source accuracy and prior evidence

I found the necessary mathematical inputs resolved at their stated scopes.
I checked the selected statements and applicability of Hen02, Theorem 1.3, and Vou96, Theorem and Corollary 2, against the preprint pages.
I used established results at statement scope without a fresh audit of their full proofs.
The unit ball in the lattice span contains the cube of side \(2/\sqrt{q'}\), and both of Voutier's estimates concern \(dh\) for the actual individual degree.
I checked the monic restriction in Con26d and the centered formula (1.2) in Hay59, which applies to the reversed monic multiplier with constant coefficient one.

The citation in [v929, line 499](../../claims/Yin_C_G0345_v929.md#sources) overstates what is printed in Den09, §1, pp. 1–2.
Those pages give Haar normalization and logarithmic integrability and refer to Jensen's formula, but do not display the general univariate root formula.
The linked Den09 unit gives that consequence, and Smy08, pp. 322–323, (1)–(5), explicitly gives the root product and the height normalization.
I checked both originals at these passages.
The source attribution for the root formula should distinguish this from the literal text in Den09.
The disputed height sentence in Den09 is unused.

I checked [Amo08, author manuscript, pp. 6–8](https://iris.unito.it/retrieve/2e88f2df-ed18-422d-8329-e8c1bfa7c0ce/Mahler-n-variables-accepted.pdf#page=7), (2.3) and (3.6)–(3.7), for the dimension and exterior product comparison.
No density assumption or prime saving from Proposition 3.2 enters the finite calculation.
Hab17, workshop version, §3.2, pp. 9–11, gives the indicated minor norms and identities (3.4)–(3.5).
In [Hab17b, §2, Lemma 3, pp. 263–264](https://www.math.purdue.edu/~eremenko/Pdf/habegger.pdf#page=7), the substitution \((p,q,n,m)=(t,s,a,B-s)\) gives the same forbidden rows and surplus, with a different height cost.
I checked Len99a, (2.1) and the proof of Proposition 2.3, pp. 269–271, for the placewise argument.
These are comparisons of methods.
The proof of (12) supplies its own nonvanishing and coefficient bounds.

The earlier findings agree at the interfaces checked here.
The current working digests of C345 v901 and v161 were `7E50F96F8A3576EE947782781B613EEEE8617C19A1F2ABFC7E23B4C29CD42B3A` and `1BC1FB95D6A3F2B2B2230168EB2F1436BE554C9989188FDDEFE8702A0C186D0D`, respectively.
I could reproduce the candidate digest in R1806 from v928 before its assessment, but could not reproduce R1490's candidate digest from the current pre-assessment text of v901.
I checked the needed v901 arguments directly and rely on no assumption of historical byte identity.
The review of consecutive powers in R0502 is a self-review and supplies no independent coverage of the completed matrix in (7).
The fixed-curve error in v769 depends on the curve, and the earlier estimate in v928 concerns this particular aligned family.
Neither estimate is a premise of (4).
I found no circular reliance or applicable local erratum.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exact statement](../../claims/Yin_C_G0345_v929.md#statement) | All hypotheses, (1)–(4), absolute constants, relative limit, all nontorsion factors, simplicity and torsion degree. |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0345_v929.md#provenance) | Fixed and moving curves, and the separate roles of the determinant and gap arguments. |
| [Finding](#finding) | [Rectangle kernel](../../claims/Yin_C_G0345_v929.md#kernel) | Resultant degree, rational descent, integral basis, saturation, isometry and (5)–(6). |
| [Finding](#finding) | [Completed determinant](../../claims/Yin_C_G0345_v929.md#determinant) | Monicity, completion, complementary minors, image index, discriminant, (7) and recovery of all coefficients. |
| [Finding](#finding) | [Evaluation rows](../../claims/Yin_C_G0345_v929.md#evaluation) | All places in (8)–(9), geometric splitting, nonzero roots, derivative gcd, ranks and multiplicities in (10)–(11). |
| [Finding](#finding) | [Two strips](../../claims/Yin_C_G0345_v929.md#gap) | Projection, rank and volume, short vector, separate nonvanishing and (12) at all places. |
| [Finding](#finding) | [Unequal widths](../../claims/Yin_C_G0345_v929.md#widths) | Floors, endpoints, uniform reciprocals and both rescalings yielding (1)–(3). |
| [Finding](#finding) | [Obstruction and examples](../../claims/Yin_C_G0345_v929.md#obstruction) | Complement bound, two distinct missing hypotheses, exact measures, irreducibility and power degree loss. |
| [Finding](#finding) | [Moving polynomial](../../claims/Yin_C_G0345_v929.md#application) | Equation (13), delay, cancellation, partial degrees, integral content and absence of vertical factors. |
| [Finding](#finding) | [Component measures](../../claims/Yin_C_G0345_v929.md#components) | Equations (14)–(16), fiber resultant, integrability, cofactor comparison and uniform specialization. |
| [Finding](#finding) | [Individual factors](../../claims/Yin_C_G0345_v929.md#individual) | Positive partial degrees, (17)–(18), successive lower bounds for the degree, rate in (4) and all three multiplicity checks. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v929.md#limits) | Cyclotomic multiplicity sum, degree and count implications, component complement and unresolved existence. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0345_v929.md#sources) | Direct inputs, Den09 citation qualification, and the precise comparisons with Amo08, Hab17, Hab17b and Len99a. |
| [Finding](#finding) | [Aligned products decision](../../claims/Yin_C_G0345_v901.md#decision-aligned-cyclotomic-products) | Selected evidence for the boundary bound and the parent estimates only. |
| [Finding](#finding) | [Parent hypotheses](../../claims/Yin_C_G0345_v901.md#statement) | Alignment with common factors, probability normalization and (2). |
| [Finding](#finding) | [Cancellation identity](../../claims/Yin_C_G0345_v901.md#identity) | Boundary case of (3) and rational logarithmic singularities. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0345_v901.md#centering) | Inner factor, Fourier averaging, arbitrary center and limiting (6). |
| [Finding](#finding) | [Circle loss](../../claims/Yin_C_G0345_v901.md#boundary) | Estimate (10), both classes of roots and (2) at the unreduced degree. |
| [Finding](#finding) | [Parent construction](../../claims/Yin_C_G0345_v901.md#construction) | Exact (13), rounding, parity, delay, multiplicities, degree, total measure and house in (14). |
| [Finding](#finding) | [Profile](../../claims/Yin_C_G0345_v901.md#profile) | Covariance, tail, inversion, rounding and positive part through the first conclusion of (14). |
| [Finding](#finding) | [House](../../claims/Yin_C_G0345_v901.md#house) | Delay equation at interior roots, both radial ranges and reciprocal transfer. |
| [Finding](#finding) | [Parent limitations](../../claims/Yin_C_G0345_v901.md#limits) | Scope of the total mass conclusion for individual orbits. |
| [Finding](#finding) | [Cyclic specialization decision](../../claims/Yin_C_G0345_v161.md#decision-residue-progression-measure-reviewed) | Selected argument and review for the upper inequality only. |
| [Finding](#finding) | [Specialization hypotheses](../../claims/Yin_C_G0345_v161.md#statement) | First inequality of (1) at positive width below the base exponent, other exponent one and phase zero. |
| [Finding](#finding) | [Cyclic average](../../claims/Yin_C_G0345_v161.md#norm) | Noncollision, exceptional fibers and (3) at radius one, applied to divisor and cofactor. |
| [Finding](#finding) | [Reflected factors](../../claims/Yin_C_G0345_v159.md#series) | Fiber identity retaining the entire leading coefficient and common base content. |
| [Finding](#finding) | [Coefficient method](../../claims/Yin_C_G0917_v5.md#coefficient) | Disk factors and Fejér weights adapted locally in v901. |
| [Finding](#finding) | [Circle series](../../claims/Yin_C_G0147_v130.md#coordinates) | Radial square-integrable limit, signs and Möbius inversion for the slow logarithm. |
| [Finding](#finding) | [Total logarithm](../literature/Den09/Yin_U001.md#mahler-measure) | Torus measure and integrability in §1 and the unit's Jensen consequence. |
| [Finding](#finding) | [Den09 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | The incorrect normalization in the source is excluded. |
| [Finding](#finding) | [Root and height formulas](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Equations (1)–(5), primitive minimum, finite places, extension invariance and division by degree. |
| [Finding](#finding) | [Centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, corollary (1.2), including boundary zeros. |
| [Finding](#finding) | [Lattice theorem](../literature/Hen02/Yin_U001.md#hen02-u001) | Theorem 1.3 for a full lattice in its Euclidean span. |
| [Finding](#finding) | [Ball estimate](../literature/Hen02/Yin_U001.md#minima) | Successive minima and the inscribed cube for the first minimum. |
| [Finding](#finding) | [Irreducibility](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic rational factors and Theorem 4.1 at two for the translated example. |
| [Finding](#finding) | [Height lower bounds](../literature/Vou96/Yin_U001.md#height) | Corollary 2 followed by the Theorem for each nontorsion unit of degree at least two. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Factorization of binomials and the minimal polynomial of a root of unity. |
| [Finding](#finding) | [Den09 original](../../literature/pdf/Den09.pdf#page=1) | Preprint §1, pp. 1–2, precise scope of normalization, integrability and the reference to Jensen. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | Printed pp. 322–323, integral, root product and all-place height. |
| [Finding](#finding) | [Hay59 original](../../literature/pdf/Hay59--tifr17.pdf#page=8) | Printed p. 4, boundary treatment and centered corollary (1.2). |
| [Finding](#finding) | [Con26d original](../../literature/pdf/Con26d--author.pdf#page=3) | Printed pp. 3–4, monic Eisenstein criterion and reduction argument. |
| [Finding](#finding) | [Hen02 original](../../literature/pdf/Hen02--arxiv-v1.pdf#page=1) | Preprint pp. 1–2, Definition 1.1 and Theorem 1.3. |
| [Finding](#finding) | [Vou96 original](../../literature/pdf/Vou96--arxiv-v1.pdf#page=3) | Preprint pp. 3–4, hypotheses and exact two lower bounds. |
| [Finding](#finding) | [Aligned review](Yin_R_G1490_v1.md#finding) | Earlier independent cancellation, circle, profile, construction and house checks, compared to the present proofs. |
| [Finding](#finding) | [Specialization review](Yin_R_G0562_v161.md#residue-progression-measure) | Independent upper bound by conditional averaging with common content. |
| [Finding](#finding) | [Fiber review](Yin_R_G0562_v159.md#separated-block-transfer) | Independent vertical Jensen and reflection check only. |
| [Finding](#finding) | [Coefficient review](Yin_R_G1162_v1.md#finding) | Earlier independent inner factor and Fejér calculation. |
| [Finding](#finding) | [Fourier review](Yin_R_G1383_v1.md#finding) | Earlier independent logarithmic Fourier coefficients and inversion. |
| [Finding](#finding) | [Earlier factor decision](../../claims/Yin_C_G0345_v928.md#decision-factorwise-aligned-profile) | Evidence selection for the earlier relative comparison and its degree tests. |
| [Finding](#finding) | [Earlier factor estimate](../../claims/Yin_C_G0345_v928.md#statement) | Same family and relative error in (1), for comparison. |
| [Finding](#finding) | [Fast products](../../claims/Yin_C_G0345_v928.md#fast) | Origin of the comparison at a common root. |
| [Finding](#finding) | [Earlier normalization](../../claims/Yin_C_G0345_v928.md#comparison) | Relative error compared with the total parent measure. |
| [Finding](#finding) | [Bounded completions](../../claims/Yin_C_G0345_v928.md#divergence) | Location and restricted use of the fixed-support theorem. |
| [Finding](#finding) | [Degree tests](../../claims/Yin_C_G0345_v928.md#tests) | Least degree, subsequences, windows, sufficient counts and complementary degree shares. |
| [Finding](#finding) | [Fixed support](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 for bounded support in v928 only. |
| [Finding](#finding) | [Previous factor review](Yin_R_G1806_v1.md#finding) | Independent evidence for the comparison, degree tests and the v901 interfaces. |
| [Finding](#finding) | [Full observation](../../claims/Yin_C_G0910_v16.md#statement) | Rational affine rank threshold as a scope comparison only. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Full coefficient recovery before selection of evaluation rows. |
| [Finding](#finding) | [Observation review](Yin_R_G1668_v1.md#finding) | Independent scope of the rank restriction for reciprocal inputs. |
| [Finding](#finding) | [Fixed curve](../../claims/Yin_C_G0345_v769.md#statement) | Fixed-polynomial dependence and the rank-two restriction. |
| [Finding](#finding) | [Earlier gap](../../claims/Yin_C_G0345_v769.md#geometry) | Local bounds at both sides of a cut. |
| [Finding](#finding) | [Fixed calibration](../../claims/Yin_C_G0345_v769.md#calibration) | Comparison with calibration on whole fixed-curve sections. |
| [Finding](#finding) | [Consecutive powers](../../claims/Yin_C_G0209_v1.md#argument) | Earlier saturated kernel with an identity block. |
| [Finding](#finding) | [Earlier determinant](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Vandermonde factor and row cost for consecutive powers. |
| [Finding](#finding) | [Derivative elimination](../../claims/Yin_C_G0345_v319.md#elimination) | Specialized logarithmic derivative and resultant divisibility only. |
| [Finding](#finding) | [High part of a cut](../../claims/Yin_C_G0345_v459.md#cuts) | Monic version of the separated-piece norm argument. |
| [Finding](#finding) | [Classical gap](../../claims/Yin_C_G0345_v250.md#cuts) | Lenstra attribution and distinction from the integral-unit argument. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0345_v653.md#degree) | Case of the example with exponent two. |
| [Finding](#finding) | [Fixed-curve review](Yin_R_G0562_v911.md#finding) | Independent comparison for fixed support and the product formula. |
| [Finding](#finding) | [Earlier fixed-curve review](Yin_R_G0562_v909.md#finding) | Independent scope of the translated gap argument. |
| [Finding](#finding) | [Gram review](Yin_R_G0502_v1.md#orbit-gram-current-finding) | Self-review of the consecutive case only. |
| [Finding](#finding) | [Elimination review](Yin_R_G0562_v319.md#bm23-twist-ramification-review) | Earlier specialized derivative and Sylvester calculation only. |
| [Finding](#finding) | [High-part review](Yin_R_G0562_v591.md#finding) | Independent integral norm comparison. |
| [Finding](#finding) | [Cut review](Yin_R_G0562_v250.md#finding) | Independent unit-factor cut estimate. |
| [Finding](#finding) | [Quartic review](Yin_R_G0562_v790.md#finding) | Independent check of the degree-four example. |
| [Finding](#finding) | [Workshop edition](../literature/Hab17/readme.md#edition) | Identification of the workshop text for the local minor norms. |
| [Finding](#finding) | [Minor norms](../../literature/pdf/Hab17--workshop.pdf#page=9) | Workshop pp. 9–11, §3.2 and Remark 3.2, including (3.4)–(3.5). |
| [Finding](#finding) | [Product formula](../../literature/pdf/Len99a--author.pdf#page=3) | Printed pp. 269–271, (2.1), absolute normalization and the proof of Proposition 2.3. |
| [Finding](#finding) | [Literature register](../../literature/references.bib) | Amo08 and Hab17b identities for the two original passages linked in the finding. |
| [Finding](#finding) | [Participation](../../tasks/Yin_T_G0001_v1.md#task-coordination) | Adopted joint contract and primitive normalization. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original total measure and the limits of a restricted construction. |
| [Finding](#finding) | [Selected Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active individual scope only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted alternative and its distinction from the negation for one family. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted scope of the common question. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Current arithmetic observation requirement and scope of the construction test. |
| [Finding](#finding) | [Individual-factor question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | The aligned parent and an uncontrolled nontorsion complement. |
