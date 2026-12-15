---
author: Yin
---

# Proximity on a fixed curve over varying number fields

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T21:53 UTC I found the full [statement of C933 v46](../../claims/Yin_C_G0933_v46.md#statement) supported, including (1)–(3), the local assertion (5), the consequences by genus and the stated limits.
The field inequality is an accepted external input for triples.
The conclusion supplies neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development summaries or a defense of the proof.
I received the fixed locator and digest, Task and allocation scope, the two local questions and the instruction to use Ope26u-U001 at its accepted external scope.
Before reading the candidate I verified SHA-256 `30E7DCBD36E65428C0F43D68E4EA4DC56D37158F5FB712AFA81D6300FD8CA259`.
This finding covers the 29,421 bytes through line 421 before any decision append.
I read the applicable rules and Task materials, the fixed argument, the mathematical inputs and the relevant original passages.
I formed my first findings before consulting prior project verdicts, then checked the applicable decisions, findings, bindings and source acceptance limits.
The entry in `mathematics/erratum.md` concerns C147 v223 and affects none of the inputs here.
I made no Claim or Task decision.

### Local comparison

At a prime above \(p\), the logarithm with \(|p|_p=p^{-1}\) carries the factor \(1/e\).
The local degree \(ef\) therefore gives exactly \(-v_{\mathfrak p}(z)\log N\mathfrak p\).
Completion preserves the value group and residue field by approximation, and the degree sum includes all primes in the separable extension.
A complex place contributes two equal logarithms to the embedding sum.
Thus scaling cancels by the product formula, zero coordinates cause no problem, and putting one nonzero entry equal to one gives nonnegativity.
Vojta's sum divided by \([F:L]\) needs one further division by \([L:\mathbb Q]\).
For a bound over the completed algebraic closure at \(v\), the factor at \(w\) is \([F_w:L_v]\), including the factor two for a complex place over a real one.
Summing the absolute bounds over any subset and dividing by \(n\) costs at most \(\sum_v c_v/[L:\mathbb Q]\), as in (4).

The coefficient normalization of a fixed nonzero row is a local constant supported at finitely many places.
At infinity, passing from the maximum norm to the Euclidean norm has a bounded logarithmic cost in each fixed dimension.
The wedge expressions are scale invariant and nonnegative by the minimum order inequality and the Gram determinant identity.
These comparisons respect the grouping of conjugate embeddings.

I checked (5) for an arbitrary nonempty finite list, allowing repeated maps and different line bundles.
Only the effective Cartier divisors \(B_j\) on the same complete curve enter Vojta's Lemma 8.9.
After omitting identically zero pullbacks, the residual orders \(\operatorname{ord}_P(B_j-B)\) are nonnegative and at least one is zero at each closed point.
The supports of the residual divisors have empty total intersection, even if some intersect pairwise.
Off \(B\), the indices admitted by the lemma are exactly those with finite values at \(y\).
This set is nonempty and the difference of the two minima is bounded by the maximum of the individual error bounds on it.
In particular, no equality of degrees, pairwise disjointness or nonvanishing of every section at \(y\) is required.

For the minors against a mark, on a chart with \(U_i\ne0\) the affine differences generate the maximal ideal by the closed immersion.
Its order in the discrete valuation ring is one.
Zero forms and identically vanishing restrictions play no role.
The minimum for the other forms uses the maximum absolute minor, so the fixed norm adjustments give precisely the point proximity up to the stated error.
Additivity gives (5) for split common support, with exact finite equality away from the fixed exceptional places.
The same reasoning on the target of \(\phi\) uses the order of the pulled-back point ideal separately on every branch, which may exceed one.
For distinct marks the common divisor is zero, so every term except a largest one is bounded by a pairwise minimum.
This gives the sum comparison for nonempty \(T\).

### Heights and three fibers

A nonconstant coordinate ratio cannot have a nowhere vanishing denominator section since global regular functions on \(C\) are constant.
The divisor of zeros of that section has positive degree \(D\).
For a geometric divisor one may calculate heights over a fixed field of definition and its compositum with the point field.
Degree, genus and absolute heights have the required base change laws.
An effective representative gives a lower bound off its support, and the finitely many geometric points on that support have fixed finite global heights.
This last step also handles the zero divisor.

For \(e'=\deg D'\) and \(W=D D'-e'A\), both classes \((g+1)A\pm kW\) have degree \((g+1)D\).
The curve is smooth with full constant field, so Riemann–Roch gives \(h^0\ge (g+1)D+1-g>0\) for either sign.
The lower bounds give (6) after division by \(kD\), using \(h_A=D\tau+O(1)\).
For fixed \(k\) the additive error divided by \(H\) tends to zero and the remaining upper bound is at most \((g+1)\limsup(\tau/H)/k\).
Letting \(k\) increase gives (3) without any field or prime condition.
Taking \(k=1\) and summing the nonnegative point terms over all places gives (7), including bounded heights in unbounded degree.

The initial nonconstant ratio extends to a finite map by normality, properness and nonconstancy.
In the marked construction one tracks both the marks' images and branch values, since local orders multiply.
When the maximal degree is \(d>1\), taking images under the chosen minimal polynomial strictly reduces the number of degree-\(d\) values.
No image has higher degree than its preimage, and the added branch values are rational infinity and finite critical values of degree at most \(d-1\).
Thus the pair consisting of maximal degree and its count decreases lexicographically.
At the rational stage the three nonzero orders \(a,c-a,-c\) sum to zero and have both signs, even for negative exponents.
Away from \(0,1,\infty\) the only critical point is \(a/c\), sent to one.
The four specified points therefore have three images including all new branch values.
This proves termination over the fixed \(L\) and agrees with the marked theorem.

Each of the three fibers has degree \(b\), so every local multiplicity is at most \(b\).
In characteristic zero the differential of a local parameter pulled back as a unit times the \(e\)-th power of a parameter has order \(e-1\).
There is no other ramification.
Riemann–Hurwitz gives \(2g-2=-2b+3b-\deg E\), counting each reduced closed point with its residue degree.
In particular (8) does not assume that the fibers split.

### Reduced support and the moving set of primes

In an affine chart meeting \(E\), the coordinate relations leave a finite-dimensional quotient of the polynomial ring.
Lifts of a basis of the remaining ideal together with those relations generate the entire ideal of the reduced finite set over \(L\).
At a closed point \(Q\) of this set, localization removes the other maximal ideals and restriction to the curve gives exactly \(\mathfrak m_{C,Q}\).
This argument allows \(\kappa(Q)\ne L\).
Homogenizing and multiplying by the chart coordinate preserves these generators on that chart after trivialization and gives vanishing on its complement.
Every point off \(E\) lies on some chart with a nonvanishing generator, also when the chart misses \(E\).
The pure powers prevent base points in each monomial map.
Consequently the common divisor of the nonzero restrictions is exactly \(E\), by the order-one calculation in each local ring.
The common-divisor part of the minimum argument applies over \(L\) itself.
Only the expansion into individual \(L\)-point distances in (5) needs split support.

For \(y\notin E\) the finite minimum for \(E\) is a nonnegative integral multiple of \(\log N\mathfrak p\) in \(F\), since each finite entry is a difference of integer orders there.
For \(x=\beta(y)\), write \(t=v_{\mathfrak p}(x)\).
The three orders after making the coordinates primitive are \(t_+\), \((-t)_+\) and \(v_{\mathfrak p}(1-x)-\min(t,0)\).
The last equals \(v_{\mathfrak p}(1-x)_+\) because \(v_{\mathfrak p}(1-x)=t\) when \(t<0\).
Their sum is positive exactly when the three orders of \((x,-1,1-x)\) are not all equal.

Both effective differences in (9) give the asserted directions by additivity and the local lower bound.
Outside the fixed bad places, a counted prime forces \(b\Lambda_{E,\mathfrak p}>0\).
Integrality gives the entire weight \(\log N\mathfrak p\) without dividing it by \(b\) or any ramification index.
Over a bad \(v\), the sum of the residue degrees is at most \([F:L]\), giving the fixed normalized allowance in (10).
Charging all of \(S_f\) once leaves only the complementary finite sum of \(\Lambda_E\).
Up to bounded error this is the global height minus the contributions at \(S\), including all embeddings.
The second inequality of (9) bounds the sum being subtracted from below by \(m_S(T,y)-O(1)\).
Equation (4) makes the error independent of the choice and size of \(S_f\).

### Uniform inequality, limits and scope

With \(F\) on both sides of the extension, the ratio field has relative degree one and the relative ramification charge is zero.
The three nonzero entries sum to zero and \(r=2\) makes the exceptional polynomial one.
Keeping the first two coordinates never increases the height, including at poles.
Thus the accepted inequality with its constant preceding the field and the tuple gives (11) upon dividing by \(1+\varepsilon\), leaving coefficient one on \(r_F(S)\).
Using (6) from above for \(E\) and from below for \(\beta^*\mathcal O(1)\) gives the coefficient
\[
  2-2g+\frac{b\varepsilon}{1+\varepsilon}
        +\frac{g+1}{k}\left(1+\frac1{1+\varepsilon}\right).
\]
Fixing \(\varepsilon\) small and \(k\) large in terms of the fixed data and \(\eta\) suffices.
All bounded errors are absorbed since \(n^u(1+\delta_F)\ge1\).
The finitely many possibilities in \(E\setminus T\) satisfy (7) with bounded \(\tau\), so this also works when the coefficient of \(\tau\) is negative.

For the one fixed admissible \(u>0\), the normalized excess over \((2-2g)\tau\) has upper limit at most \(\eta\limsup(\tau/H)\) for every fixed \(\eta>0\).
Only after this limit does \(\eta\) decrease to zero.
This proves (2) even when \(\tau\) stays bounded.
Nonnegativity gives \(m_S=o(H)\) for \(g=1\) and also \(\tau=o(H)\) for \(g\ge2\).
In the latter case the empty choices of marks and finite primes with \(\eta=g-1\) give the asserted bound for every point.
For \(y=2^j\) on the line the two archimedean terms are \(\tfrac12\log(1+2^{-2j})\) and \(H+\tfrac12\log(1+2^{-2j})\).
The finite terms sum to \(H\), both field and prime costs stay bounded and \(h(y^q)/q=H\), confirming sharpness.

Failure of (2) is equivalent to \(\limsup (m_S(T,y)-(2-2g)\tau)/H>0\) on an admissible sequence.
Equivalently, on a subsequence with the same fixed data and exponent, the excess is at least \(\xi H\) for some fixed \(\xi>0\).
Separately, negating universal supply in v45 requires one eligible record with no witnesses at any integer in \([d^2,2d^2]\).
At each length every admissible return with all three values nonzero must have \(d\Delta(B(\alpha))<n\mu/4\), vacuously so if there is no such return.
Neither condition produces a sequence of positive total logarithmic measures tending to zero.
The observation restriction in the allocation concerns use of the full polynomial or demonstrable recovery of its coefficients.
C910 v16 tests deficient rational affine data and functions of those data under its stated hypotheses.
The curve estimate supplies no recovery, no transfer from shrinking records and no uniformity in varying geometric data.

### Source checks and prior evidence

I found the cited mathematical sources sufficient at the indicated scope.
I checked the original passages in Voj11, Sil24 and vF99, including the rendered construction in vF99, and matched the public PDFs to the retained copies byte for byte.
With the usual positive ideal index, the finite exponent printed in [Voj11 (1.1), p. 116](../../literature/pdf/Voj11--author.pdf#page=4) lacks the minus sign required by the product formula.
For \(p\) over \(\mathbb Q\) it would give \(p\) instead of \(p^{-1}\).
The claim expressly uses (1.4)–(1.6) and the calculation before (2.2), which agree with Sil24 and the valuation formula above.
This source discrepancy does not affect the proof.
The local comparisons here use effective divisors, and the global line bundle properties for arbitrary divisor classes also agree with Sil24, Theorem 4.8.
I checked the Stacks Project statements and the local differential calculation in §53.12 directly.
The26b-U006 records the general Riemann–Roch statement with a different application.
I checked the number field hypotheses here separately.
I accepted these established results without auditing their general proofs.

I used Ope26u-U001 only for the equal-field triple at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The current unit has SHA-256 `6752D729EC163248169951BA2C6885E0BEE156CC2730F1C418359643309694C6`.
Excluding only the later `#bounded-extension` section in memory reproduces the digest in R1812 and R1818.
R1812 covers a unit triple and R1818 also checks the normalization for fractions.
I checked all three orders here for arbitrary \(x\ne0,1\) directly against the unit.
I did no further Lean inspection, replay or independent audit of that external proof.
The pre-assessment texts of C933 v45 and C910 v16 match the reviewed digests in R1978 and R1668.
I used these findings only for the indicated comparisons.
No previous review supplies the curve argument.

For attribution I checked Elk91's identity against the [author's list, item 10](https://people.math.harvard.edu/~elkies/math_pubs.html) and the account in Ope26l, p. 4.
I did not inspect the original Elk91 proof.
The comparison with vF99 concerns rational points and fixed places, and Voj11, Proposition 31.2 compares truncated counts with discriminant terms.
[Cla26, Theorem 1.1](https://hexagonmath.org/pdf/2612.00908v1#page=2) has excluded points and [Corollary 8.6](https://hexagonmath.org/pdf/2612.00908v1#page=17) uses a separate announced inequality with degree-dependent terms.
Ope26l, Theorems B and C, and Ope26m, Theorem A, retain degree bounds.
None of these comparisons is used to infer (1).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0933_v46.md#provenance) | Origin, intended application and separation from v45. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v46.md#statement) | All fixed data, varying fields and places, exclusions, quantifiers and conclusions (1)–(3) and (5). |
| [Finding](#finding) | [Proof](../../claims/Yin_C_G0933_v46.md#proof) | Entire argument (4)–(11), all interfaces and consequences through the genus bounds. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0933_v46.md#normalization) | Projective height, field independence, local degrees, complex weights and (4). |
| [Finding](#finding) | [Proximities](../../claims/Yin_C_G0933_v46.md#proximity) | Wedges, hyperplanes, coefficient normalization, nonnegativity and infinite terms. |
| [Finding](#finding) | [Local minima](../../claims/Yin_C_G0933_v46.md#local) | Several maps, partial zeros, closed point orders, split expansion, raw orders and exactness outside fixed places in (5). |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0933_v46.md#fibers) | Image distance, all branch orders and the comparison of sums and maxima. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0933_v46.md#heights) | Positivity of degree, geometric classes, (6)–(7), bounded heights and limit (3). |
| [Finding](#finding) | [Marked map](../../claims/Yin_C_G0933_v46.md#belyi) | Construction over the fixed field, termination, multiplicities and (8) with residue degrees. |
| [Finding](#finding) | [Radical](../../claims/Yin_C_G0933_v46.md#radical) | Reduced ideal, nonsplit support, integral minimum, poles, bad places, moving set and (9)–(10). |
| [Finding](#finding) | [Triple and limit](../../claims/Yin_C_G0933_v46.md#abc) | Equal fields, (11), coefficient, exceptional points, parameter order, (1)–(2) and all genera. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v46.md#inputs) | Source identifications, adaptations, comparison roles and acceptance limits. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v46.md#limits) | Sharp example, both negations, full arithmetic requirement and missing transfer to polynomials. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and relative Theorem B. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Accepted external theorem restricted to equal fields and three entries. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Equation (1) for \(r=2\), degree bound one on ratios, no relative charge or exception, arbitrary fixed positive rates. |
| [Finding](#finding) | [Triple normalization](../literature/Ope26u/Yin_U001.md#normalization) | Equation (2), all embeddings and finite minima, arbitrary nonzero \(x\ne1\), one weight per prime. |
| [Finding](#finding) | [Evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded basis and limits of external acceptance only. |
| [Finding](#finding) | [Comparisons](../literature/Ope26u/Yin_U001.md#comparisons) | Degree restrictions of Ope26l and Ope26m only. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent equal-field unit triple and applicable source bindings only. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent triple normalization for fractions and order of quantifiers only. |
| [Finding](#finding) | [Voj11 edition](../literature/Voj11/readme.md#edition) | Author copy and its own page labels. |
| [Finding](#finding) | [Voj11 conventions](../../literature/pdf/Voj11--author.pdf#page=4) | Pages 116–118, finite sign issue in (1.1), complex square and product and extension formulas. |
| [Finding](#finding) | [Voj11 weights](../../literature/pdf/Voj11--author.pdf#page=5) | Equations (1.4)–(1.6) and rational calculation preceding (2.2). |
| [Finding](#finding) | [Voj11 hyperplanes](../../literature/pdf/Voj11--author.pdf#page=22) | Pages 134–135, Definition 7.9 and (7.9.1) before coefficient normalization. |
| [Finding](#finding) | [Voj11 local bounds](../../literature/pdf/Voj11--author.pdf#page=28) | Page 140, Definitions 8.5–8.6 and Theorem 8.7 for effective divisors over completed algebraic closures. |
| [Finding](#finding) | [Voj11 minimum](../../literature/pdf/Voj11--author.pdf#page=29) | Pages 140–141, Theorem 8.8(a)–(e) and Lemma 8.9 with no common residual support. |
| [Finding](#finding) | [Voj11 extension](../../literature/pdf/Voj11--author.pdf#page=30) | Page 142, Definition 8.11 and (8.12)–(8.13) for points and error constants. |
| [Finding](#finding) | [Voj11 sum](../../literature/pdf/Voj11--author.pdf#page=31) | Page 143, Definition 9.1 and (9.1.1)–(9.2), relative normalization and projective height. |
| [Finding](#finding) | [Voj11 height properties](../../literature/pdf/Voj11--author.pdf#page=32) | Pages 144–145, Definitions 9.4 and 9.6, Proposition 9.5 and Theorem 9.7(a)–(e). |
| [Finding](#finding) | [Voj11 marked map](../../literature/pdf/Voj11--author.pdf#page=107) | Pages 219–221, Theorem 31.1 over a number field and Proposition 31.2 for comparison only. |
| [Finding](#finding) | [Sil24 edition](../literature/Sil24/readme.md#edition) | Arizona Winter School notes and section pagination. |
| [Finding](#finding) | [Sil24 projective heights](../../literature/pdf/Sil24.pdf#page=13) | Pages 13–14, Definitions 4.1 and 4.4–4.5, Propositions 4.3 and 4.6 for absolute heights. |
| [Finding](#finding) | [Sil24 height properties](../../literature/pdf/Sil24.pdf#page=15) | Pages 15–16, Theorem 4.8(a)–(c), (f) and Remark 4.10 as a cross-check. |
| [Finding](#finding) | [Sil24 curve comparison](../../literature/pdf/Sil24.pdf#page=21) | Exercise 4.C for attribution at growing height only. |
| [Finding](#finding) | [vF99 edition](../literature/vF99/readme.md#edition) | Journal pagination and rendered formulas. |
| [Finding](#finding) | [vF99 construction](../../literature/pdf/vF99.pdf#page=16) | Section 6.3, Theorem 6.1, pp. 60–61, reduction of algebraic and rational values over \(\mathbb Q\). |
| [Finding](#finding) | [vF99 comparison](../../literature/pdf/vF99.pdf#page=23) | Sections 6.7–6.8, pp. 67–70, (6.17)–(6.22) and Theorem 6.4 for comparison only. |
| [Finding](#finding) | [The26b-U001](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for separable extensions, local degree and the sum over primes. |
| [Finding](#finding) | [Degree sum](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Remark 15.113.6, including the complete case and \(\sum f_i\le\sum e_i f_i\). |
| [Finding](#finding) | [The26b curve editions](../literature/The26b/readme.md#curves-and-finite-lattices) | Tags 0BXX and 0B5B and their retained HTML copies. |
| [Finding](#finding) | [The26b-U006](../literature/The26b/Yin_U006.md#the26b-u006) | General Riemann–Roch statement for smooth proper curves with full constant field. |
| [Finding](#finding) | [The26b-U006 application](../literature/The26b/Yin_U006.md#accepted-curve-lattice-inputs) | Limit of the earlier finite-field application only. |
| [Finding](#finding) | [Riemann–Roch](../../literature/pdf/The26b/0B5B--20261105.html#0BS6) | Section 53.5, Lemma 53.5.2, Euler characteristic of an invertible sheaf in (6). |
| [Finding](#finding) | [Extension of the map](../../literature/pdf/The26b/0BXX--20261105.html#0BXZ) | Section 53.2, Lemma 53.2.2, normal curve and proper target. |
| [Finding](#finding) | [Finiteness](../../literature/pdf/The26b/0BXX--20261105.html#0CCL) | Section 53.2, Lemma 53.2.4, separated target and noncontracted proper curve. |
| [Finding](#finding) | [The26b local citation](../../claims/Yin_C_G0933_v46.md#local) | [0B8Y](https://stacks.math.columbia.edu/tag/0B8Y) for smooth closed points, including nonsplit points over the perfect base. |
| [Finding](#finding) | [The26b base change citations](../../claims/Yin_C_G0933_v46.md#heights) | [0B59](https://stacks.math.columbia.edu/tag/0B59) and [0BY9](https://stacks.math.columbia.edu/tag/0BY9) for degree and genus. |
| [Finding](#finding) | [The26b degree citations](../../claims/Yin_C_G0933_v46.md#heights) | [04L2](https://stacks.math.columbia.edu/tag/04L2), [0AYY](https://stacks.math.columbia.edu/tag/0AYY) and [0AYX](https://stacks.math.columbia.edu/tag/0AYX) for constants, effective divisors and additivity. |
| [Finding](#finding) | [The26b fiber citations](../../claims/Yin_C_G0933_v46.md#belyi) | [0AYY](https://stacks.math.columbia.edu/tag/0AYY) and [0AYZ](https://stacks.math.columbia.edu/tag/0AYZ) for the three pullback degrees. |
| [Finding](#finding) | [The26b ramification citations](../../claims/Yin_C_G0933_v46.md#belyi) | [0C1B](https://stacks.math.columbia.edu/tag/0C1B) and [0C6U](https://stacks.math.columbia.edu/tag/0C6U) for Riemann–Hurwitz, local multiplicities and genus zero. |
| [Finding](#finding) | [Ope26l restriction](../../literature/pdf/Ope26l.pdf#page=2) | Theorems B and C, dependence on a bound for the absolute degree. |
| [Finding](#finding) | [Ope26l attribution](../../literature/pdf/Ope26l.pdf#page=4) | Secondary account of Elk91 and the fixed-curve argument. |
| [Finding](#finding) | [Ope26m-U001](../literature/Ope26m/Yin_U001.md#ope26m-u001) | Theorem A, fixed base and bounded relative degree for comparison only. |
| [Finding](#finding) | [External comparisons](../../claims/Yin_C_G0933_v46.md#inputs) | Elk91, publication 10, for identity only and Cla26, version 2612.00908v1, Theorem 1.1 and Corollary 8.6 for scope only. |
| [Finding](#finding) | [C933 v45](../../claims/Yin_C_G0933_v45.md#statement) | Earlier question, full polynomial input and scale for context only. |
| [Finding](#finding) | [Earlier field inequality](../../claims/Yin_C_G0933_v45.md#field) | Equation (4) and its source correspondence only. |
| [Finding](#finding) | [Earlier supply assertion](../../claims/Yin_C_G0933_v45.md#records) | Eligible records, window, nonzero conditions and negation of universal (21). |
| [Finding](#finding) | [v45 assessment](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selected scope of the comparison and its review. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent evidence for v45, especially the source scope and distinction of supply quantifiers. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses and scope of the denominator obstruction only. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Combined rational affine rank on reciprocal perturbations. |
| [Finding](#finding) | [Perturbation line](../../claims/Yin_C_G0910_v16.md#irreducibility) | Fixed-prime slope drop and bounded complementary denominator in the calibration. |
| [Finding](#finding) | [Original degree](../../claims/Yin_C_G0910_v16.md#powers) | Kernel direction, exact denominator and persistence conditions in (1). |
| [Finding](#finding) | [Processing](../../claims/Yin_C_G0910_v16.md#filters) | Information limited to functions of the common observations. |
| [Finding](#finding) | [Rank assessment](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Adopted obstruction and its scope only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of that rank comparison and its limitations. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, total measure and full completion criteria for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives on the unrestricted integer-polynomial domain, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic observation requirement of 15 December 2026 only. |
