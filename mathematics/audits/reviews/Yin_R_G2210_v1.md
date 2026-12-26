---
author: Yin
---

# Independent review of common divisors and the sharp height threshold for sparse rational functions

## Finding

At 2026-12-26T18:29 UTC I reviewed the entire working version of [C904 v276](../../claims/Yin_C_G0904_v276.md#statement) for Sheng Yin as an isolated Codex reviewer with no role in developing the proof.
The file had SHA-256 `70372B16BE50079344CB521E1C4A42200A873D5CFAFAD953BC5576E88E89B317`.
I formed my initial findings from the statement, all six arguments and the mathematics of the cited inputs, cutting off assessment histories.
I then checked the source evidence and its limits.
I used no development discussion, author defense, earlier project verdict or inherited review coverage.

**I found no mathematical gap in the theorem.**
The conclusions include eventual nonvanishing with unrestricted rational coefficients, (3) with bounded integral coefficients, the boundedness equivalence for the primitive list, the elementary limit and the sharp lower bound (4).
The support cap is fixed throughout.
One attribution check remains below.

### Heights and small values on the torus

With integer orders the local factor \(ef\) times \(\log |z|_v\) is \(-f\operatorname{ord}_{\mathfrak p}(z)\log p\).
Taking the maximum therefore gives \(-\min_j\operatorname{ord}_{\mathfrak p}(z_j)\log\mathrm N\mathfrak p\), including its sign when every entry is divisible.
Under extension the minimum scales by the ramification index, the log norm by the residue degree, and the sum of the relative products \(ef\) is the extension degree.
Counting both complex embeddings gives the same invariance at infinity.
This checks (2), its specialization to an ideal of integral values and the ratio formula by projective rescaling.

In (5) the bad translations contribute at most \(\delta^2/4\) to a mean of \(\delta^2\).
Outside them the difference polynomial loses a term while retaining the designated coefficient exactly, even with complex coefficients.
The estimate \(\delta^{2+\lambda_{s-1}}\le 2C_{s-1}(8t)^{\lambda_{s-1}}\) gives the claimed exponent, including when \(8t/\delta\ge1\) by the trivial probability bound.
For the normalized list the entry containing a largest coefficient controls every lower tail of the maximum.
Integrating the exponential bound and using the upper bound \(\log s\) proves (6) and justifies the subsequent logarithmic truncations.

### Prime selection and the archimedean limit

Separate shifts in \(Y\) are units at torsion points.
A common factor of all coefficient polynomials would divide the entire list.
Over \(\mathbb Q(X)[Y]\) a common positive-degree factor would descend by primitivity to the Laurent ring, since the nonzero constant terms exclude \(Y\).
Bézout is applied over the field of fractions, so clearing denominators yields the required integral \(J(X)\) without assuming a multivariate principal ideal property.

For the product of the distinct primes, a prime multiplier coprime to the product preserves the minimal polynomial by squarefreeness modulo that multiplier.
Iteration and the Chinese remainder theorem give the full uniform product orbit.
Weak convergence and the null zero set in (5) allow the preceding tuples to avoid \(J=0\).
Induction also keeps every nonzero coefficient polynomial nonzero there.
A common prime upstairs must lie over a divisor of \(J(\xi')\).
At each such divisor at least one polynomial survives reduction, so even if all the others vanish identically the common nonzero residue roots form a finite set.
Avoiding their orders and the residue characteristics works for **every** prime above that divisor, since the geometric sum rules out reduction of a primitive root of the new prime order to one.
Outside this finite test the cleared identity suffices, including at the new prime itself.
The individual complex roots exclude only finitely many more choices.

For \(C>0\), dividing by \(C\) gives uniform logarithmic tails and continuous truncated integrals, hence a bounded continuous \(J_1-\log C\) there.
The exceptional closed set \(C=0\) is Haar-null.
Closed shrinking neighborhoods control the omitted orbit mass by weak convergence, while induction supplies convergence for the unbounded term \(\log C\).
Fubini applies by (5) and the upper bound for the fixed list.
For each fixed preceding tuple the identity with \(J\ne0\) precludes simultaneous zeros on every last circle.
There are finitely many preceding embeddings, so one last prime achieves a prescribed error at all of them while meeting the finite exclusions.
Taking that error to zero proves (7) from the coprime integer base case.

### The fixed graph and the moving lattice

For a nonconstant map the normalized graph is integral and projective, has dimension \(r\), and agrees with the base on the dense open domain used in the proof.
A proper closed subset cannot contain lifts of a generic subsequence, by restriction to this open set.
Finite normalization applies over both \(\mathbb Q\) and \(\mathbb Z\).
The auxiliary embedding retains the normalized generic fiber, and the integral model dominating \(\operatorname{Spec}\mathbb Z\) is flat by torsion freeness.
The projective pullbacks are generated on vertical curves and their archimedean maximum weights are plurisubharmonic in local frames.
The base metric uses the sum of the factor weights.

In BS26 the required bigness is geometric.
Pullback injects the \((m+1)^r\) base sections, while nonnegative height and the dense lifts of torsion points give both minima zero.
Thus Theorem 4.22 and Corollary 6.12 give the differentiability used by Proposition 6.4.
The last projective factor gives a fixed adelic direction even if its image has smaller dimension.
Its height is precisely (2).
This invocation provides a common global limit without requiring ampleness of the base pullback or an estimate for a singular local test.
For a constant map the height is already constant.
The sequence in (7) is generic since a nonzero equation over a number field yields a nonzero rational equation by taking its conjugate product.
It identifies the common limit in both cases.

Bilu applies in fixed dimension to strict small tuples with all embedding multiplicities.
The capped logarithm is bounded and continuous even at joint zeros.
The upper excess and \(B^-\) are each bounded in mean by the sum of the heights of the finitely many support monomials.
Thus \(\limsup A\le H_{\mathbb T}\), and \(0\le B^+=A+B^- -H\) forces \(B^+\to0\) and \(A\to H_{\mathbb T}\).

After fixing the coefficient matrix, diagonal extraction stabilizes every fixed relation.
Saturation gives an integral basis for the quotient, and finite generation makes the factorization through it simultaneous on a tail.
For a proposed common nonunit of the fixed \(P_j\), **all** differences of distinct exponents of that factor form a fixed finite set, however large its support.
Eventually none maps to zero.
Thus the factor stays a nonunit, also in the single-term case with coefficient of modulus greater than one.
Cancellations in products cannot destroy divisibility under substitution, and a vanishing cofactor would give a zero original polynomial.
Rank zero leaves relatively prime constants.

Fixed lifts of the quotient basis bound the new coordinate heights by fixed multiples of the maximum in (1).
Each nonzero fixed character eventually differs from one by independence, which excludes every fixed proper subgroup by the character argument in v274.
A rational equation on an infinite subsequence would contain the full orbits in its closed zero set, contradicting Bilu and (5).
Taking conjugate products gives algebraic genericity.
For the moving integrals the Fourier coefficients tend to the Haar coefficients, and the displayed product approximation by circle kernels gives weak convergence.
The truncation error on the image measures is controlled on the original tori by (5).
This proves (3) by extraction from every subsequence, with no bound on the original dimension.

### Recovery of the coefficient vector

I checked (1) of v271 at \(L=\mathbb Q\).
The finite-place difference inequality gives the lower bound \(-2h(a)\) for each ordered pair after averaging over embeddings of a common normal field.
For \(m\ge2\) reflection and the logarithm series with \(t=1-1/m\) bound the squared modulus of the reflected mean by \(2h(a)+(2\log m+1)/m\).
Replacing reflected values by phases adds at most \(4h(a)\).
The projection estimate gives \(k\le\mathbb E\|I-G\|_{\rm HS}^2+2\mathbb E\|U-W\|_{\rm HS}^2\) in that notation, hence the stated \(16h_{ij}+6\log(2m_{ij})/m_{ij}\) per unordered pair.
Degree one is covered by the trivial phase bound.
Quotients of distinct monomial values are nontorsion, so small height and bounded-degree finiteness force their degrees uniformly to infinity.
The bound on the integer dimension loss tends to zero even for the at most \(s^2\) **distinct** sums of exponents, whose monomial heights are at most twice the maximum in (1).
Thus the loss is eventually zero, and linear independence on the original support also proves nonvanishing for arbitrary nonzero rational coefficient vectors.
Repeated sums are collected before testing independence, so all coefficients of \(P_jF_1-P_1F_j\) vanish regardless of the number of representations of a sum.

A solution with \(P_1=0\) is zero.
Otherwise a reduced denominator of the common multiplier divides every \(F_j\) over the rational Laurent ring and must be a unit by Gauss's lemma.
In each coordinate the leading and trailing coefficients multiply in a domain, so support containment forces the multiplier's maximum exponent to be at most zero and its minimum exponent to be at least zero.
This proves uniqueness up to a rational constant.
The embedding matrix is invertible by the separating-element Vandermonde argument, so the stacked equations retain rational rank \(s_0-1\) over the algebraic closure.

Restricting each local maximum to entries \(1,j\) gives \(h(u_j)\le H\).
All selected matrix entries have height at most \(H+o(1)\), even when the selected rows come from different embeddings.
A minor of size \(b=s_0-1\) has at most \(b!\) products of \(b\) entries, giving a bound depending only on \(s\) times \(1+H\) in any common field.
The nonzero vector of signed maximal minors spans the kernel and its projective height is bounded by the sum of the coordinate heights.
Primitivity identifies it with \(\log L\).
The reverse bound follows from (3) and (6), and \(k=1\) permits only a unit.

### The threshold and its scope

In one variable Jensen and reversal cover either nonunit endpoint.
With unit endpoints a nonreciprocal product has a nonreciprocal monic irreducible factor after signs are removed.
It has neither zero nor one as a root, so Smy71 gives the bound in total logarithmic measure.
For the powers \(1,n,\ldots,n^{r-1}\), every fixed nonzero difference has nonzero image eventually.
Injectivity on support **and on its sum set** lifts a reciprocal pairing, including its common sign and translation.
Fourier convergence with (5) therefore transfers both nonnegativity and the nonreciprocal bound.

If all pairwise quotients were signed monomials, coprimality would force every entry to be a unit.
Removing the chosen pair's gcd costs its nonnegative measure.
Jensen in \(T\) gives the joint integral of the reduced pair.
Reciprocity of \(F+TG\) forces the \(T\)-shift to be one and \(G=\pm X^v F(X^{-1})\).
The moduli then agree on the torus, and reciprocity of \(F\) itself would contradict the choice of pair.
Hence (8) applies to \(F\) in this remaining case.
A violation of (4) supplies a bounded-height subsequence, hence bounded coefficients on it, contradicting (3) and the joint integral bound.
For fixed \(s\) and \(\varepsilon>0\) this gives \(H\ge\log\theta-\varepsilon\) for all admissible nonelementary lists once the maximum in (1) is sufficiently small, since failures at maxima tending to zero would give such a sequence.
There is no error estimate for growing caps.
For elementary lists the joint logarithm vanishes.
Rational rescaling preserves \(H\), with the common-factor hypothesis still required after primitive normalization.

The cubic and its reverse attain the limit with six terms in total.
As a separate finite-place check, their sum is \(-X(1+X)\) and the cubic is \(-1\) at both \(0\) and \(-1\), excluding common reductions at every integral input.
The cubic has no rational root and both critical values are negative, so its conjugate pair has modulus \(\theta^{-1/2}\).
The joint integral is \(\log\theta\), and the largest support height at \(2^{1/n}\) is \(3\log(2)/n\).
Sharpness is for the universal constant, with no assertion of attainment for each smaller cap.

The record example uses bounded-degree attainment and norm descent in C933 v35.
A proper power subfield would give a smaller-degree unit with positive measure at most the record measure, since the moduli agree over each embedding of that subfield.
For the two factors in v275 the input heights are at most \(L\mu/d\) under its independence conditions.
Their opposite triangles are not translates and irreducibility follows by Eisenstein at a simple root of the corresponding binomial and inversion.
These are applications or comparisons only.
This review makes no Task determination and gives no bound on the support of an arbitrary record polynomial.

### Source evidence

I accept the cited external inputs at the statement and applicability scopes in the linked local source records.
I checked the interfaces against those records, including the BS26 author typescript locators on pp. 13–16, 22 and 30–32, without reopening original files or auditing the external proofs.
The endpoint qualification in the Smy71 coefficient lemma does not affect the theorem used here.
I found no unsupported external premise.
The one-polynomial limit in v276 lines 334–337 is a case of the specialization result commonly called Boyd–Lawton.
The cited sections supply no verified attribution for that result.
The responsible agent should check an exact source locator for this attribution.
The local Fourier and tail proof establishes the needed limit independently.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0904_v276.md#statement) | All hypotheses, (1)–(4), coefficient normalization, examples and scope. |
| [Finding](#finding) | [Uniform lower tails](../../claims/Yin_C_G0904_v276.md#sublevel) | Difference induction, normalized truncation and (6). |
| [Finding](#finding) | [Torsion calibration](../../claims/Yin_C_G0904_v276.md#calibration) | Coefficient induction, simultaneous prime exclusions and convergence in (7). |
| [Finding](#finding) | [Fixed graph](../../claims/Yin_C_G0904_v276.md#fixed) | Model, positivity, minima, generic lifts, common height limit and local estimates. |
| [Finding](#finding) | [Moving supports](../../claims/Yin_C_G0904_v276.md#moving) | Saturated quotient, preservation of a fixed factor, strictness and convergence of integrals. |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0904_v276.md#coefficients) | Independence, convolution, uniqueness, embedding rank and bounds for minors. |
| [Finding](#finding) | [Sharp bound](../../claims/Yin_C_G0904_v276.md#threshold) | (8), reciprocal alternative, subsequences, elementary case and sharpness. |
| [Finding](#finding) | [C904 v271, (1)](../../claims/Yin_C_G0904_v271.md#statement) | Dimension loss over the rationals for the support and its sum set. |
| [Finding](#finding) | [C904 v271, phase estimate](../../claims/Yin_C_G0904_v271.md#phases) | Product formula, reflection and constants for (3). |
| [Finding](#finding) | [C904 v271, rank estimate](../../claims/Yin_C_G0904_v271.md#rank) | Gram and scaling errors, projection and integrality. |
| [Finding](#finding) | [C904 v274, strictness](../../claims/Yin_C_G0904_v274.md#generic) | Character criterion and the closed-set argument. |
| [Finding](#finding) | [C904 v274, graph](../../claims/Yin_C_G0904_v274.md#graph) | Fixed rational map construction and its extension to the last projective factor. |
| [Finding](#finding) | [C904 v274, torsion](../../claims/Yin_C_G0904_v274.md#torsion) | Cyclotomic orbit proof for a product of distinct primes and the trinomial irreducibility test. |
| [Finding](#finding) | [C904 v274, conventions](../../claims/Yin_C_G0904_v274.md#orbit) | Independence premise of the comparison and the valuation conversion only. |
| [Finding](#finding) | [C904 v275, window](../../claims/Yin_C_G0904_v275.md#statement) | (1)–(3) and the two denominator factors under the stated independence conditions. |
| [Finding](#finding) | [C904 v275, comparison](../../claims/Yin_C_G0904_v275.md#overlap) | Two- and four-variable calibrations as context for the extension, without relying on (18). |
| [Finding](#finding) | [C933 v35, records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases, unit reduction and the norm descent in the example. |
| [Finding](#finding) | [C933 v4, place formulas](../../claims/Yin_C_G0933_v4.md#weights) | Field invariance and projective normalization used in v271 only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Jensen, field-independent absolute height, bounded-degree finiteness and the torsion exception. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Integer orders, norm weights and absolute height in §2. |
| [Finding](#finding) | [Hun74, Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | Content over a UFD and the primitive factor argument. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 for the polynomial ring over the fraction field. |
| [Finding](#finding) | [The26b U006](../literature/The26b/Yin_U006.md#integer-normalization) | Tags 032F, 032R and 0335 for finite normalization of both closures. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for the separable extension degree sum in the place calculation. |
| [Finding](#finding) | [Mil22, separability](../literature/Mil22/readme.md#finite-splitting-field) | Distinct conjugates and the extension count in the rank estimate. |
| [Finding](#finding) | [BS26 edition](../literature/BS26/readme.md#edition) | Identification and pagination of the author typescript used by U001. |
| [Finding](#finding) | [BS26 U001, metrics](../literature/BS26/Yin_U001.md#adelic-divisors) | Adelic model and metric conditions, point heights and both minima. |
| [Finding](#finding) | [BS26 U001, height convergence](../literature/BS26/Yin_U001.md#equidistribution-height) | Theorem 4.22, Proposition 6.4 and Corollary 6.12 for a fixed arbitrary adelic direction. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Theorem 1.1 and Lemma 2.1(d) with bounded continuous tests in fixed dimension. |
| [Finding](#finding) | [Smy71 U001, theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, unit endpoints, excluded roots and the multiplicative constant. |
| [Finding](#finding) | [Smy71 U001, scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Relevance of the endpoint qualification and scope of the irreducible reduction. |
