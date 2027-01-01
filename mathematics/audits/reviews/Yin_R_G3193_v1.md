---
author: Yin
---

# Independent review of descent from a single dyadic level in C931 v11

## Finding

The hypotheses of the one-level test imply (3).
I found no error in the descent, the equivalences concerning an absolute gap or the two-sided bounds on the upper density in the quadratic examples.
Here \(s\) and \(s_0\) are integer indices of dyadic levels, as in the construction of the delayed readings.
The conclusion concerns an intermediate criterion and leaves the existence of an absolute gap undecided.

At `2027-01-01T06:00` UTC I completed this review for Sheng Yin as an independent agent in a separate context with no role in developing the proof.
I checked the entire working file [Yin_C_G0931_v11.md](../../claims/Yin_C_G0931_v11.md#statement) with SHA-256 `DCBBBB5CA1219C1822F931078015F93457EB572BAEFBF02B7C77029C718DCFDD`.
I formed my initial findings from the statement, proof and cited mathematical arguments with assessment histories withheld.
I then checked the source evidence and relevant decisions in [C931 v9](../../claims/Yin_C_G0931_v9.md#decision-consecutive-congruence-reconstruction), [C931 v10](../../claims/Yin_C_G0931_v10.md#decision-finite-power-interval-recovery), [C933 v5](../../claims/Yin_C_G0933_v5.md#decision-weighted-frobenius-powers), [C933 v35](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) and [C931 v1](../../claims/Yin_C_G0931_v1.md#decision-dyadic-units-and-bridge).
I compared the rigidity steps in [R3181](Yin_R_G3181_v1.md#finding) and [R3182](Yin_R_G3182_v1.md#finding) and the local and fixed-root calculations in [R3189](Yin_R_G3189_v1.md#finding) and [R3190](Yin_R_G3190_v1.md#finding).
I also checked the corresponding passages on [local degrees](Yin_R_G1819_v1.md#finding), [strict records](Yin_R_G1890_v1.md#finding) and [cyclotomic degree](Yin_R_G1797_v1.md#finding).
I received no proposer discussion or author defense and used no earlier finding to supply an inference in v11.

### The two bounds from the same finite list

The upper density condition leaves infinitely many successes since \(dN\ge2\).
Newton's recursion makes \(j!e_j\) integral by induction, so all coefficients reduce at \(p>D\).
Expansion of (1) counts every subset once, including the empty subset and coincidences of values.
The first \(D\) sums therefore identify the reduced monic polynomial with multiplicities and give \(e_D\ne0\).
Each later sum through \(J\) follows the monic recurrence with the rational coefficients of \(f\).
After clearing denominators the difference from \(B_j\) vanishes at infinitely many primes, which gives (4).

At a finite place use \(v(p)=1\), even in a ramified splitting field.
If \(R>1\) and exactly \(a\) indexed roots attain \(R\), only their full index set contributes a term of norm \(R^a\) to \(e_a\).
This uniqueness survives coincidences and powering.
Rationality of \(e_a\) forces \(R^a\ge p\), even when individual valuations are fractional.
Write \(e_a^{(q)}\) for the corresponding symmetric function on the powered roots.
Choose the smallest \(k\ge0\) with \(q=p^k>a/(p-1)\).
Then either \(q=1\) or \(q/p\le a/(p-1)\), so \(q\le2a\).
Since \(aq\le2a^2\le2D^2\), the sums at \(q,2q,\ldots,aq\) give \(a!e_a^{(q)}\in\mathbb Z\).
Counting multiples of each power of \(p\) gives \(v_p(a!)\le a/(p-1)<q\), so this integer would have negative valuation at most \(v_p(a!)-q\).
This includes \(p=2\) with \(a\) a power of two, where strictness gives \(q=2a\).
Thus the rational coefficients are integral at every prime.

For \(L=\exp(NB_*)\), the sums on the \(2D\)-th powers satisfy \(\lvert B_{2Di}\rvert\le (L^{2D})^i\) through \(i=D\).
In the recursion at order \(k\) each of the \(k\) summands is bounded inductively by \((L^{2D})^k\), and division by \(k\) cancels their count.
A powered root \(\xi^{2D}\) outside radius \(2L^{2D}\) would force \(1\le\sum_{k=1}^D(L^{2D}/\lvert\xi^{2D}\rvert)^k<1\) by the triangle inequality and a geometric series.
Taking logarithms and dividing by \(2D\) gives exactly (5) with final index \(2D^2\).

### Lifts, torsion and multiplicity

The finitely many nonzero norms of the indicated products and their nonzero differences exclude collisions of distinct values simultaneously at every prime of \(K\) above a remaining \(p>D\).
Lying over applies to the injective integral inclusions of the integer rings.
At any remaining successful prime each singleton selects a root value, and each indexed subset product then agrees in characteristic zero with its uniquely identified value.
Reduction counts all occurrences of each value, even when \(f\) has repeated roots.
The same separation detects inverse pairs, so every label and its inverse are integral.

An even order \(u\) would give \(\varphi(u)\le D\) since the label is a root of \(f\).
In \(\varphi(u)^2/u\) only the factor at \(2^1\) can be below one, and that factor is \(1/2\).
The index \(u/2\le D^2\) would therefore give a zero factor in \(B_{u/2}\).
For a label \(w\) of odd order \(r\), the inverse of \(1+[w]\) in the group algebra is \(\frac12\sum_{j=0}^{r-1}(-[w])^j\).
This includes the label one.

The common subset multiset already gives the group algebra identity used in C931 v9.
A rational functional nonzero on the finitely many nontorsion label images gives an integral grading after clearing denominators.
Orienting the negative degrees extracts a monomial, and the lowest component is that monomial times the invertible torsion product.
After division, the smallest positive component counts precisely the individual entries at that degree.
Each corresponding binomial preserves the lowest component of any nonzero finite sum under multiplication, so cancellation is injective even with torsion in the generated group.
Iteration and halving the oriented counts recover the nontorsion multiset by inversion symmetry.
Applying this to all lifts and conjugates gives a single integral reciprocal \(P\).
The largest subset modulus takes all factors outside the circle, giving (6) by the total root formula.
If all subset moduli were at most one, (4) would give \(\lvert B_j\rvert\le D\) for every \(j\), contradicting the size condition.
This rules out a purely torsion lift.

For \(y\) as chosen in the proof, all \(a\) conjugates occur with the same multiplicity \(q\), so \(aq\le d\) and \(q m(y)\le m(P)\).
For **each** degree-one prime of \(F\) over a sufficiently large successful \(p\), extend that prime to \(K\) and apply the separation there.
Exactly \(q\) indexed labels have \(N\)-th power equal to the residue of \(y\).
Frobenius preserves the full list and permutes this submultiset because the residue belongs to \(\mathbb F_p\).
Its product is therefore in \(\mathbb F_p^\times\) and proves (7).
For instance, locally at \(19\), the two square roots of \(2\) are interchanged since \(2^9=-1\bmod 19\).
Their product \(-2\) has square \(2^2\), illustrating why the multiplicity occurs in (7).

The qualification on degree one matters in the sentence preceding (7).
For \(V=X^2-6X+1\), take \(N=2\) and the actual readings from its roots \(\rho=3+2\sqrt2\) and \(\rho^{-1}\).
They succeed everywhere with \(B_1=36>4\), and \(y=\rho^2\) gives \(F=\mathbb Q(\sqrt2)\).
For \(p\equiv3,5\bmod 8\) Frobenius negates the reduction of \(\sqrt2=\zeta_8+\zeta_8^{-1}\) for the usual choice of \(\zeta_8\).
This residue is nonzero, so there is no degree-one prime above such \(p\).
Equation (7) is vacuous there, and the counting argument uses exactly this conditional reading.

### Descent and counting

The splitting field of \(T^N-c\) over \(F\) contains \(\zeta\) by ratios of its roots.
The kernel of restriction to \(F(\zeta)\) acts faithfully by translations on the \(N\) indices.
A nontrivial kernel supplies at least half its elements as fixed-point-free translations and has index at most \(\varphi(N)\).
With trivial kernel even one fixed-point-free element suffices for the first alternative of (8).

In the remaining case the abelian group embeds in the odd residue classes modulo \(N\), and every element fixes some root.
A trivial group gives a root in \(F\) immediately, covering \(N=2\) when the kernel is trivial.
For a nonidentity \(g\) minimizing \(t=v_2(u-1)\), choose \(\alpha\) fixed by \(g\).
Writing \(h\alpha=\zeta^b\alpha\), commutation gives \(2^s\mid (u-1)b\).
When \(t=1\) every \(b\) is a multiple of \(2^{s-1}\), hence \(\alpha^2\in F\).
When \(t\ge2\), successive squarings increase \(v_2(u^{2^j}-1)\) by one since the complementary factor is two modulo four.
The order \(2^{s-t}\) exhausts all classes congruent to one modulo \(2^t\), which contain the image by minimality.
Thus \(g\) generates the image and \(\alpha\in F\).
In both cases \(c^2=(\alpha^2)^N\) with \(\alpha^2\in F\).

Outside the ramified primes and those above two, the roots reduce distinctly since \(c\) is a unit and \(N\) is dyadic.
Residue Frobenius fixes a reduced root exactly when that root lies in the residue field below, and distinctness detects the same fixed point upstairs.
For fixed \(E/F\), summing KW22 over the conjugacy classes without a fixed root gives the stated prime ideal asymptotic.
The local degree sum for \(F/\mathbb Q\) bounds the number above one rational prime by \(a\), including for nonnormal \(F\).
The ideals of higher residue degree thus contribute at most \(a\sqrt X=o(\operatorname{Li}(X))\).
Each remaining obstructing degree-one ideal outside the finite exclusions lies over an unsuccessful prime by (7).
Dividing by \(a\) and using KW22 for the trivial extension of \(\mathbb Q\) gives lower density at least \(1/(2a\varphi(N))=1/(aN)\ge1/(dN)\) under the first alternative.
This contradicts the strict upper bound (2) with the fields fixed throughout.

For \(z^N=y^{2q}\) in \(F\), integrality of \(z\) and \(z^{-1}\) follows from their monic equations over the algebraic integers.
The selected embedding gives \(\lvert z\rvert>1\).
Summing the positive parts of the logarithms over \(F\) counts each conjugate of \(z\) exactly \([F:\mathbb Q(z)]\) times.
The sum equals \(2q\,m(y)/N\le 2m(P)/N\), proving (3) and \(\deg z\le a\le d\).
For \(d=1\) a single inverse-stable label has square one, forcing every \(B_j=2\) by infinitely many successes and contradicting the size condition.

### The two sequences and the quadratic threshold

If \(B_*\to0\), the lower bound \(\log(D+1)/(2D^2N)\) excludes any bounded subsequence of \(DN\).
The error in (3) then tends to zero, producing positive total measures tending to zero.
At each bounded degree the coefficient bound \(2\binom{k}{i}\) for degree \(k\) and multiplicative measure at most two gives a finite set.
Thus the resulting degrees must escape every bound.

Conversely, failure of the unrestricted gap gives strict minima decreasing to zero at unbounded degrees by the same finiteness argument with the constant two as competitor.
Below \(\log 2\) the leading coefficient has modulus one, a zero root could be removed and a nonzero constant coefficient has modulus at most \(\exp m(V)<2\).
Any proper factorization after choosing the monic sign gives a positive lower-degree competitor by additivity.
The irreducible minimizers have no torsion roots and eventually satisfy Smyth's strict multiplicative threshold, hence are reciprocal.
Their readings are integers by the monic resultant formula and positive by conjugation, the even exponent and exclusion of torsion.
At every prime the reduced polynomial stays monic with nonzero constant term and supplies the same inversion-stable and Frobenius-stable root multiset for all \(j\), counting repeated roots.

For each fixed \(V\), the root calculation of C931 v10 (12) applies at \(j=1\) because no interval restriction enters the calculation.
At a nontorsion circle root \(u\), the logarithmic form with arguments \(u,-1\) and coefficients \(2N,-2b\), with \(b\) nearest to \(2N\arg(u)/(2\pi)\), has exponential \(u^{2N}\ne1\).
Its coefficient height is \(O(\log(2N))\) and the other heights are fixed.
The Wus02 distance bound and \(2\ge\lvert u^N+1\rvert\ge\lvert u^{2N}-1\rvert/2\) give a logarithmic contribution tending to zero after division by \(N\).
The remaining roots give their positive logarithmic parts, so \(N^{-1}\log B_1\to m(V)>0\).
For this fixed input \(B_1>D\) eventually, and the triangle inequality at every index gives \(B_*\le m(V)+d\log(2)/N\).
Choosing the dyadic level separately for each record with \(N>d\) and \(d/N\to0\) proves the converse even with positivity and success at every prime.

In degree two put \(n=Nj/2^{s_0}\).
The trace of \(\alpha^n\) has initial values \(2,3\) and the integral recurrence from \(X^2-3X+1\).
The factorization \(B_j=\alpha^n(1+\alpha^{-n})^2\) gives the claimed limit uniformly for all 32 indices and eventual strict size.
Frobenius fixes or inverts a reduced root, including the double root at five.
Projection to its odd component and the unique \(2^{s_0}\)-th root there commute with both operations.
If the power \(2^{s-s_0}\) kills the other component, the same inverse pair works at every index.
Otherwise an odd \(p\) must lie in the two classes \(\pm1\) modulo \(r=2^{s-s_0+1}\).
For large \(s\) the classes are distinct, the translated \(X^{r/2}+1\) is monic Eisenstein at two, and reduction at odd primes preserves the order \(r\) since the half power is \(-1\).
For each fixed level the two Frobenius classes have combined density \(2/\varphi(r)=2^{s_0+1}/N\).

A rational unit is torsion, and a nonreal quadratic unit has norm one and trace \(-1,0,1\), giving orders \(3,4,6\) respectively.
For a real nontorsion pair with larger modulus \(x>1\), the integer absolute trace is \(x+1/x\ge3\) or \(x-1/x\ge1\).
Hence \(m(z)\ge\log\phi\), while the right side of (3) tends to \(2^{2-s_0}\log\phi<\log\phi\).
For each sufficiently large level the strict density hypothesis must fail, so the upper density is at least \(1/(2N)\).
This uses the contrapositive at a fixed level and gives no optimal constant.

### Source scope

I found the cited evidence sufficient for the mathematical uses above and accepted the external statements at the indicated editions and hypotheses.
The root formula follows from the Den09 normalization and the centered Hay59 formula after removing zero roots, with integrable circle zeros and the leading coefficient retained.
The recorded height qualification in Den09 and the constant-function endpoint in the Smy71 inspection do not affect these uses.
Hil05 supplies the grading comparison and Wan14 explains the exceptional square in the background.
The positive-binomial cancellation and quantitative obstruction count have local proofs.
I did not re-audit the original external proofs or make a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v11, context](../../claims/Yin_C_G0931_v11.md#origin) | I checked the change from shifted lengths to one fixed level and the stated comparison with the power exception. |
| [Finding](#finding) | [C931 v11, statement](../../claims/Yin_C_G0931_v11.md#statement) | I checked the common multiset, strict density, size, degree, total measure, variants and quadratic range. |
| [Finding](#finding) | [C931 v11, moments](../../claims/Yin_C_G0931_v11.md#moments) | I checked Newton reconstruction, the factorial contradiction and the powered root bound through the last available index. |
| [Finding](#finding) | [C931 v11, labels](../../claims/Yin_C_G0931_v11.md#labels) | I checked simultaneous separation, torsion, Galois descent, (6) and the multiplicity in (7) for each available degree-one prime. |
| [Finding](#finding) | [C931 v11, powers](../../claims/Yin_C_G0931_v11.md#power) | I checked (8), both group cases, the ideal count, rational density and the embedding sum in (3). |
| [Finding](#finding) | [C931 v11, equivalence](../../claims/Yin_C_G0931_v11.md#equivalence) | I checked both sequences for unbounded degrees, including positive readings and success at every prime. |
| [Finding](#finding) | [C931 v11, density](../../claims/Yin_C_G0931_v11.md#density) | I checked the delayed trace, simultaneous local construction, both bounds on the upper density and failure of (3). |
| [Finding](#finding) | [G0002, objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the equivalence with the full polynomial domain and total measure including constants and the leading coefficient. |
| [Finding](#finding) | [C931 v9, rigidity](../../claims/Yin_C_G0931_v9.md#rigidity) | I checked the argument starting at equality of subset multisets, including cancellation and inverse multiplicities. |
| [Finding](#finding) | [C933 v5, orbits](../../claims/Yin_C_G0933_v5.md#orbits) | I checked the decomposition group action on residues and the local degree sum. |
| [Finding](#finding) | [C933 v35, records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the reduction to irreducible reciprocal units through the strict threshold. |
| [Finding](#finding) | [C931 v10, interval](../../claims/Yin_C_G0931_v10.md#statement) | I checked the shift and multiplier range for the comparison in the introduction. |
| [Finding](#finding) | [C931 v10, original lengths](../../claims/Yin_C_G0931_v10.md#original) | I checked the fixed-polynomial root calculation in (12) and its applicability at multiplier one. |
| [Finding](#finding) | [C931 v10, delay](../../claims/Yin_C_G0931_v10.md#delay) | I checked (11), the odd component and the simultaneous inverse pair for positive multipliers. |
| [Finding](#finding) | [C931 v10, Frobenius](../../claims/Yin_C_G0931_v10.md#shift) | I checked the order and power action at odd primes and its extension from order eight to dyadic orders. |
| [Finding](#finding) | [C931 v1, coordinates](../../claims/Yin_C_G0931_v1.md#coordinates) | I checked the translated cyclotomic polynomial and its degree over the rationals. |
| [Finding](#finding) | [Den09, integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in the recorded preprint convention. |
| [Finding](#finding) | [Den09, root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction for nonzero polynomials with multiplicities and leading coefficient. |
| [Finding](#finding) | [Hay59, centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, formula (1.2) and the boundary-zero qualification. |
| [Finding](#finding) | [BGH21, valuations](../literature/BGH21/Yin_U001.md#normalization) | I checked division by the ramification index in the normalization of the finite absolute value. |
| [Finding](#finding) | [The26b, lying over](../literature/The26b/Yin_U002.md#the26b-u002) | I checked Tag 00GQ for the integer rings in the lifting step. |
| [Finding](#finding) | [Bel17, cyclotomic degree](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the degree on page 7 for a primitive root of the actual torsion order. |
| [Finding](#finding) | [The26b, local fields](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tags 09EC, 09ED and 09E8 for residue actions and the degree sum. |
| [Finding](#finding) | [KW22, prime counting](../literature/KW22/Yin_U001.md#kw22-u001) | I checked the first display on page 1 for the fixed splitting field, the trivial extension and each fixed cyclotomic field. |
| [Finding](#finding) | [Smy71, theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the monic irreducible minimum. |
| [Finding](#finding) | [Smy71, inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded extent of the inspection of pages 169–175 used for the record reduction. |
| [Finding](#finding) | [Smy71, endpoint](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the constant endpoint leaves the theorem applicable. |
| [Finding](#finding) | [JT26, resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 convention for the product over all roots of the monic polynomial. |
| [Finding](#finding) | [Wus02, form](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the Section 5 hypotheses and primitive coefficient height at the doubled exponent. |
| [Finding](#finding) | [Wus02, circle roots](../literature/Wus02/Yin_U001.md#unit-circle) | I checked the nonvanishing and distance estimate for a fixed algebraic nontorsion root. |
| [Finding](#finding) | [Con26d, monic criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic hypotheses of Theorem 4.1 at two for the translated binomial. |
| [Finding](#finding) | [Hil05, grading](../literature/Hil05/readme.md#factors) | I checked the recorded comparison with Lemmas 2.6–2.8 at the scope of method attribution. |
| [Finding](#finding) | [Wan14, powers](../literature/Wan14/readme.md#powers) | I checked the exceptional coset comparison on pages 6–7 solely as background. |
