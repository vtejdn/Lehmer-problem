---
author: Yin
---

# Periods modulo one for a fixed Salem–Boyd seed

<a id="finding"></a>
## Independent finding on C917 v229

At 2026-12-15T20:58 UTC I found the full [statement](../../claims/Yin_C_G0917_v229.md#statement) and argument supported, including both tests, (3)–(5), the growth equivalences and the golden ratio example.
The upper bound uses a finite set depending on the budget.
The converse realizes each prescribed finite set simultaneously with a budget allowed to depend on the witnesses.
It gives no single budget for an infinite list.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or author defense.
Before inspecting the candidate I verified SHA-256 `5CECFF6BFCA48EDEA4820766B60FFAFEF51A4FE45BADDBAF03FCC65E893528E8` on the 33,308-byte working file.
This finding covers that revision before any assessment append.
I read the assignment, local rules and Task scope, then the candidate, the necessary mathematical arguments and source evidence.
I formed my first findings before reading earlier project verdicts, then checked the selected dependency decisions, findings, bindings and further source passages.
I found no project erratum file or relevant outstanding objection.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### The polynomial and the two tests

For either sign the strict Rouché comparison for \(0\le r<1\) counts \(N+l-1\) interior zeros and leaves exactly one exterior zero counted with multiplicity.
Small disks wholly outside the unit circle about any exterior zeros at \(r=1\) preserve their counts for \(r\) close to one.
Uniform convergence after division by \(X^N\) on arbitrarily short real intervals about \(\theta\) above one gives the required sign change, hence \(\alpha\to\theta\).
Reversal gives the sole interior zero.
Each monic irreducible factor has constant term of modulus one, so the pair stays together and every other factor is cyclotomic by Kronecker.

The first assertion of C262 v2 applies to the actual nonzero terms, including signs and repeated values.
For the order \(D\) of the normalized ratios, the relative degree over \(\mathbb Q(\zeta_{D/p})\) is \(p\) if \(p^2\mid D\) and \(p-1\) if \(p\Vert D\).
In the first case independence forces separate vanishing in each class, contradicting minimality and the definition of \(D\).
In the second the class sums are equal and cannot all vanish, so all \(p\) classes occur, also for \(p=2\).
Two terms from the same interval in one block thus bound the torsion order by \(l\prod_{p\le 2(l+1)}p\), over primes.
Otherwise each block pairs opposite intervals, giving a sign for each indicated power.
Two different displacements give order at most \(4l\), while one common displacement must be zero by the support minima and would make \(F,F^*\) proportional.

At a circle zero, substitution of \(x^NF(x)=\epsilon F^*(x)\) gives (6) with bounded logarithmic derivatives and \(\min_{\mathbb T}|F|>0\).
Thus the torsion factors are simple on a tail and form a finite list.
The remaining degree is \(N+O_F(1)\), eventually at least four, and the irreducible factor is reciprocal with constant one since it contains the inverse pair and has no root at one.
Only \(\alpha\) has its modulus, so every embedding fixing a positive power fixes \(\alpha\), giving full degree by separability.
The total logarithm is \(\log\alpha\).
The bound \(|T_N|\le 2\ell(F)\) on the circle and integrable logarithmic singularities for finitely many \(W_N\) give the asserted bound on \(J(P_N)\).

The change of generators has determinant one.
The determinant of cyclic multiplication has integral Laurent coefficients and factors by finite Fourier inversion as in (2).
No component vanishes identically, since a nonzero root of \(F\) has a preimage under \(Z\mapsto Z^a\zeta^{-v}\) where the substituted \(F^*\) is nonzero.
Modulo \(p\), invertibility is equivalent to coprimality with \(J^t-1\) over the rational function field, even when \(p\mid t\).
A common root belongs to \(\overline{\mathbb F}_p\), and the least exponents give \(b=-a\operatorname{ord}_0(\overline F)\), forcing \(a=1\).
Changing the complementary generator rescales each component variable by a root of unity.
This preserves the zero identity and, by extending either root-field embedding to a common splitting field, preserves the existence of a conjugate of modulus one.

Suppose both tests fail and (7) has no circle poles on any component.
The adjugate gives coordinates over \(\mathbb Q(Z)\) with denominator dividing the determinant, and inverse finite Fourier transformation shows they have no circle poles.
Every uncancelled nonunit denominator factor would divide the determinant and have a circle zero where the reduced numerator cannot vanish.
Only Laurent monomials and scalar denominators can remain.
A prime dividing the least common scalar denominator would leave a nonzero kernel vector after clearing and reducing, contradicting the first test's failure.

### Upper divisibility and disk corrections

In the negation of (3) one can choose arbitrarily large violating \(N_i\) for each trial subset and \(i!\), beyond the positivity threshold of that subset.
Any fixed finite list and constant obtained on a subsequence are absorbed eventually by the trial lists and factorials.
The same reasoning covers an empty or finite exceptional set.
A negative budget is vacuous and at zero the lift vanishes.

Reciprocity makes \(A_i f_i\) integral, with Fourier norm at most \(2\ell(F)V\).
Sanders applies on the real period grid with budget enlarged to at least one.
It bounds the signed count, allowing the empty sum, repetitions and different subgroups.
For the smallest modulus \(q_i\), the lcm \(m_i\) of its group divides \(M_i\) and has bounded ratio to \(q_i\).
For an outside modulus \(q'\), minimality forces \(q'/\gcd(q',q_i)\to\infty\) after extraction, and replacing \(q_i\) by \(m_i\) loses at most \(m_i/q_i\).
The splitting therefore has bounded size and the outside terms have uniformly vanishing averages.

For \(m_i\to\infty\) there are countably many tests of relations and offset differences, so diagonal stabilization suffices.
Projection of \(L\) onto its second coordinate is injective.
A nonzero image gives a generator \(t(-b,a)\) with \(t,a>0\) and \(\gcd(a,b)=1\), so \(m_i\mid t(aN_i-b)\) eventually.
An exceptional slope permits immediate removal by a difference.
In the remaining rank-one case \(b/a\notin\mathcal E\), so both tests fail at this particular \(t\).
Averaging at a class center projects onto the \(m_i\)-grid with a phase and cannot increase the norm.
For each fixed \((r,s)\) only its stabilized offset class contributes in the limit.
The monomial \(X^{-r}Y^{-s}\) evaluated at the inverse frequencies gives \(\zeta^{r+sN_i}\), matching the coefficient selected by Haar integration.
In rank one the generator relation puts the entire grid in \(H\) eventually, while in rank zero \(H\) is the entire torus.
This proves (11) for each fixed polynomial without a simultaneous limit over tests.

Finite products of Fejér kernels have mass one and vanishing mass off any neighborhood of the identity by the geometric sum bound.
Uniform continuity suffices for complex tests in the one or two angular variables, with finite inversion on the cyclic component.
The cutoff in the proof has \(\|QA\|_\infty\le1\) and \(QB=\chi |B|/|A|\) on its support.
Consequently every compact subset of \(AB\ne0\) has quotient integral at most \(C_0\).
In rank zero a nonzero value of \(B\) on the graph persists on a strip of positive base length.
Angular translation in each fiber preserves arclength and integrating over \(\delta\le y\le y_0\) costs at least a positive multiple of \(\log(y_0/\delta)\).
Vanishing on the graph therefore gives a rational identity, since the denominators are nonzero there.
After clearing monomials, the linear factor in \(Y\) is primitive over the unique factorization domain \(\mathbb Z[X]\) by monicity and coprimality, so Gauss's lemma gives integral Laurent division.
In rank one each component has positive mass \(1/t\).
Any residual pole, even of order one, gives the same divergence on a punctured arc.
Identically zero numerators are harmless, and the two failed tests now give the required integral quotient.

The shift \(S^{-r-sN_i}\) moves the indicator center from \(c_i\) to \(c_i+r+sN_i\) modulo \(m_i\), and (10) makes the lattice generator act trivially on that indicator in rank one.
Subtraction thus removes the full class at every translate, including intersections and cancellations, with norm cost bounded by the fixed quotient length.
Bounded or exceptional groups are removed by one difference each, at cost at most a factor two.
Differences introduce no new moduli, so the number of stages is bounded.
The remaining kernel has frequencies among the zeros of the finite list of \(W_N\), killed by a single fixed step, also when the kernel is zero.

I checked the period lemma of v227 separately.
With integral second difference the first difference modulo one is constant.
Subtracting the representative \(x_j\in[0,1)\) of the \(j\)-fold slope from the \(j\)-step difference gives an integer function of mean \(-x_j\) and norm at most twice the original norm plus one.
Sanders puts all these means in one compact countable set of bounded sums of signed reciprocal indices and zeros.
The image of that set modulo one misses an open arc and contains the entire subgroup generated by the slope, so the mesh of this finite cyclic subgroup bounds its order.
For higher order the resulting common multiple kills the constant top difference after passage to that step, and restriction to a progression cannot increase the norm because coincident frequencies add.
Induction applies uniformly on all progressions.
Each step binomial divides the binomial at their lcm, so the product divides its corresponding power even for repeated steps.
The lemma applied to the original lift shows that the least period modulo one divides a fixed multiple of this lcm.
The bounded steps and the finitely many fixed \(t\)'s in (10) are absorbed in the constant of (3), contradicting the chosen violations.

For a rational trace, clearing the first \(d\) values works bilaterally and the integral state transition permutes states modulo the denominator.
Poisson probabilities preserve nonnegative moments and contract variation, retaining the original boundary atoms.
The shift to \(Ms_{n+1}\) and \(z\,d\eta\), with \(M\) the denominator and \(\eta\) the circle measure, uses only the supplied positive indices.
The bounded geometric kernels tend to zero off the diagonal, null for the product variation of the atomless part.
Its moments therefore have vanishing mean square.
Uniform approximation of the atomic moments by finite sums and compactness give almost periods of bounded gaps in the residue period lattice.
Translates of each integer meet the good nonnegative indices at every tolerance, giving bilateral congruence by closedness.
Accuracy below \(1/M\) then forces exact periodicity, and Fourier uniqueness gives finite torsion support.
Undoing the shift yields a real lift of norm at most \(V\), including empty support.
The trace recurrence gives integrality of \(P_N(S)f\) and the opposite classes have identical periods.
No bound on the trace weights is needed for this implication.

### Realization and the trace weights

In finite characteristic clearing denominators preserves a nonzero kernel vector over the Laurent ring.
The leading \(Z\)-coefficient of \(W_N(Z^aJ^{-v})\) is a unit, so multiplication is injective even with nilpotents in the cyclic ring.
Division of the lifted vector by \(p\) therefore gives (12).
For the complex test removing the entire multiplicity of \(H_0\) makes \(B\) nonzero at every root of \(H_0\).
The adjugate leaves no other possible finite nonzero poles.
Geometric expansions on a common annulus give real summable coefficients by conjugation.
At least one component has a genuine pole at each such root, and \(W_N\) cannot cancel it since \(a>0\) and the root is off the circle.
An integral summable list would have finite support and hence no such pole.

Under (13) the images of \(X,Y\) are \(1,N\), and \(a(u+vN)-vq=1\).
Thus the free coordinate maps by a unit modulo \(q\), and the torsion subgroup maps injectively onto the multiples of \(q\).
Absolute summability permits summing convolution over fibers.
The exact factorization \(T_N=W_NP_N\) gives (14), and reciprocity converts the inverse shift back to the required shift.
The period sum of absolute values controls the Fourier norm.
For a nonintegral coefficient at distance \(\delta\), eventual injectivity on the finite set with tail below \(\delta/4\) leaves distance at least \(3\delta/4\) at its image.
Its whole orbit under any period must stay in that finite image.
A first translate with nonzero bounded free displacement \(n\) would have displacement of order \(q/\gcd(n,q)\) modulo \(q\), exceeding the orbit bound eventually.
Hence every period is divisible by \(q\), uniformly for the finite list arising from \(W_N\).

For summand \(i\) the differences annihilate all other summands.
On its own group the fixed representatives of \(a_i m_j\) have free coordinates \(a_i t_j(a_j b_i-a_i b_j)\ne0\).
If such a difference were integral, the original coefficients would be constant modulo one on each infinite progression and tend to zero there.
Those coefficients would then all be integral, so nonintegrality persists through the product, including the empty product.
Every period of the sum survives differencing, giving all lower divisors in (4), while \(\operatorname{lcm}_i m_i\) is a real period of the sum.
Pairwise gcds divide the fixed nonzero cross determinants, and prime by prime the sum of exponents minus their maximum is bounded by the sum of pairwise minima.
Both lcms thus grow as \(N^{|E|}\).

Division by the monic \(J^t-1\) after clearing negative \(J\)-powers in (16) introduces no poles in \(Z\) on the circle.
At \(Z=x^{u+vN},J=x^q\) the term containing \(A\) is zero.
Only the fixed Laurent polynomial \(\widetilde B\) needs exponent reduction.
Each exponent has size \(O(N)\) and \(m\asymp N\), so the change divided by \(1-x^m\) is a bounded sum of phases, even for negative exponents.
This verifies (15) without a separation assumption on \(x^m\) from one.

The rational function is proper with integral Taylor series and disjoint simple denominator zeros.
At \(z=\zeta^{-1}\) dividing by \(P_N\) cancels the multiplier \(P_N(\zeta^{-1})\) from (14), recovering the Fourier coefficient, including zero.
At \(x\) on the Salem orbit the coefficient of \(1/(1-z/x)\) is minus the residue divided by \(x\), exactly (17).
The embedding taking \(\alpha^{-1}\) to \(x\) takes \(\alpha^n\) to \(x^{-n}\).
The circle weights are individually \(O(1/N)\) by (6), (15) and bounded \(W_N\), and there are \(d-2=O(N)\) of them.
At \(\alpha^{-1}\) the differentiated delayed term tends to zero exponentially up to a factor \(N\), leaving the nonzero derivative of the reversed seed with its sign.
Reversal gives the exterior derivative factor \(\alpha^{N+l-2}\).
The bounded coefficient sum and degree below \(m\) bound the numerator quotient at both real roots since \(\alpha\) stays bounded away from one.
Finite summation proves the total bound.
The unit constant gives backward integrality from the nonnegative Taylor coefficients, and zero combined trace weight would force an integral lift despite (4).
The grid atoms with masses \(\widehat f(\zeta)\) supply the disk correction of the stated variation.

### Quantifiers and limits

If \(|\mathcal E|\le k\), (3) gives the bound for every fixed budget, including \(k=0\) with empty lcm.
If \(|\mathcal E|>k\), choose \(k+1\) slopes once.
Equations (4) and (5) give one finite budget and periods of order \(d^{k+1}\) for all sufficiently large \(N\), for lifts and for corrected traces.
This defeats every proposed constant at that budget.
It does not establish finiteness of \(\mathcal E\).

For the golden ratio the two seed roots have the required moduli and neither is a zero of the reversal.
At zero slope the determinant is \(2(Z^2-1)\).
At slopes \(-1,1\) the relevant components are \(Z^{-1}(F-ZF^*)\) and \(-(ZF+F^*)\), respectively.
The displayed factorizations give irreducible quadratics of discriminant five with neither real root equal to \(1\) or \(-1\).
Thus the single period lies between the stated divisors with \(t=1,1,2\) at slopes \(-1,0,1\), and is of cubic order.
The limiting total logarithm is \(\log((1+\sqrt5)/2)\in(0,\log 2)\).

This argument uses the full integral recurrence, including the actual cyclotomic factor and every conjugate of the marked factor.
It infers no denominator from deficient rational observations.
The cubic example excludes the quadratic period estimate for arbitrary bounded lifts here.
It gives no violation of the separate two-term index bound in v227.
The negation of v225 (13) would require, for every finite \(K\ge0\), a strict record \(P\in\mathcal R\) for which every integer \(h\ge d\) with \(A_h\le1\) has \(B_h>K\).
Even that negation would only exclude that sufficient estimate.
Neither alternative of G0001 follows.

### Sources and earlier evidence

I found the source identifications sufficient at the scopes below.
I accepted the stated classical inputs and Sanders's theorem after checking their hypotheses against the cited passages or recorded inspections, without a new full audit of the external proofs.
Hironaka identifies the construction and Smyth describes Salem's method.
Evertse reports Mann's rational bound before Lemma 1.
The local proof supplies the order bound independently of Mann's original proof, which I did not inspect.
The Wiener attribution identified in R1940 is present in C147 v190 and the bibliography.
Only qualitative Fejér approximation is used.

<a id="lsv13-source"></a>
I checked [Lind, Schmidt and Verbitskiy, arXiv:1108.4989v2, §3, pp. 9–10](https://arxiv.org/pdf/1108.4989v2#page=9) using the [arXiv copy](https://arxiv.org/pdf/1108.4989#page=9) whose title page identifies v2 dated 7 April 2012.
The paragraph preceding the Fourier conventions describes the summable coefficients of the reciprocal or a regularized quotient.
Theorem 3.2 and its one-variable case concern a nonzero irreducible Laurent polynomial on a free lattice.
This is method attribution only.
The cyclic factor, determinant tests, nonintegrality after multiplication by \(W_N\), finite projections and trace bounds are checked here directly.

The pre-assessment texts of v225 and v227 match the hashes in R1940 and R1969.
Removing only the later citation markup and reference for cyclicity in the factor section of v228 reproduces the pre-assessment hash in R1971.
The later attribution and whitespace changes recorded in C934 v7 likewise leave the kernel calculation reviewed in R1939 unchanged.
R0532 is a self-review.
I checked the rational block argument directly and compared the independent checks in R0562 v204 and R1971.
The earlier findings cover only the inputs indicated below.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v229.md#statement) | All seed, sign, delay, factor, norm, measure and period conventions and conclusions. |
| [Finding](#finding) | [Two tests](../../claims/Yin_C_G0917_v229.md#tests) | Determinant (2), choice of generators, both tests, quantification over \(t\) and finite characteristic restriction. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0917_v229.md#bounds) | All quantifiers of (3)–(5), both growth equivalences, empty lcm and golden ratio assertion. |
| [Finding](#finding) | [Salem polynomials](../../claims/Yin_C_G0917_v229.md#inputs) | Root counts, convergence, all torsion blocks, (6), finiteness of the cyclotomic list, degree, powers and both logarithmic quantities. |
| [Finding](#finding) | [Quotient ring](../../claims/Yin_C_G0917_v229.md#algebra) | Basis, determinant criteria including repeated roots, invariance, rational denominators and integral division in (7). |
| [Finding](#finding) | [Local limits](../../claims/Yin_C_G0917_v229.md#patterns) | Diagonal contradiction, signed cosets, reduced ratios, extraction, lattice and (8)–(10). |
| [Finding](#finding) | [Coset averages](../../claims/Yin_C_G0917_v229.md#projection) | Offset equivalence, phases, outside errors, character pairing and limit in (11). |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0917_v229.md#division) | Continuous tests, cutoffs, graph and component singularities, rational identity and integral quotients in both ranks. |
| [Finding](#finding) | [Global removal](../../claims/Yin_C_G0917_v229.md#removal) | Shift signs, all translates, norm and stage bounds, kernel, lcm contradiction and arbitrary corrected traces. |
| [Finding](#finding) | [Summable solutions](../../claims/Yin_C_G0917_v229.md#construction) | Both constructions in (12), injectivity modulo the prime, pole multiplicities, reality, summability and nonintegral coefficients. |
| [Finding](#finding) | [Finite projection](../../claims/Yin_C_G0917_v229.md#quotient) | Surjection, integral recurrence, norm and lower divisor from the tail bound and displacement orders in (13)–(14). |
| [Finding](#finding) | [Simultaneous periods](../../claims/Yin_C_G0917_v229.md#combination) | Fixed translations, infinite progressions, all divisibilities, pairwise gcds and growth. |
| [Finding](#finding) | [Trace weights](../../claims/Yin_C_G0917_v229.md#trace) | Regularity and exponent reductions in (15)–(16), torsion coefficients, all residues in (17), uniform variation, bilateral integrality and nonvanishing. |
| [Finding](#finding) | [Golden ratio](../../claims/Yin_C_G0917_v229.md#golden) | Both polynomial identities, three witnesses, common period divisors and precise failure of the quadratic bound. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v229.md#origin) | Arithmetic inputs, proof provenance, earlier comparisons, method attribution and limits for Lehmer’s problem. |
| [Finding](#finding) | [C917 v225 selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Selected argument and R1940 for the following uses. |
| [Finding](#finding) | [Mixed spectrum](../../claims/Yin_C_G0917_v225.md#statement) | Unit, Fourier convention, shift and least period modulo one. |
| [Finding](#finding) | [Fixed-polynomial method](../../claims/Yin_C_G0917_v225.md#proof) | Structure of the earlier argument only. |
| [Finding](#finding) | [Earlier local division](../../claims/Yin_C_G0917_v225.md#local) | Finite pairing and one-variable comparison, without transferring its fixed-polynomial conclusion. |
| [Finding](#finding) | [Signed classes](../../claims/Yin_C_G0917_v225.md#periods) | Sanders specialization, grid divisors, integer multiplicities and norm of an indicator. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G0917_v225.md#groups) | Smallest period, gcd ratios, splitting and fractions of translates only. |
| [Finding](#finding) | [Subtraction](../../claims/Yin_C_G0917_v225.md#subtraction) | Global removal, signs at intersections and uniform Fourier cost. |
| [Finding](#finding) | [Disk correction](../../claims/Yin_C_G0917_v225.md#disk) | Clearing trace denominators, probability sweep, shift, torsion support, norm and bilateral congruence up to the lift. |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0917_v225.md#construction) | Definitions of the two costs in (9) and the grid in (10) for comparison. |
| [Finding](#finding) | [Two-term indices](../../claims/Yin_C_G0917_v225.md#returns) | Specific numerator and common index for comparison. |
| [Finding](#finding) | [Record test](../../claims/Yin_C_G0917_v225.md#criterion) | Record class and quantifiers of the proposed estimate (13) only. |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0917_v225.md#limits) | Logical scope of the negation of the simultaneous cost condition. |
| [Finding](#finding) | [C917 v227 selection](../../claims/Yin_C_G0917_v227.md#decision-growth-of-periods) | Selected period and trace arguments and R1969. |
| [Finding](#finding) | [Period conventions](../../claims/Yin_C_G0917_v227.md#statement) | Mixed input, Fourier normalization, positive-index disk hypothesis in (2) and two-term restriction. |
| [Finding](#finding) | [Polynomial sequences](../../claims/Yin_C_G0917_v227.md#periodic) | Slopes, compact countable set, induction, progressions, repeated factors, empty product and lcm conclusion. |
| [Finding](#finding) | [Trace to lift](../../claims/Yin_C_G0917_v227.md#trace) | Initial atomic reduction and applicability at positive indices only. |
| [Finding](#finding) | [Two-term comparison](../../claims/Yin_C_G0917_v227.md#two-term) | Separate linear index conclusion with both costs bounded at the same index, for scope only. |
| [Finding](#finding) | [C917 v228 selection](../../claims/Yin_C_G0917_v228.md#decision-many-periods) | Selected earlier proof, R1971 and citation follow-up. |
| [Finding](#finding) | [Earlier delays](../../claims/Yin_C_G0917_v228.md#statement) | Simultaneous variations and dependence on the seed, for comparison. |
| [Finding](#finding) | [Earlier torsion argument](../../claims/Yin_C_G0917_v228.md#orders) | Block partition and contrast with the special progression. |
| [Finding](#finding) | [Earlier root count](../../claims/Yin_C_G0917_v228.md#salem) | Strict comparison, limiting exterior root, inverse pair, degree and integral estimates with the changed sign and cofactor checked here. |
| [Finding](#finding) | [Earlier residues](../../claims/Yin_C_G0917_v228.md#trace) | Reciprocal frequency, normalized residue, backward recurrence and conjugate estimates as comparison for (17). |
| [Finding](#finding) | [C262 v2 selection](../../claims/Yin_C_G0262_v2.md#decision-complete-retained-adoption) | First assertion, retained proof and actual self-review. |
| [Finding](#finding) | [Rational relations](../../claims/Yin_C_G0262_v2.md#statement) | Minimal rational relations including coincidences and signs only. |
| [Finding](#finding) | [Block argument](../../claims/Yin_C_G0262_v2.md#argument) | First order bound only, independent of later polynomial hypotheses. |
| [Finding](#finding) | [Relative orders](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Prime powers, squarefree grouping and the prime two. |
| [Finding](#finding) | [C345 v204 selection](../../claims/Yin_C_G0345_v204.md#decision-cyclotomic-resultants-reviewed) | Rational block calculation and R0562 v204. |
| [Finding](#finding) | [Mann attribution](../../claims/Yin_C_G0345_v204.md#orders) | Rational block argument and secondary identification through Evertse only. |
| [Finding](#finding) | [C934 v7 selection](../../claims/Yin_C_G0934_v7.md#decision-finite-quadratic-minima) | Approximation step, R1939 and scope of subsequent edits. |
| [Finding](#finding) | [Product kernels](../../claims/Yin_C_G0934_v7.md#energy) | Mass, concentration and the uniform continuity argument only. |
| [Finding](#finding) | [C147 v186 selection](../../claims/Yin_C_G0147_v186.md#decision-explicit-pisot-return-gaps) | Poisson step and R1453 only. |
| [Finding](#finding) | [Disk sweep](../../claims/Yin_C_G0147_v186.md#torsion) | Probability kernels preserving nonnegative moments with variation contraction. |
| [Finding](#finding) | [C147 v190 selection](../../claims/Yin_C_G0147_v190.md#decision-torsion-corrections-for-divided-traces) | General reduction and R1464 only. |
| [Finding](#finding) | [Circle convention](../../claims/Yin_C_G0147_v190.md#support) | Positive exponent and starting index zero only. |
| [Finding](#finding) | [Atomic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | General modulus, mean square, almost periods, bilateral congruence and finite torsion support. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation restriction and R1668 for scope only. |
| [Finding](#finding) | [Observation boundary](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the denominator warning at integral reciprocal centers. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine data on the reciprocal perturbation space for comparison only. |
| [Finding](#finding) | [R0532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Self-review of the first assertion and opening argument of C262 v2. |
| [Finding](#finding) | [R0562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | Independent check of minimal rational blocks including coincident roots in C345 v204. |
| [Finding](#finding) | [R1453](Yin_R_G1453_v1.md#finding) | Independent check of disk probabilities and their variation bound in C147 v186. |
| [Finding](#finding) | [R1464](Yin_R_G1464_v1.md#finding) | Independent check of the general atomic reduction in C147 v190. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent review of the rank warning, for comparison only. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Independent finite product approximation check in C934 v7. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Independent classes, subtraction, disk and record-scope checks in C917 v225. |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | CEF19 preprint v6, Theorem 1.1 on p. 1, atomless specialization and shift of endpoints for attribution. |
| [Finding](#finding) | [R1969](Yin_R_G1969_v1.md#finding) | Independent review of the period lemma and initial trace reduction in C917 v227, with the separate two-term scope. |
| [Finding](#finding) | [R1971](Yin_R_G1971_v1.md#finding) | Independent check of the rational block, Salem count and trace calculations on the earlier seed in C917 v228. |
| [Finding](#finding) | [Measure and Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, integrability and measure-one irreducible unit factors. |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree and conjugate conditions only. |
| [Finding](#finding) | [Integral convention](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization and logarithmic singularities in the earlier mixed convention. |
| [Finding](#finding) | [Salem’s method](../literature/Smy15/Yin_U002.md#smy15-u002) | Nonreciprocal Pisot construction in §3.1 for identification only. |
| [Finding](#finding) | [Salem–Boyd sequence](../literature/Hir06/readme.md#reciprocal-sequence-method-attribution) | Reversal convention and both signs in (4). |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict inequality on disk boundaries, with multiplicities. |
| [Finding](#finding) | [Cyclotomic degrees](../literature/Bel17/Yin_U001.md#bel17-u001) | Irreducibility and rational degrees used in the relative degree computation. |
| [Finding](#finding) | [Homogeneous equation](../literature/Eve99/Yin_U001.md#eve99-u001) | Proportionality and nondegeneracy in (2.1) only. |
| [Finding](#finding) | [Polynomial Bézout identity](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 over a field for invertibility in the cyclic quotient. |
| [Finding](#finding) | [Sanders edition](../literature/San20/readme.md#arxiv-v5) | Preprint and theorem locator. |
| [Finding](#finding) | [Fourier convention](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Probability on the finite group and sum on its dual. |
| [Finding](#finding) | [Signed cosets](../literature/San20/Yin_U001.md#san20-u001) | Theorem 1.1 for both the defect and the integer differences in the period lemma. |
| [Finding](#finding) | [Torus notes](../literature/Tao10/readme.md#edition) | Author HTML edition and formula transcriptions. |
| [Finding](#finding) | [Measure theory edition](../literature/Tao11/readme.md#edition) | Preliminary edition and pagination. |
| [Finding](#finding) | [Product integration](../literature/Tao11/Yin_U001.md#fubini) | Tonelli for nonnegative functions in the angular and variation integrals, independent of the duplicated display in Theorem 1.7.21. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive unit mass and reproduction for harmonic polynomials on the disk. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, printed p. 322, (1)–(2) and the irreducible Kronecker case. |
| [Finding](#finding) | [Smy15 definition](../../literature/pdf/Smy15.pdf#page=1) | Salem degree and conjugates on p. 1. |
| [Finding](#finding) | [Smy15 construction](../../literature/pdf/Smy15.pdf#page=6) | Both signs and the reciprocal exception on p. 6. |
| [Finding](#finding) | [Hir06](../../literature/pdf/Hir06.pdf#page=9) | Published p. 504, §3.1, equation (4), method only. |
| [Finding](#finding) | [Sha23](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44 for the circle comparison and perturbation on exterior disks. |
| [Finding](#finding) | [Bel17](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Author notes pp. 6–7, Theorem 7 and subsequent irreducibility and field degree. |
| [Finding](#finding) | [Eve99 equation](../../literature/pdf/Eve99.pdf#page=2) | Equation (2.1) and the proper-subsum condition on p. 2. |
| [Finding](#finding) | [Eve99 attribution](../../literature/pdf/Eve99.pdf#page=3) | Rational formulation of Mann’s Theorem 1 before Lemma 1. |
| [Finding](#finding) | [Gauss’s lemma](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, content, primitive products and polynomial unique factorization. |
| [Finding](#finding) | [Extension of embeddings](../../literature/pdf/Hun74.pdf#page=286) | V.3.8, pp. 260–261, common splitting field over the two isomorphic root fields. |
| [Finding](#finding) | [San20 conventions](../../literature/pdf/San20--arxiv-v5.pdf#page=1) | Preprint v5, §1, probabilities and transform on p. 1. |
| [Finding](#finding) | [San20 theorem](../../literature/pdf/San20--arxiv-v5.pdf#page=2) | Theorem 1.1 on p. 2, integer coefficients and uniform sum of absolute values. |
| [Finding](#finding) | [Dominated convergence](../../literature/pdf/Tao11--author-preliminary.pdf#page=127) | Theorem 1.4.49, p. 111, bounded kernels against finite product variation. |
| [Finding](#finding) | [Fejér products](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | Proof of Proposition 9, convolution, product formula and mass only, with no quantitative rate. |
| [Finding](#finding) | [LSV13 passage](#lsv13-source) | Preprint v2, §3, pp. 9–10, Fourier method and Theorem 3.2 at their free-lattice scope. |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | Keys for the cited works, including Man65, CEF19 and LSV13. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active selection and objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted degree and completion alternatives, for scope only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure for all nonzero integer polynomials and both alternatives, for scope only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full arithmetic observation and scope of the period question. |
| [Finding](#finding) | [Periodic lifts](../../strategies/Yin_S_G0004.md#periodic-lifts) | Fixed-seed question and distinction from the two-term construction only. |
