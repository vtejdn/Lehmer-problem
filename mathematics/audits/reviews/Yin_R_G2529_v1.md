---
author: Yin
---

# Two powers in separate relations and the count of admissible exponents

## Finding

At 2026-12-28T14:58 UTC I found the full argument of [C147 v296](../../claims/Yin_C_G0147_v296.md#statement) valid at its stated scope, including (1)–(7), the examples and the conditional criterion on strict records.
I reviewed the unassessed file with SHA-256 `D966E1EFBF9DAF30A4824E774F0494157F6AD1FEABF947E463F3F6E005A8EC5E` for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my first findings from the candidate and the requisite mathematical passages before consulting prior assessments, reviews or strategy references.
I received no development discussion, author defenses or prior verdict on the candidate.

### Conjugate fibers

The absolute height counts the finite places even for a nonintegral root.
On each rational orbit the sum of the heights is exactly the total logarithmic measure of the primitive minimal polynomial.
Gauss's lemma thus gives (2) with the logarithm of the positive content added separately, and a shift by a power of the variable costs zero.
Computing all powers in a common field gives \(m_j=d_j j h_{\rm abs}(\alpha)>0\) by the nontorsion hypothesis.
The ratios for \(m_l\) follow since \(l=Ab=Ba\).

The rotations of \(F_2\) indexed by the \(A\)-th roots of unity permute under Galois conjugation, and their product has algebraic integer coefficients even for negative exponents.
The local order at a nonzero point is the total multiplicity in its entire \(A\)-th power fiber.
Extending each embedding of \(\mathbb Q(\alpha^l)\) to the algebraic closure carries the fiber containing \(\alpha^b\) to the corresponding conjugate fiber with the same total \(t_2\).
There are \(d_l\) disjoint such fibers, each charged at \(t_2 h_{\rm abs}(\alpha^l)/A\) in (2).
The other product gives the charge \(t_1 h_{\rm abs}(\alpha^l)/B\) per fiber, proving (3).

The selected set is finite and Galois invariant, contains \(\alpha^g\) and gives a primitive squarefree polynomial of positive measure.
For fixed \(\xi^A=\gamma\), equality of two values of \(\xi^B\) forces the quotient of the points to have order dividing both \(A\) and \(B\), hence to be one.
The distinct values lie among roots of \(F_2\) of total multiplicity \(t_2\), by the order test on this very fiber even when \(\gamma\) is unrelated to \(\alpha^a\).
This charges at most \(t_2 h_{\rm abs}(\gamma)/A\) per distinct root of \(F_1\).
Summation, the symmetric charge and (3) give (4), also for repeated factors or \(a=b\).

### The four equations and the examples

For \(k\ge2\) terms, BS13, Theorem 2.1, p. 556, applies on one period with imaginary frequencies.
For \(t\ge0\) and a positive probability \(\eta\) of normalized modulus below \(e^{-t}\), it gives \(1\le (C/\eta)^{k-1} e^{-t}\).
The bound \(\eta\le C e^{-t/(k-1)}\) also holds when \(\eta=0\).
Integrating against \(2t\,dt\) gives squared logarithmic norm at most \(2C(k-1)^2\).
A normalized monomial has logarithm zero.
The probability mean and integration against each character now give \(\log L(F)\le m(F)+O(k)+\log k\) directly for the original coefficients, including content.

Each rotation product uses at most \(T\) factors, so the two blocks of generators \(Au_1,Bu_2\) suffice with radius \(RT\).
Translation before rotation changes the products only by Laurent units.
At least one generator is nonzero, and choosing one lift per exponent preserves every coefficient and the nonzero specializations.
Submultiplicativity gives the stated \(H_0\), with \(\log S+\log(2+H_0)\ll n\log(2nRT)+\log(2+M)\).
The four order tests define one function of the full vector, bounded everywhere by its first entry.
Both power substitutions are unramified away from zero, so v290 (1) with \(\ell=1\) selects exactly \(W\).
For \(f(x)=\log(2+x)/x\) and \(C\ge1\) we have \(f(x)\ge f(Cx)\ge f(x)/C\) for \(x>0\).
Thus the parameter comparison and (4) yield (1) with an absolute constant.

The first example uses [Eisenstein's criterion](../literature/Hun74/readme.md#eisenstein), Theorem III.6.15, pp. 164–165, over \(\mathbb Z\) at \(2\).
Indeed a nontrivial monic factorization of \(X^A-2\) over \(\mathbb Q\) would be integral by Gauss's lemma.
Modulo two both factors would be positive powers of \(X\), making the product of their constant terms divisible by four.
Thus the \(A\) simple roots all lie over \(2\), \(t_2=A\), and all three upper bounds in (4) equal \(\log 2\).
With generators \(1,A\) in the separate rows, \(Z=O(\log(2+A))\), so the proposed replacement costing \(O(1/A)\) fails.
In the second example \(2^A\ne3\), and the \(A\) roots over \(3\) contribute \(\log 3\) to the unfiltered sum but have order \(A>1\) in \(G_2\).
Only \(2\) passes the filter, as claimed.
In the rational example the two linear rows give singleton root sets, and coprimality leaves just \((2/3)^g\) in the common selection.
The primitive leading coefficients give \(a\log3,b\log3,l\log3\) for the corresponding measures and equality at \(g\log3\) in (4).

### Cancellation and the integer generators

For each pair the presentation of v291 (3) used in v292 preserves the quotient before specialization.
The digit differences have exponentially bounded coefficients in \(1+h_i\), and a lift costs at most \((2R_0+1)^{n_0}\) terms.
These bounds give the displayed budget for \(n_0,R_0,S_0,H_0\) since \(0\le h_i\le H\).
Taking the positive part of either order difference is subadditive and bounded by the sum of the two orders.
Thus v292 applies to the whole reduced primitive row with \(\ell=2\), including factors of measure zero.
The two inputs of that construction are nonzero before the last substitution.
After it only the selected row must survive, and its prescribed zero rules out a monomial or the zero lattice map.

In v292 the intermediate map factors through the character lattice, and the divisor product there maps to the row times the cyclotomic correction up to a scalar and a monomial.
A killed cyclotomic argument contributes a nonzero initial scalar, either \(\Phi_j(1)\) for \(j>1\) or the transverse exponent for \(j=1\).
The initial coefficient operation introduces no exponents outside the projected support.
Removing its scalar preserves this containment and leaves the surviving correction of measure zero.
Keeping any nonzero integer multiplier preserves support and costs the logarithm of its absolute value.

The determinant basis in v289 gives radius \(2n_0R_0\) in real coordinates and index \(J\le D_j\) with the stated logarithmic bound from v292.
The rank is positive because the final support has at least two points.
After subtraction of \(v_0\), the coordinate bound doubles and multiplication by the order \(J\) of the quotient lattice gives integral coefficients \(k_j\).
Euclidean division of each projected basis vector by \(J\), also for negative values, leaves one integral remainder sum \(k_0=\lambda(v-v_0)-\sum_j k_j q_j\) of modulus at most \(\sum_j |k_j|\).
This proves the claimed integer box with \(r+1\) generators.
Taking maxima of the radii and adding the two dimensions still costs at most \(\exp(C(1+H))\) for \(n+\log(2+R)\).
Substitution in (1), dropping the bounded reciprocal of \(\log(2+Z)\) and absorbing fixed powers into the exponential, gives (5).
For the cancellation example the original moduli are bounded by \(4\) and \(2\).
Division by \(1-Y\) gives \(1+Y+\cdots+Y^{k-1}+Z\) and \(1\), so the first image has measure \(\log k\) despite the original vanishing pair.

### Exponents and records

Under degree preservation, (2) gives \(a\mu\le M_0\) for every member, hence \(T\le M_0/\mu\) for every pair.
Since \(m_l=l\mu\), (5) yields (6) even for two copies of one witness.
The same monotonicity of \(f\) yields the common box variant.
The diagonal bounds every member by \(U\), so \(E\) is finite and empty for \(U<1\).
For each \(l\) there are at most \(\tau(l)^2\) ordered pairs of divisors, and the stated prime split gives \(O_\varepsilon(U^{1+2\varepsilon})\) for the sum when \(U\ge1\).
For distinct indices their difference is a nonzero multiple of their gcd, giving reciprocal spacing at least \(1/U\).
Packing the closed reciprocal interval proves the first inequality of (7), including the infinite endpoint.
Using \(1/U\) as the lower endpoint for a nonempty tail removes the additive one.
Splitting at \(\sqrt U\) proves the total bound and the initial segment through \(\lfloor\sqrt U\rfloor\) verifies its optimal order.

The strict minima used in C933 v35 include all integer competitors of bounded degree.
Attainment follows from the coefficient bound at measure at most \(\log 2\), and strict decreases tending to zero give irreducible units after normalization.
If \(L=\mathbb Q(\alpha^j)\) were a proper subfield of \(K'=\mathbb Q(\alpha)\), all extensions of a given embedding of \(L\) would give equal moduli on \(\alpha\).
The norm \(\gamma\) to \(L\) would then have total logarithmic measure \(\mu/[L:\mathbb Q(\gamma)]>0\) at a smaller degree, contradicting strict decrease.
This part of R1890 suffices without the separate code estimates.

Along such records \(1/\mu=K\to\infty\), and the hypotheses on \(H,M_0\) give \(U=K^{1+o(1)}\).
The total and tail estimates therefore have the claimed exponents.
On an infinite subsequence of every hypothetical shrinking record sequence, a fixed positive excess in the exponent of the least common multiple would contradict (6).
Two distinct indices comparable to \(K\) with the stated separation give this excess since their gcd divides their difference.
The constant in \(\gg K^{1+\delta}\) can be absorbed by reducing \(\delta\).
The argument constructs no such witnesses and decides neither alternative of the unrestricted problem.

### Source evidence and limits

I checked the cited normalization and algebra statements against the retained source inspections, using Smy08 for the degree factor in the height.
The first example names Eisenstein's criterion without a locator in the candidate body.
The Hungerford passage identified above supplies the matching attribution, and the example also follows from the direct calculation here.
I could not reproduce the full candidate digest recorded in R1481 from the present pre-assessment body of v204.
I checked the needed sublevel estimate directly against BS13 as above, independently of any whole-file correspondence for v204.
The pre-assessment bodies of v289–v292 and C933 v35 matched the respective reviewed digests.
I found no unresolved source dependency in the stated argument.
I did not re-audit the original publications, all upstream proofs, the development history or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0147_v296.md#origin) | Mathematical roles of the rotations and conjugate counts, with the provenance references checked for context only. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v296.md#statement) | All nonzero nontorsion algebraic inputs, positive powers, integral Laurent relations, box parameters, (1) and both degree qualifications. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0147_v296.md#fibers) | Height normalization, multiplicities, integral rotations, selection and (2)–(4). |
| [Finding](#finding) | [Box](../../claims/Yin_C_G0147_v296.md#box) | Coefficient length, four lifts, order rule, parameter comparison and (1). |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0147_v296.md#drop) | Degree loss, unfiltered cost and the nonintegral equality case. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0147_v296.md#rows) | Independent pairs, subadditivity, singular images, integral coordinates, content, (5) and the cancellation example. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0147_v296.md#count) | Variable witnesses, diagonal pairs, uniform box version, divisor sum, closed intervals, tails and sharp order in (6)–(7). |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0147_v296.md#records) | Conditional sequence, asymptotics, sufficient witnesses and their quantifiers. |
| [Finding](#finding) | [Power question](../../strategies/Yin_S_G0048.md#powers) | Heading and locator only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the unrestricted target only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | All integer competitors, normalization and alternatives only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability measure, Laurent shifts, circle formula and total logarithmic measure. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, all places, field extension, leading coefficient and positivity. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over the integers and primitive products. |
| [Finding](#finding) | [Eisenstein](../literature/Hun74/readme.md#eisenstein) | Theorem III.6.15 for the monic example at the prime two. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 on one period with purely imaginary frequencies. |
| [Finding](#finding) | [Normalized sublevels](../../claims/Yin_C_G0147_v204.md#blocks) | First paragraph only, including the uncentered normalized logarithm. |
| [Finding](#finding) | [Torus degree](../../claims/Yin_C_G0147_v289.md#height) | Uniform bound on the logarithm of the degree used in v292. |
| [Finding](#finding) | [Character coordinates](../../claims/Yin_C_G0147_v289.md#count) | Divisor support in a translated real box and the index of its generating sublattice. |
| [Finding](#finding) | [Order selection](../../claims/Yin_C_G0147_v290.md#selection) | Equation (1) for four nonzero images with the first order as budget. |
| [Finding](#finding) | [Parameter](../../claims/Yin_C_G0147_v290.md#sumsets) | Dependence on the box data and positive branch of (1). |
| [Finding](#finding) | [Complex presentations](../../claims/Yin_C_G0147_v291.md#box) | Method of normalization and lifting for comparison only. |
| [Finding](#finding) | [Group presentation](../../claims/Yin_C_G0147_v291.md#presentation) | Common translation, coefficient control via digit differences and (3) as used in v292. |
| [Finding](#finding) | [Intermediate selection](../../claims/Yin_C_G0147_v292.md#statement) | Full primitive row with subadditive rule and nonzero final image. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0147_v292.md#projection) | Character lattice factorization and degree bound. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0147_v292.md#orders) | Positive and zero measure factors and the auxiliary product before the last substitution. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0147_v292.md#support) | Translated support containment and first nonzero coefficient at killed arguments. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0147_v292.md#height) | Lift parameters for either reduced row before final substitution. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict minima and norm descent for every positive exponent. |
| [Finding](#finding) | [R1481](Yin_R_G1481_v1.md#finding) | Comparison of the normalized sublevel calculation only. |
| [Finding](#finding) | [R2495](Yin_R_G2495_v1.md#finding) | Degree, divisor support and index in v289. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Uniform order selection and the positive lower bound in v290 (1). |
| [Finding](#finding) | [R2521](Yin_R_G2521_v1.md#finding) | Normalization comparison and group presentation in v291. |
| [Finding](#finding) | [R2522](Yin_R_G2522_v1.md#finding) | Intermediate orders, subadditivity, projected support and joint height in v292. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | The strict record reduction and all-power degree preservation only. |
