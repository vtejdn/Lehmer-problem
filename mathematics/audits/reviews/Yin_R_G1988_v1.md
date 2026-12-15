---
author: Yin
---

# Prime ideal orders in three-term sums and the four-digit minimum in C933 v48

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T22:04 UTC I found the full [statement and argument of C933 v48](../../claims/Yin_C_G0933_v48.md#statement) supported at the stated scope.
This includes the bounded-degree assertion (6), the classification (2), its consequences through (16) and the precise implications and negations concerning (17).
The estimates use relative Theorem B of Ope26u at the external scope specified below.
Neither a witness for every record nor a sequence of positive total logarithmic measures tending to zero has been established.
The unrestricted gap remains open.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer discussion or author defense.
I received the fixed input, Task and allocation, with particular attention requested to inertia, the relative charge and coincident reductions.
Before inspection I verified the working SHA-256 `160C7D5D504AE5FA26AB549B5AF8E7230420252A766CF6DBE3944FB927BD6E7F`.
The review covers all 674 lines and 40,101 bytes before any assessment append.
I read the applicable rules and Task materials, then the candidate, necessary mathematical arguments, statements and source passages.
The candidate itself identifies earlier checks.
I formed my first findings before consulting prior project verdicts and then compared the selected dependency decisions, relationships, bindings and source evidence.
I saw an erratum file listed initially, but it was absent when I tried to read it after forming those findings.
R1984 and R1986 identify the intervening issue as concerning C147 v223, which supplies no input here.
I found no outstanding objection affecting the uses below.

### Heights and compatibility

The last column of multiplication by the marked generator in the power basis gives every nonleading coefficient with reversed sign.
On the reciprocal perturbations it recovers the middle coefficient and each of the other \(g-1\) independent coefficients.
This gives rank \(g\) and retains the original polynomial even if \(U\) has lower degree.
Prime ideals in \(K\) are counted separately, with integer orders and absolute norms.
In particular \(dH=n\mu\) counts all original embeddings.

For (3) the squared power-basis determinant includes the square of the integral index.
Hadamard's inequality gives \(\delta_K\le\log d+2\mu\) on dropping that nonnegative logarithmic contribution.
With \(\gamma=\kappa/(1+\kappa)\), Voutier's Corollary 2 applies since a nontorsion unit has degree at least two.
Thus \(H\ge 2n^\gamma/\log^3(3n)\), \(d^{\kappa/4}\le n^{\gamma/4}\) and \(\mu/H=d/n\le n^{-\gamma}\).
These estimates give both errors even with unbounded \(\mu\) or bounded \(d\).
The positive finite orders of a fraction contribute to the height of its inverse, equal to its own height.
For (4) the single maximum of \(1,|\sigma\alpha|^n\) bounds all three powers, so the leading cost is \(H\).

In (1) coprimality makes both \(a\) and \(b-a\) units above every prime dividing \(b\).
The order equation forces \(v_{\mathfrak p}(c_1)\ge v_{\mathfrak p}(b)\) there, including the full ramification index.
Hence \(\log b\le L(c_1)=o(H)\).
The reduced rational constant has height \(b\log b\), so isolating \(\alpha^{br-an}\) gives (5) with no bound on \(b\).
For rational coefficients \(\alpha^{br-an}\) is a rational unit, hence \(1\) or \(-1\), forcing \(br=an\).
Two different reduced pairs would make a nonzero power of \(y_2/y_0\) rational.
The common archimedean log modulus would then be \(L(c_2)-L(c_0)\), while the finite height costs at most \(L(c_0)\).
This contradicts \(h(y_2/y_0)\ge H-o(H)\), uniformly even for two varying denominators.

### Ramification, collisions and descent

With \(s_0\) fixed, the distinct roots generate a Galois splitting field of relative degree \(m\le s_0!\).
The equation for \(A_s\beta\) is monic and integral, and the bound at embeddings with \(|\sigma(A_s\beta)|>1\) gives \(h(A_s\beta)=o(H)\) and then \(h(\beta)=o(H)\).
In particular \(A(V)\ne0\) eventually if \(T\) is bounded below by a positive multiple of \(H\).
Using the distinct scaled roots once each makes their squared difference product \(D\) nonzero and Galois invariant, including \(D=1\) for one distinct root.
The bounded number of differences gives \(h(D)=o(H)\).
Therefore the primes \(S\) dividing \(A_0 A_s D\) have weight \(o(H)\).
Off this set, all roots are integral and their product with multiplicities is a local unit, so every root is a unit.

At a fixed prime \(\mathfrak P\) above \(\mathfrak p\notin S\), any collision of distinct roots would make a factor of \(D\) vanish in the residue field.
An inertia element permutes the integral scaled roots and fixes their residues, hence fixes all these generators.
This proves triviality of inertia without assuming the decomposition group trivial or assuming that the primes split completely.
For the DVR \(O_{\mathfrak p}\), [09EC](https://stacks.math.columbia.edu/tag/09EC) and [09ED](https://stacks.math.columbia.edu/tag/09ED) identify the kernel and surjection.
The opening calculation of [09EE](https://stacks.math.columbia.edu/tag/09EE) gives decomposition order \(ef\), and the finite residue extension is separable, giving quotient order \(f\) as in the proof of part (6).
Thus inertia has order \(e\), so \(e=1\) off \(S\).

For each fiber [09E8](https://stacks.math.columbia.edu/tag/09E8) gives \(\sum ef=m\), while \(w_E(\mathfrak P)=f w_K(\mathfrak p)/m\).
Consequently the weight of the fiber and its contribution to the relative charge are respectively
\[
 \frac{\sum f}{m}w_K(\mathfrak p),\qquad
 \left(1-\frac{\sum f}{m}\right)w_K(\mathfrak p).
\]
The second vanishes off \(S\), so \(w_E(S_E)+\mathcal C(E/K)=w_K(S)=o(H)\).
This uses exactly the charge \(e-1\) even at wild primes.
The calculation requires no estimate on the different or on a degree-weighted absolute discriminant of \(E\).

For each distinct root the triple from \(z=V/\beta\) is defined and nonzero coordinatewise by \(A_0 A(V)\ne0\).
Its ratios generate \(K(z)\) over \(K\) and its height dominates \(h(z)\ge T-h(\beta)\).
Off \(S_E\) the orders are \(0,0,v_{\mathfrak P}(V-\beta)\), with the last nonnegative.
On \(S_E\) each prime contributes to the radical at most once.
Theorem B with relative bound \(s_0!\) thus gives (8) with the cost of \(K\).
For \(t_\beta=V-\beta\), the lower bound \(T/(1+\varepsilon)-o_\varepsilon(H)\) on \(R_E^+(t_\beta)\) and the upper bound \(T+o(H)\) on \(L_E^+(t_\beta)\) imply (9).
Here \(T/H\) is bounded and one first takes limits at fixed \(\varepsilon\), then decreases it to zero.
The argument includes \(T=o(H)\) and is uniform over the bounded list by allowing arbitrary root choices.
Negative orders come only from poles of \(\beta\) and cost at most \(h(\beta)\).

Small radical weight alone would leave the orders at collisions uncontrolled.
For each difference the full positive order on \(S_E\) costs at most
\[
 w_E(S_E)+L_E^+(t_\beta)-R_E^+(t_\beta)=o(H).
\]
All orders at least two cost at most twice the same excess \(L_E^+-R_E^+\).
Since the multiplicities are bounded and \(L_E(A_s)=o(H)\), all discarded orders of \(A(V)\) together cost \(o(H)\), including those at primes where several conjugates coincide.
At each remaining prime divisor of \(A(V)\) exactly one difference of order one contributes its root multiplicity.
Distinct primes above the same base prime may select different roots.
There is no loss from this change because the order of the single element \(A(V)\in K\) is unchanged throughout every good fiber and the weights sum to \(w_K(\mathfrak p)\).
On a bad fiber the weighted full order is still preserved by \(\sum ef=m\).
This gives \(q_j T+o(H)\) for each of the bounded orders and an \(o(H)\) tail with multiplicity, proving the absolute error sum in (6).

### The three limiting cases

A vanishing sum with a separated largest exponent forces the gap times \(h(\alpha)\) to be at most the sum of coefficient heights plus \(\log(l-1)\) by averaging over expanding embeddings.
The inverse unit handles a smallest exponent.
For the given three terms one extreme has a gap at least \(n/2\), but a cancelling pair could leave just a unit times a coefficient, as in the stated example.

For irrational \(\theta\), distinct monomials of a fixed homogeneous equation have distinct limiting exponents \(i\theta+j\).
Their coefficients after substitution have height \(o(H)\), so a separated maximum excludes vanishing, with a single monomial immediate.
This applies to the exceptional equation for each fixed \(\varepsilon\) before taking a limit.
For the four nonzero entries summing to zero, the height retains \(h(y_2/y_0)\), and a charged prime divides \(x\) or a coefficient.
Thus the radical of \(x\) has lower limit at least \(1/(1+\varepsilon)\) after division by \(H\).
The upper bound (4) and \(\varepsilon\downarrow0\) give the first-order assertion since \(\sum_{j\ge2}jW_j\le2\Delta\).
At either endpoint the nearer pair combines to a nonzero integral coefficient of height \(o(H)\), including the negative power at the upper end.
In v45 (8) the common ideal cancels between the height and radical bounds, and (9) applies since the mean log maximum of the two coefficients is at most the sum of their heights.
This gives the same order estimates.
In both cases (5) excludes every fixed finite list of denominators eventually.

For an interior rational limit, the residual exponents \(r-ak=o(n)\) and \(0\le n-bk<b\) give the required small integral coefficients, and \(T=H/b+o(H)\).
Solving \(F=XF'=0\) yields precisely the two signed powers in (10).
Coprimality makes \(A^b=B^a\) necessary and sufficient with a unique root \(A^pB^q\) in \(K\) when \(pa+qb=1\).
The powers of \(V\) cancel in (1), and the second Euler derivative is \(ab c_0\ne0\), so this root is exactly double.
In (6) the counts are therefore \(b-2I,I,0,\ldots\), including \(b=2\).
For each fixed bound all other fractions within it are eventually excluded by (5), which suffices for \(1/b_*-I/b\to0\) even if \(I\) alternates.
Any fixed positive normalized error would persist on a subsequence with a convergent ratio, contradicting one of the cases.
This proves all of (2) and the excess beyond order two without any uniform estimate as the splitting degree grows.

### The square divisor and the tests

Taking half-orders rounded down gives (11) since the full contribution above order two is negligible.
It also bounds all cube divisors and gives the claimed \(2w_K(S)+o(H)\) bound for the mass on any exceptional set.
For (12) the two prescribed powers satisfy the same coprimality test, and the height of \((b-a)/a\) is at most \(\log b\).
Thus \(b h(t)=H+o(H)\) and \(t\ne1\).
The primes over \(2ab(b-a)c_0c_1c_2\) cost \(o(H)\) even for growing \(b\).
Elsewhere \(t\) is a unit and the quadratic coefficient \(ab(b-a)/2\) is a unit, giving (13) at every contact with one.
The triple inequality over \(K/K\) bounds the contact weight below by \(h(t)/(1+\varepsilon)-o_\varepsilon(H)\), while the full positive order costs at most \(h(t)+\log2\).
Letting \(\varepsilon\) decrease after taking limits gives both totals on the scale \(H\), even if \(H/b\) is small.
The weighted minimum of the two orders in (14) already accounts for \(H/b-o(H)\), proving the absolute difference estimate.
Off the same set, simultaneous divisibility of \(x,D_1\) gives both congruences via \(D_1+D_2=(b-a)x\).
Bézout gives \(t\equiv1\), and the geometric sum at \(t\equiv1\) reduces to the unit \(a\).
Hence the minimum order in \(xO+D_1O\) is exactly the order of \(1-t\) there, and on the exceptional set it is bounded by the order of \(x\).

The next denominator above \(\lfloor1/\eta\rfloor\) leaves a fixed positive gap below \(\eta\) in the loss coefficient.
This proves necessity, with sufficiency only at the claimed strict margin and no conclusion from the leading term at equality.
Excess is monotone under divisibility, and \(y^2\mid x\) bounds \(L(y)\) by \(L(J)\).
Subtracting twice this bound from \(L(x)\) gives the lower estimate on \(L(z)\), and evaluation gives the stated degree bound after division by \(h(\alpha)=H/n\).
A negligible cofactor forces \(b_*=2\), as does a negligible multiplier by \(R_K(x)\le L(y)\) when \(sx=y^2\).
The reverse multiplier implication follows from \(4y_0x=(2y_0+y_1)^2\) without extracting a principal ideal root.
The fixed-denominator examples satisfy (1), have no cancelling pair by nontorsion and have a separated extreme, giving the asserted losses.

### Ternary words and returns

A unit middle coefficient excludes every compatible denominator.
For each pair of distinct sign patterns with constant term one, their sum or difference is twice a unit, so all overlap is above two and costs \(O(1)\).
A shift preserves orders, and multiplication by a nonzero common factor increases the logarithmic norm by its own and the radical by at most that amount.
The word bound is \(o(H)\) for length \(o(n)\) by (3).
At spacing \(k=n/3+o(n)\), \((1-V)^2(1+V)\) has one double and one simple root in the variable \(V\).
Thus \(W_1\), \(W_2\) and the excess each equal \(H/3+o(H)\).
For identical or alternating copies, nontorsion excludes both zeros in the geometric quotient.
The numerator controls the excess by divisibility.
For bounded \(l\) the denominator estimate uses exponent \(k=n/l\ge d^{1+\kappa/2}\) eventually, whereas for \(l\to\infty\) the upper bound \(H/l+\log2\) suffices.
Every subsequence has a further subsequence in one of these cases.
A length-\(k\) word with nonzero value has negligible cost in the latter case.

For at most three digits the norm bound forces the shifted span \(s\ge\eta n/2\) eventually, excluding a monomial and allowing exponent \(s\) with rate \(\kappa/2\) for two or three digits.
The resulting excess is \(o(H)\).
With \(k=\lfloor(n-1)/3\rfloor\), the four positions are distinct for \(n\ge4\), the degree is below \(n\) and nontorsion ensures nonvanishing.
This proves the minimum for each fixed \(0<\eta<1/3\), including \(1/4\), without an endpoint assertion.

For (15) a zero coefficient would contradict \(L(x)=H+o(H)\).
The two height comparisons force \(m/n\to1\), so the coefficient change by \(\alpha^{m-n}\) costs \(o(H)\).
If both gaps were bounded below by a fixed positive multiple of \(n\) on a subsequence, deletion of zero coefficients would leave a single nonzero term or a separated extreme.
Conversely merging the nearer pair at each index and multiplying the last coefficient by \(\alpha^{n-m}\) preserves integrality and the height bound.
The cut identities use the prefix at expanding and neutral embeddings and the suffix at contracting ones, bounding each cut by \(N\).
For \(m=O(n)\) the finite inequality v45 (8) applies with \(h(\alpha^m)=O(H)\) and cut heights at most \(\log N=o(H)\), without imposing a lower bound on \(m\).
One zero cut leaves norm cost at most \(\log N\), and two zero cuts are excluded by nonvanishing.
Thus the divisibility obstruction follows from monotonicity of excess, including the four-copy example.
The converse construction in (15) supplies no digit representation.

### Strict records and the scope of the negations

At bounded degree the coefficient bounds at \(M\le2\) give finiteness and the constant two gives attainment.
Failure of the gap would yield infinitely many strict decreases to zero.
Below \(\log2\) the extreme nonzero coefficients have modulus one, a zero root is removable and additivity excludes reducibility at a strict record.
Smyth's strict threshold gives reciprocity.
For \(L=\mathbb Q(\alpha^j)\) and \(\xi=N_{K/L}\alpha\), equal moduli in each embedding fiber give \(\mu=[L:\mathbb Q(\xi)]m(\xi)\).
A proper subfield would give a lower-degree positive competitor even at equality.
The individual-factor bound of C345 v181 applies to any three-digit polynomial divisible by the minimal polynomial, contradicting \(\mu<\log\theta_0\).
Indeed the equations at inverse roots give an integer trace for the inner power, and the relative norm up to sign yields a positive quadratic unit of norm one and trace at least three in the reciprocal case.
The nonreciprocal bound uses the same Smyth threshold.

Root transport preserves the prime orders and norms.
Since \(dH=n\mu\), the four-digit minimum at \(\kappa=1\) excludes (17) for every sufficiently large eligible record throughout the window.
The explicit four-digit value satisfies the inequality but cannot divide a nonzero middle value of a length \(3n\) return because \(\log(6n)=o(H)\).
Universal supply in (17) would contradict the records forced by failure of the gap.
Its negation needs one eligible record with strict failure at every allowed length for every admissible three-digit value.
For v45 (21) one needs strict failure at every allowed length for every admissible return with three nonzero values and unrestricted middle support.
The three-digit exclusion alone cannot negate that assertion.
An empty choice set at one length gives vacuous failure of supply at that length.
The sequence version requires a shrinking sequence with an entire witness-free tail for its negation.
One failed record would defeat only the corresponding universal mechanism.
No such record or shrinking sequence is produced here.

### Source completeness and limits

I found the source identifications and applicability sufficient.
I checked the retained declaration and definitions of Ope26u, family 383, relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, against the three uses here.
The rational homogeneous exception on the first coordinates precedes the rate and fields, and the constant precedes the fields and tuple.
For triples the polynomial is one.
For four entries the identity extension has ratio degree one and zero charge.
The field terms separate the relative charge normalized upstairs from \(d^u(1+\delta_K)\) downstairs.
The pinned height definitions give each complex place weight two, counting each embedding once.
The solution divides by the absolute degree once.
For fractions, clearing denominators cancels by the product formula.

The solution entry applies the relative Jacobian implication.
The placeholder belongs to the challenge, whose digest agrees with the copy in Sut26.
I checked the named theorem, permitted axioms and recorded successful external comparisons.
I accept the theorem as external mathematics within U001's stated limits.
I did not rebuild Lean, replay kernels, verify the transitive proof or assume minimality of the exceptional equation.
Removing just the bounded-extension section of the current U001 in memory reproduces the digest in R1812 and R1818.
Those findings and R1978 cover the relevant equal-field uses only.
I checked the extra relative specialization directly.

The mathematical prefixes of v45 and v35 match R1978 and R1890 respectively, and that of C910 v16 matches R1668.
I checked the specific carry, norm and trinomial arguments and used the cited reviews only at their bound scopes.
R515 is self-review and R450 records an unknown relationship.
I checked the local algebra directly in the Stacks passages above, including the separability restriction, and used no assertion about higher ramification groups.
For attribution I checked [Swan's Theorem 2](https://msp.org/pjm/1962/12-3/pjm-v12-n3-p27-s.pdf#page=8) on printed p. 1105.
Substitution of \(b,a\) for the exponents and \(d_1/d_2,c_0/d_2\) for the lower coefficients gives the displayed discriminant factor with sign \((-1)^{b+1}\) and gcd one.
The double-root proof in (10) is independent of that citation.
I used the remaining established inputs at their indicated statement and application scopes without a new full source-proof audit.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v48.md#statement) | All hypotheses, original field, full data, sequential uniformity, (1)–(2) and excess above order two. |
| [Finding](#finding) | [Provenance](../../claims/Yin_C_G0933_v48.md#provenance) | Origin, earlier two-term estimate and role of the splitting field. |
| [Finding](#finding) | [Height bounds](../../claims/Yin_C_G0933_v48.md#proof) | Base-field error (3), theorem parameters, fractions and the single power cost in (4). |
| [Finding](#finding) | [Compatibility](../../claims/Yin_C_G0933_v48.md#compatibility) | Divisibility, rational height, (5), rational coefficients and uniqueness for moving pairs. |
| [Finding](#finding) | [Bounded degree](../../claims/Yin_C_G0933_v48.md#splitting) | Entire weighted absolute error assertion (6) for fixed degree bound, including small unit height. |
| [Finding](#finding) | [Ramification](../../claims/Yin_C_G0933_v48.md#ramification) | Scaled roots, distinct-root discriminant, collisions, inertia and the full charge in (7). |
| [Finding](#finding) | [Root differences](../../claims/Yin_C_G0933_v48.md#relative) | Nonzero triples, ratio field, bad primes, positive and negative orders, (8)–(9) and uniformity. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0933_v48.md#descent) | Full exceptional orders, simple contacts, multiplicities and all prime fibers in (6). |
| [Finding](#finding) | [Ratios](../../claims/Yin_C_G0933_v48.md#ratios) | Subsequence selection and exclusion of bounded denominators. |
| [Finding](#finding) | [Dominance](../../claims/Yin_C_G0933_v48.md#dominance) | Both extreme gaps, arbitrary integral powers and the cancelling-pair example. |
| [Finding](#finding) | [Irrational limit](../../claims/Yin_C_G0933_v48.md#irrational) | Eventual avoidance of the fixed equation, four-entry inequality and order bounds. |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_G0933_v48.md#endpoints) | Both mergers, nonzero coefficients, heights and application of v45 (8)–(9). |
| [Finding](#finding) | [Rational limit](../../claims/Yin_C_G0933_v48.md#rational) | Fixed degree, (10), uniqueness, multiplicity, attribution, fluctuating compatibility and full subsequence conclusion. |
| [Finding](#finding) | [Square divisor](../../claims/Yin_C_G0933_v48.md#square) | All of (11)–(14), varying denominator, cube divisors, arbitrary small sets and the ideal sum. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0933_v48.md#tests) | Thresholds and equality caveat, ideals, polynomial cofactor, multiplier equivalence and examples. |
| [Finding](#finding) | [Signed trinomials](../../claims/Yin_C_G0933_v48.md#ternary) | All positions, four sign patterns, overlap, shifts and common words. |
| [Finding](#finding) | [Copies](../../claims/Yin_C_G0933_v48.md#blocks) | Fixed patterns, four copies, growing geometric sums, denominator limits and common factor. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0933_v48.md#minimum) | Both bounds for every fixed threshold strictly between zero and one third, with degree below the length. |
| [Finding](#finding) | [Returns](../../claims/Yin_C_G0933_v48.md#returns) | Both directions in (15)–(16), arbitrary cuts, zero cases and divisibility for \(m=O(n)\). |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v48.md#records) | Strict record hypotheses, short spans, entire window, both supply assertions, exact negations and unresolved goal. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected Task and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted positive total measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 arithmetic observation requirement only. |
| [Finding](#finding) | [Reciprocal data](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal perturbation space. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the observation convention only. |
| [Finding](#finding) | [v45 setting](../../claims/Yin_C_G0933_v45.md#statement) | Varying nontorsion units, fixed positive rate, full data and power height. |
| [Finding](#finding) | [v45 weights](../../claims/Yin_C_G0933_v45.md#weights) | Original-field ideal weights and monotonicity of excess. |
| [Finding](#finding) | [v45 middle](../../claims/Yin_C_G0933_v45.md#middle) | Nonzero middle value and the scope of the excess conclusion in (3). |
| [Finding](#finding) | [v45 extension](../../claims/Yin_C_G0933_v45.md#proof) | Integer orders, norm, projective conventions and extension by relative indices and residue degrees. |
| [Finding](#finding) | [v45 field](../../claims/Yin_C_G0933_v45.md#field) | The base-field part of (5)–(6), Voutier and uniformity for arbitrary measure. |
| [Finding](#finding) | [v45 difference](../../claims/Yin_C_G0933_v45.md#difference) | The finite inequality (8) with an arbitrary unit and the two asymptotics (9) for small coefficients. |
| [Finding](#finding) | [v45 cuts](../../claims/Yin_C_G0933_v45.md#returns) | Both cut formulas in (17), embedding bound and zero cuts. |
| [Finding](#finding) | [v45 factors](../../claims/Yin_C_G0933_v45.md#factors) | Repeated-factor comparison in (18) and polynomial evaluation cost. |
| [Finding](#finding) | [v45 several blocks](../../claims/Yin_C_G0933_v45.md#several) | Product in (19) as a comparison only. |
| [Finding](#finding) | [v45 records](../../claims/Yin_C_G0933_v45.md#records) | Exact domain and negations of (21), including the sequence version. |
| [Finding](#finding) | [v45 decision](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selected proof and R1978 for the preceding uses only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decreases in (9), unit and reciprocity tests and the norm descent. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the strict record reduction and R1890 only. |
| [Finding](#finding) | [Trinomial factors](../../claims/Yin_C_G0345_v181.md#statement) | Lower measure bound for an integral divisor of positive logarithmic measure. |
| [Finding](#finding) | [Quadratic field](../../claims/Yin_C_G0345_v181.md#powers) | Two orientations, trace and exclusion of torsion. |
| [Finding](#finding) | [Quadratic unit](../../claims/Yin_C_G0345_v181.md#norm) | Embedding multiplicities and norm-one trace bound for reciprocal factors. |
| [Finding](#finding) | [Other factors](../../claims/Yin_C_G0345_v181.md#other) | Smyth threshold, content and multiplicativity for the general bound. |
| [Finding](#finding) | [Factor decision](../../claims/Yin_C_G0345_v181.md#decision-arbitrary-trinomial-factor-gap-reviewed) | Adoption of the factor bound with R562 v181. |
| [Finding](#finding) | [Local degree](../../claims/Yin_C_G0179_v1.md#local-degree-source-interface) | Stacks chapter passages for the degree sum and decomposition group order only. |
| [Finding](#finding) | [Local degree decision](../../claims/Yin_C_G0179_v1.md#decision-current-complete-residue-mass-home) | Selection of that source interface and R450 only. |
| [Finding](#finding) | [Carry setting](../../claims/Yin_C_G0212_v1.md#statement) | Part B for returning paths of an algebraic unit. |
| [Finding](#finding) | [Carry proof](../../claims/Yin_C_G0212_v1.md#argument) | Only the identities for states on a return. |
| [Finding](#finding) | [Two sums](../../claims/Yin_C_G0212_v1.md#carry-state-bound) | Prefix and suffix, integrality and choice of embedding bound. |
| [Finding](#finding) | [Carry decision](../../claims/Yin_C_G0212_v1.md#decision-isolated-whole-review-20261023-m04) | Adoption of this returning-path calculation with R800. |
| [Finding](#finding) | [Degree drop](../../claims/Yin_C_G0231_v1.md#statement) | Part D for the norm of a unit at a degree-lowering power. |
| [Finding](#finding) | [Norm proof](../../claims/Yin_C_G0231_v1.md#argument) | The direct embedding product only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(18), multiplicity, positivity and degree. |
| [Finding](#finding) | [Norm decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Adoption of the norm calculation with self-review. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent v45 coverage of the weight, field, difference, return, factor and record interfaces only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent finding and actual bindings for v35 (9). |
| [Finding](#finding) | [R1890 record argument](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Strict decreases, irreducibility, reciprocity and the exact power-degree argument only. |
| [Finding](#finding) | [R562 v181](Yin_R_G0562_v181.md#trinomial-factor-gap) | Independent coverage of the factor bound for all integral trinomials. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the rational observation convention. |
| [Finding](#finding) | [R450](Yin_R_G0450_v1.md#powered-centralizer-whole-independent-finding) | Historical Stacks source comparison only, with relationship recorded as unknown. |
| [Finding](#finding) | [R800](Yin_R_G0800_v1.md#fresh-c212-whole) | Independent coverage of the two returning sums. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm and embedding multiplicity only. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Earlier equal-field unit triples and source digest only. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Earlier equal-field triples, quadruples, normalization and source digest only. |
| [Finding](#finding) | [R1984](Yin_R_G1984_v1.md#finding) | Identification of the earlier erratum only. |
| [Finding](#finding) | [R1986](Yin_R_G1986_v1.md#sources-and-limits-of-reliance) | Contemporaneous description of the sole erratum entry only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, leading coefficient, multiplicity, field enlargement and total logarithmic measure. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer valuation and absolute prime norm including residue degree. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2, manuscript p. 4, degree-dependent lower bound for nontorsion units of degree at least two. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection of printed pp. 169–175 and limits. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, monic irreducible nonzero unit, strict threshold in multiplicative normalization. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Constant endpoint qualification and its irrelevance to these applications. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09E8, 09EC and 09ED for separable number fields and finite residue extensions. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and separate specification and solution. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | External relative Theorem B at the recorded statement and application scope. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Equation (1) at three and four entries, exception quantifiers and zero relative charge. |
| [Finding](#finding) | [Projective terms](../literature/Ope26u/Yin_U001.md#normalization) | Equation (2), fractions, poles, embeddings, unequal orders and triple comparison. |
| [Finding](#finding) | [Bounded extensions](../literature/Ope26u/Yin_U001.md#bounded-extension) | Three nonzero entries, ratio degree, exceptional polynomial one, relative charge and base-field cost. |
| [Finding](#finding) | [Evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded proof interfaces and external acceptance boundaries, without local replay. |
| [Finding](#finding) | [The26c edition](../literature/The26c/readme.md#edition) | Mathlib revision for the logarithmic height definitions. |
| [Finding](#finding) | [Sut26 edition](../literature/Sut26/readme.md#edition) | Identification of the external SharpHigherABC comparison records. |
| [Finding](#finding) | [Swa62](../../literature/pdf/Swa62.pdf#page=8) | Printed p. 1105, Theorem 2 at coprime exponents, for attribution only. |
| [Finding](#finding) | [The26b degree sum](../../literature/pdf/The26b--more-algebra-20261002.pdf#page=334) | Version ed88ff78, Remark 113.6, all primes above a DVR. |
| [Finding](#finding) | [The26b action](../../literature/pdf/The26b--more-algebra-20261002.pdf#page=335) | Lemmas 114.1–114.2, transitivity and equal indices for a finite Galois extension. |
| [Finding](#finding) | [The26b inertia](../../literature/pdf/The26b--more-algebra-20261002.pdf#page=336) | Definition 114.3, Lemma 114.4 and opening of 114.5, compared with official tags through the separable order calculation in 09EE online. |
| [Finding](#finding) | [Sut21c principal norms](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7, field norm and multiplicativity. |
| [Finding](#finding) | [Sut21c prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11, prime and extended ideals. |
| [Finding](#finding) | [Sut21c absolute norms](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13, absolute norm of a principal fractional ideal. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | Original p. 257, Lemma 1 applied to the transposed embedding matrix. |
| [Finding](#finding) | [Specification](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 9–64, challenge definitions and quantified assertion with its placeholder. |
| [Finding](#finding) | [Solution](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, theorem quantifiers, first coordinates and proof entry. |
| [Finding](#finding) | [Ratio field](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, field generated by all ratios and the relative bound. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost of the base and prime sum divided by the extension absolute degree. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, single base-degree normalization. |
| [Finding](#finding) | [Radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, tuple normalization and one weight per prime of unequal orders. |
| [Finding](#finding) | [Jacobian implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, immediate implication used by the theorem entry. |
| [Finding](#finding) | [Relative Jacobian](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, transfer invoked in that implication. |
| [Finding](#finding) | [Transfer scope](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 8–33, roles of varying base, relative degree and rate. |
| [Finding](#finding) | [Toolchain](../../literature/pdf/Ope26u/lean-toolchain) | Lean version in the source identification only. |
| [Finding](#finding) | [Manifest](../../literature/pdf/Ope26u/lake-manifest.json) | Pinned Mathlib revision only. |
| [Finding](#finding) | [Tuple height](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, product of local maxima and logarithm. |
| [Finding](#finding) | [Places](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133 and 197–201, infinite multiplicities and finite norm factor. |
| [Finding](#finding) | [Checked challenge](../../literature/pdf/Sut26/SharpHigherABC.lean) | Byte comparison with the retained specification. |
| [Finding](#finding) | [Comparator configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Selected theorem, modules, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41, reported kernel acceptances and exit status. |
| [Finding](#finding) | [Comparator log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, separate exports, challenge warning, solution result and exit status. |
