---
author: Yin
---

# Independent review of integral multiples of translated Laurent polynomials

## Finding

**The argument of [C1013 v7](../../claims/Yin_C_G1013_v7.md#statement) establishes (1) and (2) with their respective hypotheses, the product estimate (7), the substitutions and the application (8).**
I found no mathematical gap or unresolved source dependency in this intermediate result.
For the modular products the uniform positive bound proved here applies when some nonzero direction in the rational plane has support of size at most a fixed $r$.
This review gives no Task verdict.

At 2026-12-31T09:14 UTC I completed the mathematical inspection for Sheng Yin as a separate Codex delegate in a fresh isolated context.
I took no part in developing the proof.
I checked the entire working file with SHA-256 `9D793F553B288CF9362680B158BA4A9415DE95348FA62C4D9A5F50D713DE4CB5`.
The assignment supplied the research scope, startup facts and earlier adoption identifiers.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then compared the applicable decisions and earlier findings for those inputs.
I used no development dialogue, author defense or prior review of v7.

### The integral and the two unit tests

I used the total integral of the natural logarithm against Haar probability throughout.
For every fixed radius vector the dilated Laurent polynomial is nonzero and has integrable logarithm.
Thus the exceptional set where $L_z(1)=0$ is null.
The circle formula after extracting $T^q$ gives the contribution $qt$ for every integer $q$, and each nonzero root contributes $\max(t,\log|\alpha_j|)$ even at equality.
For fixed $t$ the absolute logarithm integrated first in $z$ has the same finite integral for every phase of $T$.
This justifies averaging the formula and its convexity inequalities.
Cancellation can only narrow the range of exponents of $L_z$, so the slope bounds are uniform in $z$.
Coordinate bounds give continuity by changing one coordinate at a time, which permits passage from rational to real directions.
An integral functional strictly exposing a vertex leaves just that coefficient times a phase at the top degree.
This proves (4) including the scalar and implies that every vertex of the integral multiple has coefficient $\pm1$ below $\log 2$.

For an edge of the first factor, the strict comparisons off the edge leave an open set in $d^\perp$ even for a support of smaller affine dimension.
Each forbidden equality for the other factor removes a proper hyperplane there.
For a segment in one variable the zero functional exposes the whole segment and all differences are parallel.
Primitivity of $d$ makes the second face a monomial times a polynomial in the same character, possibly constant.
The two extreme terms of the product survive and are vertices of the product polytope.
Consequently the integral edge polynomial and its reversal are monic up to signs.
Every root $\xi$ of $E$ contributes a root $c^d\xi$ of that polynomial, with the direction of scaling fixed by $E(X^d/c^d)$.
A single unit $\xi$ on each of the spanning edges suffices.
Clearing rational denominators gives a positive integral power of each $c^w$ for $w\in V\cap\mathbb Z^n$ as a product of units and their inverses.
Substituting that power in monic equations for the value and its inverse gives both integrality assertions for $c^w$.

For the other test, an integral functional exposing $v$ can separate all three finite supports simultaneously.
The lowest exponents add, and the separated extreme exponents of the multiple again have coefficients $\pm1$.
Every root of the specialized first factor is therefore a unit.
Making that factor monic gives exactly the ratios $(a_u/a_v)c^{v-u}$ as coefficients, including all interior support points.
Exchanging two vertices makes the two corresponding ratios reciprocal.
Equal absolute vertex coefficients then give unit characters on vertex differences, which span $V$ over $\mathbb Q$.
Under either test each $a_u/a_v$ is now a rational algebraic integer, so $a_v$ divides every coefficient and primitivity forces $|a_v|=1$.
For a singleton support the only coefficient is already a sign, $V=0$ and the normalized translate is constant.
At or above $\log 2$ the minimum in (1) gives the bound directly.

### Integral quotients and conjugates

For any $b\in A$ the coefficient at $u-b$ of $H_c$ is $a_uc^{b-u}$.
Only characters of differences need belong to the common finite splitting field.
The factor $c^b$ considered alone may even be transcendental in lower dimension.
For a product $B$ of finitely many such normalized translates dividing $P$, the largest term of the finite Laurent quotient $Q=P/B$ is forced by the largest terms of $P$ and $B$.
Removing it shortens the quotient, proving descent to the field without a termination assumption on general Laurent division.

The product $N$ over all automorphisms has rational integral coefficients.
For each prime $p$, one index with $p\nmid a_u$ supplies a unit times this integer in every conjugate factor.
Reduction at a single prime above $p$ leaves each factor nonzero in the same Laurent domain, proving primitivity of $N$.
The denominator step uses the full ideal $p\mathcal O$.
A common integer denominator exists by scaling the monic rational equations for the finitely many coefficients.
If $p\mid s$ for a least positive common denominator, the identity for $NQ$ gives $N(sQ)=0$ modulo that ideal.
The largest surviving coefficient of $N$ is an integer coprime to $p$, hence invertible by an integer Bézout identity.
A nonzero reduction of $sQ$ would give a unique nonzero product of largest terms even in this ring with possible zero divisors.
Thus $sQ$ has every coefficient in $p\mathcal O$ and $s/p$ works, a contradiction.
This proves the assertion for a single factor and for products with whatever multiplicities actually divide $P$.
When the coordinates are units, reversing the normalization multiplies the quotient by $c^bX^{-b}$ and preserves integrality.

A character on the difference lattice extends one coordinate at a time because its relations with a new coordinate are indexed by a subgroup of $\mathbb Z$.
The chosen roots need only exist in $\mathbb C^\times$.
For every difference the product of its conjugate values is a rational unit, so the mean log radius pairs to zero with every exponent $u-b$.
Convexity therefore gives (6) even when that mean radius vector is nonzero.
A fixed vertex of the quotient survives in every conjugate, and its coefficient has nonzero integral norm.
Taking the sum of (4) over the group gives a nonnegative total quotient contribution.
Additivity of the integrals and invariance of $P$ now give (7) for any such product, with all scalar factors retained.
This proves the single-factor comparison at every measure under the character hypothesis.

### Degree, exponent maps and curve equations

For (2), removing the least exponent in each variable leaves an irreducible polynomial since a polynomial factor that is a Laurent unit would be a monomial and no variable divides the result.
Primality over $\mathbb C$ survives localization because the prime ideal misses every monomial.
The conjugates are translates by the extended characters, hence also prime.
An associate with the same finite support has zero monomial shift, and the common nonzero coefficient at zero forces scalar one.
Their distinct product divides $P$ by successive cancellation of primes.
Dividing by the nonzero $a_u$ recovers all $c^{b-u}$, whose ratios generate the stated field $K_0$.
The splitting field remains a splitting field over $K_0$, so the stabilizer has size $[K:K_0]$ and the orbit has size $[K_0:\mathbb Q]$.
This is the count in (7) for this product.
No irreducibility condition enters either unit test or the integral quotient argument.

Injectivity of $L$ on $V$ suffices for distinct support points, the affine identification of faces and preservation of the coefficients at vertices.
Writing $Ld=kd'$ converts an edge polynomial to $E(T^k)$, with unit roots above each unit root.
For the integral, $JL=qI$ is needed only on the differences $u-b$.
For fixed $Y$, rotation of $Z$ contributes $Y^{JL(u-b)}$ and preserves the absolute logarithm integral.
For fixed $Z$, each powered coordinate of $Y$ is uniform and the additional phases rotate the original torus.
This proves equality of total measures even for a nonsurjective exponent map or a nonprimitive input, since the averaging identity keeps every coefficient.
The application requires divisibility by the entire translated image, which can be reducible.

For rational Laurent series the row space on each finite monomial set has a finite rational basis, so passing to complex coefficients creates only complex linear combinations of rational relations.
A nonconstant series is transcendental over the algebraically closed constant field.
After choosing it first, a rational relation forces algebraicity of the second series over the rational function field in the first.
Clearing denominators of the minimal polynomial and removing content gives a primitive polynomial over $\mathbb Q[X]$.
Each irreducible denominator factor in $DR=FS$ leaves $F$ nonzero modulo that factor, so divides $S$ and can be canceled with its full multiplicity by iteration.
Inverting the variables is legitimate since both series are nonzero.
The resulting complex kernel is principal and prime, giving absolute irreducibility of its generator.
Two primitive integral generators differ by a Laurent unit whose scalar is rational by coefficient comparison and a sign by primitivity.
This reasoning allows a constant second series.
On a connected surface the germ determines a global meromorphic identity, and on a compact one the nonconstant first function gives the required relation by Mil97.

For each nonzero order vector the minimal order must occur at least twice.
Two independent vectors exclude a segment since both would have to annihilate its direction.
In dimension two their minimizing edges have independent primitive directions obtained by dividing $(-k,h)$ by the positive gcd, also when one entry vanishes.
The initial terms after division by the endpoint monomial give the character $\alpha^{d_1}\beta^{d_2}$ as an edge root.
It suffices that each of these two character values be a unit.
The complex kernel gives $F\mid P(c_1X,c_2Y)$, so inverse scaling gives exactly the divisor required for (1) and, below the threshold, (2).

### Lifts, the modular application and limits

For a nonsingular integer matrix $M$ the exponent map of composition is $M^{\mathsf T}$.
It preserves nonvanishing, integrality and measure of the original equation.
Solving over complex logarithms produces a lift, and the adjugate equations give finitely many lifts for either sign of the determinant.
Every lift yields a divisor of the same composed equation.
Below $\log 2$ all lifts have unit coordinates by the full dimensional test and hence so does their image.
Conversely unit coordinates of the image give units for every lift by taking powers and inverses.
The bound with $j$ uses one prime for each distinct normalized equation.

For example, take $f=t$, $g=-1-t^2$, $F=1+X^2+Y$, $M=\operatorname{diag}(2,1)$ and $c=(-1,1)$.
At zero and at $i$ the parameters $t$ and $t-i$ give independent orders, and the second parameter can be rescaled to $-2i(t-i)$ to give initial coefficients $i,1$ there.
The equation $P=1-X+Y$ pulls back to $1-X^2+Y$.
Both lifts $(\pm i,1)$ give that same translate with $b=0$, so $j=1$ and the difference field is $\mathbb Q$.
The circle formula gives $m(P)=m(F)>0$ since $|1+Y|$ exceeds one on an arc.
Counting the two lifts or using the field of their coordinates would overstate the bound.

For C1013 v1 the series in (7) have leading sign and integral unit part after extracting the indicated power of the cusp parameter.
Arbitrary integer powers preserve this property.
The order map in (9) acts on all columns, including the first.
The two equal Fourier terms at $\pm1$ dominate the remaining mass by at least $(4/\pi^2-1/4)p$, which verifies injectivity on the full array space.
The images of $u,v$ thus have a nonzero two-row minor, and both functions are nonconstant on the same compact connected curve.
The argument applies whenever such independent arrays exist.
It needs no condition singling out one of the two products.
Independent integral combinations give a nonsingular matrix and preserve the rational plane.
C1013 v3 (1) applies to the integral equation $F_{u,v}$ of the original pair before any complex scaling, giving $\min\{\log 2,\eta_r\}$ for fixed $r\ge1$ uniformly in the level, the entries and the scalings.

In the example $1-2X-Y$ only the vertical edge supplies a unit root.
The circle mean in $X$ is $\log 2$ before scaling, and afterwards the integrand $\log\max(1,|1-Y|)$ is positive on an arc and strictly below $\log 2$ almost everywhere.
The unused coordinate in $1-X$ can be scaled arbitrarily.
For shrinking translated equations (8) eventually bounds the untranslated measures above by the shrinking measures, and (4) bounds them below by zero.
There is no uniform positive estimate here for planes whose minimum support grows.

### Source evidence

I checked the Haar convention and integrability in Den09 arXiv v1, the Ronkin attribution on printed pages 482–483 of PR04b, Proposition 1.16 of Mil97 and the cited algebra lemmas in the local The26b revision ed88ff78.
I used the cited Hay59 and Den09 records for the centered formula with boundary zeros, the Mil22 record for splitting fields in characteristic zero and the Hun74 records for the polynomial arguments.
I accept these inputs at statement and applicability depth without a new audit of the original proofs.
The vertex comparison with C901 v78 and the adaptations from C1012 v1 and v2 are justified directly in v7.

I checked the selected decisions for C1013 v1 and v3 and the relevant reasoning and bindings in R3071, R3072, R3075 and R3076.
The respective texts before the assessment histories with LF endings and one final newline reproduce the reviewed digests.
I use the established compact surface, cusp and order statements and the fixed sparse direction theorem at those interfaces.
This inspection does not repeat the underlying annulus proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1013 v7 Question](../../claims/Yin_C_G1013_v7.md#origin) | I checked the scope of the scaling question for the two products. |
| [Finding](#finding) | [C1013 v7 Statement](../../claims/Yin_C_G1013_v7.md#statement) | I checked the two alternative hypotheses, the threshold, the lattice of characters, the normalized quotient and the degree bound. |
| [Finding](#finding) | [C1013 v7 Logarithmic means](../../claims/Yin_C_G1013_v7.md#means) | I checked (3), absolute integrability, convexity in all directions and the vertex estimate (4). |
| [Finding](#finding) | [C1013 v7 Edge and vertex tests](../../claims/Yin_C_G1013_v7.md#edges) | I checked the exposed factors, root scaling, coefficient ratios in (5), saturation and primitivity. |
| [Finding](#finding) | [C1013 v7 Integral quotient](../../claims/Yin_C_G1013_v7.md#quotient) | I checked field descent, the primitive norm and denominator cancellation for arbitrary finite products dividing the multiple. |
| [Finding](#finding) | [C1013 v7 Conjugate averages](../../claims/Yin_C_G1013_v7.md#average) | I checked character extension, the vanishing mean on the support and the quotient contribution in (6) and (7). |
| [Finding](#finding) | [C1013 v7 Distinct factors](../../claims/Yin_C_G1013_v7.md#orbit) | I checked primality, the exclusion of associates and the stabilizer over the field of support differences. |
| [Finding](#finding) | [C1013 v7 Exponent maps](../../claims/Yin_C_G1013_v7.md#powers) | I checked face correspondence, powers of edge roots and both orders of integration for maps injective on the difference space. |
| [Finding](#finding) | [C1013 v7 Curve equations](../../claims/Yin_C_G1013_v7.md#curves) | I checked rational descent, absolute irreducibility, the local order test and the direction of divisibility. |
| [Finding](#finding) | [C1013 v7 Monomial images](../../claims/Yin_C_G1013_v7.md#images) | I checked all lifts, both signs of the determinant, the unit implications and the distinct factor count. |
| [Finding](#finding) | [C1013 v7 Independent products](../../claims/Yin_C_G1013_v7.md#products) | I checked (8), independent integral combinations and application of the sparse direction bound before scaling. |
| [Finding](#finding) | [C1013 v7 Limits](../../claims/Yin_C_G1013_v7.md#limits) | I checked the two boundary examples, the divisibility requirement and the implication for shrinking sequences. |
| [Finding](#finding) | [C901 v78](../../claims/Yin_C_G0901_v78.md#faces) | I compared (4) with the vertex case of the face inequality. |
| [Finding](#finding) | [C1012 v1](../../claims/Yin_C_G1012_v1.md#equation) | I checked the extension of the finite support argument to the rows of Laurent series coefficients. |
| [Finding](#finding) | [C1012 v2 equation](../../claims/Yin_C_G1012_v2.md#equation) | I checked cancellation after division over the rational function field and localization in both variables. |
| [Finding](#finding) | [C1012 v2 faces](../../claims/Yin_C_G1012_v2.md#faces) | I checked the primitive tangent and the direction from a boundary value to a face root. |
| [Finding](#finding) | [C1013 v1 data](../../claims/Yin_C_G1013_v1.md#statement) | I checked the prime, representatives, derivative ratios and the full domain of the order map. |
| [Finding](#finding) | [C1013 v1 charts](../../claims/Yin_C_G1013_v1.md#charts) | I checked compactness, connectedness and the local parameters at cusps of width $p$ on the same curve. |
| [Finding](#finding) | [C1013 v1 expansions](../../claims/Yin_C_G1013_v1.md#products) | I checked the signs, rational coefficients and orders from (7) for positive and negative powers. |
| [Finding](#finding) | [C1013 v1 orders](../../claims/Yin_C_G1013_v1.md#matrix) | I checked that (9) gives rank two for any independent pair of arrays. |
| [Finding](#finding) | [C1013 v3](../../claims/Yin_C_G1013_v3.md#statement) | I checked the hypotheses of (1) for the primitive unscaled equation and uniformity for each fixed support bound. |
| [Finding](#finding) | [Modular products decision](../../claims/Yin_C_G1013_v1.md#decision-modular-products) | I confirmed the selection of the v1 series and matrix arguments. |
| [Finding](#finding) | [Sparse direction decision](../../claims/Yin_C_G1013_v3.md#decision-sparse-direction) | I confirmed the selection of the bound for all integral equations of the original pair. |
| [Finding](#finding) | [R3071](Yin_R_G3071_v1.md#finding) | I checked coverage of the marked curve, signed series and full order matrix. |
| [Finding](#finding) | [R3072](Yin_R_G3072_v1.md#finding) | I checked coverage of the cusp coordinates and uniform singular value bound. |
| [Finding](#finding) | [R3075](Yin_R_G3075_v1.md#finding) | I checked coverage of the sparse direction and the two lattice alternatives. |
| [Finding](#finding) | [R3076](Yin_R_G3076_v1.md#finding) | I checked coverage of the rescaling, repetition estimate and uniform conclusion of v3 (1). |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and integrability of the logarithm for every nonzero Laurent polynomial. |
| [Finding](#finding) | [Den09 original](../../literature/pdf/Den09.pdf#page=1) | I verified the convention and finiteness statement in the first section of arXiv v1. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with the leading scalar and the removed Laurent monomial. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses of the centered formula (1.2) and the treatment of circle zeros. |
| [Finding](#finding) | [PR04b convention](../literature/PR04b/readme.md#ronkin) | I checked the normalization of the mean at fixed logarithmic radii. |
| [Finding](#finding) | [PR04b definition](../../literature/pdf/PR04b.pdf#page=2) | I verified the integral in Section 2, equation (1), on printed page 482. |
| [Finding](#finding) | [PR04b theorem](../../literature/pdf/PR04b.pdf#page=3) | I verified the attribution of convexity to Ronkin on printed page 483. |
| [Finding](#finding) | [The26b 00GO](../../literature/pdf/The26b--algebra-20261002.pdf#page=77) | I checked closure of integral elements under sums and products in Lemma 36.7. |
| [Finding](#finding) | [The26b 00GQ](../../literature/pdf/The26b--algebra-20261002.pdf#page=79) | I checked Lemma 36.17 for the integral inclusion of the integers into the ring of integers. |
| [Finding](#finding) | [The26b 034T](../../literature/pdf/The26b--algebra-20261002.pdf#page=288) | I checked the implication from unique factorization to primality of irreducibles in Lemma 120.5. |
| [Finding](#finding) | [The26b 0BC1](../../literature/pdf/The26b--algebra-20261002.pdf#page=290) | I checked the polynomial ring hypothesis over the complex field in Lemma 120.10. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and the group orders over the rationals and the intermediate coefficient field. |
| [Finding](#finding) | [Hun74 polynomial ideals](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked the Euclidean and principal ideal facts for reduction modulo an irreducible polynomial. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked use of the reduction argument of Lemma III.6.11 over the polynomial ring in one variable. |
| [Finding](#finding) | [Mil97 surface](../literature/Mil97/Yin_U001.md#surface) | I checked the compact surface hypothesis and the algebraic relation supplied for the second function. |
| [Finding](#finding) | [Mil97 proposition](../../literature/pdf/Mil97.pdf#page=20) | I verified Proposition 1.16 for a nonconstant first meromorphic function. |
