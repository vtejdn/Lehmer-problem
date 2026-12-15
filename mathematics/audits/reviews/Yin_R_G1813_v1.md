---
author: Yin
---

# Cyclotomic relations and the least measure of a factor of the aligned products

<a id="finding"></a>
## Independent finding on C933 v3

At 2026-12-15T06:58 UTC I found the full [statement of C933 v3](../../claims/Yin_C_G0933_v3.md#statement) supported, including the uniformity in (1)–(2), divisibility for every \(k\ge2\) in the same sufficiently large range, and all assertions in (3).
I used [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) at its exact varying-degree scope and accepted Ope26u as external mathematics for the equal-field unit triple.
This finding concerns a proof in ordinary mathematics and leaves the unrestricted Lehmer problem open.

Yin is the human record author.
I was the separate Codex reviewer, outside all proof development and repair.
I received the fixed input and the checking instructions without collaborator dialogue, author defenses or prior project verdicts on the argument.
Before inspection I verified the working SHA-256 of v3 as `D6C7A963CEDC1AE9398BCBFB7B5A4A78909786817A5407B99C978EA4D4E3B32B`, before any decision append.
After reading the applicable rules and Task scope, I read v3, the mathematical argument of v2, the relevant factor estimates and the equal-field formulation.
I formed my first findings before consulting the external comparison results and project reviews.
I then checked the source evidence and the applicable dependency reviews below.
My direct check of v2 used SHA-256 `DFB27DA9582B1B982DA7206130DC4B8B3C31F0571F21B7AE1837AD5F1080BC4D` and did not assume the outcome of its concurrent review.
I subsequently read [R1812](Yin_R_G1812_v1.md#finding), which binds that same v2 digest and covers (1) independently.
At 2026-12-15T06:59 UTC I checked the appended [v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) selecting R1812 and reproduced the reviewed digest from the first 10,986 bytes.
I found no local mathematics erratum.

### Variation and integral relations

Nontorsion ensures nonvanishing of every cyclotomic value, and the unit hypothesis defines the residue order at every finite prime.
A contribution at index \(s\) requires order dividing \(s\), even in residue characteristic dividing \(s\).
Thus the restriction in \(V_T\) kills all lower indices exactly, including their inverses, and a unit contributes nothing.
This proves the zero case for every \(T\).

For each \(s\ge T\), the retained order-\(s\) primes have valuation one in \(\Phi_s(\alpha)\).
The retained vectors have mutually disjoint supports, so the weighted absolute sum of their signed combination is precisely \(\sum |b_s|S_s\).
A discarded valuation at one index could meet a retained one at another.
By the reverse triangle inequality the change is at most \(\sum_{s\ge T}|b_s|(L_K(\Phi_s(\alpha))-S_s(\alpha))\), since restricting the discarded valuations can only reduce their absolute sum.
For any fixed \(\delta>0\), v2 gives a single threshold for all \(s\ge T\) when \(T\ge d^{1+\kappa}\).
The discarded cost is then at most \(2\delta hW_T\), and replacing the retained sum by \(hW_T\) costs at most \(\delta hW_T\).
This gives a relative error independent of the finite support, signs, multiplicities and field, including when \(dh\) is small.

For sufficiently large such \(T\), positivity at the largest active index \(N\ge T\) supplies a prime whose valuation on the full product is exactly \(b_N\).
It cannot divide any lower layer.
A unit would have zero valuation, and a unit times a \(k\)-th power has valuation in \(k\mathbb Z\).
Once \(k\mid b_N\), removing that factor preserves the power condition even for a negative exponent.
Finite descent uses the original threshold for every remaining high index, uniformly in \(k\).

In the polynomial relation, \(\eta^{-1}A(\alpha)/B(\alpha)=G(\alpha)/F(\alpha)\).
Both residual values are nonzero algebraic integers.
At each prime the absolute difference of their orders is bounded by the sum of those orders.
Averaging the two archimedean coefficient bounds over all \(d\) embeddings gives (2) with the actual degrees and lengths, including constant polynomials.
When \(F=G=1\) and the surviving support is nonempty, take \(T=N\) at its largest index.
The inequality \(d\le N^{1-\lambda}\) would put \(N\) in the forbidden range for the fixed \(\kappa=\lambda/(1-\lambda)\).
Common factors have nonzero values here, and either sign and \(\alpha^\ell\) supply only a unit, also when \(\ell=0\).

### The precise primitive weight input

I checked the argument for v2 (1), including the dependence on the degree.
Write \(\rho=\kappa/(1+\kappa)\), so \(d\le N^{1-\rho}\).
Voutier applies since \(d\ge2\) and \(\alpha\) is a nontorsion unit.
The elementary divisor estimate then gives \(\varphi(N)h\ge N^{\rho-o(1)}\).
On the circle of radius \(e^{-1/s}\), \(1-e^{-1/s}\ge1/(2s)\) controls every inverse in the Möbius product.
The coefficient loss is at most \(e\) times the circle bound since \(\varphi(s)\le s\).
Summing the logarithmic length errors over divisors therefore costs \(N^{o(1)}\).

The dyadic binomial bound gives \(q\le N^{\rho/8}\).
The quotient \(k\varphi(q)/\varphi(N)\) retains precisely the factors \((1-1/p)^{-1}\) for \(p\mid N\) above \(y\), even if \(q\) and \(k\) overlap.
Its logarithm is at most \(2\log N/(y\log y)=o_\kappa(1)\).
The integral tower basis in v2 is a basis over \(\mathbb Q\) of integral elements, sufficient for the discriminant inequality by the square of the lattice index.
The row norms and equal extension counts give \(\delta_E\le\log f+2(d-1)h\), with \(f=[E:\mathbb Q]\le dq\le N\).

Each twist \(x=\xi^{-1}\alpha^k\) is a unit and \(x\ne1\) by nontorsion.
Every embedding of \(K\) extends equally often to \(E\), and every image of \(\xi\) has modulus one, so \(h(x)=kh\) even when the power has smaller degree.
Away from \(q\), separability of \(X^q-1\) gives at most one contact per prime of \(E\).
For a prime of \(K\) the sum of residue degrees above it is at most \([E:K]\), since the sum with ramification indices is \([E:K]\).
Hence the normalized radical can only decrease on extension for an element of \(K\).
Above each rational \(p\mid q\) the analogous bound is \(\log p\) per twist.
These arguments include \(q=1\), with no bad primes.

For fixed \(\varepsilon>0\) and \(u=\rho/4\), the total error in the radical lower bound divided by \(\varphi(N)h\) is \(O_{\varepsilon,\kappa}(N^{-5\rho/8+o(1)})\).
The term containing \(\mu=dh\) uses \(d/\varphi(N)\le N^{-\rho+o(1)}\), so no upper bound on \(\mu\) enters.
The polynomial \(\Phi_q(X^k)\) divides the squarefree \(X^N-1\) and contains \(\Phi_N\), since a primitive \(N\)-th root has \(k\)-th power of order \(q\).
The excess degree is \(o_\kappa(\varphi(N))\), and the previous length bound makes the entire complementary norm negligible.
Taking the uniform lower limit first and then letting the fixed \(\varepsilon\) decrease gives the radical asymptotic, squeezed above by the norm.
The inequality \(\mathbf1_{v=1}\ge2-v\) for positive orders and the cost at most \(\log N\) over primes dividing \(N\) preserve this main term.
Elsewhere the separable factorization for all divisors gives exact order and equality of the two valuations.
Conversely an element of order \(N\) in a finite residue field has characteristic prime to \(N\).
This supplies the simple weight required by v3 at every sufficiently large admissible index, without any restriction on the degree of a power.
The primitive-orbit average in v2 (2) is unnecessary here.

### External theorem and source scope

I checked Ope26u-U001 at SHA-256 `273A40FB407A29E938EF204F02D458D6818EEF7EC8E797C49192236B3CFB7E99`.
For Ope26u, family 383 at `0a7d702ba75db81ba09de7600adeefcd637588c1`, I compared the actual solution declaration, proposition, defining expressions and challenge.
With \(n=2\), the exceptional polynomial is one.
Taking both fields to be the twist field \(E\) makes the ratio-field degree one and every relative ramification index one.
Thus \(b=1\) suffices and the relative charge is zero.
For each fixed \(\varepsilon,u>0\) the constant precedes both fields and the tuple, with cost \(f^u(1+\log|\operatorname{disc}E|/f)\).
The statement puts no cap on \(f\).

The pinned Mathlib tuple logarithm takes the log of a product of local maxima.
Infinite places occur with multiplicity and the finite product for integral entries is the reciprocal norm of their generated ideal.
For \((x,-1,1-x)\) all entries are nonzero, the sum is zero, and the generated ideal is the unit ideal.
The archimedean maximum dominates \(\max(1,|\sigma x|)\) at each embedding.
The source divides this logarithmic height by \(f\) once.
The coordinate orders are \(0,0,v_{\mathfrak p}(1-x)\), so exactly the primes dividing \(1-x\) contribute to the radical, each with weight \(\log N\mathfrak p/f\).
This verifies v2 (3) with the needed direction and uniformity.

The solution applies the relative Jacobian implication to the bound obtained through transfer from the rational Jacobian and joint radical bounds.
I read these immediate interfaces.
The challenge contains a placeholder, while the solution entry supplies the proof term.
The two retained challenge files have identical SHA-256 `7BE493E05E8B2224EF672CB71FCB61E55343137A2ECF2F648333ECE9FE5C5EEF`.
The Sut26 configuration names precisely this theorem and allows propositional extensionality, quotient soundness and classical choice.
I checked the dated report and both logs for the distinct exports, the challenge warning and the successful comparisons, including the five reported judge kernels.
The standalone log includes package modification warnings, and the report separately records a comparison using pristine Mathlib.
The bundled lean4lean export reader limitation is distinct from the reported per-module replay.
The separate rejection for the minimal four-term exception concerns a different theorem.
I accept the stated external input at this scope.
I did not replay the checks, audit the transitive Lean proof or verify the exports locally.

### The aligned family and the scope of exclusion

For C345 v928 I reproduced the candidate digest in [R1806](Yin_R_G1806_v1.md#finding) from the first 23,249 bytes, ending before the blank line preceding its assessment history.
I used its independent coverage of the underlying estimates and checked the argument through the height comparison directly.
With even slow multiplicities the slow products are monic with constant term one and combined degree \(O(n^{34})\).
The half-difference of the fast degrees is \(n(n^{59}-1)\), so the delay is eventually a positive integer.
The full parent has constant term one and leading coefficient one, and has degree \(D\sim2n^{61}\).
Its positive logarithmic measure \(m(P_n)\sim n^{20}\) ensures a nonempty set of nontorsion factors for large even \(n\).

In v928 the bound on both radial signs and the square-mass estimate give \(d\gg n^{39}/\log^2 n\).
At that degree the smoothed discriminant estimate controls the frequencies through \(2n^{22}\).
The integral norms in (6) control the negative errors near torsion in (8).
The squared trigonometric error has absolute coefficient sum \(O(n^2\log^4 n)\), so the phase error \(O(n^{-8})\) suffices for (7) and, after smoothing, the mean of the negative part in (9).
Opposite parities separate the fast zero sets and allow (14) at the same roots.
After removal of the common roots with \(B\), the nonexceptional resultants cost \(O(n^{14})\) in (15), including the removed factors.
The exceptional row has \(2u_{n/2}/D_U=O(n^{-1})\).
Absorbing this term in (14)–(15) gives \(D_U h=n^{20}(c_n+O(n^{-1}))\), where \(c_n=1+O(n^{-1/2})\).
Thus the height used in v3 is uniform over individual factors, with no restriction to a measure window or to reciprocal minima.
This reasoning uses the actual integer factor, its entire orbit and the parent divisibility, as the primitive-weight argument uses the full field and its ideals.
A low-rank projection of the coefficients would not justify these arithmetic steps.

The factorization of \(X^{4u_i}-1\) shows that the largest order in \(1+X^{2u_i}\) is \(4u_i\), and likewise for \(v_i\).
Every slow order is at most \(n^{13}\), and \(u_n-v_n=n^{59}-1>0\).
Consequently \(N=4u_n\) survives with positive multiplicity after cancellation against \(BV\).
Each nontorsion root gives the unit relation, with the same \(N\) for the whole family at that \(n\).
For \(0<\epsilon<1\), \(\lambda=\epsilon/60\) gives \(d\gg_\epsilon n^{60-\epsilon}\).
Multiplication by the uniform \(h\sim1/(2n^{41})\) gives \(m(Q)\gg_\epsilon n^{19-\epsilon}\).
Dividing \(D\) by the degree bound counts all copies, and decreasing \(\epsilon\) suffices for larger requested exponents.

For every fixed bound, eventually all these factors exceed it in total logarithmic measure.
This is the negation of the existence of a bounded-measure selection along an infinite subsequence.
It is stronger than excluding a selection tending to zero, which would require only one eventual positive lower bound.
It neither refutes G0001 nor proves a gap for arbitrary integer polynomials.

### Other source checks and limits

I used the recorded statement checks for cyclotomic factorization, Voutier and the height and measure conventions.
I used the ideal-norm evidence in R1809 and R1812 and the elementary tower identities for rings of integers, without any monogenicity assumption.
Mahler's polynomial determinant bound identifies the method, and v2 supplies the tower calculation itself.
The PM26 twists are provenance, and PM26b and Ste13 are comparisons.
The order argument is proved directly, and the total norm estimate of Ste13 supplies no separation by order or multiplicity.
R1812 confirms the scope of PM26 and the multiplicity convention of PM26b (1.2) on p. 2.
I found the source evidence sufficient for each mathematical premise.
I used the recorded edition and passage information for these comparisons without a fresh inspection of the comparison PDFs.
I did not use the conditional height argument of C345 v930 or any prior verdict on another version of C933.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v3](../../claims/Yin_C_G0933_v3.md#statement) | All hypotheses, (1)–(3), both exact conclusions, uniformity, counting and divergence. |
| [Finding](#finding) | [Inputs and comparison](../../claims/Yin_C_G0933_v3.md#scope) | Source roles and distinction from the conditional argument for the same parent. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0933_v3.md#orders) | Order restriction, disjoint retained supports, discarded mass and the simultaneous relative estimate. |
| [Finding](#finding) | [Last active index](../../claims/Yin_C_G0933_v3.md#maximal) | Units, descent for arbitrary powers, the residual norm estimate and the degree threshold. |
| [Finding](#finding) | [Aligned products](../../claims/Yin_C_G0933_v3.md#aligned) | Surviving largest order, all nontorsion factors, both powers of \(n\) and count with multiplicities. |
| [Finding](#finding) | [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) | Definitions and the full uniform assertion (1) for varying units, fields and indices. |
| [Finding](#finding) | [Theorem used by v2](../../claims/Yin_C_G0933_v2.md#inputs) | Equal-field unit inequality (3), source conventions and attribution of twists. |
| [Finding](#finding) | [Size estimates](../../claims/Yin_C_G0933_v2.md#size) | Voutier, divisor losses, cyclotomic length and the simultaneous lower scale. |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0933_v2.md#twists) | Small-prime selection, tower discriminant, unit heights and prime counts in (6)–(8). |
| [Finding](#finding) | [Norm of the complementary factors](../../claims/Yin_C_G0933_v2.md#transfer) | Uniform error including the unbounded measure term, divisibility and order of limits. |
| [Finding](#finding) | [Simple primitive ideals](../../claims/Yin_C_G0933_v2.md#simple) | Both order implications, equality of orders of vanishing, bad primes and multiplicities for (1). |
| [Finding](#finding) | [Range of v2](../../claims/Yin_C_G0933_v2.md#limits) | Superlinear index requirement and limits of the primitive weight estimate. |
| [Finding](#finding) | [Selected v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Later selection of the unchanged argument for (1), its external inputs and R1812. |
| [Finding](#finding) | [C345 v928](../../claims/Yin_C_G0345_v928.md#statement) | Exact even family and uniform height estimate (1) for all nontorsion factors. |
| [Finding](#finding) | [Full orbit](../../claims/Yin_C_G0345_v928.md#orbit) | Parent normalization, nonemptiness, degree, two radial signs, (3)–(6) and integral norms. |
| [Finding](#finding) | [Slow factors](../../claims/Yin_C_G0345_v928.md#transfer) | Truncation range, norm control, squared error and mean in (7)–(9). |
| [Finding](#finding) | [Fast factors](../../claims/Yin_C_G0345_v928.md#fast) | Both radial ranges, separation by parity, (12)–(14) and the lower height bound. |
| [Finding](#finding) | [Fast resultants](../../claims/Yin_C_G0345_v928.md#resultant) | Exceptional row, removed common zeros and nonzero integer products in (15)–(17). |
| [Finding](#finding) | [Individual height](../../claims/Yin_C_G0345_v928.md#comparison) | Absorption of the exceptional term and uniform conversion from degree to measure. |
| [Finding](#finding) | [Selected factor decision](../../claims/Yin_C_G0345_v928.md#decision-factorwise-aligned-profile) | Applicable proof and independent finding for (1) and the parent. |
| [Finding](#finding) | [R1806](Yin_R_G1806_v1.md#finding) | Independent coverage reused for v928 through its uniform height and underlying estimates. |
| [Finding](#finding) | [Original parent](../../claims/Yin_C_G0345_v901.md#construction) | Formula (13), exponents, parity, delay, degree and positivity in (14). |
| [Finding](#finding) | [Parent estimate](../../claims/Yin_C_G0345_v901.md#statement) | Boundary estimate (2) with common factors allowed. |
| [Finding](#finding) | [Boundary identity](../../claims/Yin_C_G0345_v901.md#identity) | Integrability and derivative identity (3) on the circle. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0345_v901.md#centering) | Lower bound for the mean logarithm in (6) and limiting radii. |
| [Finding](#finding) | [Circle bound](../../claims/Yin_C_G0345_v901.md#boundary) | Normalized logarithmic derivatives and the loss in (2). |
| [Finding](#finding) | [Slow profile](../../claims/Yin_C_G0345_v901.md#profile) | Möbius signs, square-integrable tail, (16) and total measure asymptotic. |
| [Finding](#finding) | [Radial bound](../../claims/Yin_C_G0345_v901.md#house) | Interior equation and inversion for (14). |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | Earlier independent parent coverage compared with the current construction, profile and house. |
| [Finding](#finding) | [Square mass](../../claims/Yin_C_G0855_v2.md#statement) | Part A for every nontorsion unit, using all embeddings. |
| [Finding](#finding) | [Reciprocal bound](../../claims/Yin_C_G0855_v2.md#argument) | Square estimate through (SC15), with the underlying capacity proof covered by R1806. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | Actual degrees and endpoint alternatives in (SC18)–(SC20). |
| [Finding](#finding) | [Smoothed discriminant](../../claims/Yin_C_G0901_v36.md#arch) | Inequality (2) applied in v928 to the complete integral orbit. |
| [Finding](#finding) | [Circle logarithm](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier coefficients with probability measure and the radial limit. |
| [Finding](#finding) | [Resultant identity](../../claims/Yin_C_G0345_v215.md#factors) | Integral multiplication determinant with multiplicity. |
| [Finding](#finding) | [Different calculation](../../claims/Yin_C_G0345_v930.md#application) | Comparison only with the conditional use of a single power. |
| [Finding](#finding) | [R1809](Yin_R_G1809_v1.md#finding) | Earlier v928 interface and Mah64 and Sut21c statement evidence only, excluding any inference of the height hypothesis. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent coverage of the same v2 input, including (1), the source scope and the PM26 and PM26b comparisons. |
| [Finding](#finding) | [Ope26u](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Family 383, relative Theorem B at the stated edition and inspection depth. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Three coordinates at \(n=2\), relative degree one, uniformity in the base field and arbitrary positive rate. |
| [Finding](#finding) | [Triple conventions](../literature/Ope26u/Yin_U001.md#normalization) | One degree division, embeddings, unequal orders and the unit specialization. |
| [Finding](#finding) | [Accepted external scope](../literature/Ope26u/Yin_U001.md#evidence) | Statement, immediate proof interfaces and published comparison evidence only. |
| [Finding](#finding) | [Other formulations](../literature/Ope26u/Yin_U001.md#comparisons) | Distinction from bounded degree and other revisions, for comparison only. |
| [Finding](#finding) | [Source revision](../literature/Ope26u/readme.md#edition) | OpenAI family 383, release of 12 December 2026 and pinned versions. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, quantifiers, conclusion and proof term. |
| [Finding](#finding) | [Height inequality](../../literature/pdf/Ope26u/HigherAbc-HeightInequality.lean) | Lines 11–30, field of ratios and exact proposition. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, logarithm of the absolute discriminant divided by absolute degree. |
| [Finding](#finding) | [Projective radical](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, tuple logarithm and one weight per prime of unequal valuations. |
| [Finding](#finding) | [Jacobian implication](../../literature/pdf/Ope26u/HigherAbc-JacobianBound.lean) | Lines 18–30, generic bound, extraction and reduction interfaces. |
| [Finding](#finding) | [Relative Jacobian input](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, transfer from the rational bound and joint radical input. |
| [Finding](#finding) | [Transfer formulation](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 8–65, variable base, relative degree and field cost in the Jacobian bound. |
| [Finding](#finding) | [OpenAI challenge](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Lines 9–64, definitions and specification distinguished from the solution. |
| [Finding](#finding) | [Toolchain](../../literature/pdf/Ope26u/lean-toolchain) | Lean v4.34.1 as specified by the source. |
| [Finding](#finding) | [Manifest](../../literature/pdf/Ope26u/lake-manifest.json) | Mathlib revision in the source dependency record. |
| [Finding](#finding) | [The26c](../literature/The26c/readme.md#edition) | Pinned revision d13f23b723b8a846827a245b89c10fc7d3f11612. |
| [Finding](#finding) | [Mathlib tuple height](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, local maxima and logarithm. |
| [Finding](#finding) | [Number field instance](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133 and 197–201, infinite multiplicities and integral finite product. |
| [Finding](#finding) | [Sut26](../literature/Sut26/readme.md#edition) | MIT report of 12 December 2026 at 21:39 UTC and supporting records. |
| [Finding](#finding) | [Reported checks](../../literature/pdf/Sut26/index.html#SharpHigherABC) | Revision, SharpHigherABC module and statement, comparison and replay scope, reader limitation. |
| [Finding](#finding) | [MIT challenge](../../literature/pdf/Sut26/SharpHigherABC.lean) | Digest comparison with the OpenAI specification and theorem declaration. |
| [Finding](#finding) | [Comparator configuration](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Modules, sole theorem, allowed axioms and external kernels. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41, reported five kernel acceptances and zero exit. |
| [Finding](#finding) | [Standalone log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 1–46 and 68–69, package and challenge warnings, separate exports, solution acceptance and zero exit. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, factorization, integral coefficients, roots, degrees and irreducibility. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for nonzero nontorsion inputs of degree at least two. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height and total logarithmic measure, embedding counts and extension invariance. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable root formula and multiplicities only. |
| [Finding](#finding) | [Sut21c scope](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Lecture identity only, with no monogenic hypothesis imported from Theorem 6.14. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Pages 4–5, principal ideals, multiplicativity and residue degrees via R1809 and R1812. |
| [Finding](#finding) | [Mah64 edition](../literature/Mah64/readme.md) | Facsimile and original pagination for the determinant estimate. |
| [Finding](#finding) | [Determinant bound](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1 and the Vandermonde calculation on pp. 257–258 via R1812. |
| [Finding](#finding) | [Mahler's inequality](../../literature/pdf/Mah64--reprint.pdf#page=6) | Theorem 1 for attribution via R1809 and R1812, with the lattice argument checked in v2. |
| [Finding](#finding) | [PM26](../literature/PM26/readme.md#edition) | Sections 3.2–3.4, origin of the twist method only. |
| [Finding](#finding) | [Twist selection](../../literature/pdf/PM26.pdf#page=14) | Lemma 3.1 and Propositions 3.3–3.4 on pp. 14–17 via R1812, as provenance. |
| [Finding](#finding) | [PM26b](../literature/PM26b/readme.md#edition) | Edition and limits of the primitive-weight comparisons. |
| [Finding](#finding) | [Primitive divisor comparison](../../literature/pdf/PM26b.pdf#page=3) | Pages 1–4 as cited in v3, terminology only, with the order distinction checked directly in the argument. |
| [Finding](#finding) | [Comparison of weights](../../literature/pdf/PM26b.pdf#page=4) | Formula (1.2) on p. 2 and Theorem 1.2 on p. 4 via R1812, with no transfer of the degree range. |
| [Finding](#finding) | [Total primitive weight](../../literature/pdf/PM26b.pdf#page=9) | Lemma 2.3, (2.5), multiplicity and degree dependence via R1812, comparison only. |
| [Finding](#finding) | [Degree range](../../literature/pdf/PM26b.pdf#page=51) | Theorem A.1 via R1812, comparison only. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Editions of the cited external theorem, verification report, Mathlib and mathematical inputs. |
| [Finding](#finding) | [Ste13](../literature/Ste13/readme.md#ste13-discovery-screen) | Theorem 1.1 on page 3 for the total norm and its degree threshold, comparison only. |
| [Finding](#finding) | [Observation scope](../../claims/Yin_C_G0910_v16.md#statement) | Class of reciprocal inputs tested by the allocation, for context. |
| [Finding](#finding) | [Linear observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank restriction compared with the use of complete integral data. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected question and scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure and both alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, with no completion finding. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026, full arithmetic observation and scope of the construction test. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Extraction of an individual factor of the aligned parent, for context only. |
