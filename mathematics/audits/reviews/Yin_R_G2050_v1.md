---
author: Yin
---

# Independent review of the real resultant tests and torsion fibers in C147 v232

## Finding

At 2026-12-20T18:15 UTC I found the full mathematical argument of [C147 v232](../../claims/Yin_C_G0147_v232.md#statement) supported, including (1)–(5), the simultaneous restrictions on the tests and the conditional implication for strict records.
The little-\(o\) estimate remains a hypothesis.
One attribution for a locally proved step remains unchecked, as detailed below.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no proposer dialogue or defenses.
I checked the entire supplied working file through line 294 before any later decision, with SHA-256 `46EC3212A3E0A084FC72964779E2545805AD5806EE035380A527530FC2A47121`.
I received the fixed input, Task requirements and review instructions, examined the mathematics and necessary dependency arguments, and formed initial findings before reading earlier review conclusions.
I then compared the relevant source statements, selections, findings and bindings with the actual uses.
This is a key-step review and makes no adoption or completion decision.

### Passing to the real interval

The constant term of \(F\) is one and no root is torsion by irreducibility and positive total measure.
Inversion induces a nonidentity automorphism of \(K\) of order two fixing \(\alpha+\alpha^{-1}\), over which \(\alpha\) satisfies a quadratic.
Thus the trace has degree \(h\) without any assumption that its conjugates are real.
The recurrence for \(X^j+X^{-j}\) with \(j\ge1\), together with the separate constant term, gives an integral triangular change of basis with diagonal one.
It gives the monic minimal polynomial \(f\) and preserves content in both directions.

For any admissible \(g\), a root \(y\) generates a real field in the chosen embedding and \(X^2-yX+1\) has negative discriminant.
Either root recovers \(y\) and has degree \(2p\), so the primitive lift \(W\) is irreducible, also for \(p=1\).
All roots have modulus one, giving \(m(W)=\log c_g\), while \(F\) has an exterior root and cannot share a factor with \(W\).
In the product of \(W\) over the roots of \(F\), the monomials cancel in inverse pairs and each root \(y\) of \(f\) contributes \(g(y)^2\).
Both numerator and denominator of the lifted ratio are twice those of \(J(g)\).
For fixed \(G,k\) in v229, \(2p>\deg G\) ensures the cofactor resultant is a nonzero integer.
The bound by \(2p\log\ell(G)+(\deg G)\log c_g\) for the log resultant with \(G\) gives the upper bound after the tail limit and then the infimum.
This argument needs no bound on a single low-degree reciprocal test.

### The fibers, primitivity and gaps

The disjoint root sets of \(Q\) and \(Q^*\) lie strictly outside and inside the circle respectively, and \(q\ge2\).
They give a degree-\(n\) cover over \(\mathbb Q\) whose values at zero and infinity are nontorsion.
For each \(m>0\) the function-field polynomial \(Y^m-\pi(X)\) is irreducible because at a simple zero of \(Q^*\) two nonconstant monic factors would reduce to powers of \(Y\) and give constant-term valuation at least two instead of one.
The valuation can be tested in the function field even though that zero has been removed from the domain.
On the remaining curve \(\pi\) is a unit, so \(Y\) is invertible in the monic quotient and freeness embeds the affine pieces into the generic field with the same generic point.
This proves geometric irreducibility of every required pullback.

I checked the cover definition, (PB) and Theorem 2.1 of Zannier in the specified preprint.
In dimension one the exceptional proper torsion cosets give only finitely many points for this fixed \(Q\).
For \(t=2^r\) with \(r\ge1\), order six after powering by \(t\) is equivalent to order \(6t\) since the order must have 2-part \(2^{r+1}\) and odd part three.
No zero of \(Q\) is a zero of \(P_t\).
For a root \(z\) above such a torsion point \(Y\), one has \(\mathbb Q(Y)\subseteq\mathbb Q(z)\) and \(\mathbb Q(Y)\subseteq\mathbb Q^c\).
Outside the exceptions the degree of \(z\) over \(\mathbb Q(Y)\) is therefore at least \(n\), and \(\varphi(6t)=2t\) gives the entire degree \(2nt\).
This works also for \(n=1\).

Evenness of \(t\) gives leading and constant coefficient \(q^{2t}-q^t+1>1\) for either sign of \(Q(0)\).
A content prime would be prime to \(q\), and the ratio of the two reductions would be algebraic over the constant field, hence constant in the rational function field.
Reversal makes this constant its own inverse, so its \(t\)-th power is one and cannot solve the required quadratic.
The leading coefficient is one modulo two and three, and every prime divisor elsewhere gives \(q^t\) of order six, hence \(q\) of order \(6t\).
Thus the leading primes escape every fixed finite set.

Conjugate pairing gives the disk factors with a constant of modulus one.
For each root \(w\) of \(Q^*\) one has \(|w|<1\), and logarithmic differentiation gives the positive angular contribution \((1-|w|^2)/|e^{i\theta}-w|^2\) of integral \(2\pi\) in angle.
In each of the \(nt\) turns of \(\pi^t\) the two targets \(\pm\pi/3\) alternate with \(0,\pi\).
Both endpoints of the upper semicircle map to the second pair of targets, and all preimages are simple.
Dividing the anti-reciprocal numerator by \(X^2-1\) leaves a reciprocal integral polynomial of degree \(2nt-2\) since \(q^{2t}-1\ne0\).
Conjugation and strict decrease of \(2\cos\theta\) give \(p\) simple roots of \(g_t\) in \((-2,2)\) and one simple root of \(k_t\) in each of the \(p-1\) gaps.
Triangularity gives the stated leading coefficient and primitivity of \(g_t\), and a proper rational factorization would lift to one of \(P_t\).

### Evaluation and the two suprema

Neither \(u\) nor \(v\) can vanish since the irreducible \(F\) has roots on both sides of the circle.
At an exterior conjugate the difference of squared moduli in each disk factor is strictly positive, so there \(|v|>|u|\).
Consequently \(\xi\) is nontorsion and \(A(Q)>\log|N_{K/\mathbb Q}u|\ge\log\mathrm N\mathfrak c\) by \((u)\subseteq\mathfrak c\).
The finite local contribution is minus the minimum valuation times the log residue cardinality.
Adding the archimedean terms over all embeddings, including both members of each complex pair, gives precisely the relative height in the claim.
The ideal is integral, so its log norm is nonnegative and \(H(Q)>0\).

For unequal moduli the smaller-to-larger ratio raised to \(t\) tends to zero.
At equality the chosen embedding of \(\xi\) still has infinite order.
In the recorded Baker–Wüstholz specialization the nonzero form uses \(6t\log\xi-2k\log(-1)\) with nearest integer \(k\) to \(6t\arg\xi/(2\pi)\).
Its coefficients are at most \(6t+1\) in magnitude and the field degree and heights are fixed.
The principal logarithm estimate near one gives the required lower bound for \(\log|\xi^{6t}-1|\).
Since \(|(\xi^t+1)(\xi^{3t}-1)|\le4\), the lower bound for \(\log|\xi^{2t}-\xi^t+1|\) loses at most \(\log4\), and the modulus is at most three.
Summing the logarithms over the fixed \(d\) embeddings and using \(|N_{K/\mathbb Q}P_t(\alpha)|=|\operatorname{Res}(f,g_t)|^2\) gives the error in (3).
Since \(\log c_{g_t}=2t\log q+\log(1-q^{-t}+q^{-2t})\), division by \(t\) in \(J(g_t)\) leaves \(n+2h\log q/\lambda\) in the denominator.

For each fixed \(Q\), the same sequence of degrees \(nt\to\infty\) meets all the real test restrictions eventually.
Its limit bounds \(J_\lambda(F,Q)\) from above and is at most the restricted tail limit.
The unrestricted real tail is bounded by \(B_\lambda(F)\), and v229 gives the opposite bound already from arbitrarily large expanding degrees.
This proves both equalities even with any specified lower cutoff on \(n\), without interchanging an input-dependent limit with a supremum.
I matched the v229 body through line 354 to the digest in R2046 and checked its separation, unrestricted upper bound and realization interfaces.
In particular the smoothed tests lose at most \(p\epsilon\) at degree \(p\), and the added circle offsets that loss and the degree charge by the product of its added mass and log radius, \(a\lambda/d+\epsilon\).
The symmetric compact union contains the entire outer circle of radius \(R>1\).
Orloski–Sardari gives distinct complete orbits eventually in neighborhoods missing the roots of \(F\) and staying outside the unit circle.
Bounded roots force their degrees to diverge, and the ordered limits in v229 give denominator \(1+a/b\) before the outer parameter tends to infinity, including \(a=0,1\).
Of the two comparisons, only the lower bound on the real tail uses the orbit realization.

### Local factors and rational primes

Dividing both entries by the common uniformizer power decreases the valuation of the homogeneous evaluation by \(2t\) times the minimum valuation.
It leaves integral entries with at least one unit, so \(\mathfrak a_t\) is integral and a single unit gives valuation zero.
With two units, away from two and three the quadratic in the \(t\)-th power has precisely the primitive sixth roots as zeros.
Thus the support is exactly as asserted, with all multiplicities retained and no prime ideal repeated across levels.

In characteristic three the required order \(2t\) eventually exceeds the fixed residue group size.
In characteristic two the residue order must be three, and in this case \(\xi^t+1\) is a unit.
Starting with \(\xi^3\equiv1\), squaring increases the valuation of the difference from one by at least one at every step.
Once it exceeds \(v_{\mathfrak p}(2)\), the sum with one has valuation exactly \(v_{\mathfrak p}(2)\), even at a ramified prime.
The finitely many early values are finite by nontorsion.
This proves the bounded remainder in the first line of (4), and subtracting the common term from (3) gives its second line.
The opening description of two contributions holds for the limiting numerator and up to this bounded term at finite levels.
The term can be nonzero, since for \(F=X^2-3X+1\) and \(Q=X-2\) the quotient reduces to \(\alpha\) of order three above two.

For fixed \(F,Q\) the residue orders above primes dividing \(uv\) are bounded wherever the quotient is a unit.
Outside the indicated finite set, \(y=x+x^{-1}\) has residue degree \(e\le h\) by the monic \(f\).
The \(l^e\)-power map fixes \(y\) and preserves or exchanges the roots of its quadratic, so it fixes or inverts the quotient.
This proves (5) without identifying the residue field of the prime ideal with the field generated by \(y\).
Even at repeated reduced roots, each of at most \(h\) trace values gives just one possible order and therefore at most one level.
As a check on the distinction between ideals and rational primes, take \(F=X^2-4X+1\), \(Q=X-2\) and \(t=2\).
The ideals \((\alpha-6)\) and \((\alpha+2)\) each have norm 13 and are distinct since their generators differ by eight.
The quotient reduces to \(2\) and \(7\) respectively, both of order 12 modulo 13.
Here \((\alpha-2)\) has norm three and divides \((1-2\alpha)\), so the common ideal can retain a small prime absent from the leading coefficient.

### Strict records and source limits

At bounded degree the coefficient bounds at multiplicative measure at most two and the constant competitor two give attainment.
Failure of the unrestricted gap supplies strict decreases tending to zero.
Eventually the leading coefficient and content are units, a zero root is impossible by strictness, the constant term has modulus one and additivity forces irreducibility.
Smyth's strict threshold gives reciprocity for the original records.
A power degree drop would give a lower-degree unit by relative norm with positive total log measure equal to the original measure divided by the remaining embedding multiplicity, again contradicting strictness.
Hence the first crossing has degree \(d\), retains inversion and has \(1\le 2^j\mu<2\) with \(j\to\infty\).
At prime two the tower estimate with the triple \((k,G,1)\) uses \(H\ge1\) in the notation of v225 and gives v229 (8).
Taking the maximum of the two nonnegative charges per copy and then the infimum gives
\[
 B_1(F)^2\ge (j+1)\log 2/(6+\log 2).
\]
The sum in (1) is at most twice the larger contribution, so the proposed bound along an infinite subsequence of every shrinking sequence contradicts this lower bound.
Each finite set of excluded primes may depend on \(F\) because the real tail is taken first.
No estimate of this size follows here from the prime restrictions alone.
Neither alternative of the unrestricted problem is established.

I checked the cited external statements at the scopes bound below, using the recorded Wüstholz inspection and checking its specialization directly.
I did not re-audit the external proofs or the entire earlier project chain.
The present first 632 lines of C933 v67 contain 37,391 bytes, whereas R2011 identifies 37,289 bytes.
I used its source qualification and checked the needed Sutherland statements directly, without assuming identity of the two bodies.
The argument uses neither scalar multiplication by residue classes on the quotient by a higher prime power nor an integral power basis.
The argument in v232 lines 158–162 proves the binomial case of Eisenstein's criterion over a discrete valuation ring.
I found no checked attribution for that criterion in the candidate or its indicated pullback sources.
A precise source attribution for this step remains outstanding under the known-result rule, with no mathematical premise left open by it.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total log measure and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the individual Task only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives, without a completion review. |
| [Finding](#finding) | [C147 v232 origin](../../claims/Yin_C_G0147_v232.md#origin) | Opening assertions, provenance, fixed cover and order of limits. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v232.md#statement) | Trace field, relative height, all hypotheses and both equalities in (1), including the simultaneous restrictions and every positive price. |
| [Finding](#finding) | [Sequence](../../claims/Yin_C_G0147_v232.md#sequence) | Both lifts in (2), leading primes, eventual irreducibility, companion, error and limit in (3). |
| [Finding](#finding) | [Prime ideals](../../claims/Yin_C_G0147_v232.md#primes) | Integrality, full multiplicities, (4)–(5), disjointness and number of possible levels per rational prime. |
| [Finding](#finding) | [Real comparison](../../claims/Yin_C_G0147_v232.md#proof) | Involution, triangular integral substitution, irreducibility, content, resultant square and degree-tail upper bound. |
| [Finding](#finding) | [Torsion fibers](../../claims/Yin_C_G0147_v232.md#fibers) | Every power pullback, field degrees, primitivity, order, derivative, endpoint removal and strict interlacing. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0147_v232.md#arch) | Strict positivity, unequal and equal moduli, logarithmic losses, limit normalization and both comparisons in (1). |
| [Finding](#finding) | [Local factors](../../claims/Yin_C_G0147_v232.md#local) | Normalized valuations, exceptional residue characteristics, norms, Frobenius alternatives and counting distinct levels. |
| [Finding](#finding) | [Record implication](../../claims/Yin_C_G0147_v232.md#limits) | Subsequence quantifiers, price one, varying finite exclusions and the unproved size requirement. |
| [Finding](#finding) | [C147 v229 statement](../../claims/Yin_C_G0147_v229.md#statement) | Exact cost (1), resultant denominator and the two degree tails of (2). |
| [Finding](#finding) | [C147 v229 duality](../../claims/Yin_C_G0147_v229.md#dual) | Cofactor inequality, upward rounding and compact separation with all tests for the optimizer used in realization. |
| [Finding](#finding) | [C147 v229 upper bound](../../claims/Yin_C_G0147_v229.md#upper) | Unrestricted degree tail with degree exceeding the fixed multiple and the nonmonic leading coefficient retained. |
| [Finding](#finding) | [C147 v229 realization](../../claims/Yin_C_G0147_v229.md#source) | Simultaneous losses, two-circle hypotheses, weak limits, degree divergence and expanding tail for fixed input. |
| [Finding](#finding) | [C147 v229 records](../../claims/Yin_C_G0147_v229.md#records) | First dyadic crossing and product bound (8) for every admissible multiple. |
| [Finding](#finding) | [C147 v229 selection](../../claims/Yin_C_G0147_v229.md#decision-one-multiple-and-all-resultants) | Selected fixed argument and independent finding for those uses only. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent v229 coverage of the cost, separation, upper bound, realization, strict records and (8) on the matching body. |
| [Finding](#finding) | [C933 v67 sources](../../claims/Yin_C_G0933_v67.md#sources) | Sutherland lecture locators for Dedekind rings, inclusion, residue fields and norms only. |
| [Finding](#finding) | [C933 v67 selection](../../claims/Yin_C_G0933_v67.md#decision-primes-on-joint-returns-at-powers) | Exact lecture inputs and scope of the qualification to the earlier review. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent source checks and Lecture 5 qualification only, with the body size difference noted above. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | All integer competitors, strict decrease, eventual reciprocal units and preservation of every power degree. |
| [Finding](#finding) | [C231 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm and embedding multiplicity in (17)–(18), including equality of the measures. |
| [Finding](#finding) | [C147 v226 records](../../claims/Yin_C_G0147_v226.md#records) | First crossing and retained degree and reciprocity only. |
| [Finding](#finding) | [C147 v225 costs](../../claims/Yin_C_G0147_v225.md#cost) | Admissibility and the pair height for a constant second row. |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1 at prime two with all powered degrees preserved. |
| [Finding](#finding) | [C147 v225 argument](../../claims/Yin_C_G0147_v225.md#proof) | Power congruences, surviving signed orders and the two resultant bounds giving the coefficient six. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent v35 strict records and norm descent coverage only. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent v226 first crossing and reciprocity check only. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent v225 tower, cancellation and determinant estimate only. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, total one-variable measure, multiplicities and leading coefficient. |
| [Finding](#finding) | [Normalization warning](../literature/Den09/Yin_U001.md#height-normalization-finding) | The normalized-height sentence on p. 1 supplies no identification here. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered (1.2) with integrable boundary logarithms for the v229 convention. |
| [Finding](#finding) | [Resultant convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | Root product with monic first polynomial, including nonmonic second arguments. |
| [Finding](#finding) | [JT26 p. 5](../../literature/pdf/JT26--arxiv-v1.pdf#page=5) | Lemma 2.2 uses this monic product, and Lemma 2.3 treats only real disk parameters. |
| [Finding](#finding) | [Zannier source unit](../literature/Zan10/Yin_U001.md#zan10-u001) | Power pullbacks and full cyclotomic fiber degree for a fixed cover, without a uniform exceptional set. |
| [Finding](#finding) | [Zannier edition](../literature/Zan10/readme.md#arxiv) | January 2010 preprint v1 and its pagination. |
| [Finding](#finding) | [Zannier p. 1](../../literature/pdf/Zan10--arxiv-v1.pdf#page=1) | Finite-degree dominant rational map of irreducible varieties. |
| [Finding](#finding) | [Zannier p. 2](../../literature/pdf/Zan10--arxiv-v1.pdf#page=2) | Geometric irreducibility for every positive multiplication pullback. |
| [Finding](#finding) | [Zannier p. 6](../../literature/pdf/Zan10--arxiv-v1.pdf#page=6) | Theorem 2.1 over the cyclotomic closure and proper torsion cosets, statement and applicability only. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Bel17/Yin_U001.md#bel17-u001) | Characteristic-zero degree of a primitive root of arbitrary order, without using an integral basis. |
| [Finding](#finding) | [Bell p. 6](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Irreducibility statement following Theorem 7. |
| [Finding](#finding) | [Bell p. 7](../../literature/pdf/Bel17--author-2017.pdf#page=7) | Minimal polynomial and degree applied to order six times a power of two, statement only. |
| [Finding](#finding) | [Disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive normalized kernel for the disk and its mass, with the angular derivative checked locally. |
| [Finding](#finding) | [ABR01 PDF p. 20](../../literature/pdf/ABR01.pdf#page=20) | Formulas 1.15–1.16 in dimension two. |
| [Finding](#finding) | [ABR01 PDF p. 22](../../literature/pdf/ABR01.pdf#page=22) | Proposition 1.20(a)–(b) for positivity and unit mass under normalized arclength. |
| [Finding](#finding) | [Wüstholz edition](../literature/Wus02/readme.md#cambridge-2002) | Recorded 2002 chapter, section 5, printed pp. 5–6. |
| [Finding](#finding) | [Complex logarithms](../literature/Wus02/Yin_U001.md#logarithmic-form) | Recorded Baker–Wüstholz statement for a nonzero form in two logarithms with fixed modified heights. |
| [Finding](#finding) | [Power estimate](../literature/Wus02/Yin_U001.md#unit-circle) | Nearest integer, nonvanishing, coefficient size and distance bound at exponent six times the level parameter. |
| [Finding](#finding) | [Ideal divisibility](../../literature/pdf/Sut21d.pdf#page=4) | Corollary 3.13 and the rules after Remark 3.14 for products, sums and inclusion. |
| [Finding](#finding) | [Ring of integers](../../literature/pdf/Sut21e.pdf#page=7) | Corollary 5.27 with the full integral closure in a number field. |
| [Finding](#finding) | [Degree formula](../../literature/pdf/Sut21e.pdf#page=10) | Theorem 5.35 for finite separable extensions, with ramification. |
| [Finding](#finding) | [Degree proof qualification](../../literature/pdf/Sut21e.pdf#page=11) | The residue-field basis assertion for higher powers is excluded. |
| [Finding](#finding) | [Norm multiplicativity](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 for principal ideals and fractional ideal products. |
| [Finding](#finding) | [Prime norm](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and finite residue degrees. |
| [Finding](#finding) | [Absolute norm](../../literature/pdf/Sut21c.pdf#page=7) | Section 6.4 and Proposition 6.12 for the positive ideal index. |
| [Finding](#finding) | [Principal norm](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 for the absolute value of the field norm. |
| [Finding](#finding) | [Orbit realization](../literature/OS23/readme.md#realization) | The v2 neighborhood interpretation used only via v229. |
| [Finding](#finding) | [OS23 p. 1](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Monotonicity and the circle value of transfinite diameter. |
| [Finding](#finding) | [OS23 p. 2](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1 on distinct complete conjugate sets and eventual neighborhood containment. |
| [Finding](#finding) | [OS23 p. 3](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | All nonzero integral tests in (3) and Theorem 1.2 for the symmetric compact union, statement and applicability only. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed p. 169 for the original record before powering. |
