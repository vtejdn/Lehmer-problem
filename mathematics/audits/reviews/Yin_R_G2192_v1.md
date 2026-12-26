---
author: Yin
---

# Independent review of the reciprocal quotient for two conjugate powers

## Finding

At 2026-12-26T16:50 UTC I found the full argument of [C904 v274](../../claims/Yin_C_G0904_v274.md#statement) valid under (1), including the exact eventual multiplicity and both limits in (4).
The global height tends uniformly to \(2c>0\) on the unequal pairs.
The reduced finite contribution tends to \(2c\) in mean absolute deviation for general signatures and uniformly for Salem numbers.
The general estimate allows exceptional exponent pairs for the separation into places.
This is an intermediate proof review and makes no decision on the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire 614-line, 35,696-byte working candidate with SHA-256 `0E0FC14990D3FD3896923BD899C0B2E4CE0064C64C28D67E275CB59B964C0CB4`.
I received the fixed locator, digest, scope and human requirements, with no development dialogue or defense.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting prior decisions, review findings and their bindings.
I then compared the relevant selections and source evidence with the actual uses below.
The digest identifies the reviewed text before any assessment append.

### Hypotheses, orbit and height

The record implication uses the minimum over all nonzero integer polynomials through degree \(d\).
The coefficient bounds at measure at most \(\log 2\) give attainment, so failure of the gap forces infinitely many strict drops tending to zero.
Below \(\log 2\) a minimizer at a drop has full degree, leading and constant coefficients of modulus one after excluding a removable zero, and no proper positive-measure factor of smaller degree.
Smyth's strict threshold applies eventually to the monic irreducible minimizer, and positive measure excludes torsion.
For \(L=\mathbb Q(\alpha^j)\) the extensions of any embedding of \(L\) give one common modulus on \(\alpha\).
Thus the norm \(\gamma=\mathrm N_{\mathbb Q(\alpha)/L}\alpha\) satisfies \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
A proper \(L\) would give a smaller-degree unit of positive measure at most the new minimum, impossible even at equality.
I matched the first 27,255 bytes of C933 v35 to the digest in R1890.
Subsequent arguments require only (1).

A torsion quotient of distinct roots would collapse two images of a positive power.
Compression is therefore trivial, and a torsion product forces an inverse pair by comparison with the inverse root.
The block theorem applies with fixed bound \(1\), so \(b_0=d/(2u)\to\infty\) and every support on at most four labels omits a label in every block.
The whole-block relation condition gives independence modulo torsion for one representative per such label, even across blocks.
In the first sign case we can first move the block by transitivity, then send the ordered labels to the targets by an even permutation using two spare positions for parity.
An even flip using a spare label corrects any remaining sign choices.
In the second case the supported lifts act naturally on each oriented half, and Galois permutes the halves transitively.
Thus (5) has exactly \(d(n-e)\) elements, each specifying one embedding of \(K\).
Both exchange and simultaneous inversion permute this orbit, including when inversion changes halves.
For unequal positive exponents the signed coefficient vector of a monomial recovers the ordered roots by the two magnitudes.
This proves injectivity modulo torsion, generation of \(K\), and absence of fixed points of exchange even modulo inversion.

For integral \(F,G\ne0\) the valuation of their ideal sum is the minimum, giving precisely \((v_{\mathfrak p}(G)-v_{\mathfrak p}(F))_+\) in the denominator.
This applies to the two whole products and includes cancellations between different factors.
At \(\mathfrak p\mid p\) the ramification index in the local degree cancels that in the normalized valuation, leaving the residue degree times \(\log p\).
Counting both embeddings of each complex pair and then restricting to \(\mathbb Q(z)\) with equal extension counts gives (3), (6) and (7), including the primitive leading coefficient.
Jensen's integral for the linear factor in \(v\) is finite even at a circle zero.
The bounded positive part then gives integrability on the product, and the arc near \(u=1\) gives \(c>0\).

### Genericity and the fixed graph

On a proper algebraic subgroup a vanishing Laurent polynomial forces two characters to agree by linear independence of distinct characters.
The resulting fixed nonzero character test also handles disconnected subgroups.
The dimensions used below are fixed after taking subsequences.
For the powered pair the sum of heights is at most \(2\mu\) and independence gives strictness for every sequence of choices, including equal exponents, exchanges and inverses.
Bilu's weak convergence applies to the full absolute orbit with the stated embedding multiplicities.
A subsequence in a proper algebraic set would put all its orbits in a finite union of conjugate proper closed sets, which cannot contain the Haar support by uniqueness of Fourier coefficients.
Hence the tuples are generic, and no one of the four factors can vanish infinitely often.
Choosing a violating subsequence likewise proves uniform convergence for each fixed bounded continuous test.

The normalization of the graph closure is projective, normal and geometrically integral with a dense open isomorphic to the chosen open of the torus.
A proper closed subset has closed image of smaller dimension under the base projection, so genericity passes to the lifts.
The infinity divisors pull back since the base projection is dominant and the final function is nonconstant.
The normalization of the projective closure including the auxiliary embedding and all projections has generic fiber \(X\) and is flat by torsion freeness over \(\mathbb Z\).
The pulled-back model bundles are globally generated, hence vertically nef, and the continuous maximum weights in the two complex charts are plurisubharmonic under pullback.
These give semipositive adelic metrics with heights exactly \(\sum h(t_i)\) and \(h(f(t))\).
The base sections inject under pullback, giving growth at least \((j+1)^k\) and geometric bigness.
Nonnegativity on all of \(X\) and density of torsion lifts of height zero give both minima zero.

I checked the cited BS26 author typescript directly, including the distinction between geometric and adelic divisors in the displayed hypotheses.
Section 6 requires geometric bigness.
Theorem 4.22 gives equality of the essential minimum with the normalized self-intersection, so Corollary 6.12 gives differentiability and Proposition 6.4 identifies the limit with the same directional derivative for every small generic sequence.
The direction is fixed on each graph.
CLT09's ample hypothesis need not hold here.
BS26 Theorem 8.13 in its toric setting with wide roof also requires zero generalized measure of the effective divisor.
At \(u_v=0\) formula (8.17) gives zero finite terms and archimedean term \(c>0\) for \(1+X+Y\).
That theorem does not supply the singular local limit here, and the candidate obtains the required tail estimate separately.

### Calibration, changing slopes and multiplicity

For fixed \(r\ne s\), Eisenstein at a simple zero of \(1+X^r\) works also when \(s=1\).
Localization preserves the prime factors, and the vertex incident to the two coordinate edges determines their signed lengths up to translation.
The four triangles are distinct, so the two products are coprime.
After clearing powers of \(Y\), the constant coefficients in \(Y\) are \(1+X^r\) and \(1+X^s\).
Thus no factor \(Y\) intervenes, and Bézout over \(\mathbb Q(X)\) gives (8) after clearing denominators.

For fixed large \(p\) avoiding the zeros of \(J\), every common prime must lie over a divisor of the nonzero algebraic integer \(J(\zeta_p)\) in \(\mathbb Q(\zeta_p)\).
At each such divisor the displayed factors stay nonzero polynomials by monicity or constant coefficient one, even if a leading coefficient vanishes.
The nonzero common roots in the algebraic closures of the residue fields therefore have a finite list of orders.
Choosing \(q>p\) outside that list and the residue characteristics leaves exact order \(q\) at every extension prime, since order one would force \(\Phi_q(1)=q=0\) in the residue field.
This rules out all common reductions, including those between exchanged factors.

At infinity a zero on the second circle would force \(|1+\zeta_p^{ir}|=1\) or its counterpart for \(s\), making a primitive \(p\)-th root a primitive third root.
The quotient has modulus one at the torsion points, and the extra monomial is a unit of modulus one.
Thus the height equals the logarithm of the absolute norm of \(G\) divided by the cyclotomic field degree.
The squarefreeness argument for primes away from \(pq\) gives the full cyclotomic orbit, hence the product average by the Chinese remainder theorem.
For fixed \(p\) the continuous circle tests admit the asserted prime Riemann sums.
Haar invariance under powers and Jensen give two copies of the same primitive \(p\)-average of \(\log^+|1+z|\), tending to \(2c\).
The choice of \(q\) after \(p\) needs no uniform continuity in \(p\).
The distinct prime orders give strictness as both grow, calibrating the fixed two-variable graph.

For the four-variable graph the choices with ratio \((1,j)\) and error at most \(1/j\) are available separately for each \(j\).
The bounds \(q_j>p_j>j^2\) turn both character congruences into equalities eventually, and two linear forms vanishing infinitely often force the zero character.
This calibrates one fixed four-variable function at the same \(2c\).
Every subsequence of unequal exponent pairs admits a further subsequence with a fixed reduced pair or with reduced pairs escaping finite sets.
In the first case the \(g\)-th powers are independent and small.
In the second, any fixed nonzero character forces at least one nontrivial linear equation in \(a,b\), admitting at most one reduced positive ratio.
All coordinate heights are at most \(\mu\), so the two applications give the uniform global limit without a limit theorem for varying graphs.

An extra coincidence on the orbit along a subsequence would have a fixed overlap and sign pattern after extraction.
The same character test works for one power per label in the fixed case and two powers per label in the escaping case, in dimension at most eight.
Genericity then forces an identity after denominators are cleared.
In the common Laurent ring the irreducible factors remain prime on adjoining unused variables.
In the escaping case each factor becomes linear in a variable after inversion as needed, and its two axes record the exponent assignment with unit edge lengths.
In both cases the reduced factors determine the two labels, and flipping only one sign produces opposite axis directions absent from the original supports, even after exchange.
Exchange alone and inversion alone give the inverse, which differs because the function is nonconstant.
The identity and their composition give two distinct preimages in (5), exhausting each fiber.
Thus \(d_R=D/2\) eventually uniformly, and \(d_R h(R)=(c+o(1))D\).

### Distances and the two height contributions

Height \(j\mu/d\) separates different powers, and (1) separates the roots for fixed \(j\).
There are \(N=nd\) distinct entries per set and \(ed\) forbidden partners per entry.
This gives \(k_0N^2(1-e/n)=d^2D\), including equal exponents while excluding equal entries.
Equation (11) gives the weak limit by uniformity for bounded tests, and conditioning changes probabilities by at most \(e/n=o(1)\).
Constant partner counts give uniform marginals on the \(d^2\) choices, with positive log mean \((d+1)\mu/(2d)\) also for inverses.

Deleting the equal entries costs exactly \(1/N\) in mass.
The discriminants of the monic block polynomials are nonzero algebraic integers permuted by Galois.
Their product gives the nonnegative logarithm in (13), with the square of each unordered difference already counted by the two orders.
At fixed lower cutoff the excess over \(\log 2\) is bounded by the two marginal positive logarithms.
Subtracting the nonnegative untruncated integral gives (14) in the stated direction.
The Haar integral tends to zero by the integrable circle logarithm with Jensen mean zero.
Integrating the distance indicators now gives (15) with no diagonal mass at infinite depth.

For an edge charged to \(v\) with opposite degree at least two, the other neighbors of \(w\) are distinct points within \(2r\) of \(v\).
Thus \(j(v)\le j(w)\le 1+s(v)\le2s(v)\) at every receiving vertex.
Counting both orders costs \(4C_d(2r)\).
The remaining edges form a matching.
For \(r\le\delta\), if \(w\) has radial error below \(\delta\), then \(\big||1+v|-1\big|<2\delta\).
Each such edge therefore meets \(Q_\delta\).
This gives the second term of (17) without any degree bound on the exceptional vertices.
The closed-set upper bound applies at fixed \(\delta\), and the exceptional Haar mass decreases to zero since only two points survive on the circle.

For every admissible pair the nonzero integral sum belongs to a conjugate of the same degree-\(D\) field.
Its norm bounds any one negative logarithm by the sum of all positive parts, at most \(B_d=D(\log 3+2\mu)\).
Only the ordinary distance integral extends to infinity after shifting the depth by \(\log 2\).
The matching contribution is integrated for length at most \(B_d\), so the coefficient of \(\rho_d(Q_{e^{-L}})\) in the upper bound is
\[
  \frac{2B_d}{N(1-e/n)}=2(\log 3+2\mu).
\]
This cancellation uses the full exponent square.
Taking the upper limit in \(d\) first and then sending \(L\) to infinity proves (20).

The two bounded truncations agree on the limiting torus.
Simultaneous inversion preserves the admissible law, so (12) and (20) control both truncation errors for each test.
The resulting \(L^1\) difference in (21) controls the two exchanged terms, with \(2d/(d-1)\) in (22) after dropping the diagonal.
Subtracting the archimedean contribution from the uniform height estimate gives the finite mean absolute bound and then the density conclusion.
For Salem inputs, the two real roots occupy a single label, so the two exceptional events are disjoint with total mass \(4/d\).
Each exceptional factor has modulus between \(t\) and \(2+t\) for \(e^{-d\mu}\le t\le e^{d\mu}\).
All other embeddings have quotient of modulus one.
The resulting \(16(\log 3+d\mu)/d\) tends to zero without requiring \(d\mu\to0\).
A number with a unit power has zero finite contribution, so \(H_f>0\) excludes membership in the divisible group generated by the conjugates and torsion at the stated density or eventual uniform scope.
The positive global limit and the degree calculation exclude small total measure for these quotients alone.

### Source scope

I accept the stated BS26 results at the checked interfaces, including the deduction from the equality of minima to the common global limit.
I did not re-audit the general approximation theorem, the theorem on minima or their underlying proofs.
For Bilu, the height and valuation conventions, Smyth's threshold and the Salem definition, I relied on the recorded primary-source inspections without rechecking the original proofs.
I treated finiteness of normalization for integral schemes of finite type over \(\mathbb Z\) as standard background at the precise hypothesis used in the model construction.
The candidate supplies no separate reference for this fact, and I did not check a bibliographic attribution for it.
I found no unresolved mathematical input in the cited applications.
The earlier reviews below were checked at their indicated interfaces, without repeating the underlying classification or the entire upstream proof chain.
The methodological precedents and concluding comparisons supply no additional theorem needed for (4) or (9).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v274.md#origin) | Conditional construction and distinction between motivation and mathematical premises. |
| [Finding](#finding) | [Conditional limits](../../claims/Yin_C_G0904_v274.md#statement) | All hypotheses, normalization, Jensen constant, quantifiers, density and total measure. |
| [Finding](#finding) | [Ordered orbit](../../claims/Yin_C_G0904_v274.md#orbit) | Both partitions, signed support, joint degree, exchange, ideal cancellation and (5)–(7). |
| [Finding](#finding) | [Small points](../../claims/Yin_C_G0904_v274.md#generic) | Strictness, geometric genericity, eventual nonvanishing throughout the square and uniform weak tests. |
| [Finding](#finding) | [Normalized graph](../../claims/Yin_C_G0904_v274.md#graph) | Model, metrics, bigness, minima, differentiability, fixed direction and limits of the singular theorem. |
| [Finding](#finding) | [Fixed ratio](../../claims/Yin_C_G0904_v274.md#torsion) | Irreducibility, Bézout identity, all common residue roots, norm and iterated prime averages. |
| [Finding](#finding) | [Moving slopes](../../claims/Yin_C_G0904_v274.md#slopes) | Four-variable calibration, strictness in both subsequence cases and uniform global convergence. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0904_v274.md#degree) | All overlaps and signs, identity test, two-element fibers and (9). |
| [Finding](#finding) | [Powers per block](../../claims/Yin_C_G0904_v274.md#pools) | Distinct entries, admissible law, marginal heights and (10)–(12). |
| [Finding](#finding) | [Ordinary distances](../../claims/Yin_C_G0904_v274.md#discriminant) | Ordered discriminant sum, truncations, integrability and (13)–(15). |
| [Finding](#finding) | [Translated distances](../../claims/Yin_C_G0904_v274.md#translated) | Exceptional mass, edge charges, isolated matching, individual depth and averaged cutoff in (16)–(20). |
| [Finding](#finding) | [Separation of places](../../claims/Yin_C_G0904_v274.md#separation) | Two truncation errors, inverse law, off-diagonal normalization, (21)–(22) and density. |
| [Finding](#finding) | [Salem case](../../claims/Yin_C_G0904_v274.md#salem) | Disjoint real events, positive real powers and the uniform bound. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0904_v274.md#scope) | Exclusion from the divisible group, total measure and the limits of this test. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict minima, reciprocity and norm descent in (9) supplying (1). |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | Torsion classes, inverse labels and the block convention. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | Fixed measure bound, block sizes, alternating factors and independence after omissions. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness and supported alternating actions on the labels. |
| [Finding](#finding) | [C345 v270 rank](../../claims/Yin_C_G0345_v270.md#rank) | Whole-block support for relations spanning several blocks. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | Reciprocal unit hypotheses, even flips or two transitive inverse halves. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Supported three-cycles and natural alternating action on the chosen halves. |
| [Finding](#finding) | [C345 v792](../../claims/Yin_C_G0345_v792.md#calibration) | Precedent for strictness, genericity and prime avoidance, extended here to all common residue roots. |
| [Finding](#finding) | [C345 v539](../../claims/Yin_C_G0345_v539.md#energy) | Precedent for the product of discriminants over a Galois-invariant partition. |
| [Finding](#finding) | [C904 v58 notation](../../claims/Yin_C_G0904_v58.md#statement) | Power hypotheses in the comparison only. |
| [Finding](#finding) | [C904 v58](../../claims/Yin_C_G0904_v58.md#images) | Comparison with the product of power polynomials only. |
| [Finding](#finding) | [C901 v51](../../claims/Yin_C_G0901_v51.md#statement) | Scope of the primitive Salem monomial and radical comparison only. |
| [Finding](#finding) | [C904 v273](../../claims/Yin_C_G0904_v273.md#statement) | Divisible group and reciprocal sum comparison only. |
| [Finding](#finding) | [C345 v116](../../claims/Yin_C_G0345_v116.md#statement) | Bounded-rank joint field and small-height hypothesis for comparison only. |
| [Finding](#finding) | [C904 v271 field](../../claims/Yin_C_G0904_v271.md#lines) | Identification of the root field in the comparison. |
| [Finding](#finding) | [C904 v271](../../claims/Yin_C_G0904_v271.md#sparse) | Combined height cost in (10) for comparison only. |
| [Finding](#finding) | [C345 v554 identity](../../claims/Yin_C_G0345_v554.md#cuts) | Cyclotomic elimination in (3) at the prescribed power relation for comparison. |
| [Finding](#finding) | [C345 v554](../../claims/Yin_C_G0345_v554.md#norm) | Divisibility and norm estimate for that comparison only. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adoption of the strict-record reduction and R1890. |
| [Finding](#finding) | [Compression selection](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Label argument and its selected review. |
| [Finding](#finding) | [Block selection](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Partition and rank arguments at bounded measure. |
| [Finding](#finding) | [Orientation selection](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Sign alternatives and their supported lifts. |
| [Finding](#finding) | [Calibration selection](../../claims/Yin_C_G0345_v792.md#decision-simultaneous-exterior-orbits-reviewed) | Scope of the earlier prime selection. |
| [Finding](#finding) | [Discriminant selection](../../claims/Yin_C_G0345_v539.md#decision-block-disk-estimates-reviewed) | Scope of the earlier product argument. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Jensen, primitive leading coefficient, all-place normalization and field invariance. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Integral ideal valuation, ramification, residue degree and height over a containing field. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Theorem 1.1 and Lemma 2.1(d) for fixed dimension, strict sequences and bounded tests. |
| [Finding](#finding) | [BS26 U001 metrics](../literature/BS26/Yin_U001.md#adelic-divisors) | Model, local positivity, point heights and minima. |
| [Finding](#finding) | [BS26 U001 global limit](../literature/BS26/Yin_U001.md#equidistribution-height) | Big geometric divisor and fixed adelic direction under equality of minima. |
| [Finding](#finding) | [CLT09 U001](../literature/CLT09/Yin_U001.md#height-convergence) | Ampleness in Lemme 6.1, comparison only. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique real inverse pair, remaining unit circle and measure. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold in the C933 record implication. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Primary inspection scope and endpoint qualification behind that threshold. |
| [Finding](#finding) | [BS26 edition](../literature/BS26/readme.md#edition) | Identification and pagination of the 83-page author typescript. |
| [Finding](#finding) | [BS26 pp. 13–15](../../literature/pdf/BS26.pdf#page=13) | Definition 4.1, pullbacks, vertical nefness, Remark 4.3 and orbit heights. |
| [Finding](#finding) | [BS26 p. 22](../../literature/pdf/BS26.pdf#page=22) | Theorem 4.22 and the normalized arithmetic self-intersection. |
| [Finding](#finding) | [BS26 p. 28](../../literature/pdf/BS26.pdf#page=28) | Section 6 geometric bigness, genericity and smallness. |
| [Finding](#finding) | [BS26 pp. 30–31](../../literature/pdf/BS26.pdf#page=30) | Proposition 6.4, the fixed derivative and the approximation hypothesis of Theorem 6.9. |
| [Finding](#finding) | [BS26 p. 32](../../literature/pdf/BS26.pdf#page=32) | Corollary 6.12 and its constant approximation. |
| [Finding](#finding) | [BS26 p. 55](../../literature/pdf/BS26.pdf#page=55) | Formula (8.17) at zero weights for the trinomial. |
| [Finding](#finding) | [BS26 p. 58](../../literature/pdf/BS26.pdf#page=58) | The zero-measure condition in Theorem 8.13, outside the global argument. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Strict drops and relative norm with the multiplicity over the norm field. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Compression and inverse-label applicability only. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Bounded-measure partition, natural alternating actions and signed relation condition. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Double flips, supported lifts and transitivity of the two selections per block. |
| [Finding](#finding) | [R562 v933](Yin_R_G0562_v933.md#finding) | Earlier residue-order exclusion and strict-to-generic passage only. |
| [Finding](#finding) | [R562 v673](Yin_R_G0562_v673.md#finding) | Earlier integral product of block discriminants only. |
