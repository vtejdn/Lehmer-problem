---
author: Yin
---

# Independent review of small integral lifts modulo a power minus one

<a id="finding"></a>
## Scope and conclusion

At 2026-12-15T18:40 UTC I found the full argument of [C933 v40](../../claims/Yin_C_G0933_v40.md#statement) supported at its stated scope.
This covers (1)–(4) for all the indicated nontorsion units, the sharp ternary bound (5) with the restrictions in (6), the counterexamples, and the implications and exact negation of the proposal (17).
The lower bound (17) remains conjectural.
The examples refute specific stronger classifications and leave both alternatives in the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development discussions or an author defense.
Before inspecting the working file I verified its SHA-256 as `19AA4568DE424F343437791317E8E66812B44E9F2551A6FB40E0E397749CC292`.
This finding covers all 46,292 bytes through line 764 before any decision append.
The assignment identified the accepted scope of Ope26u and the candidate itself named prior evidence.
I read the current rules and Task context, examined the candidate, the needed mathematics and source statements, and formed my first findings before consulting prior project verdicts.
I then compared the relevant decisions, findings and bindings with the actual uses and checked additional source passages.
I found no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Varying fields and the exceptional equation

The map to the full coefficient vector is injective on the reciprocal perturbation space of dimension \(d/2\).
The proof retains the marked field and the actual ideal, including distinct lifts in one residue.
For a nonzero integral element the normalized log norm is the sum of its nonnegative finite orders with the normalized prime weights.
That sum is bounded by the height of the inverse.
Both the height and normalized log norm survive extension, even when \(U\) or \(b\) lies in a proper subfield.
The radical need not survive extension and is always calculated in the field of application.

I accept the equal-field specialization of Ope26u, relative Theorem B, family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, at the recorded external scope.
The current U001 digest `273A40FB407A29E938EF204F02D458D6818EEF7EC8E797C49192236B3CFB7E99` matches R1818.
Taking both fields equal to the actual \(E\) gives relative degree one for the ratio field and zero relative ramification charge.
The height counts both embeddings at every complex place, uses the minimum finite order with a minus sign and divides once by \(D\).
Each prime with unequal orders enters the radical once.
The polynomial precedes \(u\) and the field, and the constant for fixed \(r,\varepsilon,u\) is uniform in \(E\).
For triples the polynomial equals one, while the four-term test allows a nontrivial exception.
I used U001 and the inspection evidence in R1818 for both arities, with R1812 confined to its triple scope.
No minimal exceptional set, effective constant, local Lean check, kernel replay or renewed audit of the source proof enters this finding.

The products of the powers \(1,\alpha,\ldots,\alpha^{d-1}\) with a fixed integral basis of \(J\) span \(KJ\) even if the two fields intersect nontrivially.
The absolute discriminant of \(D\) independent products equals the absolute field discriminant times the square of the lattice index.
The determinant expansion contributes at most \(2\log D+2\log C_J\) after normalization in addition to \(2(d-1)h(\alpha)\).
Since \(d\ge2\), Voutier applies to the original \(\alpha\).
Dividing by \(H=n\mu/d\) absorbs the term proportional to \(\mu\) even for unbounded measures.
The other terms cost at most a constant times \(1+\log^4(3d)\) after division by \(\mu\).
For \(u=\kappa/2\) and \(\gamma=\kappa/(1+\kappa)\), \(d^{1+u}/n\le n^{-\gamma/2}\), while \(H\ge 2n^\gamma/\log^3(3n)\).
This proves the uniform error in (8) and \(\log(n+1)=o(H)\) without a power-degree hypothesis.

For \(B=0\) the constant parametrizations with \(q=1\) suffice.
Otherwise the four entries are nonzero and sum to zero.
The last entry and integrality remove the finite height term.
The first pair contributes at least \(H+L_K(B)\) on averaging, retaining the sign of \(\log|\sigma B|\).
Only primes of \(bB\) contribute to the radical.
Since \(L_K(B)\le kAH+\log 2\), the nonexceptional bound for \(H\) would have leading coefficient at most
\(1-\eta+\varepsilon(kA+1-\eta)\le1-\eta/2\)
after cancelling \(L_K(B)\).
The parametrization covers the part of the plane \(a_1+a_2+a_3=-1\) with \(a_2\ne0\), and scaling covers a dense open set in three-space.
Thus the homogeneous polynomial has nonzero pullback.
A nonzero coefficient excludes identically vanishing fibers outside a finite set of \(U\)'s, eventually avoided by height.
The resulting root count includes at most \(k\) lifts per \(B\).

### Simple divisors and the smooth model

For the triple \((v,-c,c-v)\), height separates \(v\) from fixed \(c\) eventually and the first pair has height at least \(H/q-h(c)\).
The degree sum bounds the omitted radical over any fixed rational prime \(p\) by \(\log p\), including ramified primes.
After excluding the nonunit places of \(c\), the remaining radical is the weight \(R\) of the distinct primes dividing \(v-c\).
Their weight \(S\) with multiplicities satisfies \(R\le S\le h(v-c)\le H/q+O_c(1)\).
For fixed \(\varepsilon\) the uniform lower limit of \(R/H\) is at least \(1/(q(1+\varepsilon))\).
Only after this limit does \(\varepsilon\) decrease to zero.
The weight lost by keeping simple divisors alone is at most \(S-R=o(H)\).
This applies in each required \(KJ\) with \(J\) fixed.

The substitution for \(Z\) is transcendental over the rational function field in \(X\), so clearing its denominator leaves a nonzero polynomial.
The finite first coordinates of vertical components, exceptional points of the birational identification and any further fixed finite set have bounded height.
On a remaining component \(x\) is nonconstant and the extension generated by \(y\) has degree \(q\).
I checked the applicable statements of The26b, [§53.2](https://stacks.math.columbia.edu/tag/0BXX), [§29.45](https://stacks.math.columbia.edu/tag/01WG) and [Remark 15.113.6](https://stacks.math.columbia.edu/tag/09E8).
The smooth projective model over the perfect algebraically closed field maps finitely to the projective line.
The preimage of the torus is affine and integral over the Laurent ring.
Localizing over a base point gives the integral closure by normality, and separability and residue degrees one give the sum \(q\) of the fiber orders.

One fixed defective nonzero fiber would have at most \(q-1\) good points.
The powers of \(y\) below \(q\) are independent over the field of \(x\), and each good point costs at most \(m\) conditions in its discrete valuation ring.
The dimension surplus \(q(a+1)-(q-1)m=q\) includes \(q=1\) even with no good points.
The resulting function is nonzero and its finitely many zeros are eventually avoided.
The local monomial bounds give a height upper coefficient \(m-j_0+(q-1)A<m\) in (10).

All functions needed for the denominator identities and the representation of one have rational expressions in \(x,y\) over one fixed number field after enlarging \(J\).
For elements of \(\mathcal A\), specialization of their monic equations at the unit \(U\) gives integrality outside fixed rational primes.
The two possibly nonregular functions \(y,g\) separately have integral values \(b,B\).
The \(D_p\) together with \(x-c\) generate one because no maximal ideal of the finite fiber contains the corresponding \(D_p\).
At each order-one divisor of \(U-c\) outside the omitted set some evaluated \(D_p\) must therefore be a unit.
At a pole the inverse used in the proof has order \(-e_p(1+\operatorname{ord}_p w)\ge0\), and the factor \(U-c\) prevents a unit.
At a remaining ramified point both factors of \(D_p\) would be units, forcing the integer order one to be divisible by \(e_p>1\).
Thus a good point supplies the unit, and \(D_pR=(x-c)^m a_p\) forces order at least \(m\) in the specialized \(R\).
Taking \(v=U\) and \(q=1\) in (9), independently of the curve degree, gives the contradictory lower bound \(mH+o(H)\).
This argument requires no uniformity over the choice of the defective fiber.

I checked [The26b, §53.12](https://stacks.math.columbia.edu/tag/0C1B) and [Proposition 53.10.4](https://stacks.math.columbia.edu/tag/0C6U) at the stated hypotheses.
The smooth projective curves have full constant field, and in characteristic zero the different has order \(e_p-1\) at \(p\).
The remaining contribution yields \(2g(C)-2=-r_0-r_\infty\), so both fiber counts are one and the genus is zero.
A rational point supplies the degree-one bundle in condition (5) of the proposition.
Rescaling the coordinate gives \(x=T^q\), and regularity above the torus makes both \(y\) and \(g\) Laurent polynomials.
The identity for \(g\) gives the values at every \(q\)-th root of unity, while \(x,y\) still generate the full function field.
The parameter at a lift lies in \(KJ\) for a fixed \(J\) because \(T\) itself is rational in \(x,y\) with fixed coefficients.
Its \(q\)-th power is a unit.
Only finitely many components and parametrizations occur, so all discarded bounded ranges have a common threshold.

### Heights and the finite count

At infinity the two extreme terms govern opposite tails, uniformly over the finitely many coefficient conjugates.
The intervening annulus contributes bounded positive logarithms, even close to zeros.
The positive and negative parts of \(\log|t|\) each have average \(H/q\), and integrality of \(b\) supplies the height formula.
Adjoining the finitely many nonzero roots of \(F/T^l\) only enlarges the fixed constants.
Off a fixed set the valuations add with multiplicity, so (9) for \(v=t\) gives the lower norm coefficient \((r-l)/q\) even for repeated roots or coincident primes.
The positive parts over all primes give the matching upper bound by \(h(t-c_i)\le H/q+O(1)\) and the bounded coefficient contribution.
This also covers the empty product.
Passing to arbitrarily large inputs on each surviving component gives (3), and finiteness makes (4) uniform.
A unit eventually forces \(r=l\), whence the root condition gives \(a^k=1\) and \(q\mid kl\) for \(F=aT^l\).
Thus the exponent is an integer of modulus at most \(kA\), leaving only the three stated possibilities when \(k=2,A=4/5\).
Bounded height of \(b^k\) forces \(w=0\) and then \(b^k=1\).

The strict width bound makes every nonzero sum in (11) a single coefficient.
The right side belongs to the cyclotomic field of order \(\operatorname{lcm}(q,k)\).
An automorphism with exponent one modulo \(k\) fixes all \(s_i\) and transports a nonzero frequency \(v\) to \(uv\).
For \(m>1\) the two prescribed residues agree modulo \(g_0\), and retaining the larger prime power and avoiding the remaining primes of \(q\) gives a unit at every required prime.
The denominator one has just one class.
No admissible class meets the open gap of length at least \(m\eta\) in the scaled interval.
Inclusion-exclusion costs at most one per progression, also at integral endpoints, giving the defining inequality for \(M\).
In the product for \(\varphi(m)/2^{\omega(m)}\) only the factor at two can fall below one, and it is at least \(1/2\), so bounding the product bounds all primes and their exponents.
A proper least common multiple of the support denominators would give a nontrivial rotation fixing both field generators.
Thus \(q\mid M\).
After fixing one root of \(U\), rotation absorbs its other choices.
There are at most \(k^q\) value lists and at most \(2\lceil A\rceil+1\) positions per active residue in the allowed interval, giving (1) without an extra factor \(q\).

### Ternary representatives and the prime two

The word estimate holds at every embedding and eventually places every nonzero value in the \(4/5\) list, since \(L_K(b)\le h(b)\).
There are embeddings with \(\log|t|\ge H/q\) and with \(\log|t|\le-H/q\).
The extreme terms there force \(r\le\rho q\) and \(l\ge0\), respectively, for the finite collection on the tail.
All subsequent sign choices preserve the class.
A constant sign list gives the constant polynomial by the degree bound.

For a nonconstant list the first \(a-1\) power sums on \(S\) vanish by the geometric sum.
The formal derivative identity gives the initial coefficient zeros of \(D\) in characteristic zero and forces \(s\ge a\).
Reflection gives the opposite zeros.
Since \(a\ge q/4\) and \(s\le q/2\), the only possibilities are the binomial case \(s<2a\) and the quadratic in \(X^a\) at \(s=2a\).
In the former the full coset has \(s\mid q\), giving just \(p=2,3,4\).
The geometric polynomial (14) has the prescribed signs, degree \(q-s\) and unique interpolation in degree below \(q\).
The nonzero identity for \(b+1\) recovers \(z\) in \(K\), so the inversion automorphism applies.

For \(p=2\) one gets \(b^2=U\).
For \(p=3\) the integral quotient \(4(z+2)/9\) forces \(z\equiv-2\bmod9\), hence \(z\tau(z)\equiv4\bmod9\).
This product is a cube root of unity and cannot equal one by the congruence modulo nine.
Writing it as \(1+3v\) with \(v\) integral would give \(1+3v+3v^2=0\), impossible modulo three.
For \(p=4\) the quotient is \((z^2+2z+3)/4\).
Two qualifying roots with ratio \(i\) or \(-i\) would force \((1\pm i)z+3\) to vanish above two, impossible because \(1\pm i\) vanishes there.
Thus at most an opposite pair qualifies.
When \(s=2a\), simplicity gives two distinct cosets with \(q=4a\).
If the two positive positions are opposite, the interpolating polynomial is \(Z^2\), already covered by the square \(U\).
For adjacent positions the two coefficients in v40 give the four signs and the quotient \(1+iZ^2/2\), of negative order above two even after extension.
This proves all three counts in (5), with each fixed square contributing at most one sign class.

With \(v(2)=1\), cancellation in \((z+1)^2+2\) forces \(v(z+1)=v(z-1)=1/2\).
The remaining factor \(z^2+1\) has valuation \(3/2\), giving \(v(U-1)=5/2\) and even ramification at every dyadic prime.
For \(I^2=2\mathcal O_K\) the [discrete valuation rings](https://stacks.math.columbia.edu/tag/034X) give local isomorphisms from \(\mathcal O_K/I\) to \(I/I^2\) by multiplication by the uniformizer to half the ramification index.
The Chinese remainder theorem combines these isomorphisms.
They intertwine multiplication by \(\alpha\), so its two characteristic polynomials coincide.
Their product is \(P\bmod2\) by the invariant filtration and rational cyclic basis, with no assumption on the index of the power order.

### The examples and their ranges

For the quadratic example the two real absolute values exceed one even at \(X=Y=\lambda\).
Their product is below \((X+1)(Y-1)<XY\), so \(L_K(b_j)=h(b_j)<H\).
The positive values are distinct and remain so modulo multiplication by roots of unity.
For odd prime \(p\), a proper factor of \(X^p-\lambda\) over the quadratic field would make \(\lambda^j\), then \(\lambda\), a \(p\)-th power there.
The real root would be a unit of norm one with integral trace strictly between two and three.
This verifies degree \(2p\), logarithmic measure \(\log\lambda\) and \(U=\lambda^{4p}\) at \(n=d^2\).
The congruences and heights persist while the \(p\)-th power loses degree.

In (12) the two factors \(b-1,b+1\) are \(2(x-1)^2/(3x)\) and \(2(x^2+x+1)/(3x)\).
The congruence modulo nine makes both the lift and the quotient integral and the two extreme powers give \(h(b)=2H/3+O(1)\).
For reciprocal \(P\), inversion fixes \(b\) and sends \(U\) to \(U^{-1}\), excluding every power for \(b^2\) since the quotient is nonzero.
For each admissible equation separately, infinitely many distinct \(x\)'s force the claimed Laurent identity.
In the growing example the negative family at \(d\equiv2\bmod6\) has only the cofactor \(X+1\), one exterior conjugate in \((2,9/4)\) and no power collision by transitivity.
Cancelling \(X+1\) modulo three gives \(X^d+1\), and cubing \(\alpha^{2d}\equiv1\bmod3\) gives the required congruence modulo nine.
The window of length \(d^2\) contains a multiple of \(18d\) eventually.

For the sharp example the sine sum telescopes and the alternating signs give \(a-2\) distinct upper semicircle roots.
Their conjugates, \(1,-1\), and the real inverse pair from the opposite signs in (15) exhaust the degree.
The unit norm puts the sole interior root in the minimum, giving reciprocity and \(\mu=\log\alpha\).
Transitivity would carry any power collision to another root of the exterior modulus.
The quadratic in (15) has nonzero value at \(\alpha\), bounded by \((15+11/2^a)2^{-a}\), and modulus at most four at every other conjugate.
Hence \(1\le24\cdot2^{-a}4^{d-1}\), so the interval of length \(d^2/(4a)\) eventually contains an odd \(v\).
No irreducibility of \(Q_a\) is needed.

Modulo two the sum \(A_a+X^a\) uses every odd exponent through \(2a-1\) once.
Thus \(D\equiv\alpha^a\equiv x\) for odd \(v\), and (16) gives both integral quotients.
The odd blocks in \(D\) are disjoint and miss \(a\bmod 2a\).
The shift by \(m\) makes their exponents even, and \(\pm x\) occupies the missing residue.
The degree is \(3m-1\).
The sum \(x^2-1\) and difference \(x^3+x\) separate the two new values up to sign, and both moduli eventually exceed \(x^2\).
Together with \(1,x^2\) they attain four classes.
The squares exceed \(U\) in the real embedding but have height at most \(8H/5\), excluding all powers.
Divisibility and (9) force their heights to diverge.
The ratio \(3/4-1/n\) tends to the endpoint, consistent with the fixed-\(\rho\) quantifier.

### Records and the remaining question

The coefficient box for \(M(f)\le2\) contains the constant two and gives attainment at each bounded degree.
A failure of the full gap forces strict records tending to zero through unbounded degrees.
Below \(\log\theta_0\) the leading and nonzero constant coefficients have modulus one, a zero root is removable, and a proper factorization gives a smaller-degree positive competitor.
Smyth's strict threshold gives reciprocity for the monic irreducible unit minimum.
For \(L=\mathbb Q(\alpha^j)\) and \(\gamma=N_{K/L}\alpha\), each fiber of embeddings has one common modulus on \(\alpha\).
Consequently \(\mu=[L:\mathbb Q(\gamma)]m(\gamma)\), excluding any drop in degree by strict minimality.
I checked this descent directly, preserving the self-review status of R515.

If (6) holds on a record, the Bézout combination in v40 gives a unit \(\beta\in K\) with \(\beta^4=\alpha^{g_0}\).
Its positive total log measure is at most \(g_0\mu/4\).
The comparison includes degree \(d\) itself, forcing \(g_0=4\).
Taking \(\kappa=1\) covers the entire integer window simultaneously.
At \(\mu\le(\log2)/5\) the floor in (17) is at least five, whereas the maximum is eventually at most four.
Thus (17) would suffice for a uniform gap.
Its exact negation requires one eligible strict record with strict failure at every integer in its window.
Such a witness alone gives no shrinking sequence, and the sharp examples have \(\mu>\log2\).

### Source completeness and prior coverage

I found the source identifications and applicability sufficient at the scopes below.
I checked the listed Stacks statements, the indicated pages of Hun74, Vou96, Mas12 and ZY26, and the relevant norm and height formulas in Sut21c and PM26b.
I used the remaining source inspections at their recorded depths without independently re-auditing the external proofs.
The endpoint qualification in the Smy71 inspection does not affect the strict theorem.
Mas12 identifies the coefficient recurrence proved locally, and ZY26 and Sur04 serve only for comparison.
The general curve results apply here over \(\overline{\mathbb Q}\) independently of the finite-field application in The26b-U006.

The mathematical prefixes of C933 v4, C917 v186, C917 v223 and C933 v35 match the respective digests in R1818, R1814, R1937 and R1890.
I used the earlier work only for the indicated interfaces.
In particular the former bounded-measure estimate and the former interpolation argument supply no automatic extension to the fields, nonunits or ramified fibers of v40.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v40 statement](../../claims/Yin_C_G0933_v40.md#statement) | All hypotheses, normalizations, uniform (1)–(4), the unit conclusion and its stated specialization. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_G0933_v40.md#lists) | Actual nonzero lifts, both size conditions, totient restriction and definition of the common multiple. |
| [Finding](#finding) | [Words](../../claims/Yin_C_G0933_v40.md#words) | Reciprocal hypothesis, invariance, distinct sign classes, endpoints, (5)–(6) and exact sharpness range. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v40.md#provenance) | Comparisons and distinction between the two lifting questions and the separate proposal. |
| [Finding](#finding) | [External input](../../claims/Yin_C_G0933_v40.md#proof) | Finite weights, projective conventions and the complete use of (7) for triples and quadruples. |
| [Finding](#finding) | [Discriminant and height](../../claims/Yin_C_G0933_v40.md#cost) | Basis selection, lattice index, unbounded measure, choice of exponent and uniform (8). |
| [Finding](#finding) | [Exceptional equation](../../claims/Yin_C_G0933_v40.md#pullback) | Zero quotient, four entries, tolerance, homogeneity, exceptional fibers and initial list count. |
| [Finding](#finding) | [Simple divisors](../../claims/Yin_C_G0933_v40.md#simple) | All fixed nonzero values, omitted primes, multiplicity loss, varying fields and limit order in (9). |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0933_v40.md#curves) | Nonzero substitution, smooth model, finite map, degree sums and specialization, including The26b 0BXX, 01WG and 09E8. |
| [Finding](#finding) | [Vanishing conditions](../../claims/Yin_C_G0933_v40.md#interpolation) | Good points, dimension surplus, eventual nonvanishing and strict saving in (10). |
| [Finding](#finding) | [Local identities](../../claims/Yin_C_G0933_v40.md#specialization) | All three kinds of points, unit ideal, fixed constants, integer orders and the contradiction. |
| [Finding](#finding) | [Two fibers](../../claims/Yin_C_G0933_v40.md#parameters) | The26b 0C1B and 0C6U, coordinate choice, Laurent regularity, root condition, field generation and specialization. |
| [Finding](#finding) | [Height and norm](../../claims/Yin_C_G0933_v40.md#units) | Both formulas in (4), multiplicities, uniform passage to (3), units and finite constant sets. |
| [Finding](#finding) | [Orders and count](../../claims/Yin_C_G0933_v40.md#orders) | Fourier identity (11), restricted conjugacy, open interval, finiteness, rotation and the explicit bound. |
| [Finding](#finding) | [Norm cutoff](../../claims/Yin_C_G0933_v40.md#cutoff) | Strict height, same residue, distinct values, fixed degree and growing degree with a power collision. |
| [Finding](#finding) | [Nonmonomial lifts](../../claims/Yin_C_G0933_v40.md#counterexample) | Both versions of (12), height, involution, forced Laurent identity and the degree window. |
| [Finding](#finding) | [Polynomial signs](../../claims/Yin_C_G0933_v40.md#positive) | Embedding estimates, (13)–(14), both coset cases, exact quotients and exclusions at three and two. |
| [Finding](#finding) | [Dyadic restriction](../../claims/Yin_C_G0933_v40.md#dyadic) | Normalized valuations, even indices, local module identifications and the square reduction. |
| [Finding](#finding) | [Four classes](../../claims/Yin_C_G0933_v40.md#sharpness) | Root count, (15), degree growth, odd multiplier, (16), digit supports, separation and limits. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v40.md#supply) | Record reduction, divisibility by four, sufficiency, exact negation and conjectural status of (17). |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and the two alternatives, for scope comparison. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation and route limits only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rank convention for the full reciprocal coefficient vector. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation interface only. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and separation of the challenge and solution. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Relative Theorem B for the two arities in (7) only. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative bound one, zero ramification charge, polynomial and constant quantifiers for varying fields. |
| [Finding](#finding) | [Projective normalization](../literature/Ope26u/Yin_U001.md#normalization) | Absolute height, nonintegral entries, integer orders and a single charge per prime. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded statement and comparison evidence, its limitations and the separate minimality question. |
| [Finding](#finding) | [Other versions](../literature/Ope26u/Yin_U001.md#comparisons) | Distinction from alternative formulations and revisions only. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent inspection of both arities and the reported external evidence at this U001 digest. |
| [Finding](#finding) | [R1818 source scope](Yin_R_G1818_v1.md#relative-theorem-b-and-its-evidence) | Polynomial coordinates, normalization, ratio field and precise limits of the external comparison. |
| [Finding](#finding) | [R1818 field estimate](Yin_R_G1818_v1.md#uniform-cost-and-avoidance-of-fixed-curves) | Earlier discriminant and interpolation checks in the original bounded range only. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent external-input inspection restricted to the equal-field unit triple. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total product, leading coefficient, height invariance, multiplicativity, coefficient bound and nonzero nontorsion case. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders, absolute norms and logarithmic height over extensions. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original nontorsion unit of degree at least two. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author manuscript and pagination. |
| [Finding](#finding) | [Voutier, p. 4](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Strict lower bound for degree times height, including degree two. |
| [Finding](#finding) | [The26b-U001](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for finite separable extensions, including all primes in the degree sum. |
| [Finding](#finding) | [The26b-U006](../literature/The26b/Yin_U006.md#the26b-u006) | Theorem 53.2.6 and Lemma 53.2.8 at the general curve-model scope. |
| [Finding](#finding) | [The26b edition](../literature/The26b/readme.md#curves-and-finite-lattices) | Identification of the retained section on curve models. |
| [Finding](#finding) | [The26b 0BXX](../../literature/pdf/The26b/0BXX--20261105.html) | Curve morphisms, finiteness and smooth projective models over perfect fields. |
| [Finding](#finding) | [The26b 09E8](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Degree sum for the integral closure of a discrete valuation ring. |
| [Finding](#finding) | [The26b 034X](../../literature/pdf/The26b/034X--20261101.html) | Lemma 10.120.17 on localizations of Dedekind domains, also checked on the official page. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | Lecture 6 and printed page correspondence. |
| [Finding](#finding) | [Sut21c, p. 4](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6 and 6.7 for principal ideals and multiplicativity. |
| [Finding](#finding) | [Sut21c, p. 5](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 for prime norms and extension. |
| [Finding](#finding) | [Sut21c, p. 7](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 for the additive index in the full ring. |
| [Finding](#finding) | [Sut21c, p. 8](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 for the absolute value of a principal field norm. |
| [Finding](#finding) | [PM26b edition](../literature/PM26b/readme.md#edition) | Hexagon 2612.01833v1 and page correspondence. |
| [Finding](#finding) | [PM26b, pp. 8–9](../../literature/pdf/PM26b.pdf#page=8) | Lemma 2.1 for heights, differences, inversion, powers and normalized positive orders. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots and the irreducibility statement on pp. 3 and 6–7 for the common cyclotomic field. |
| [Finding](#finding) | [Hun74, p. 131](../../literature/pdf/Hun74.pdf#page=157) | III.2.25 for the compatible prime-power prescriptions over the integers. |
| [Finding](#finding) | [Hun74, p. 132](../../literature/pdf/Hun74.pdf#page=158) | III.2.27 in a unital ring for the pairwise comaximal primary factors. |
| [Finding](#finding) | [R1833](Yin_R_G1833_v1.md#finding) | Independent source check of III.2.25 at the integer prime-power scope only. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Identification of the locally derived recurrence with Newton identities. |
| [Finding](#finding) | [Mas12, p. 2](../../literature/pdf/Mas12.pdf#page=2) | Problem 7(a), general variables through the degree, for attribution only. |
| [Finding](#finding) | [ZY26](../literature/ZY26/readme.md#edition) | Version 2612.01709v1 and page correspondence. |
| [Finding](#finding) | [ZY26, p. 4](../../literature/pdf/ZY26.pdf#page=4) | Sampling in Lemma 3.2 for comparison. |
| [Finding](#finding) | [ZY26, p. 5](../../literature/pdf/ZY26.pdf#page=5) | Lemma 3.3 and (3.5), exceptional values and homogeneous substitution for comparison. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities including The26b, Ope26u, Mas12, ZY26 and Sur04. |
| [Finding](#finding) | [C933 v4 conventions](../../claims/Yin_C_G0933_v4.md#weights) | Field change, normalized positive orders and height formulas. |
| [Finding](#finding) | [C933 v4 lattice](../../claims/Yin_C_G0933_v4.md#cost) | Discriminant argument in (7) only, with the new estimate checked here. |
| [Finding](#finding) | [C933 v4 comparison](../../claims/Yin_C_G0933_v4.md#four-terms) | Rescaling by the fourth coordinate for the indicated substitution, for provenance. |
| [Finding](#finding) | [C933 v4 interpolation](../../claims/Yin_C_G0933_v4.md#fiber) | Original dimension and valuation argument as a method only. |
| [Finding](#finding) | [C917 v186 interpolation](../../claims/Yin_C_G0917_v186.md#interpolation) | Earlier vanishing argument (9)–(12), for comparison. |
| [Finding](#finding) | [C917 v186 triple](../../claims/Yin_C_G0917_v186.md#triple) | Earlier (13)–(14), fixed constants and degree dependence only. |
| [Finding](#finding) | [C917 v186 sources](../../claims/Yin_C_G0917_v186.md#comparison) | Sur04 arXiv v1, Theorem 1 and (2) on p. 3, dependence on field or degree only. |
| [Finding](#finding) | [R1814](Yin_R_G1814_v1.md#finding) | Independent evidence for the Sur04 comparison and the prior conditional interpolation argument. |
| [Finding](#finding) | [C917 v223 lift](../../claims/Yin_C_G0917_v223.md#lifting) | The original minimum for roots of the shift, distinguished from the list in v40. |
| [Finding](#finding) | [C917 v223 sources](../../claims/Yin_C_G0917_v223.md#sources) | Prime powers, discrete valuations and norms in the full ring of integers. |
| [Finding](#finding) | [R1937](Yin_R_G1937_v1.md#finding) | Independent coverage of those ideal arithmetic sources and the earlier lifting convention. |
| [Finding](#finding) | [C345 v941](../../claims/Yin_C_G0345_v941.md#orders) | Conjugacy of rational word frequencies as method only, with the smaller automorphism group checked here. |
| [Finding](#finding) | [R1885](Yin_R_G1885_v1.md#finding) | Independent evidence on the earlier frequency argument and Bel17 only. |
| [Finding](#finding) | [C345 v134](../../claims/Yin_C_G0345_v134.md#examples) | Second example, odd-prime radical irreducibility, degree and measure. |
| [Finding](#finding) | [C345 v134 decision](../../claims/Yin_C_G0345_v134.md#decision-trace-commutator-orbits-reviewed) | Adoption of the second example and the corresponding finding. |
| [Finding](#finding) | [R562 v134](Yin_R_G0562_v134.md#trace-commutator-orbits) | Independent verification of the proper-factor and quadratic trace argument. |
| [Finding](#finding) | [C147 v135 family](../../claims/Yin_C_G0147_v135.md#family) | Negative sign at degrees two modulo six, exterior root, degree and all powers. |
| [Finding](#finding) | [C147 v135 reduction](../../claims/Yin_C_G0147_v135.md#multiplicity) | Factorization of the parent at three and cancellation of the linear factor. |
| [Finding](#finding) | [C147 v135 decision](../../claims/Yin_C_G0147_v135.md#decision-salem-residue-model) | Selected signed family, reduction and review. |
| [Finding](#finding) | [R1388](Yin_R_G1388_v1.md#finding) | Independent coverage of the Salem family and its reduction at three. |
| [Finding](#finding) | [C345 v682 statement](../../claims/Yin_C_G0345_v682.md#statement) | Negative family, unique exterior root, bracket and cofactor in the stated progression. |
| [Finding](#finding) | [C345 v682 roots](../../claims/Yin_C_G0345_v682.md#roots) | Circle count, reciprocal pair and torsion classification for the required sign. |
| [Finding](#finding) | [C345 v682 decision](../../claims/Yin_C_G0345_v682.md#decision-two-sided-integer-two-reviewed) | Selection of the root argument and review. |
| [Finding](#finding) | [R562 v819](Yin_R_G0562_v819.md#finding) | Independent review of that root count and cofactor. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Kronecker classification of the remaining monic factors with nonzero constant term. |
| [Finding](#finding) | [C904 v268](../../claims/Yin_C_G0904_v268.md#consecutive) | Alternating signs on a circle grid as comparison only. |
| [Finding](#finding) | [R562 v1993](Yin_R_G0562_v1993.md#salem-jets) | Self-review of the earlier consecutive-period variant, with no transfer to (15). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict records (9), attainment, all integer competitors, reciprocity and power preservation. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record argument and its evidence only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent verification of the reduction to strict records. |
| [Finding](#finding) | [R1890 record argument](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Coefficient box, strict threshold and norm descent only. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175 and limits of the retained source check. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold for the nonzero irreducible unit input. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The coefficient-lemma endpoint and the main theorem use. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#statement) | Part D for degree loss of an algebraic unit. |
| [Finding](#finding) | [C231 v1 argument](../../claims/Yin_C_G0231_v1.md#argument) | The selected embedding-product calculation only. |
| [Finding](#finding) | [C231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), equality of moduli, multiplicities and strict degree drop. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adoption of the norm calculation and its self-review. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review at the norm descent interface only. |
