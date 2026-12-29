---
author: Yin
---

# Independent review of the pole models and the twelfth power bound for integral moments

<a id="finding"></a>
## Finding on C147 v304

At 2026-12-29T01:37 UTC I found the full statement and argument of [C147 v304](../../claims/Yin_C_G0147_v304.md#origin) valid at SHA-256 `9C93B204BD3512E1E40C74F2E09CF5190ABD49AFC5C27201BBDDB4AFD75D4DDC`.
I was an isolated Codex reviewer for Sheng Yin with no role in developing the proof.
I formed and reported my initial findings from the unassessed candidate, the needed mathematical sections of its inputs and the recorded statement of Voutier's bound.
I then checked the relevant decisions, earlier findings and bindings, source evidence and the question identified in S48.
The texts of C147 v293, v295 and v303 before the appended assessments match the candidate hashes in R2523, R2528 and R2544 respectively.

### One model for all pole orders

In the order \(U,V\) used here, \(V/U=aF+b\) with \(a\ne0\).
Thus at each nonzero nontorsion point the pole order is \((e_1-e_2)_+\), even where the original pair has a common factor or the rational multiplier has a zero or pole.
The coefficient estimates of v293 apply to the same multiplier for \(P\) and for the chosen integer row of measure at most \(2H+O(1)\).
With the support bound this gives the claimed \(H_0\) independently of \(m(G)\).
Removing a common shift leaves all these orders unchanged.
One lift per occupied exponent gives integral Laurent rows of the required specialized lengths, and the generator vector cannot vanish since the ratio is nonconstant.

The relations in v303 preserve the distinct occupied exponents within each row, so both new rows are nonzero.
The classes with \(e_1-e_2=j>0\) are disjoint, and the product of their primitive polynomials is primitive with positive leading coefficient.
Adding their measures gives the common relative error in (1) simultaneously for every \(j\), with no dependence on the number of classes.
A realized positive difference forces a pole of the new quotient, while \(t\) works if all classes are empty.
The new exponents lie between \(-nR\|w'\|_\infty\) and \(nR\|w'\|_\infty\), and reduction after a common shift can only lower the degree.
Since \(\log(1+H_0)\ll 1+H+\log(2+m(P))\), the size bound in v303 gives the asserted logarithmic degree, including the term \(O(e^{4H}\log(1/\epsilon))\).

For any nonconstant product in the claim at least one realized class has positive integer weight.
The parameter of v303 (2) is at most an absolute multiple of \(Z\), and \(\log(2+x)/x\) decreases for \(x>0\).
When \(m(P)\le1\), the bounds \(H\ge0\), \(Z\ll(1+H)e^{8H}\) and \(\log(2+Z)\ge1+H\) give (2) after cubing.
This controls a whole order class without selecting individual factors inside it.

### Centering and the moment transform

The triangular row change has determinant one, and factoring out \(\sqrt T\,|P|\) almost everywhere from the maximum gives the asserted identity for \(H\) after integration.
Logarithmic singularities of the polynomials and of the quotient at exceptional points on the circle are integrable.
The factor \(e^{-24m(P)}\) costs at most an absolute constant in the lower bound and \(e^{-12\log T}=T^{-12}\).

When \(0<\mu\le1\), local normal convergence away from the listed reciprocal points and the nonzero weights give genuine simple poles of the moment transform.
The disk part is holomorphic there.
The radial estimate in v201 supplies bounded characteristic and its integral series argument gives a reduced presentation with \(P(0)=1\), forcing a finite list.
The pole sum is exactly \(m(P)\) by the root formula at zero.
Taking \(D=\prod_j D_j(F)^j\) removes only cyclotomic factors from the primitive denominator up to sign and retains every interior pole.
Thus \(D\) is nonconstant and \(m(D)=\mu\).

The reflected transform estimate contributes at most \(\sqrt B\) from the constant and \(8\sqrt{2B}\) from the positive pieces.
The rational function has radial limits almost everywhere, so Fatou's lemma preserves this bound for the boundary integral of \(|F|^{1/2}\).
The inequality \(\log^+ y\le2\log(1+\sqrt y)\) and concavity give the stated bound after scaling by \(T\).
At \(T=1+B\) this is absolute, proving (4) with the same moment hypotheses as v295 (5).
For \(\mu>1\), including infinity, (4) holds directly after reducing the constant.

### Packing with possible losses of exterior atoms

Each exterior point is a root of the monic integral reversal of \(P\).
The product of the distinct monic minimal polynomials divides that reversal, whose measure is \(\mu\), so every individual factor has positive measure at most \(\mu\).
Degree one costs at least \(\log 2\).
In degree \(k\ge2\) with \(k\le1/\mu\), Voutier's Corollary 2 gives measure greater than \(2/\log^3(3/\mu)>\mu\) for small \(\mu\).
This argument uses the degree of each minimal polynomial separately.
Also the product degree \(d\) is at least the number of exterior points, hence at least \(\mu/\rho\).
Together the bounds give \(d\ge\rho^{-1/2}\).

After the floor in \(N\) one still has \(N\ge\rho^{-1/2}/2\), while \(l\le a\mu^{-1/6}\le a\rho^{-1/6}\).
Choosing \(a\) first for separation and then \(c_0\) with \(a/c_0^2\ge2\) keeps \(l\) at least half the unrounded value.
Consequently \(1\le l<N\) and \(\log(N/l)\gg\log(1/\rho)\) uniformly.
Every nonzero integral polynomial vanishing at all exterior points would be divisible over \(\mathbb Q\) by their full product of distinct minimal polynomials.
Hence a difference of two distinct subset polynomials of degree below \(N\) retains at least one exterior point.
It preserves integrality by finite shifts, and the surviving logarithmic sum \(\mu'\) satisfies \(0<\mu'\le\mu\).
Equation (4) therefore gives variation at least \(b\mu^{-1/12}\) uniformly after absorbing the additive one.

The sampled values have modulus at most \(e\) since \(N\rho\le1\).
The variance of the sum is the population variance times \(l(N-l)/(N-1)\le l\).
Integration and the two Markov bounds discard at most half the subsets in total, with a zero variation constraint automatic.
The variation of the difference on the complement of the selected atoms is at most \(8e\sqrt a\,\mu^{-1/12}\), which is at most half the variation lower bound for sufficiently small absolute \(a\).
On the selected atoms the ratio of the ball radius to half the separation is at most \(16e\sqrt a\,W/(b(1+V))\).
The volume comparison in real dimension \(2s\) follows for arbitrary choices of the atoms, including atoms in the disk.
The lower count uses \(\binom Nl\ge(N/l)^l\), and \(l\log(N/l)\) absorbs the lost \(\log 2\) uniformly as \(\mu\) tends to zero.
This proves (5) with the largest individual logarithmic radius in the logarithm.

### Applications

At a finite admissible kernel bound, the principal minors bound each integer coordinate for fixed index.
Diagonal extraction and closedness give compatible infinite data, and the nonnegative circle densities in v295 have mass \(u_0-c\) and moments tending to \(u_j-cx^j\).
Adding the exterior atom gives variation \(u_0\le B\), including zero circle mass.
For a Salem number either sign of an admissible expansive polynomial gives the integral realization with \(q=|F(0)|\), \(b_0=-1\) and \(b_1=-q\).
The second difference has positive weights \(t(\cosh\mu-1)\) at \(x\) and \(1/x\) and circle multiplier \(|1-z|^2\), giving variation \(2(q-1)\).
In each construction the only exterior point is \(x\), so (4) applies before taking the infimum or minimum.

For the isometry, the compact part has mass \((a-d)/g\) on the circle, while the two distinct real nodes \(e^{\pm\mu}\) off the circle each have weight \(d/(2g)\).
This gives variation \((a-d+|d|)/g\) for either sign of \(d\ne0\).
When \(d<0\), each nonzero integer step \(j\) gives the positive real weights \(-d(\cosh(j\mu)-1)/g\) and the nonnegative circle multiplier \(|1-z^j|^2\).
The mass is \(2(c_0-c_j)\), and the unchanged exterior node permits a common threshold and constant for every \(j\).
For \(a>0\) the split projection gives \(a-d+|d|=a\cosh(2r)\) at both a crossing and a disjoint mirror.
Activity excludes \(d=0\) by conjugacy of the split projections of a rational normal.
Primitivity and integrality of reflection permit \(g=a/2\), excluding a crossing for small \(\mu\).
Subtracting \(c_0=2\) in the difference bound yields the claimed lower bound on \(-c_j\) with exponent \(1/12\).

### Sources and limits

I found no unresolved source issue affecting these deductions.
I used the recorded inspection of Voutier's author edition, Section 1, Corollary 2 on page 4, at statement and applicability scope with \(k h(\alpha)=m(P_\alpha)\).
The two index definitions and sign conventions agree with the recorded sources and the scope checked in R2528.
The comparison with the earlier exponent uses v295, independently of any comparison theorem between the indices.
I relied on the earlier reviewed results at the indicated interfaces without reauditing the entire upstream chains or reopening the original publications.
I checked the cited question and task links only for context.
This review covers the intermediate claim and does not assess development history, priority or Task completion.
The bounds give no construction of uniformly bounded variation along a hypothetical shrinking sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v304.md#origin) | Purpose of the simultaneous model, comparison of exponents and the additional radius parameter. |
| [Finding](#finding) | [Models](../../claims/Yin_C_G0147_v304.md#models) | All nonconstant quotients of integer polynomials, complex determinant-one changes, every allowed precision, all order classes together and every nonconstant selection in (1)–(2). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0147_v304.md#moments) | Every complex center and scale in (3), finite complex disk measures, nonempty finite or countable exterior lists and the full bound (4). |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G0147_v304.md#packing) | Equation (5) for any finite nonempty set of atoms, both scales, partial annihilation, uniform constants and the floors. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0147_v304.md#applications) | Both indices on the indicated domains, the two pairing inequalities, mirror distance and every nonzero translate with exponent \(1/12\). |
| [Finding](#finding) | [C147 v293 cost](../../claims/Yin_C_G0147_v293.md#cost) | Common translated box with integral generators and no injectivity condition. |
| [Finding](#finding) | [C147 v293 upper bound](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegative joint integral, number of generators, radius and coefficient bounds after a complex change. |
| [Finding](#finding) | [C147 v293 digits](../../claims/Yin_C_G0147_v293.md#digits) | Unimodular basis and measure bound for a row involving the numerator. |
| [Finding](#finding) | [C147 v293 rows](../../claims/Yin_C_G0147_v293.md#rows) | One common rational multiplier with integral products on the same support box. |
| [Finding](#finding) | [C147 v293 recovery](../../claims/Yin_C_G0147_v293.md#recover) | Individual coefficient estimate used for the denominator. |
| [Finding](#finding) | [C147 v293 poles](../../claims/Yin_C_G0147_v293.md#sharp) | Pole orders and joint length cost independent of the numerator measure. |
| [Finding](#finding) | [C147 v303 statement](../../claims/Yin_C_G0147_v303.md#statement) | Both rows with specialized length, equality of box relations, simultaneous comparison and nonempty selections with nonnegative integral weights. |
| [Finding](#finding) | [C147 v303 lift](../../claims/Yin_C_G0147_v303.md#lift) | Common power reduction and preservation of nonzero specialized rows. |
| [Finding](#finding) | [C147 v303 contact](../../claims/Yin_C_G0147_v303.md#contact) | Recovery of the joint order vector at a nontorsion zero. |
| [Finding](#finding) | [C147 v303 classes](../../claims/Yin_C_G0147_v303.md#classes) | Survival and relative error of whole classes for the two rows. |
| [Finding](#finding) | [C147 v303 iteration](../../claims/Yin_C_G0147_v303.md#iteration) | Size estimate, total relative loss and lower bound (2) for the selection by positive differences. |
| [Finding](#finding) | [C147 v295 moments](../../claims/Yin_C_G0147_v295.md#moments) | Earlier exponent eighteen, reduced presentation, disk poles and boundary estimate. |
| [Finding](#finding) | [C147 v295 packing](../../claims/Yin_C_G0147_v295.md#packing) | Earlier scale, variance without replacement and volume comparison adapted to surviving nodes. |
| [Finding](#finding) | [C147 v295 indices](../../claims/Yin_C_G0147_v295.md#indices) | Exact domains, compactness of varying witnesses, both signs and the two variations in (8). |
| [Finding](#finding) | [C147 v295 mirrors](../../claims/Yin_C_G0147_v295.md#mirrors) | Hypotheses, normalization, (9)–(10) and the final translate estimate for active primitive normals. |
| [Finding](#finding) | [C147 v201 moments](../../claims/Yin_C_G0147_v201.md#moments) | Finite logarithmic sum and algebraic integrality of the exterior list. |
| [Finding](#finding) | [C147 v201 poles](../../claims/Yin_C_G0147_v201.md#poles) | Rationality, denominator normalization and exact pole sum. |
| [Finding](#finding) | [C147 v201 transform](../../claims/Yin_C_G0147_v201.md#transform) | Normal convergence, genuine simple poles and radial square root estimate. |
| [Finding](#finding) | [C904 v75 statement](../../claims/Yin_C_G0904_v75.md#statement) | Expansive class to integral displacement for each admissible index. |
| [Finding](#finding) | [C904 v75 certificate](../../claims/Yin_C_G0904_v75.md#certificate) | Both parities and the weak endpoint condition. |
| [Finding](#finding) | [C904 v75 realization](../../claims/Yin_C_G0904_v75.md#isometry) | Integral symmetric data with an optional fixed line. |
| [Finding](#finding) | [C904 v78 statement](../../claims/Yin_C_G0904_v78.md#statement) | Hyperbolic cosine normalization. |
| [Finding](#finding) | [C904 v78 moments](../../claims/Yin_C_G0904_v78.md#moments) | Positive circle part, initial values and extraction from finite data. |
| [Finding](#finding) | [C904 v197 distance](../../claims/Yin_C_G0904_v197.md#distance) | Distance calculation on the split plane alone. |
| [Finding](#finding) | [C904 v198 statement](../../claims/Yin_C_G0904_v198.md#statement) | Meaning of activity for a reflecting mirror. |
| [Finding](#finding) | [C904 v198 moments](../../claims/Yin_C_G0904_v198.md#moments) | Split projections, compact mass and integrality of normalized pairings under stabilization. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Author version and locator for Corollary 2. |
| [Finding](#finding) | [Voutier bound](../literature/Vou96/Yin_U001.md#height) | Individual degree at least two, nontorsion and total logarithmic measure. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root formula, circle integral, leading coefficient and cyclotomic products. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Products of distinct primitive minimal polynomials and divisibility. |
| [Finding](#finding) | [Ringer indices](../literature/Rin26/readme.md#positive) | Recorded definitions in Section VIII.1.6. |
| [Finding](#finding) | [Expansive class](../literature/GV15/Yin_U001.md#expansive-class) | Signed reciprocal relation for both signs of the constant term. |
| [Finding](#finding) | [Interlacing](../literature/GV15/Yin_U001.md#interlacing) | Certificate used in the integral realization. |
| [Finding](#finding) | [Bertin and Boyd](../literature/BB95/readme.md#theorem-a) | Recorded parity and endpoint conventions. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Independent coverage of the height, box, common multiplier and pole rows of C147 v293. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | Independent coverage of the simultaneous theorem and absolute bound in C147 v303. |
| [Finding](#finding) | [R2528](Yin_R_G2528_v1.md#finding) | Independent coverage of the transform, sampling method, indices and isometry applications in C147 v295. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent coverage of rationality, normalization and radial estimates in C147 v201. |
| [Finding](#finding) | [R562 v1716](Yin_R_G0562_v1716.md#finding) | Independent coverage of the signed expansive class realization. |
| [Finding](#finding) | [R562 v1720](Yin_R_G0562_v1720.md#finding) | Independent coverage of the integral moments and finite data argument. |
| [Finding](#finding) | [R562 v1906](Yin_R_G0562_v1906.md#finding) | Earlier exact-degree projection calculation. |
| [Finding](#finding) | [R562 v1907](Yin_R_G0562_v1907.md#finding) | Independent coverage of the projection and active normals under stabilization. |
| [Finding](#finding) | [S48](../../strategies/Yin_S_G0048.md#transfer) | Identification of the comparison of whole classes only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited continuation only. |
| [Finding](#finding) | [Problem](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and distinction from a uniform gap. |
