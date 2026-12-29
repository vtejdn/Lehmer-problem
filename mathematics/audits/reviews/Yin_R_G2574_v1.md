---
author: Yin
---

# Independent review of parity changes in integral trace polynomials

<a id="finding"></a>
## Finding on the exchange and the finite tests

I found the statements and proofs of [C965 v1](../../claims/Yin_C_G0965_v1.md#exchange) valid at their stated scopes.
The rational factorization argument and the test for arbitrary positive real weights have different hypotheses.
Only the latter requires real nodes for its interpolation bound.
Neither the two exclusions nor the measure comparison resolves the unrestricted gap.

I completed this review at 2026-12-29T04:01 UTC as an isolated Codex reviewer for Sheng Yin, the human record author.
I took no part in developing the proof.
I read the assigned text and necessary mathematical passages and reported my initial findings before consulting prior assessments or review conclusions.
I received no development discussion, draft or author defense.
The initial SHA-256 was `59103CADBEB5BACD0CBFA98D8DAADEC070BE5905C267DF54C9DF2547D91AF52F`.
This finding covers the final text with SHA-256 `58F142011C96C928EE6CB327EA3C93A4F24BAB3F2B53D6108557C87119105F9D` before the addition of a decision.
Restoring the original last sentence alone reproduced the initial digest.
The revised question correctly asks whether assuming a sequence of shrinking records could force a contradiction to the factor bound.
It asserts no such construction.

### Exchange and comparison

The earlier Salem construction has grade \(g\) for an input of degree \(2g\).
Here each monic trace of degree \(g\) lifts to degree \(2g\).
For a strict record below the logarithm of the plastic number, additivity rules out reducibility and Smyth's theorem gives reciprocity.
Let \(\alpha\) be a root of this record and \(j\) a positive integer.
For \(L=\mathbb Q(\alpha^j)\) and \(K=\mathbb Q(\alpha)\), all extensions of an embedding of \(L\) agree on the modulus of \(\alpha\).
Thus the unit \(\gamma=N_{K/L}\alpha\) has total log measure \(\mu/[L:\mathbb Q(\gamma)]>0\), excluding \(L\ne K\) by strict descent in degree.
In particular opposite roots would collide on squaring.
A common zero of \(T,T^\dagger\) would yield such roots by lifting the two opposite traces, including the case of trace zero.
The recurrence for \(z^j+z^{-j}\) gives a monic integral trace basis with constant element one.

At \(it\) the coefficient multipliers after removing \(i^g\) are \(1,-is\) according to index parity.
Hence a common zero \(it\) of \(F,F^\dagger\) would give \(E(t)=O(t)=0\).
For rational \(s>0\) the transformation is invertible over \(\mathbb Q\).
In \(GG^\dagger=FF^\dagger\) a self-paired irreducible cannot occur by coprimality.
For each remaining pair, any split of its total multiplicity is realized by applying the dagger to the requisite copies.
The same operation undoes that choice, and monic rational factors of an integral monic polynomial are integral.
At \(s=1\) the inverse transformation preserves integrality as well.

The rotation \(z\mapsto-z\) exchanges each lift with its dagger lift.
The two log integrals per trace therefore agree, which accounts for the factor \(1/2\) in \(\Delta\).
A nonzero lift has only integrable logarithmic singularities even at the endpoints of the trace interval.
For an integral output, each positive factor costs at least \(\mu\) in degree \(2g\) and strictly more in lower degree.
Counting multiplicities proves the stated inequality for \(k\ge1\).
A zero-measure output lies outside that test.

In the quadratic example the changed product is \(x^2-3x+2\), giving the asserted \(U\).
The distances of either original trace root to \(2,-2\) are \(2,2\sqrt2\).
The identity for \(u+u^{-1}\) applies separately to every quadratic \(z^2-wz+1\), without other hypotheses on the family in C948.
Doubling the common inverse hyperbolic cosine gives \(\cosh m(T^\sharp)=(1+2\sqrt2)/2\).
Only the larger new root exceeds the trace interval, giving \((3+\sqrt{17})/4\) strictly between one and that value.

### Real weights and the two examples

For \(T_4,T_5\) at \(s=1\) the reductions of \(F\) have no roots in \(\mathbb F_2\) and give remainders \(1,t\) at the unique irreducible quadratic.
Degrees four and five require no higher trial divisor.
For a real linear factor at \(a\ne0\), dividing \(F(a)=0\) by \(a^g\) gives the displayed ratio for the coefficient change \(2a/s\).
A vanishing denominator would force both sums to vanish.
At \(v=a^{-2}>0\) the ratios lie strictly in \((0,1/4)\) and \((3/4,1)\), respectively, ruling out integral changes and their complements.

For any monic integral \(T\) of degree \(g\ge2\), the highest term of (1) fixes the degree of \(U\).
When all \(g\) roots of \(E\) are simple and real, the nonzero pairs give \(n\) distinct positive nodes after squaring.
Evaluation at their positive square roots bounds \(W\) because \(\lambda>0\).
For odd \(g\) evaluation at zero gives equality of the squared constant terms.
These \(n+e\) evaluations determine \(W\) of degree below \(n+e\), and the displayed interpolation bounds give a finite integer search even if some values vanish.

With unit resultant, the absolute product of the values of \(B\) at the roots of each irreducible \(H\) is one.
Unless \(H\mid W\), the corresponding product for \(W\) is a positive integer at most one.
Every value then attains its bound, and irreducibility fixes one sign modulo \(H\).
Equation (1) forces \(H\mid V\).
Both \(x\) and the opposite signed factor of \(W^2-B^2\) are coprime to \(H\), so the chosen congruence lifts to \(H^2\) even for real \(\lambda\).
The three choices per factor and possible extra sign give at most \(2^e3^r\) interpolants.
If no factor divides \(W\), squarefreeness gives \(A\mid V\), forcing equality by monicity and hence a trivial output.
For even \(g\) and irreducible \(A\), the alternative \(A\mid W\) forces \(W=0\).

For each fixed nontrivial \(O'\), \(D\ne0\) and one coefficient comparison makes the weight rational.
Since \(h\ge2\), the formal expansion is defined coefficient by coefficient.
Only indices up to \(k\) reach \(t^{g-kh}\), and index \(k\) gives a nonzero leading coefficient in the weight.
The zero constant term leaves at most \(k-1\) positive roots, including none for \(\deg D<g\).
The monic polynomial root must equal the polynomial part, and the final direct tests suffice conversely.

Expanding \(s_4-s_1-1\) and \(s_5+s_4-s_2-s_1-1\) recovers both traces and the cited lifts.
In trace degree four the difference of the two evaluations forces \(|c|\le1/\sqrt3\), hence \(c=0\), and the resulting \(D=(1-d^2)t^2\) must vanish by the degree obstruction.
In trace degree five the normalized value \(3\) at zero forces \(-1\) at four modulo four and then \(-1\) at one modulo three within the two node bounds.
Interpolation gives \(W=B\).
Both exclusions cover all real \(\lambda>0\) and use only the displayed coefficients.

### Sources and limits

I found the cited inputs adequate for these uses.
I checked the selected prior findings for the [grade comparison](Yin_R_G0562_v1329.md#finding), [records](Yin_R_G1890_v1.md#finding), [trace basis](Yin_R_G1822_v1.md#finding), [power degrees](Yin_R_G2382_v1.md#finding) and [trace identity](Yin_R_G2425_v1.md#finding) at those interfaces.
I used the recorded inspections of Smyth's strict threshold and the one-variable circle formula with total logarithmic measure.
For the record labels I reused the [independent finite verification](Yin_R_G0562_v1494.md#finding) under the reported exhaustive coverage below \(1.3\) through degree ten.
It checks the single row through degree nine up to sign and the unique degree-ten row below \(6/5\), with power substitutions preserving measure.
I did not repeat the catalogue computations or audit the original external proofs.
I checked the common contract for scope and the individual continuation and strategy anchors as locators only, without assessing development attribution, other claims of the cited works or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0965_v1.md#origin) | The degree comparison and the roles of the two constructions. |
| [Finding](#finding) | [Exchange](../../claims/Yin_C_G0965_v1.md#exchange) | The small strict record assumptions, rational \(s>0\), all rational monic solutions, reversibility and the integral restriction. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0965_v1.md#comparison) | The integral, multiplicities and strictness, the zero-measure exception and the off-record calculation. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0965_v1.md#controls) | Both reductions, every positive real scaling for a linear change and its complement. |
| [Finding](#finding) | [Nodes](../../claims/Yin_C_G0965_v1.md#nodes) | All monic integral traces of degree at least two, the real simple root assumption and bounds independent of the positive weight. |
| [Finding](#finding) | [Units](../../claims/Yin_C_G0965_v1.md#units) | The unit resultant assumption, all three cases of (2), squared divisibility and the count. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0965_v1.md#weights) | Rationality, the bound per fixed nontrivial odd-index part, exact recovery and the degree obstruction. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0965_v1.md#examples) | The two lifts, all integral competitors at all positive real weights and the final conditional question. |
| [Finding](#finding) | [Earlier combination](../../claims/Yin_C_G0904_v13.md#positive) | Grade of the Salem construction for comparison only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), all degree competitors, the threshold and the power norm descent. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0933_v8.md#statement) | Integral trace basis, exponent one and normalization of the lift. |
| [Finding](#finding) | [Power images](../../claims/Yin_C_G0345_v1010.md#images) | Distinct conjugate squares and exclusion of opposite roots. |
| [Finding](#finding) | [Circle formula](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the 2009 preprint, total logarithmic normalization and integrable boundary zeros. |
| [Finding](#finding) | [Radial identity](../../claims/Yin_C_G0948_v6.md#traces) | The elementary ellipse identity for a single reciprocal pair. |
| [Finding](#finding) | [Record pair](../../claims/Yin_C_G0901_v377.md#statement) | The exact degree-eight and degree-ten polynomials. |
| [Finding](#finding) | [Record comparison](../../claims/Yin_C_G0901_v377.md#records) | Catalogue scope and restoration of all integer competitors at the two degrees. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169 for the monic irreducible minimizer below the strict threshold. |
| [Finding](#finding) | [Enumeration range](../literature/MRW08/Yin_U001.md#mrw08-u001) | Reported coverage in Section 3 and the primitivity convention. |
| [Finding](#finding) | [Catalogue](../literature/Mos26/readme.md#complete-small-cores) | The May 2026 list up to sign and substitution through degree ten. |
| [Finding](#finding) | [Finite comparison](../../computations/programs/Yin_J_G0194/readme.md#records) | The cutoff and coefficient checks as verified in the prior finding. |
| [Finding](#finding) | [Prior verification](Yin_R_G0562_v1494.md#finding) | The independent check of the two record labels and its catalogue assumption. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and distinction between a finite exclusion and a uniform gap. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Locator in the origin paragraph only. |
| [Finding](#finding) | [Strategy reference](../../strategies/Yin_S_G0052.md#competitors) | Locator in the origin paragraph only. |
