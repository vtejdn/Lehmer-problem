---
author: Yin
---

# Independent review of sharp generic recovery from cyclic resultants

## Finding

I found no mathematical gap in the entire [C910 v20 argument](../../claims/Yin_C_G0910_v20.md#statement) at its stated scope.
The sharp generic lengths hold on nonempty open sets defined over \(\mathbb Q\) in both coefficient spaces, with every competitor in the same space allowed.
Both pairs satisfy the pointwise conditions in the proof of Hillar and Levine's Theorem 1.1.
The integrality criterion retains the additional readings and the size and discriminant hypotheses of C910 v18.

I reviewed the working file for Sheng Yin at 2027-01-01T20:21 UTC as an isolated Codex reviewer in a fresh context with no role in developing the proof.
The full file had SHA-256 `3D49608EE2E0290EF909EBFFE51B3438D56DBE16BB0BCF46692009CE0C586A4B`.
I received the fixed input, scope and requested checks without proposer discussion or defenses.
I formed my first findings from the candidate and the relevant mathematical bodies of C910 v18 and v19 with assessment histories withheld.
I then checked the relevant decisions, the evidence for the v18 input and the cited source passages and inspections.
This is an intermediate proof review with no adoption or Task decision.

### Which generic assertion is established

I checked Hillar and Levine, arXiv math/0411414v4, (1.1) on p. 1, the statements on p. 2, the proof conditions on pp. 9–10 and the quartic discussion on p. 11.
The field, monicity and order of the resultant arguments agree with (1).
Conjecture 1.3 uses the word “generic” for the length \(d+1\).
The proof of Theorem 1.1 on p. 9 expressly uses absence of torsion roots and distinctness of the products indexed by all subsets, including the empty subset.
On p. 10 it uses absence of torsion roots and distinctness of quotients for ordered disjoint pairs of subsets of the representatives.
Taking positive and negative supports identifies those pairs bijectively with the \(3^{d/2}\) signed exponent vectors.

For the definition of genericity in v20, the proof gives the length in Conjecture 1.3.
If one carries the explicit p. 9 definition into that conjecture, the quartics disprove that reading even with both competitors satisfying the definition.
The observation about quartic inversion on p. 11 gives no formula valid at every such point.
I draw no inference about the authors' choice between the two readings for the conjecture.

Conjecture 1.2 on p. 2 has no genericity qualifier.
I verified on the rendered page that the preceding line prints \(f(1/x)=x^d f(x)\), which is impossible for a monic polynomial of positive degree by the term of degree \(2d\) on the right.
The comparison uses the conventional \(x^d f(1/x)=f(x)\), consistent with the inverse pairs on p. 9.
With this convention the sextics disprove pointwise recovery in Conjecture 1.2 even with the p. 10 conditions.
Both examples concern shorter lengths than the sufficient lengths in Theorem 1.1.

I checked Graham, hexagon 2612.01466v1, Theorem 1 on p. 1 and the comparison and proof overview on p. 2.
For \(g=s\) the field and the unrestricted reciprocal competitor agree with v20.
By reciprocity Graham's coefficient of \(X^j\) equals that of \(X^{2s-j}\) for \(1\le j\le s\).
It supplies attribution for the reciprocal generic assertion.
The local proof establishes that assertion independently.
I did not audit either external reconstruction proof or inspect any formal companion.

### Signs, coordinates and fields

There are \(nD\) reversed differences in passing to the evaluations of \(f\) at the \(n\)-th roots of unity.
Grouping by exact order therefore gives the displayed sign \((-1)^{nD}\), also for roots of \(f\) counted with multiplicity.
On a nonzero prefix each new primitive product is obtained by dividing by the already determined proper divisor factors.
The converse uses multiplication, so equality of such prefixes is equivalent to equality of the corresponding primitive data.

In reciprocal coordinates the top terms of \(X^s(X+X^{-1})^i\) occur at \(s+i\) with coefficient one.
Descending subtraction after fixing the monic term gives an integral inverse change of coordinates.
The quadratic \(X^2-yX+1\) recovers the unordered inverse pair of a trace \(y\).
Thus the sets are disjoint, with single nodes \(2,-2\) at orders one and two and exactly two preimages per trace above order two.
Inverse pairs cancel the powers of \(X^s\), leaving the factor \((-1)^s\) at order two alone.
The general case has nodes \(1,-1\) and counts each primitive root once.
In both cases \(e_j\lvert S_j\rvert=\varphi(j)\).

I accept the cyclotomic factorization and degrees from Bell's notes of 12 April 2017, pp. 3 and 6–7, and the finite splitting field facts and symmetric polynomial theorem in Milne's 2022 edition at the linked inspections.
For the observation coefficients take the finite splitting field over \(\mathbb Q\) of the relevant roots of unity.
Its automorphisms preserve exact orders and commute with inversion.
The coefficients of each \(B_j\) are consequently fixed algebraic integers and lie in \(\mathbb Z\).
The splitting field orbit statement in Milne, Remark 3.14, also applies below to the irreducible sextics.
I used these established results at statement level without reviewing the source proofs.
C910 v19 supplies the method of proof, with its trace groups and squared extra value replaced explicitly in v20.

### Finite fibers and their generic cardinality

For fixed other equations \(I_0\), the kernel of reduction modulo \(u_0\) from the quotient by \(I_0+(u_0v_0)\) consists of the classes \(u_0h\).
Changing \(h\) by an element of \(I_0+(v_0)\) preserves this class.
This gives the dimension inequality even for repeated factors.
Splitting down to one factor per group gives \(M\) quotients of dimension one because each transversal evaluates polynomials of degree less than \(s\) at \(s\) distinct nodes.
Scalar extension preserves the dimension in each homogeneous degree.
Using homogeneous multipliers for the top parts \(G_j\) and subtracting the corresponding multiples of \(B_j-a_j\) strictly lowers the remaining degree in \(c\).
Thus at most \(M\) representatives span over \(A\), without dividing by any parameter.

At any specialization the image under evaluation at a solution is a finite dimensional algebra over the data field, so the powers of each coordinate satisfy a linear dependence there.
After field extension, products of affine factors separating one solution from each of the others isolate it on any finite list.
Consequently even a list of \(M+1\) distinct solutions is impossible.
This argument applies to every primitive fiber including zero parameters.
The bound for raw resultants uses the nonzero prefix, since a root at one can annihilate all raw readings.

The substitution \(a_j=w_j^{e_j}\) sends distinct monomials to distinct monomials.
For each transversal the derivative of the unsquared product at its starting polynomial has only the term varying \(F(t_j)\), with a nonzero multiplier by disjointness.
The resulting Vandermonde system determines every coefficient of each positive total degree recursively.
There are exactly \(e_j\) possible right side factors in group \(j\).
Distinct transversals differ in the constant polynomial and distinct signs differ in a prescribed series.
The \(M\) evaluations are independent over the fraction field, forcing equality in the spanning bound.
Any nonzero relation over \(A\) would survive the injection into that field.
This proves freeness and hence rank \(M\) after every base change.

For a pair of different branches the difference of the two values of the proposed linear form is a nonzero polynomial in the auxiliary scalar.
Avoiding finitely many roots in \(\mathbb Q\) separates all pairs.
The transposed evaluation rows form an eigenbasis of the transposed multiplication matrix, proving nonvanishing of the discriminant over \(A\).
At a point off its zero set the \(M\) simple eigenlines over \(K\) are stable under all multiplication maps.
Each scalar action respects sums, products and the unit, and therefore gives a solution, distinguished by its eigenvalue.
Freeness of positive rank makes \(A\to\mathcal B_I\) injective, and elimination of the \(a_j\) gives \(\mathbb Q[c]\).
The discriminant thus pulls back nontrivially, and multiplying by the finitely many nonzero observation polynomials preserves nonvanishing in this domain.
Taking the first \(s\) groups gives the exact count \(M_s=\prod_{j=1}^s\varphi(j)\) on a nonempty open set over \(\mathbb Q\), also after extension to any indicated \(K\).

### The extra value and the sharp length

For \(s\ge2\) the choice of groups omits order two and retains \(F(u)=T\).
The remaining parameter substitution is injective with \(T\) indeterminate.
The root \(t=u-T/H(u)\) is transcendental over the algebraic numbers since \(H(u)\ne0\).
The algebraic roots of the constant polynomial recover its transversal, and the extra derivative row at \(u\) completes the same invertible system.
This again supplies a full basis of evaluations.

Equality at \(v\) first equates two affine polynomials in \(T\) whose unique zeros are \((u-v)H(u)\).
As \(u\ne v\) and \(H(v)\ne0\), the two expressions have the same \(H(u)\) and hence the same variable \(t\).
The variation in \(w_j\) vanishes at \(u\) and the other chosen nodes.
Its value at \(t_j\) is \(\varepsilon_j\) divided by the product of the other evaluations in its group.
Interpolation gives exactly (5), since the extra observation is \(F(v)\) itself.
The interpolation numerator is constant and nonzero in \(t\), and every \(H(x)\) in the denominator is nonzero.
The finite poles are simple and omit precisely the chosen node in each group.
An empty pole set forces the singleton choice.
With all nodes fixed, the same nonzero derivatives distinguish the signs.
This proves (4) without specializing the common variable to a numerical value.

At actual data the evaluation row is a nonzero left eigenvector at \(Z\).
Condition (6) makes this root simple even if other roots coincide.
The row is unique after requiring its value on the unit to be one, and its values on the coordinates recover all coefficients.
Every competitor gives that same normalized row.
The system is over the field generated by the readings over \(\mathbb Q\), so pivot minors suffice there.
Substituting the successive divisions into the derivative and clearing the monomial denominators gives a polynomial numerator over \(\mathbb Q\).
Multiplying by the product of the readings enforces all the nonzero conditions on actual data.
The pullback is nonzero by (4) and the same injection, and the integral coordinate change preserves this property.
No embedding of the whole field \(K\) into \(\mathbb C\) is needed.

For \(s\ge3\) the factor \(\varphi(3)=2\) already prevents generic uniqueness at length \(s\).
Any proposed nonempty open set of uniqueness intersects the open set with this exact count.
For \(s=2\) two singleton evaluations interpolate the affine remainder of the monic quadratic and one leaves a free parameter.
For \(s=1\) the first value recovers the only coefficient, which is arbitrary with an empty list.
These give the stated minima, with a constant test available in dimension one.

### Verification of the quartics

Write \(a=\pm\tau\), so \(a^2=-1/2\).
The common part factors as \((X^2+1)(X^2+X+1)\), and the distinct constant coefficients \(1-a\) exclude reciprocity.
The evaluations at \(1,-1\) are \(6,2\).
At orders three and four the perturbation alone contributes, with products \(3a^2=-3/2\) and \(4a^2=-2\).
At order five the common part is \(X^2\), and \((1+a)X^2-a\) takes the value one at \(X=1\).
Squaring permutes the fifth roots, giving \((1+a)^5-a^5=1+10a^2+5a^4+5a(1+2a^2)=-11/4\).
At order six the reduction is \((2+a)X-2-2a\).
Using sum and product one for the primitive pair gives \(4+6a+3a^2\).
Multiplication over the divisors gives \(6,12,-9,-24,-33/2,-45-108a\) in order.
On the complex unit circle the common part divided by \(X^2\) is real and the imaginary part of the perturbation is \(\operatorname{Im}(a)(1-\cos(2\theta))\).
Thus a circle root could occur only at \(1,-1\), already excluded.
This complex check suffices for torsion since all the examples are algebraic.

The primes through \(\sqrt{233}\) are \(2,3,5,7,11,13\), and none divides 233.
The identity \(2\cdot62^2+1=7689=33\cdot233\) permits the reduction of \(\mathbb Z[1/2,\tau]\).
I multiplied the factors for \(43,55\) and \(141,226\) in pairs.
They give \(X^2-98X+35\) and \(X^2-134X+178\), with product \(X^4+X^3+64X^2+X+172\) modulo 233.
Starting with one and appending the products with each next root, I obtained
\[
  1,43,55,35,141,5,66,42,226,165,81,221,178,198,4,172 .
\]
All sixteen residues differ.
The elementary symmetric expressions for the coefficients of the subset product polynomial have integer coefficients by Milne, Theorem 5.36, so specialization commutes with forming that polynomial and its discriminant.
Its nonzero reduced discriminant proves distinctness in characteristic zero, and conjugation transfers this to the other sign.

### Verification of the reciprocal sextics

At \(2,-2,-1,0\) the trace values are \(-90,-38,\mp3,\mp4\).
The sign at order two gives primitive products \(-90,38,9,16\).
Thus the first four resultants are \(-90,-3420,-810,-54720\) for both signs.
The distinct trace polynomials yield distinct monic integral reciprocal sextics.

I get \(F_+(-1/2)=5/8\), \(F_-(1)=-29\), \(F_+(4)=-248\) and \(F_-(4)=-272\).
Together with the preceding evaluations and growth at infinity these signs locate the plus roots in \((-1,-1/2),(-1/2,0),(4,\infty)\) and the minus roots in \((-2,-1),(0,1),(4,\infty)\).
Each list exhausts the degree and excludes all integer divisors of four.
The monic cubics are irreducible by the rational root test.
For the exterior trace \(t\) the field \(\mathbb Q(t)\) is totally real, and the images of \(t^2-4\) under the two interior embeddings are negative.
It cannot be a square there.
A root \(x\) of \(X^2-tX+1\) recovers \(t=x+x^{-1}\), hence has degree six by the tower law.

Only the pair over the trace above four has a member of modulus greater than one.
Transitivity sends each chosen representative in turn to that member and preserves inverse pairing.
The other two images have modulus one.
Taking absolute values in a torsion relation forces the selected exponent to vanish, so all three vanish.
This excludes torsion and separates all 27 signed products by taking differences of exponent vectors.
The exterior root exceeds \(2+\sqrt3\), so the total logarithmic measure exceeds \(\log(2+\sqrt3)\).
In both families all readings are nonzero, and the two independent evaluation rows at the same observed eigenvalue force the simple root test to fail.

### Use of the integrality criterion

I checked the selected v18 decision and the portions of R3422 and R3427 covering (1).
The v18 body through its final sentence with one terminal line break matches the preassessment SHA-256 recorded in both findings.
I used this reviewed input only for the full prefix with \(d=2s\), \(g=s\) and \(j=0\) in v18.
In the notation of v18 the circle bound \(A=O_M(\sqrt d\log d)\) uses the discriminant of the original polynomial.
For a denominator prime \(p\) the quantity \(R_q\) is the absolute resultant of the primitive integral multiple with \(\Phi_{2q}\).
For tested primes \(q\ne p\) in \((s/3,s]\), the bound \(v_p(R_q)\ge q-1-A/\log 2>0\) forces a common root.
The orders are \(2q\) at odd denominator primes \(p\) and \(q\) at two.
If \(\log p\le d^{2/3}\), only \(O(d^{43/60}/\log d)\) of those primes can divide \(\prod_{i=1}^{\lceil d^{1/40}\rceil}(p^i-1)\).
The other tested primes in that interval require distinct factors of degree greater than \(d^{1/40}\), exhausting the available degree since the full prefix includes \(\gg s/\log s\) primes there.
For a remaining prime, odd divisor inversion has relative error \(O_M(d^{-1/6}\log^3 d)\) uniformly up to \(s\).
All \(s\) primitive factors would then require at least \(2s\) nonzero roots with multiplicity against the available \(2s-2\), including the even multiplicity at minus one.
This is the applicable part of the earlier argument.

Condition (6) and rationality of the first \(s+1\) signed readings give the required rational coefficients before the test is applied.
The measure is \(\log|c|+\sum_x\log\max(1,|x|)\) for leading coefficient \(c\), here one, with multiplicities and a fixed ceiling.
The remaining assumptions give a monic reciprocal polynomial of sufficiently large even degree with absolute discriminant at least one and no torsion root.
Factoring each \(x^{2j}-1\) and cancelling its nonzero factor \(x^j-1\) gives the v18 positive binomial product exactly as \(r_{2j}/r_j\).
This verifies both implications with data potentially through \(2s\).
Avoidance of the exceptional locus for strict records and a uniform positive lower bound on measure remain outside this conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C910 v20 comparison](../../claims/Yin_C_G0910_v20.md#origin) | I checked the two interpretations of genericity and the scope of the comparison with Graham. |
| [Finding](#finding) | [C910 v20 statement](../../claims/Yin_C_G0910_v20.md#statement) | I checked both spaces, all competitors, the exact counts, sharp lengths and scope of the exceptions. |
| [Finding](#finding) | [Primitive groups](../../claims/Yin_C_G0910_v20.md#groups) | I checked the signs, trace coordinates, disjointness and integrality of the observation polynomials. |
| [Finding](#finding) | [Finite algebra](../../claims/Yin_C_G0910_v20.md#algebra) | I checked every specialization, algebraicity, freeness, the exact generic count and low dimensions. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0910_v20.md#separation) | I checked the formal branches, poles, signs, discriminant, field of definition and rational recovery. |
| [Finding](#finding) | [Quartics](../../claims/Yin_C_G0910_v20.md#exceptions) | I checked six resultants, absence of torsion and the complete subset product certificate. |
| [Finding](#finding) | [Sextics](../../claims/Yin_C_G0910_v20.md#reciprocal) | I checked the four resultants, intervals, irreducibility and independence modulo torsion. |
| [Finding](#finding) | [Integral competitors](../../claims/Yin_C_G0910_v20.md#application) | I checked rationality, the exact ratios and all hypotheses of the full prefix test. |
| [Finding](#finding) | [C910 v18 statement](../../claims/Yin_C_G0910_v18.md#statement) | I used the total logarithmic normalization and (1) with no prescribed integral coefficients. |
| [Finding](#finding) | [C910 v18 circle bound](../../claims/Yin_C_G0910_v18.md#circle) | I checked the role of the original discriminant and fixed measure ceiling. |
| [Finding](#finding) | [C910 v18 orders](../../claims/Yin_C_G0910_v18.md#orders) | I checked the primitive products and the capacity at a denominator prime. |
| [Finding](#finding) | [C910 v18 smaller primes](../../claims/Yin_C_G0910_v18.md#small) | I checked the order and degree argument for the full prefix. |
| [Finding](#finding) | [C910 v18 inversion](../../claims/Yin_C_G0910_v18.md#prefix) | I checked the uniform error and the contradiction at half the degree. |
| [Finding](#finding) | [C910 v18 decision](../../claims/Yin_C_G0910_v18.md#decision-integer-products-detect-denominators) | I verified the selection of (1) and the evidence for that input. |
| [Finding](#finding) | [R3422](Yin_R_G3422_v1.md#finding) | I checked the reviewed v18 body and coverage through the full prefix argument. |
| [Finding](#finding) | [R3427](Yin_R_G3427_v1.md#finding) | I checked the matching v18 input and independent coverage of (1). |
| [Finding](#finding) | [C910 v19 statement](../../claims/Yin_C_G0910_v19.md#statement) | I compared the earlier positive binomial readings and their recovery condition. |
| [Finding](#finding) | [C910 v19 products](../../claims/Yin_C_G0910_v19.md#products) | I compared trace integrality and the earlier indexing by even orders. |
| [Finding](#finding) | [C910 v19 algebra](../../claims/Yin_C_G0910_v19.md#algebra) | I checked the adaptation of homogeneous reduction and the formal construction. |
| [Finding](#finding) | [C910 v19 separation](../../claims/Yin_C_G0910_v19.md#separation) | I compared the derivative of the squared reading with the unsquared value in v20. |
| [Finding](#finding) | [C910 v19 decision](../../claims/Yin_C_G0910_v19.md#decision-algebraicity-and-generic-recovery) | I checked the scope of the earlier method for attribution. |
| [Finding](#finding) | [HL04](../literature/HL04/readme.md#recovery) | I checked arXiv v4, (1.1), Conjectures 1.2 and 1.3, the proof conditions on pp. 9–10 and the quartic remark on p. 11. |
| [Finding](#finding) | [Gra26](../literature/Gra26/readme.md#recovery) | I compared Theorem 1 and the overview on pp. 1–2 for reciprocal polynomials. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the factorization by exact orders and primitive degrees on pp. 3 and 6–7. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and root orbit uses of Theorem 3.10 and Remark 3.14. |
| [Finding](#finding) | [Mil22 symmetry](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 over the integers for specialization of the subset product polynomial. |
