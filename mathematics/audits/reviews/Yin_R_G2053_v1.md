---
author: Yin
---

# Independent review of the second determinant congruence in C933 v95

<a id="finding"></a>
## Whole-proof finding

At 2026-12-20T18:24 UTC I found the full [proposition and argument of C933 v95](../../claims/Yin_C_G0933_v95.md#statement) mathematically supported under the stated sequence and sampling hypotheses.
This covers (1)–(13), the example and the limits of the prediction test.
The estimates are on the logarithmic scale with error \(o(a)\), and the list probabilities average over the data under the specified conditional law.
The sharp prediction rate conditional on excluding both exceptional equalities is asserted for \(c<1\).
The argument assumes a shrinking reciprocal sequence for its estimates and neither constructs one nor rules one out.

Sheng Yin is the human record author.
I worked in a fresh isolated Codex context outside proof development and repair, with the fixed assignment, applicable rules, Task requirements and necessary mathematical inputs.
I verified all 21,427 working bytes of v95 through line 340 before any later decision, with SHA-256 `FB2770A361F47DF36FFBEB9B00C797A37D93DCFA4B805EA4BE297A8EA6DEF1C9`.
I formed initial findings from the candidate and the mathematical inputs before consulting prior review conclusions.
I then compared the relevant decisions, findings, relationships, bindings and source passages with the uses below.
The strategy reference is motivation only and was outside my inputs, as were proposer dialogue and defenses.
This is a key-step proof review with no adoption or Task completion decision.

### Orders, indices and period estimates

Monicity and reciprocity give a unit with inverse in \(O\), and irreducibility and positive total log measure exclude torsion.
Inversion sends the root to another root of its minimal polynomial in \(K\), fixing \(\theta\) but moving \(\alpha\).
The quadratic relation therefore gives degree two over \(\mathbb Q(\theta)\), and it reduces every integral polynomial to a unique combination of \(1,\alpha\) over \(\mathbb Z[\theta]\).
Comparing a combination with its image under \(\iota\) forces the coefficient of \(\alpha\) to vanish for a fixed element.
This gives the stated \(F,A,O\), even \(d\), and \(4\mid n\).
Both anti-invariant factors of \(s_k\) are nonzero for every positive even \(k\).

Expansion in these coordinates gives \(Y\iota(Z)-Z\iota(Y)=\delta(y_1z_0-y_0z_1)\), so \(J\in A\) with the indicated orientation.
The cross terms in \((Y-Z)\iota(Y+Z)\) have this same sign, proving (4).
Since \(K\) is a field and \(\iota\) is injective, the product vanishes exactly on \(\Delta\), where \(R=J=0\).
On both congruences the two coordinates \(R,H\) are in \(A\).
In the target basis \(1,\alpha\), the map to \(X\) has diagonal multipliers \(s,2s_m\) and upper entry \(-\theta s_m\).
On integral bases this gives full rank \(2D\) and index \(\lvert N_{F/\mathbb Q}(2ss_m)\rvert=2^D e^{t+v}\), without any distributional assertion.

Passing from \(F\) to \(K\) squares the absolute norm of \(s_k\), and removing the unit \(\alpha^{-k/2}\) gives the formula for twice the log index.
The norm of \(\delta\) is a nonzero integer of absolute value at most \(2^d e^{2\mu}\), since the absolute log moduli of the roots sum to \(2\mu\).
Voutier's Corollary 2 gives \(\mu=d\,h(\alpha)>2/\log^3(3d)\), so \(a\to\infty\), \(d^{3/2}\log d=o(a)\) and eventually \(a\le d^2\).
For \(k=n,m\) we have \(k\ge d^{3/2}\) eventually and \(k\mu\asymp a\).
Thus v81 applies with \(M_0=1,\ \kappa=1/2\), and its auxiliary degree and factor count may be fixed at \(1,2\) independently of the period.

In v81 (15) the scale is \(H_0=k\mu/d=h(\alpha^k)\) even if \(\alpha^k\) generates a proper subfield, by embedding multiplicities.
The power basis determinant gives \(\log|\operatorname{disc}K|+2\log[\mathcal O_K:O]\le d\log d+2(d-1)\mu\) by multiplying the row bounds.
It follows that \(d^{1/4}(1+d^{-1}\log|\operatorname{disc}K|)=o(H_0)\) and the log index is \(o(a)\).
The diverging height excludes every fixed finite set of roots and poles eventually.
Hence the rational evaluations in v54 have the required eventual laws and height \(O(H_0)\) for each fixed function.

I checked the one-variable use of the relative Jacobian inequality (J) in the original field \(K\).
The identity extension has relative degree one and zero charge, and the constant rate \(1/4\) suffices for every fixed function of the rate.
For \(T,T-1\) the determinants in the basis \(d\log T\) are \(1,T/(T-1)\).
The former contributes zero, and at a prime dividing \(\alpha^k-1\) the latter contributes the excess over the first order times \(\log\mathrm N\mathfrak p/d\), since \(\alpha^k\) is a unit.
At infinity the same ratio controls the loss from the larger monomial up to a bounded additive term.
The fixed list precedes the choice at each place, so a violating subsequence would contradict the eventual bound along a nonprincipal ultrafilter there.
Multiplication by \(d\) in v54 (1) and (3) gives total log norm \(k\mu+o(a)\) and excess \(o(a)\).
This proves the two index estimates with total measure throughout.

### The second quotient and the collision bounds

The order denoted by \(A\) in v81 is \(O\) here.
In v81 (12) the image in the residue fields has index at most \([\mathcal O_K:O]\) by surjectivity from the maximal order.
Beyond the excess estimate, the first orders omitted in small characteristics cost only \(O(d)\) in the logarithm for a fixed cutoff.
There are at most \(d\sqrt{H_0}\) prime ideals above rational primes up to \(\sqrt{H_0}\), and at most \(2\log|N_{K/\mathbb Q}(\alpha^k-1)|/\log H_0\) larger ones dividing the element.
Both bounds are \(o(a)\), giving the asserted product of fields and kernel bound for \(k=m\).

The direct sum over \(A\) gives the intersection in (5), and cancellation of \(\alpha^m-1\) identifies the kernel of the middle map with \(O/\delta O\) additively.
Its size and the kernel size from v81 multiply to at most \(\exp(o(a))\), also bounding the kernel \(I_0\) on restriction to \(B\).
Each nonempty coordinate projection of the unital image \(B'\) is a finite field.
The distinct maximal kernels are pairwise comaximal and their common intersection is zero, while the identity gives the ideal product \(B'B'=B'\) for Hun74, III.2.25.
This gives a product with at most the original number of factors, including the singleton ring for the empty product.
Over a field of size \(q\), the nonzero vectors give \((q^2-1)/(q-1)\) orbits and zero gives one more.
The product count is bounded by \(|B'|2^{o(a)}\) since \(q+2\le2q\).

For the proposed lifts \(x,y\), eventual periodicity gives \(e^2=e\) by choosing \(k\) in the periodic range divisible by the period.
The proposed unit and inverse multiply to \(e^2(xy)^k+1-e=1\), and \(e\) maps to one.
Thus a unit taking an image vector to a fixed representative lifts, and every orbit above that image orbit meets the representative's fiber of size \(|I_0|^2\).
The resulting bound is \(\lvert B'\rvert\lvert I_0\rvert^2\exp(o(a))=\exp(v+o(a))\).
A scalar unit multiple has zero determinant with the original vector even for nonunit coordinates, and no converse is needed.

The five equations give exactly the two-color returns because each pair of color sums has zero sum and difference in a torsion-free additive group.
The four binary colorings in v88 (5) have sixteen labels and rank five, with \(d\log(8n)=o(a)\) and vanishing relative error.
The first modulus, residual and experiment coincide with those of v92.
Its collision lower bound is \(e^{-t}\), and summing its joint mass estimate (8) over \(e^{U+o(a)}\) residuals then dividing by the return probability gives the matching upper exponent \(-a+U=-t\).
Given a word of positive conditional mass under the returns, each singleton equation restricts just one independent sign vector.
The resulting valid choices are uniform with replacement, including empty support, so \(Y,Z\) are conditionally independent and identically distributed.
The sum of squared masses of the joint observation is at least the reciprocal of its support size.
Equality of the two observations forces both congruences, giving (7) after averaging under the conditional word law.
This uses neither coprimality nor independence of the tests and allows \(m=n\).
The same bound for exact equality gives (8) since the product of the word radii is \(n^d e^a\) and v92 (6) gives \(\#\mathcal S\le e^{a+o(a)}\).

### Counting values and preimages

For each embedding of \(F\) the reciprocal extensions have positive log parts summing to \(u_\tau\), so \(\sum_\tau u_\tau=\mu\).
Each product of one sum and the involution of another has modulus at most \(n^2 e^{nu_\tau}\).
The two triangle inequalities give (9), and \(|\sigma\delta|\) is unchanged on switching extensions.
The radii agree on conjugate pairs even for independently chosen extensions.
Their products are exactly those stated since \(\prod_\tau|\sigma\delta|=|N_{K/\mathbb Q}\delta|^{1/2}\).
In the grid of v92 (6) even a complex cell diagonal is strictly shorter than the scaled radius, so a nonzero difference would have absolute norm below the ideal norm.
This bound uses the maximum of one and the volume ratio, allowing arbitrarily small individual radii.
Using \(A\subseteq\mathcal O_F\), \(D\log(2n^2)=o(a)\), \(U\sim a/2\) and \(a-v\sim(1-c/2)a>0\) gives (10).

For \(X\ne0\) in the image the doubled box and invariance under \(\iota\) give the stated log norm bound \(2a+2d\log(2n)\).
The principal ideal of \(b=Y-Z\) divides that of \(X\) in \(\mathcal O_K\) since the other factor is integral.
At most \(d\sqrt d\) prime ideals have norm at most \(\sqrt d\), with \(O(a)\) choices per exponent.
Larger primes have exponent sum \(O(a/\log d)\), and \(e+1\le 2^e\) for integral \(e\ge0\).
Thus the log divisor count is \(O(d^{3/2}\log d+a/\log d)=o(a)\) uniformly.
For a fixed ideal, nonnegativity and the sum bound on the floors give at most \((1+\lfloor a+d\log(2n)\rfloor)^d=\exp(o(a))\) tuples.
Each floor loses less than one, giving product of radii at most \(e^d\mathrm N\mathfrak b\) and at most \(5^d e^d\) points per tuple by the grid.
This includes all unit multiples.
The sum \(\iota(X/b)\) and difference \(b\) determine at most one pair since two is invertible in \(K\).
Hence the preimage estimate is uniform off \(\Delta\), with the zero product correctly counted separately.

### Observation and normalization

A difference of fair bits is zero with probability \(1/2\) and has each sign with probability \(1/4\).
The representation by an independent support bit and sign therefore preserves the full law with the labels.
Given \(\mathcal D_0\) the occupied signs on the sixteen disjoint sets remain independent under the original law.
The Walsh matrix times its transpose is \(16I\), so taking all sixteen coordinates preserves atom masses.
The maximum is the product of the cell maxima, each unchanged by passing from bits to signs through an injective affine map.

These nonnegative maxima decrease weakly under adding sites by convolution, including the empty cell with maximum one.
At one site the exclusive multiplier \(1-\sum_\lambda t_\lambda/32\) is at most \(\prod_\lambda(1-t_\lambda/32)\) for fractional decreases \(0\le t_\lambda\le1\).
Thus v69 (12) applies before any returns, preserving the independent retention \(1/32\) within each marginal.
Evaluation gives an isomorphism of the monic quotient in v68 with \(O\).
Theorem 1 there takes the maximum before averaging and counts all \(n\) positions before thinning.
Replication at fixed polynomial and retention removes the initial cutoff before the degree varies.
With \(0<\mu\le1/10\) eventually the relative error \(C_0 e^{-c_0/(32\mu)}\) tends to zero, proving (11) for sixteen factors.
No lag condition from v93 enters this calculation.

Five coordinates vanish and \(16-5-2=9\) remain besides \(Y,Z\).
On \(\Delta\) there are at most \(2\#\mathcal S\) pairs, including the overlap at zero, yielding the exponent \((-16+9+1)a\) in (12).
Off \(\Delta\), fixing \(\mathcal D_0,T,H\) determines the observation because \(J=s_mH\).
This permits the list to depend on the exact determinant while still costing at most \(\exp(o(a))\min\{L,e^U\}\) residual choices for every prescribed \(L\ge1\).
Multiplying the tuple count by the original expected maximum and dividing by the return probability gives \((-16+9+1+5)a-v=-a-v\) before the list factor in (13).
The errors are independent of the list rule, and enumerating the entire residual box gives the unrestricted bound.
No posterior independence or estimate at every observed value is required.

The zero word ensures positive denominators for the returns and both tests.
Equations (6), (8) and (12) give log probability \(-a+o(a)\) for \(\Delta\) given the returns.
The larger of the two lower bounds matches the sum of the exceptional and nonexceptional upper bounds up to \(o(a)\) in logarithms, even at a tie.
Writing \(w=\min(t+v,a)\), the log rates for the three probabilities in (1) are \(-w,t-w,w-a\), and the exponent outside the minimum in (2) is \(w-t-v\).
These give precisely the stated positive parts and \(\log\Pr(G_m)=-5a-w+o(a)\).

For \(c<1\) the gap \(U-v\sim (1-c)a/2\) makes the conditional mass off \(\Delta\) tend to one.
The largest \(L\) masses of the marginal residual law there capture at least the fraction \(L\) divided by the support size, capped at one.
The support bound (10) thus matches (2) on this scale even for growing \(L\), proving (3) by a fixed list.
For \(c>1\) the unrestricted version of (2) gives the claimed exponential upper bound off \(\Delta\).
At \(c=1\) the rates give no positive lower bound there, so they cannot justify the same division.
For \(m=n/2+2\), divisibility of \(n\) by four gives even \(m\), and \(2m-n=4\) gives the gcd bound.
Here \(v\sim a/4,\ U-v\sim a/4,\ U\sim a/2\), giving all three example rates and the exponent \(-\eta a+o(a)\) for the stated smaller lists.

### Evidence and limits

I checked the cited primary statements and their applicability for Voutier, Hungerford and Sutherland without auditing the original proofs.
The degree sum including ramification also follows by taking absolute norms of the factorization of \(p\mathcal O_K\).
This avoids any scalar action by arbitrary residue lifts on higher prime-power quotients in the explanation on page 11 of Lecture 5.
I used (J) at statement and applicability depth for Ope26u revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, checking the retained declaration, definitions and invocation.
The reported external comparison concerns the final theorem using (J) and supplies no independent challenge comparison for (J) itself.
I did not run Lean or audit its transitive proof.

I used earlier independent findings only for the unchanged inputs specified below, without repeating unrelated parts of those proofs.
The pre-assessment texts of v54, v69, v81, v88, v89, v92 and v93 match the respective reviewed digests.
For v67 and v68 the recorded digests match after excluding in memory the later attribution to Mahler in v67 and the two later method citations in v68.
None of those additions changes a premise used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v95 statement](../../claims/Yin_C_G0933_v95.md#statement) | Sequence, total measure, periods, law, data, list quantifiers, (1)–(3) and example. |
| [Finding](#finding) | [Product identity](../../claims/Yin_C_G0933_v95.md#proof) | Fixed order, integrality, signs, ranks, (4), index and both period sizes. |
| [Finding](#finding) | [Scalar orbits](../../claims/Yin_C_G0933_v95.md#directions) | Maps in (5), kernels, image fields, unit lifting and all vectors including zero. |
| [Finding](#finding) | [Joint collisions](../../claims/Yin_C_G0933_v95.md#collisions) | Conditional word law, equalities, support size and (6)–(8). |
| [Finding](#finding) | [Values and fibers](../../claims/Yin_C_G0933_v95.md#boxes) | Embedding products, (9)–(10), ideals, generators and recovery from the nonzero product and the difference. |
| [Finding](#finding) | [Observed data](../../claims/Yin_C_G0933_v95.md#observations) | Full Walsh transform, mask law, (11)–(13) and lists selected using the determinant. |
| [Finding](#finding) | [Final rates](../../claims/Yin_C_G0933_v95.md#rates) | All normalizations, threshold cases, sharpness, example and limitation of the restriction test. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v95.md#origin) | Opening interpretation and relation to v92 and v93, excluding strategy history. |
| [Finding](#finding) | [Scope of inputs](../../claims/Yin_C_G0933_v95.md#inputs) | Arithmetic and probability dependencies, verification depth and absence of lag constraints. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Original question and separate key-step and completion review requirements only. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of this step within the unrestricted question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, full polynomial domain and both alternatives as scope limits only. |
| [Finding](#finding) | [v92 statement](../../claims/Yin_C_G0933_v92.md#statement) | Identical four-coloring experiment, residual, first modulus and (2). |
| [Finding](#finding) | [v92 fixed order](../../claims/Yin_C_G0933_v92.md#proof) | Reciprocity, lattice index, total measure and embedding conventions. |
| [Finding](#finding) | [v92 fibers](../../claims/Yin_C_G0933_v92.md#fibers) | Uniform divisor estimate, grid (6) on either maximal order and generator bins with doubled radii. |
| [Finding](#finding) | [v92 conditioning](../../claims/Yin_C_G0933_v92.md#conditioning) | Return and first congruence probabilities used in (6). |
| [Finding](#finding) | [v92 decision](../../claims/Yin_C_G0933_v92.md#decision-relative-norm-residual-rates) | Selection of the order, grid and conditional estimates. |
| [Finding](#finding) | [R2044](Yin_R_G2044_v1.md#finding) | Independent coverage of those estimates under the same law, including the first-period upper bound. |
| [Finding](#finding) | [v89 sign products](../../claims/Yin_C_G0933_v89.md#products) | Formula (5) with four valid signs and the two-color equivalence. |
| [Finding](#finding) | [v89 conditional law](../../claims/Yin_C_G0933_v89.md#test) | Uniform independent valid choices at fixed word given the returns. |
| [Finding](#finding) | [v89 decision](../../claims/Yin_C_G0933_v89.md#decision-rank-of-the-observations) | Selected common-word experiment only. |
| [Finding](#finding) | [R2038](Yin_R_G2038_v1.md#finding) | Independent check of the weighted word law and sampling with replacement. |
| [Finding](#finding) | [v88 experiment](../../claims/Yin_C_G0933_v88.md#statement) | Binary differences, independent labels and finite error parameters. |
| [Finding](#finding) | [v88 returns](../../claims/Yin_C_G0933_v88.md#color) | Equation (5) with four binary coordinates, sixteen labels and five equations. |
| [Finding](#finding) | [v88 cell bounds](../../claims/Yin_C_G0933_v88.md#cells) | Collision lower bound and marginal maxima used through v92. |
| [Finding](#finding) | [v88 decision](../../claims/Yin_C_G0933_v88.md#decision-parameter-count-and-joint-colorings) | Selected return and cell estimates only. |
| [Finding](#finding) | [R2035](Yin_R_G2035_v1.md#finding) | Independent coverage of the cell estimates and the conditional coloring law. |
| [Finding](#finding) | [v93 conditioning](../../claims/Yin_C_G0933_v93.md#conditioning) | Exposure of labels and support with independent remaining signs before constraints. |
| [Finding](#finding) | [v93 decision](../../claims/Yin_C_G0933_v93.md#decision-ordinary-high-lags-on-returns) | Conditioning method only, excluding any lag assertion. |
| [Finding](#finding) | [R2045](Yin_R_G2045_v1.md#finding) | Independent check of the sign law and the original mask average. |
| [Finding](#finding) | [v69 exclusive assignment](../../claims/Yin_C_G0933_v69.md#colors) | Equation (12) and the one-site comparison at half retention and sixteen colors. |
| [Finding](#finding) | [v69 decision](../../claims/Yin_C_G0933_v69.md#decision-first-digit-cubic-error) | Selection of the decreasing-function inequality only. |
| [Finding](#finding) | [R2013](Yin_R_G2013_v1.md#finding) | Independent coverage of (12) including zero prefactors. |
| [Finding](#finding) | [v68 Theorem 1](../../claims/Yin_C_G0933_v68.md#statement) | Expected largest atom in (1) at retention 1/32 on all sites, with absolute constants. |
| [Finding](#finding) | [v68 majorant](../../claims/Yin_C_G0933_v68.md#proof) | Gaussian mass estimate (8) underlying the error term, using prior proof coverage. |
| [Finding](#finding) | [v68 iteration](../../claims/Yin_C_G0933_v68.md#integrals) | Fixed-input limit and absolute error in (9)–(11). |
| [Finding](#finding) | [v68 random digits](../../claims/Yin_C_G0933_v68.md#random) | Maximum before the mask average and replication at fixed inputs. |
| [Finding](#finding) | [v68 decision](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Adopted finite binary estimate only. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Independent Gaussian, Gram, mask and replication checks supporting (1). |
| [Finding](#finding) | [v81 periods](../../claims/Yin_C_G0933_v81.md#periods) | Original order and varying degree at both periods with exponent parameter 1/2, without a primality condition. |
| [Finding](#finding) | [v81 reduction](../../claims/Yin_C_G0933_v81.md#reduction) | Equation (12), image of the original order, kernel size and distinct maximal kernels. |
| [Finding](#finding) | [v81 costs](../../claims/Yin_C_G0933_v81.md#cost) | Both applications of (15), excess multiplicities, fixed exclusions and field counts. |
| [Finding](#finding) | [v81 decision](../../claims/Yin_C_G0933_v81.md#decision-products-on-a-cube) | Adopted period estimates and reduction with fixed auxiliary parameters. |
| [Finding](#finding) | [R2027](Yin_R_G2027_v1.md#finding) | Independent coverage of (12) and (15), including the arithmetic inputs and their verification limits. |
| [Finding](#finding) | [v54 unit estimate](../../claims/Yin_C_G0933_v54.md#statement) | Equations (1) and (3) for the single unit and squarefree target T minus one. |
| [Finding](#finding) | [v54 local choices](../../claims/Yin_C_G0933_v54.md#proof) | Rational evaluations, fixed tuples and passage from eventual bounds to sequence estimates. |
| [Finding](#finding) | [v54 derivative](../../claims/Yin_C_G0933_v54.md#single) | Prime excess in (7) and the archimedean ratio in (8) for a unit derivative. |
| [Finding](#finding) | [v54 log norm](../../claims/Yin_C_G0933_v54.md#multiplicities) | Recovery of the two-monomial height and conversion to total norm. |
| [Finding](#finding) | [v54 determinant](../../claims/Yin_C_G0933_v54.md#field) | Single generator, power basis determinant and index bound. |
| [Finding](#finding) | [v54 decision](../../claims/Yin_C_G0933_v54.md#decision-fixed-laurent-targets-at-units) | Selection of the fixed-target unit estimate and (J). |
| [Finding](#finding) | [R1993](Yin_R_G1993_v1.md#finding) | Independent input checks on (J), heights and the local estimates. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 at statement scope for the original nontorsion root of degree at least two. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Identification of the retained author manuscript. |
| [Finding](#finding) | [Height normalization](../../literature/pdf/Vou96--arxiv-v1.pdf#page=1) | Page 1, total log measure equals degree times absolute height. |
| [Finding](#finding) | [Height bound](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Page 4, Corollary 2 with numerator two and the cube of the logarithm of three times the degree. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=157) | III.2.25, printed page 131, unital ring, pairwise comaximal ideals and uniqueness modulo the intersection. |
| [Finding](#finding) | [v67 ideal sources](../../claims/Yin_C_G0933_v67.md#sources) | Dedekind property, ideal divisibility, prime degrees, principal norms and index at statement scope. |
| [Finding](#finding) | [v67 decision](../../claims/Yin_C_G0933_v67.md#decision-primes-on-joint-returns-at-powers) | Selected number-field statements and limits on source reliance. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent checks of the cited ideal statements and the qualification on residue lifts. |
| [Finding](#finding) | [Ideal factorization](../../literature/pdf/Sut21d.pdf#page=4) | Corollary 3.13 and the inclusion rule after Remark 3.14. |
| [Finding](#finding) | [Maximal orders](../../literature/pdf/Sut21e.pdf#page=7) | Corollary 5.27 on rings of integers. |
| [Finding](#finding) | [Degree formula](../../literature/pdf/Sut21e.pdf#page=10) | Theorem 5.35 including ramification, with the qualification on page 11. |
| [Finding](#finding) | [Scalar lifts](../literature/Sut21e/readme.md#quotient) | Restriction on quotient actions in the proof, with the norm verification of the statement. |
| [Finding](#finding) | [Ideal products](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6 and 6.7 on principal norms and multiplicativity. |
| [Finding](#finding) | [Prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 on residue degrees. |
| [Finding](#finding) | [Absolute norm](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 and Remark 6.13 on pages 7–8, index and absolute value of a principal norm. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, fixed revision and distinction between the theorem and its input. |
| [Finding](#finding) | [Relative Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | Statement (J) over equal fields with unbounded absolute degree and a fixed list before place selection. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Evaluation laws, rate, differential, height, weights and prime charge. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Statement and applicability only, without separate challenge comparison for (J) or local replay. |
| [Finding](#finding) | [Jacobian entry](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, declaration and immediate proof term. |
| [Finding](#finding) | [Relative proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, field cost, relative degree and order of quantifiers. |
| [Finding](#finding) | [Evaluation and penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, eventual laws and one step for the selected tuple. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and vanishing charge for the identity extension. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, division by the degree in the log discriminant. |
| [Finding](#finding) | [Absolute height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 31–47, adjoining one and normalization over the generated field. |
| [Finding](#finding) | [Place weights](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, absolute values and local multiplicities. |
| [Finding](#finding) | [Log differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, scaling of the differential by the inverse. |
| [Finding](#finding) | [Theorem B](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, use of the Jacobian declaration in the solution. |
