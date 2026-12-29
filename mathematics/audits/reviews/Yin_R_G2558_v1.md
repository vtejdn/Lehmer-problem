---
author: Yin
---

# Independent review of the cost of powers of a prescribed denominator

<a id="finding"></a>
## Finding on C147 v314

At 2026-12-29T02:32 UTC I found that [C147 v314](../../claims/Yin_C_G0147_v314.md#statement) proves (1)–(5) and the stated consequences for both infima.
The unassessed candidate had SHA-256 `5F4B55DF925E7D0C29BB73292C920A329A9965DDF0FA1FCEF55FF1CA99210498`.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my initial findings from the candidate and the necessary mathematical passages in its cited Claims before consulting assessments, prior reviews, source evidence or the question in S48.
I received no development discussion, draft or author defense.

### The common comparison

Fix any nonconstant \(P=P_+\), positive integer \(r\), admissible column \(Y\), determinant-one complex matrix \(M\) and \(0<\epsilon\le1/2\).
Powering preserves primitivity and Haar probability, while all extra monomial and cyclotomic factors have measure zero.
Thus \(m(F)=\mu\) by the content hypothesis.
The nonconstant prescribed part and coprimality rule out proportional entries, so the presentation in v312 applies with \(L=\mu\).
Its \(J\) can be taken at least \(1+H\) since \(H\ge0\).
The common representative for each position preserves \(W=aX\) even at positions cancelled in \(W\).
Removing a common shift merely permutes the residue classes and contributes a Laurent unit.

Every nonempty part has logarithmic length at most \(J\) and diameter at most \(2\sqrt n R\).
The comparison in v311 uses dimension \(n+1\), diameter \(10\sqrt n R\), logarithmic length bound \(J_*=O(J+\log(2/\epsilon))\) and precision \(\epsilon/(100J_*)\) in v308.
These bounds still cover the enlarged list regardless of \(r\).
The radius formula gives (2) and allows \(R_*\ge4\sqrt n R\).
Every kernel vector of the extended map has last coordinate zero, so the selected lattice is \(\Lambda\oplus0\).
Width zero in the free coordinate descends to each factor up to a monomial.
The coefficient lists and the height comparison hold for every new vector with the prescribed short zero relations.
The separate interpolation of small nonzero values in v311 is unnecessary here.

### Orders before and after projection

The denominator gcd in each quotient defining \(T\) or \(B\) divides its numerator by the row identity, applied separately on each class for \(B\).
Both quotients divide \(W^\Lambda\), since a common divisor of the parts divides their sum.
For each positive measure irreducible in an image of the list, v308 identifies a unique parent with identical order vector, and that irreducible occurs simply in the image of the parent.
Hence orders in the images of both quotients are computed by the corresponding differences of minima on the list.
Every positive measure parent has at least one such image factor by (3) of v308 and additivity.
This last direction is needed to infer equality of orders on the quotient from equality at \(w\).

At an integer prime the minimum over the parts is the valuation of the full content because the coefficient positions are disjoint.
At a nonzero nontorsion \(\alpha\), all the parts vanish to order at least \(s\) exactly when all the rotations do, for every integer \(s\ge0\).
Indeed the Fourier matrix on the \(r\) classes is invertible, with empty classes contributing zero polynomials.
The change \(t\mapsto\zeta t\) preserves the local order at the corresponding point.
At each \(\zeta\alpha\) the minimum for the two full entries is the order of the common multiplier, since \(E\) is unimodular and the original pair has no common nonzero root.
The order for \(W\) adds the same \(\operatorname{ord}_\alpha P_r\) at every point of the orbit.
Subtracting minima thus gives precisely the full-row difference, including repeated roots and \(r=1\).

An irreducible primitive univariate factor with a nonzero nontorsion root has positive measure by Voutier's Corollary 2 in degree at least two and by the integer end coefficients in degree one.
This uses the rank one argument of v306, whose numerical estimate (6) already assumes positivity.
Every primitive irreducible with a torsion root divides some \(t^l-1\) and has measure zero.
Thus the order equalities at \(w\) cover every positive measure parent of either quotient.
Applying the same order property at \(w'\) gives (4) and identifies the nontorsion part of its right side with that of the actual reduced denominator.
No equality of specialized gcds at torsion points is required.

### The character and the index

The character \(u\mapsto\zeta^{w\cdot u}\) descends to \(\Gamma\), and every nonempty part is an eigenvector.
Gauss's lemma allows passage from integral gcds to rational gcds by inverting integer constants.
Over the cyclotomic field, a common nonunit of a rationally coprime list would give by conjugate multiplication a rational divisor of a positive power of each member.
The complementary products are rational, and a direction of positive width stays positive in the product of conjugates.
An irreducible divisor of this product contradicts rational coprimality.
Consequently the action takes both gcds for \(B\) to associates.
A finite nonempty support has no nonzero translational period, so the accompanying units are scalars.
All exponent differences of \(B\) therefore map into \(r\mathbb Z\).

Additivity of width along each projected difference bounds its length by the diameter of \(W^\Lambda\).
Reverse rounding leaves a component parallel to the selected span of length at most \(R_*/4\), perpendicular to a component of length at most \(R_*/2\).
The lifts and all required short kernel vectors thus generate \(S\) with lengths at most \(R_*\).
In rank \(d\) an independent selection spans a sublattice of \(S\) with covolume at most \(R_*^d\), and the saturated lattice has covolume at least one by its Gram determinant.
The image modulo \(r\) of \(\bar S\) is a quotient of \(\bar S/S\) and a subgroup of \(\mathbb Z/r\mathbb Z\).
Its order \(q\) divides both \(I\) and \(r\), giving integrality of \((q/r)w\) there, also for the trivial image.
With \(k=e^{4H}\ge1\), (2) gives
\[
 n\log R_*\ll k\big(\log(2k)+k+\log(k^2+\mu)+\log(1/\epsilon)\big)
 \ll k^2+k\log((2+\mu)/\epsilon).
\]
This proves the claimed absolute bound independently of the original degree.

Saturation permits extension in an integral basis, and any short vector outside \(\bar S\) has a nonzero free coordinate in that basis.
Taking distinct positive powers of one integer for the free values turns each forbidden equation into a nonzero polynomial equation, leaving a simultaneous choice.
In full rank the restriction itself suffices, and the empty basis gives the stated index convention in rank zero.
Since \(\Lambda\) is generated by short kernel vectors, the extension induces a map on \(\Gamma\).
Subtracting one fixed exponent of \(B\) shows that the two maps give the same coefficient sums at exponents \(rj\) and \(qj\) respectively, even if some terms coincide.
This gives the same nonzero \(b\) up to the two monomial shifts.
Powering is unramified at nonzero points and preserves and reflects torsion, so the primitive positive leading coefficient convention gives \((b(t^r))_+=b_+(t^r)\).
Equality with \(P(t^r)\) forces \(b_+=P\) and hence gives \(P_q\) at the new vector.

The new column is integral and coprime by division by its actual gcd and unimodularity.
The coefficient lists preserve the contents of \(W\) and both entries, hence the gcd content and the denominator content after division.
The comparison of reduced heights at \(ME^{-1}\) applies since the original value is \(H\le J\).
Right multiplication by \(E^{-1}\) permutes all determinant-one matrices, giving the second comparison for the same column.

### The two infima

For \(q\mid r\), substitution by \(t^{r/q}\) carries \(P_q\) to \(P_r\) and preserves coprimality, content and each transformed height.
Thus \(f(r)\le f(q)\) for \(q\mid r\).
Approximating \(f(r)\) within \(\epsilon/2\) by a column and matrix gives \(H\le f(1)+\epsilon/2\le H_0+1\), with the identity for the ordinary cost.
Equation (1) at half tolerance produces \(q\mid r\) with \(q\le B_0\) and \(f(q)\le f(r)+\epsilon\).
Since \(q\mid\gcd(r,L_0)\mid r\), this proves the first inequality pair in (5).
Taking the infimum over \(r\) in the bound for the finite minimum proves the second without assuming attainment.
Once the least prime divisor exceeds \(B_0\), the gcd is one, proving the limit for fixed \(P\).
Splitting any desired tolerance between (5) and the finitely many applications of v312 gives approximation over all powers.
For each fixed denominator v312 allows its own upper bound from the column \((1,P_q)^{\mathsf T}\), and the matrix parameter for the second cost remains continuous and bounded.
These conclusions leave open strict improvement at a particular power and uniform boundedness on shrinking records.

### Sources and limits

I checked the cited decisions, prior independent findings and relevant bindings for the five earlier C147 versions below.
Their texts before assessment history with one final newline matched the respective reviewed SHA-256 values.
I used those findings for unchanged inputs while checking their applications here.
I found the recorded inspections of Hungerford and Voutier adequate for the stated uses.
I did not reopen the original publications, re-audit all transitive proofs or perform formal verification.
The strategy and Task references identify the question and its scope only.
This review covers the intermediate claim and makes no finding on priority, development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v314.md#origin) | Rotation of the prescribed part, possible common factor and question about powers. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v314.md#statement) | All polynomials, columns, powers, matrices and tolerances in (1), with one divisor and column for both heights. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0147_v314.md#comparison) | Shared representatives, all nonempty parts, the free variable and uniform radius (2). |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0147_v314.md#residues) | Divisibility, Fourier inversion, integer primes, both directions of the order comparison and (3)–(4). |
| [Finding](#finding) | [Invariance](../../claims/Yin_C_G0147_v314.md#invariance) | Character action, scalar extension of gcds and congruence of exponent differences. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0147_v314.md#index) | Lift lengths, saturation, index and divisor, extension, denominator, content and both height comparisons. |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0147_v314.md#costs) | Divisibility, (5), limit and finite approximation for either infimum. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0147_v312.md#statement) | Primitive nontorsion part, coprime pairs, content, probability arclength and unrestricted matrix infimum. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0147_v312.md#presentation) | Common multiplier and adapted basis with the three required length bounds at \(L=\mu\). |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0147_v312.md#optimization) | Both costs and approximation for a fixed prescribed denominator with arbitrary cyclotomic factors. |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G0147_v311.md#statement) | Independence, support, reduced columns, tolerance and the height condition in (2). |
| [Finding](#finding) | [Matrices](../../claims/Yin_C_G0147_v311.md#matrices) | Norm bound for the rounding comparison on the unreduced rows. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0147_v311.md#comparison) | Extended map, precision, full contents, reduction and uniform comparison from short zero relations alone. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0147_v308.md#statement) | Radius, list size, survival, simplicity, order vectors including integer primes and simultaneous maps. |
| [Finding](#finding) | [Short relations](../../claims/Yin_C_G0147_v308.md#greedy) | Saturation, agreement of supports, reverse rounding and generation by short vectors. |
| [Finding](#finding) | [Relative comparison](../../claims/Yin_C_G0147_v308.md#relative) | Positive image factors and preservation of order vectors through the common quotient. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0147_v307.md#lattice) | Basis extension for the saturated subgroup. |
| [Finding](#finding) | [Injections](../../claims/Yin_C_G0147_v307.md#injective) | Haar probability, content and coprimality under positive powers. |
| [Finding](#finding) | [Univariate factors](../../claims/Yin_C_G0147_v306.md#lower) | Rank one argument identifying positive measure at nonzero nontorsion roots. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Hungerford, Lemma III.6.11, pp. 162–163, applied to primitive products, rational factors and content after monomial shifts. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Author version v1, Section 1, Corollary 2, positive total logarithmic measure in degree at least two. |
| [Finding](#finding) | [R2549](Yin_R_G2549_v1.md#finding) | Independent coverage of the rank one argument of v306. |
| [Finding](#finding) | [R2551](Yin_R_G2551_v1.md#finding) | Independent coverage of power substitutions and the lattice basis argument in v307. |
| [Finding](#finding) | [R2552](Yin_R_G2552_v1.md#finding) | Independent coverage of the finite test and the projected lattice estimates in v308. |
| [Finding](#finding) | [R2555](Yin_R_G2555_v1.md#finding) | Independent coverage of the comparison of reduced heights in v311. |
| [Finding](#finding) | [R2556](Yin_R_G2556_v1.md#finding) | Independent coverage of the presentation and fixed denominator approximation in v312. |
| [Finding](#finding) | [Power question](../../strategies/Yin_S_G0048.md#fibers) | Scope of the question about possible decrease of the joint height only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the individual continuation only. |
| [Finding](#finding) | [Lehmer's problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and scope of the unrestricted question only. |
