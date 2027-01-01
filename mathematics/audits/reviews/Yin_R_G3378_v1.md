---
author: Yin
---

# Independent review of the individual coordinate bounds in C1034 v1

## Finding

I found no gap in the full argument of [C1034 v1](../../claims/Yin_C_G1034_v1.md#statement) at the stated scope of its external inputs.
Both bounds in (3) hold for each nontorsion coordinate separately, uniformly in the powers and the two nonzero integer targets.
The bound for positive total measure carries the verification assumptions specified below.

At 2027-01-01T16:44 UTC I completed this review as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the working file `mathematics/claims/Yin_C_G1034_v1.md` at SHA-256 `AC0931D9B25934DCCE437287ACE8C604DF5E103824CBB01804A8085DAFFB1427`.
I first reconstructed the argument from the candidate and the cited mathematical sections of the fixed Claims with assessment history withheld.
Only after forming initial findings did I compare the selected input decisions, source evidence and relevant earlier findings.
I used the tower theorem at its reviewed scope and checked the two applications here.
I used no development dialogue or separate defense.
This review makes no adoption or Task decision.

### Elimination and specialization

The recurrence gives $C_j(z+z^{-1})=z^j+z^{-j}$ and preserves monicity for $j\ge1$.
Every trace lifts over an algebraically closed field since the lifting quadratic has constant term one, including when its roots coincide.
For $(p,e)=(3,k)$ or $(5,\ell)$, the corresponding cleared sum is $(Z^{p^{e+1}}-1)/(Z^{p^e}-1)$ as a polynomial identity.
Outside characteristic $p$, its roots have exact order $p^{e+1}$ because the numerator is separable and the denominator removes precisely the smaller orders.
In characteristic $p$ it is $(Z-1)^{(p-1)p^e}$.
The two order sets are disjoint in every characteristic, so $U,V$ are coprime over every residue field and in characteristic zero.

The maximal column degrees of the Sylvester map sum to $2ba+a(2b)=4ab$.
Multilinearity gives the determinant of $(H,J)\mapsto HU+JV$ at that degree up to the fixed basis sign.
Its kernel is zero since $V\mid H$ and $U\mid J$ force vanishing under the strict degree bounds.
This determinant survives reduction at every prime and hence is an integer unit.
When $U(T)=0$, the first polynomial is $-A$ and the padded determinant is $(-A)^{2b}V(T)^a$ up to sign, by the low and high degree blocks.
When $V(T)=0$, the corresponding value is $(-B)^aU(T)^{2b}$ up to sign.
Both are nonzero under (1).
At full degrees coprimality again forces a trivial kernel and a common factor gives the kernel vector of opposite quotients.
This accounts for all specializations, including possible drops of degree.

Only the top term of $R$ reaches either extreme power after multiplication by $X^{4ab}$ and trace substitution.
The sign in (2) makes both coefficients one and inversion gives reciprocity.
Lifting the common finite trace gives the partner of each root.
Symmetry makes both projections equal, and the monic reciprocal polynomial shows that the coordinates and their inverses are integral.
Over $\mathbb Q(x)$ the cleared equations for $y^a,y^b$ have degrees two and four and constant terms one after division by the nonzero factors at $x$.
Adjoining both costs at most eight, and Bézout's identity recovers $y$ even when one exponent is one.

### Heights and the smaller exponent

The centered Jensen formula after removal of the zero roots cancels the interior logarithms in the value at zero.
It retains $\log|c|$ and all exterior logarithms with multiplicity, with integrable boundary singularities.
The degree divisor in $h(w)=m(p_w)/d_w$ agrees with the place weights and both embeddings of a complex pair.
For a unit $w$ the finite contributions of $w$ and $w^{-1}$ vanish, giving mean absolute logarithm $2h(w)$.
For $D_j(w^n)$ integrality gives the positive logarithm mean exactly, and the infinite part of the reciprocal height bounds the negative logarithm mean from above.
The geometric tail is at most $1/2$ for modulus at least three after inversion if needed.
On the remaining annulus $jL$ is bounded, so (5) and (6) are uniform even near zeros.

The product and quotient height inequalities give (7) for each ordering.
Both target logarithms are nonnegative, including when a target is $-1$.
At the same embedding, the upper bound for $F(y^s)$ and the lower bound for $\log^+|G(y^t)|$ leave the term $\frac{rs}{qt}Y'-Y$ in (8).
Its upper bound is $2rs(h(x)+h(y))-Y+O(1)\le4rs h(x)+O(1)$ since $rs/(qt)\le2$.
This cancels the uncontrolled partner height.

Under $s h(x)\to0$, a fixed pair of powers, including $(1,1)$, admits a neighborhood of a zero of $F(Z^s)$ where $G(Z^t)$ stays separated from zero.
For bounded $t/s$ and both powers growing, the joint projective height is at most $(s+t)h(x)=o(1)$.
A fixed proper subgroup would give a nonzero Laurent polynomial vanishing on all powers of each point it contains.
The infinite order of $x$ would force identical vanishing after substitution of $Z^s,Z^t$.
A collision in the fixed support then requires differences divisible by $t,s$ respectively, impossible eventually for distinct terms.
This checks strictness even for disconnected subgroups.
Near $(\xi,1)$ one has $|G|>1$ in the second coordinate and arbitrarily small $|F|$ in the first.
For $t/s\to\infty$ the last term of (8) has mean at most $2rs h(x)+O(s/t)=o(1)$, so it exceeds one on a vanishing fraction.
The one-dimensional points $x$ or $x^s$ in the respective cases are nontorsion and strict.
Bil97 gives positive lower frequency using bounded continuous functions in these neighborhoods, with equal extension counts over $K$.
The values in (1) exclude zeros, so in each case (8) fails on some embeddings.
Subsequence extraction exhausts the possibilities and symmetry gives the same absolute floor for $s h(y)$ when $y$ is nontorsion.

### The two dependence cases

The tower conclusion of C345 v264 permits unbounded radical orders with a fixed bound on ordinary degrees.
For ordinary degree at most $n$, the extra normal group lies in a product of symmetric groups on at most $n$ letters.
Radical steps split after cyclotomic and abelian radical extensions.
A surjection from a subgroup onto the excluded simple group maps its intersection with the normal kernel either onto that group or trivially, preserving exclusion through extensions.
Thus the tower specialization has the required uniformity.
A torsion partner is a radical of one.
Over its field $x^a$ has degree at most two by the first product equation, and $x$ is a further radical.
The first bound in (3) already ensures positivity of $m(x)$.

For two nontorsion dependent coordinates both relation exponents are nonzero, and a torsion value in a relation can be cleared by a power.
Taking absolute logarithms gives $L(y_\sigma)=\lambda L(x_\sigma)$ at every embedding, including when both vanish, so $h(y)=\lambda h(x)$.
If $sH<\log 3$ or $s\lambda H<\log 3$, division by the corresponding lower bound on $s h(x)$ or $s h(y)$ gives $H/h(x)\le(\log 3)/c_0$.
Otherwise both leading terms apply at the embedding attaining $H$, including equality at the thresholds.
Dividing the two bounds for $Y$ by $rs(1+\lambda)$ gives $H\le2h(x)+O(1/s)\ll h(x)$ uniformly in $\lambda$.
This includes equal and inverse coordinates.
A nontorsion unit has degree above one and a monic irreducible noncyclotomic polynomial, so Dim19 gives $dH\ge(\log 2)/4$ and hence the required gap for $d h(x)$.

### Independent coordinates and the orbit of a pair

For multiplicatively independent coordinates suppose along a sequence that $\mu=d h(x)>0$ tends to zero.
For $\mu\le1$ each coefficient of the monic minimal polynomial is bounded by $e$ times the corresponding binomial coefficient, so bounded degrees would leave finitely many positive measures.
Thus $d\to\infty$.
Theorem 1.6 of AD99 uses the joint degree $d\le n_K\le8d$ and the product of absolute heights, with exponent $2(3(3!)^2-2)=212$.
Consequently $h(y)\gg1/(\mu\log^{212}(3d))$ and $h(x)/h(y)\ll\mu^2\log^{212}(3d)/d=o(1)$.
Also $s\ge c_0d/\mu$, so $s h(y)\gg d/(\mu^2\log^{212}(3d))$ dominates every fixed power of $1+\log d$.
The two sides of (7) now give $Y\sim2rs h(y)$ and $Y'\sim2qt h(y)$, even for unbounded $t/s$.
It follows that $h(H_0)=o(Y)$ and $h(y)=o(Y)$ without any initial smallness assumption on $h(y)$.

The mean absolute logarithm of $H_0$ is at most $2h(H_0)$.
Outside a fraction $o(1)$, the product equation therefore gives $rsL(y_\sigma)\ge9Y/10-\log 5\ge4Y/5$ eventually.
One global choice of $y$ or $y^{-1}$ retains at least half of these embeddings on the expanding side and preserves the field, products and independence.
The geometric tail in (12) then gives the same relative error bound for either sign of $M$.

If the degrees of $w=y^s$ stayed bounded on a subsequence, adjoining $w$, then $x^s$ of relative degree at most $2r$, then a radical would contradict the tower gap for $x$.
Here the fixed ordinary degree bound can depend on that subsequence.
The polynomial $(Z/M)\sum_{j=0}^{2r}W^j-W^{2r}$ at $W=w$ has nonzero constant coefficient even if the highest coefficient cancels.
Thus $[\mathbb Q(w):\mathbb Q]\le[\mathbb Q(Z,w):\mathbb Q]\le2r d_Z$, forcing $d_Z\to\infty$.

Each image of $Z$ occurs $n_K/d_Z$ times, so at least $(1/9-1/d_Z)n_K^2$ ordered pairs are good and have distinct images.
Distinctness is invariant under simultaneous Galois action.
Weighting the orbits of distinct images by their sizes gives one with good fraction at least $1/20$ eventually.
Every embedding of $E=\sigma_1 K\,\sigma_2 K$ extends by successive root choices to the normal closure, where normality makes it an automorphism.
Conversely an orbit pair fixes the images of all four generators and hence determines a unique embedding of $E$.
This proves exact transport of the uniform average even if the two embedded fields intersect.
On the good fraction both normalized images are close to one, so the denominator is bounded away from zero and $\log^-|1-\tau z|\ge4Y/(5r)-O(1)$.
Distinctness excludes $z=1$ throughout the orbit, proving (13).

### Field costs and the final limit

The quotient has height at most $2h(H_0)+2rs h(y)=O(Y)$.
The powers of $y_i$ are units, so only prime divisors of the two integral conjugates of $H_0$ can contribute to $\rho_E(z)$.
For either conjugate the sum counting each divisor once is bounded by the log absolute norm and hence by $n_E h(H_0)$, proving (14).

In C944 v5, (5), the local span of the basis lies in the fractional ideal it generates, giving an integral determinant square in the trace discriminant comparison.
The finite projective sum cancels the ideal norm term, and the row bounds on the embedding determinants give $\log m$ after normalization for relative degree $m$.
The tower formula contributes $\delta_{L'}-\delta_L$ with denominator $[L':\mathbb Q]$ on the log relative discriminant norm.
The power basis has local maximum $\max(1,|\xi|_v)^{m-1}$, so its contribution is $2(m-1)h(\xi)$, also for $m=1$.
Adjoining $x_1,x_2$ first costs degrees at most $d,d$ and leaves both partner degrees at most eight by (4).
Thus $n_E\le64d^2$ and $\delta_E\le2\log d+2\log8+4(d-1)h(x)+28h(y)=o(Y)$.
The coefficient of the larger height stays bounded.

For $z\in E\setminus\{0,1\}$, the height of $1/(z-1)$ counts each finite zero with its integer order and weight $\log\mathrm N\mathfrak p/n_E$.
Subtracting the first copy leaves the infinite mean in (16) plus the nonnegative finite remainder of orders above one.
ND26 therefore bounds the mean in the required direction.
For every fixed integer $R_0\ge4$, (10), (14) and (15) make all terms except $h(z)/R_0$ negligible relative to $Y$, including the fixed power $32^{18}$ of $1+\log n_E$.
The absolute implied constant gives a normalized upper limit at most $C'/R_0$ with $C'$ independent of $R_0$.
Taking $R_0$ arbitrarily large contradicts (13).

The argument applies with either coordinate designated as $x$.
A monic rational divisor has integral coefficients since its roots are integral and its coefficients rational.
Its total measure is the sum of nonnegative irreducible measures with multiplicities, so one positive factor suffices even with a single copy.
The unrestricted question would still require an implication from arbitrarily small positive measures to such simultaneous products.
This review establishes no such implication.

### Source evidence and limits

I checked the cited local source inspections and accepted Bil97, Dim19 and AD99 at statement and applicability scope.
I did not recheck their original proofs.
The selected decisions for C345 v264, C944 v5 and C1028 v7 and v20 cover the indicated inputs.
Only the general height and field estimates of the latter versions enter here.

For ND26, Hexagon 2612.05226v1, Theorem 2.1, the replacement covering radius in the argument on page 7 has a prefactor $4d\sqrt{\log(8d)/\pi}$ for field degree $d$.
Its logarithm contributes $O(1+\log d)$ to the auxiliary height bound.
The recorded estimate for the auxiliary height is $O(h+1+\log d+\delta_F)$, sufficient with $H=Rh$ in the large height range.
Below the threshold $R^{32^{18}}((1+\log d)^{32^{18}}+\delta_F)$ the elementary excess bound $h+\log 2$ suffices.
For bounded $R$ the same elementary estimate is $O(h/R+R^{32^{18}})$ with an absolute cutoff.
For $R$ above that cutoff and height at least the threshold, the two mean estimates give the upper bound $6h/R+40R^3(1+\rho)$, and the threshold absorbs $40R^3$.
This accounts for uniformity without relying on the sharper covering attribution.

I matched Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` to the recorded declarations `WittVanishing.inVanishingRange_of_pow_mul_le` in `Range.lean`, lines 324–327, and `WittVanishing.Atlas.exists_vanishingChain` in `Main.lean`, lines 166–169.
The specialization has two rounds, depth two, width $27\le32$ and size $R^{32}$ with exponent $32^{18}$.
The point and the valuation sets are fixed before the polynomial tests.
Decay from the first test on the second set and the strict degree margin in elimination bound the first Witt coordinate there by one.
The second family then clears the constant one, forcing its image under a unital map to vanish.

R2334 compares selected exported expressions and the reference paths for the two intermediate declarations, both outside the 287 direct challenge targets.
J218 records reference traversal, the three axioms `propext`, `Quot.sound` and `Classical.choice` and the absence of `sorryAx` in the solution export.
The traversal supplies no type check.
I rely on the recorded external build, export fidelity and correspondence to that release, and the checkers and their trusted foundations at the scope of R2334 and R2337.
I did not rerun the traversal, rebuild the formalization, replay kernels or independently prove Witt vanishing.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1034 v1 setup](../../claims/Yin_C_G1034_v1.md#origin) | I checked that both equations use the same pair and that the coprime powers recover either coordinate. |
| [Finding](#finding) | [C1034 v1 statement](../../claims/Yin_C_G1034_v1.md#statement) | I checked both absolute constants, unrestricted nonzero integer targets, total measure and the divisor assertion. |
| [Finding](#finding) | [C1034 v1 elimination](../../claims/Yin_C_G1034_v1.md#elimination) | I checked root orders, the highest coefficient, both exceptional specializations, lifting, units and the degree in (4). |
| [Finding](#finding) | [C1034 v1 height comparison](../../claims/Yin_C_G1034_v1.md#bounds) | I checked (5) through (8) with the same embedding and constants uniform in both exponents. |
| [Finding](#finding) | [C1034 v1 smaller exponent](../../claims/Yin_C_G1034_v1.md#scale) | I checked all three subsequence cases, strictness and the use of positive lower frequency. |
| [Finding](#finding) | [C1034 v1 dependence](../../claims/Yin_C_G1034_v1.md#dependent) | I checked a torsion partner, nonzero relation exponents, the two small cases and the house estimate. |
| [Finding](#finding) | [C1034 v1 target growth](../../claims/Yin_C_G1034_v1.md#targets) | I checked joint degree, the exponent in (9) and the two lower bounds behind (10) and (11). |
| [Finding](#finding) | [C1034 v1 conjugate pairs](../../claims/Yin_C_G1034_v1.md#images) | I checked a single orientation, growth of the image degree, pair counts, orbit transport and (13). |
| [Finding](#finding) | [C1034 v1 comparison field](../../claims/Yin_C_G1034_v1.md#field) | I checked finite support and the four adjunctions in (14) and (15). |
| [Finding](#finding) | [C1034 v1 excess](../../claims/Yin_C_G1034_v1.md#excess) | I checked the finite remainder, uniformity in (16), the order of the limits and additivity on factors. |
| [Finding](#finding) | [C1034 v1 input qualifications](../../claims/Yin_C_G1034_v1.md#sources) | I checked the evidence for the two Witt steps and the restriction to simultaneous products. |
| [Finding](#finding) | [G0002 v1 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared normalization and quantifiers solely to delimit this intermediate result. |
| [Finding](#finding) | [C345 v264 tower gap](../../claims/Yin_C_G0345_v264.md#statement) | I used the positive total measure gap for a fixed bound on ordinary adjunction degrees. |
| [Finding](#finding) | [C345 v264 tower closure](../../claims/Yin_C_G0345_v264.md#permutations) | I checked preservation of the simple section exclusion through ordinary and radical steps. |
| [Finding](#finding) | [C345 v264 decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | The selected decision covers the tower specialization used twice here. |
| [Finding](#finding) | [R562 v264 finding](Yin_R_G0562_v264.md#finding) | I used the existing independent coverage of the fixed section theorem. |
| [Finding](#finding) | [R562 v264 towers](Yin_R_G0562_v264.md#tower-specialization) | I checked the scope of the closure argument for unbounded radical orders. |
| [Finding](#finding) | [C944 v5 relative bases](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked the degree weights, trace determinant and coefficient of projective height in (5). |
| [Finding](#finding) | [C944 v5 decision](../../claims/Yin_C_G0944_v5.md#decision-projective-ramification) | I confirmed that the selected argument includes the relative basis estimate. |
| [Finding](#finding) | [R2358 field term](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I used the check of (5), including the fractional ideal sign and relative degree one. |
| [Finding](#finding) | [ND26 U003 tower formula](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked the relative discriminant weight used in C944 v5. |
| [Finding](#finding) | [C1028 v20 estimates](../../claims/Yin_C_G1028_v20.md#input) | I compared both inequalities in (8) for an arbitrary number field. |
| [Finding](#finding) | [C1028 v20 decision](../../claims/Yin_C_G1028_v20.md#decision-one-point-with-an-algebraic-multiplier) | I confirmed the assessment covers the two estimates at their general scope. |
| [Finding](#finding) | [C1028 v7 decomposition](../../claims/Yin_C_G1028_v7.md#excess) | I checked (2) by writing the height of the reciprocal of the difference. |
| [Finding](#finding) | [C1028 v7 evidence](../../claims/Yin_C_G1028_v7.md#sources) | I checked the external assumptions for the asymmetric estimate alone. |
| [Finding](#finding) | [C1028 v7 decision](../../claims/Yin_C_G1028_v7.md#decision-all-primes-for-the-signed-integral) | I confirmed the selected support for the excess identity and its evidence limits. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in section 1 of v1. |
| [Finding](#finding) | [Hay59 U001 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered identity (1.2) and the treatment of boundary zeros on pages 3–4. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient after removing the zero roots. |
| [Finding](#finding) | [Smy08 U001 heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial convention and division by its degree in v2. |
| [Finding](#finding) | [BGH21 U001 places](../literature/BGH21/Yin_U001.md#normalization) | I checked the local weights, prime orders and absolute norms from v5, page 4. |
| [Finding](#finding) | [Bil97 U001 strictness](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I applied Theorem 1.1 on pages 465–467 with dimensions one and two and full orbit measures. |
| [Finding](#finding) | [Dim19 via Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-house) | I used the inspected v1 Theorem 1 on page 1 for a monic noncyclotomic irreducible polynomial of degree above one. |
| [Finding](#finding) | [AD99 U001 edition](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the inspection of the published Theorem 1.6 on pages 145–148. |
| [Finding](#finding) | [AD99 U001 conventions](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | I checked the use of absolute coordinate heights and joint degree. |
| [Finding](#finding) | [AD99 U001 product bound](../literature/AD99/Yin_U001.md#exact-selected-statement) | I specialized the product estimate to two multiplicatively independent numbers. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the normality and conjugacy facts on pages 42–46 used for the pair orbit. |
| [Finding](#finding) | [ND26 U001 estimate](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the domain, absolute constant, parameter and finite sums in Hexagon v1, Theorem 2.1. |
| [Finding](#finding) | [ND26 U001 covering](../literature/ND26/Yin_U001.md#approximation) | I checked why the replacement covering estimate suffices on page 7. |
| [Finding](#finding) | [ND26 U001 Witt application](../literature/ND26/Yin_U001.md#witt) | I checked the succession of the two tests on pages 8–9. |
| [Finding](#finding) | [ND26 U001 uniformity](../literature/ND26/Yin_U001.md#conclusion) | I checked the small and large height regimes and the exponent from page 10. |
| [Finding](#finding) | [Ser26 release](../literature/Ser26/readme.md#edition) | I matched the commit, files, declaration names and line ranges to the cited evidence. |
| [Finding](#finding) | [Ser26 U001 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the two rounds, depth, width and discriminant threshold. |
| [Finding](#finding) | [Ser26 U001 chain](../literature/Ser26/Yin_U001.md#chain) | I checked when the valuation sets are fixed and which decay and vanishing conclusions apply. |
| [Finding](#finding) | [Ser26 U001 verification](../literature/Ser26/Yin_U001.md#verification) | I checked the reported build, solution export and limits of the external evidence. |
| [Finding](#finding) | [Sut26b report](../literature/Sut26b/readme.md#edition) | I checked the report identification and the distinction between the two exports. |
| [Finding](#finding) | [R2334 external evidence](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I compared the declaration identifiers, selected expression checks and trust assumptions. |
| [Finding](#finding) | [R2337 uniformity](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the scope of the deduction of the uniform inequality from the specialized input. |
| [Finding](#finding) | [J218 recorded traversal](../../computations/programs/Yin_J_G0218/readme.md#results) | I compared the two reference paths and the reported axioms at the scope of the tracing program. |
