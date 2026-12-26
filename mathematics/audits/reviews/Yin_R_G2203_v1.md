---
author: Yin
---

# Scalar orders in reduced trinomial denominators on long windows

## Finding

At 2026-12-26T17:48 UTC I found the full proof of [C904 v275](../../claims/Yin_C_G0904_v275.md#statement) valid at its stated scope.
The estimates apply along every sequence satisfying (1) and (2), uniformly in the allowed initial pair.
The isolated order bound is uniform in the positive integer \(J\), and the prime bounds allow sets varying with the input.
The quartic separates residue order from order at the depth charged to the reduced denominator.
The positive proportion needed in the shrinking regime remains an additional hypothesis of the proposed criterion.
This is an intermediate proof review with no Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire working candidate, 775 lines and 45,204 bytes, with SHA-256 `265CEF8D44C5A2D0A6CBA6D43EC27B9AF9A093070F1BC0C0135661F6BA1EA7DE`.
The digest covers the supplied candidate before any assessment append.
I received its locator and digest, the review scope, the human requirements and the main agent's startup results.
I formed my initial findings from the candidate and the mathematical passages of its inputs before checking selected dependency metadata, prior findings and their bindings.
I used no development discussion, author defense, drafts or navigation summaries.

### Records and the ordered orbit

The coefficient bound \(2\binom ji\) at multiplicative measure at most two gives attainment of the minimum through each degree, including the constant competitor two.
Failure of the unrestricted gap forces strict drops tending to zero.
Below \(\log 2\) a minimizer at a drop has full degree, unit leading coefficient up to sign and no removable zero.
Its constant coefficient has modulus one, and additivity excludes a proper factorization by giving a smaller-degree positive competitor.
Below \(\log\theta_0\), where \(\theta_0>1\) solves \(\theta_0^3-\theta_0-1=0\), Smyth's theorem gives reciprocity, and positive measure excludes torsion.
If \(H=\mathbb Q(\alpha^j)\) were a proper subfield of \(E=\mathbb Q(\alpha)\), all extensions of an embedding of \(H\) would give the same modulus on \(\alpha\).
Thus the unit \(\beta=\mathrm N_{E/H}\alpha\) satisfies \(m(P)=[H:\mathbb Q(\beta)]m(\beta)\), contradicting the drop even if the two measures coincide.
This supplies every power condition in (1).

A torsion quotient of distinct conjugates would identify two images of a positive power, and a torsion product identifies one root with the inverse of the other by the same test.
The compressed degree is therefore \(d\), and the labels are the inverse pairs.
With the eventual measure bound \(\mu\le1\), C345 v270 gives block size \(b_0=d/(2u)\to\infty\) since \(u\ll\log^{212}(3d)\).
In particular any four labels omit a position in every block.
In the signed relation argument the perfect lift fixes all roots off a block, so the block contribution of any relation is invariant.
The internal kernel has dimension at most one by the projective frame argument, and averaging lifts invariants through the quotient.
A nonzero invariant coefficient vector has constant absolute value on the block, so an omission forces the entire restriction to vanish.
This gives independence modulo torsion even across blocks.

The alternating action can take ordered distinct labels to any ordered targets using spare labels for parity.
In the even inversion case a spare label also permits either sign correction at the targets.
In the other case the unique supported three-cycle lifts act naturally on each of the two halves, which are transported by Galois.
Thus the ordered orbit consists of every admissible ordered pair, with \(n=e b_0\) and \(D=d(n-e)\).
Both simultaneous inversion and exchange permute it.
The images determine an embedding of \(K\) uniquely, and extension to the splitting field gives the same count in either algebraic closure.

### Uniform heights and multiplicity

The scalar height is \(\mu/d\), with both embeddings of a complex pair counted.
Every powered coordinate used in the window has height at most \(\eta\), also after inversion.
In fixed dimension the sum bounds Bilu's projective height.
A proper algebraic subgroup forces a nonzero character to equal one by linear independence of distinct characters on the subgroup.
The independence just checked gives strictness for powered pairs even when \(a=b\).
A subsequence in a proper algebraic set would put its full orbits in a finite union of conjugate proper closed sets, whereas the Haar support is Zariski dense by Fourier uniqueness.
This gives genericity, eventual nonvanishing throughout the square and uniform weak convergence for each fixed bounded continuous test by choosing a violating sequence.

For a fixed reduced ratio the variables are \(x^g,y^g\) with \(g=\gcd(a,b)\).
For ratios escaping all finite sets a fixed character on the four powers would require both \(a i_1+b i_3=0\) and \(b i_2+a i_4=0\).
A nonzero character permits at most one reduced ratio.
Every subsequence permits one of these two extractions.
In either case the function and dimension are fixed on the extracted sequence.

On the normalized projective graph in v274, the projection to the base is an isomorphism over the chosen open set.
The image of a proper closed subset is closed of smaller dimension, giving generic lifts.
The graph closure over \(\mathbb Q\) and the integral projective model over \(\mathbb Z\) both admit finite normalization.
The latter model is flat by torsion freeness.
The pulled-back maximum metrics have plurisubharmonic weights at infinity and globally generated model bundles at the finite places.
The base pullback has at least \((j+1)^k\) linearly independent sections in power \(j\) in dimension \(k\), hence is geometrically big.
Its height is the nonnegative sum of the coordinate heights, zero on a dense set of torsion lifts.
Both minima equal zero.
BS26 Theorem 4.22, Corollary 6.12 and Proposition 6.4 therefore give a common limit in the fixed last-coordinate direction, whose height is \(h(f(t))\).
This use requires no convergence theorem for a singular local logarithm.

For the v274 quotient at a fixed reduced ratio the four trinomials are irreducible by Eisenstein at simple roots of the binomials and inversion.
Their signed horizontal and vertical lengths distinguish the supports up to translation for unequal exponents.
After clearing powers of the second variable there is no common factor.
Specializing the first variable at a root of sufficiently large prime order gives a nonzero Bézout right side, restricting common prime divisors to a finite set.
Monicity or a unit constant term keeps each factor nonzero on reduction as a polynomial.
Taking the second prime outside the residue characteristics and all common root orders excludes every common divisor.
On these torsion pairs the quotient has modulus one at every complex embedding, so its height is the normalized log norm of the denominator.
The full product of primitive roots gives the embedding law.
At fixed first prime greater than the exponents and three, a circle zero would require a primitive third root.
Continuity gives convergence of the second circle sums, and Jensen followed by the first prime average gives \(2c\).
The four-variable calibration with ratios \((1,j)\) and both primes above \(j^2\) is strict because divisibility of the two linear forms forces their vanishing eventually for any persistent character.
This proves the first limit of (7) for all allowed windows.

An extra equality of quotient values along a subsequence would have a fixed pattern of labels and inversions after extraction.
The same strictness test on at most four labels, with one or two variables per label, makes it an identity of rational functions.
The reduced triangular factors recover both labels and the exponent assignments, recorded by distinct axes for escaping ratios.
Changing just one sign introduces opposite axis directions.
Exchange alone and simultaneous inversion alone each give the inverse of a nonconstant function.
Only the identity and their composition preserve it, so each fiber has size two and \(m(R_{a,b})=(D/2)h(R_{a,b})=(c+o(1))D\).
The embedding averages still use \(D\).

### Complex logarithms and the longer window

For fixed exponent the power degree separates the roots, and \(j\mu/d\) separates different exponents.
Each of \(N=nL\) vertices has \(eL\) forbidden partners in its set, giving \(k_0N^2\gamma=DL^2\).
The admissible law includes equal exponents and has the full orbit average (8).
Conditioning changes probabilities by at most \(e/n\), and both laws have the uniform marginal with \(\int\log^+|v|\,d\rho(v)=(L+1)\mu/(2d)\le\eta\).
Inversion preserves these laws.

The product of block discriminants is a nonzero rational integer up to sign by integrality and Galois invariance.
The squared Vandermonde row estimate gives
\[
  0\le \frac{\log\Delta}{k_0N^2}
  \le \frac{\log N}{N}+(1-1/N)(L+1)\mu/d
  \le\frac{\log N}{N}+2\eta .
\]
Deleting equal entries costs \(1/N\) in mass, and the two orders already count each squared difference.
Subtracting the nonnegative ordinary logarithmic integral from its lower truncation bounds the negative tail in (11).
The upper excess above \(\log 2\) costs at most \(2\eta\), and the limiting circle logarithm has Jensen mean zero with integrable singularity.

For a nonisolated edge assigned to the lower-degree endpoint \(v\), all other neighbors of its partner lie within \(2r\) of \(v\).
Thus \(s(v)\ge1\) and the receiving degree is at most \(s(v)+1\le2s(v)\).
Both orientations cost \(4C(2r)\).
The remaining matching has an endpoint in \(Q_\delta\) on every edge by the reverse triangle inequality.
At fixed \(\delta\) the closed-set bound applies, and the limiting Haar mass tends to zero since only two circle points survive.
Integrality of the nonzero sum bounds any single negative logarithm by the sum of all positive parts, at most \(DC_0\).
Only the ordinary differences are integrated to infinity, after shifting \(H\) by \(-\log 2\).
The matching term has coefficient \(2DC_0/(N\gamma)=2C_0d/L\le2C_0\).
Taking the upper limit along the sequence before \(H\to\infty\) therefore suffices.

The upper truncation at \(\log 3\) costs at most \(2\eta\).
The inverse test has the same tails, and both capped tests agree on the limiting torus.
This yields (15), with \(c>0\) by Jensen on the second circle and positivity near the first coordinate one.
The two exchanged terms cost \(2L/(L-1)\) times the mean absolute difference when restricted to unequal exponents.
Subtracting \(H_\infty\) from \(h\) gives the finite mean absolute bound in (7).
Each normalized log norm is in \([0,C_0]\), so removing equal exponents costs at most \(O(C_0/L)\) for each factor.
For Salem inputs the two possible real-coordinate events are disjoint with total probability \(4/d\).
The real power \(t\) is positive and each exceptional modulus lies between \(t\) and \(2+t\), giving \(16(\log 3+L\mu)/d=o(1)\) even if \(L\mu\) grows.

### Denominators, cancellation and common depths

At a prime \(\mathfrak q\mid p\), each of the \(e_{\mathfrak q}f_{\mathfrak q}\) embeddings of the completion gives \(\operatorname{ord}_{\mathfrak q}/e_{\mathfrak q}\).
The local degree count follows by taking the rank modulo \(p\) and filtering by uniformizer powers.
Their sum times \(\log p\) gives the ideal exponent times \(\log\mathrm N\mathfrak q\).
Taking negative parts gives exactly the reduced denominator, with depth \(t\) testing exponent \(\lceil e_{\mathfrak q}t\rceil\).
Thus the total mass of \(\mathcal M\) is the mean of \(H_f\), and that of \(\mathcal W\) is the sum of the two mean normalized factor log norms.
Both tend to \(2c\).
Subtracting the reduced mass from the factor mass gives the mean of the full cancellation length \(\min(b_F,u_1+u_2)\) with the specified weights, including cross terms.
This proves (17) in mean.

For (18) the new function is \(B_2/B_1\).
The finite term of its height is the normalized log norm of \(B_1\) less that of the ideal sum, whose exponents are the minima.
The infinite term subtracts the mean \(\log|B_1|\) from the mean \(\log\max(|B_1|,|B_2|)\), proving (19) with the stated sign.
The latter logarithm has Haar integral \(I\) between \(c\) and \(\log 3\).
Capping it below increases the mean, and the excess over the upper cap is bounded by the positive logs of the Laurent monomials.
Their means tend to zero on each fixed graph.
Weak convergence at fixed caps and integrability then bound the upper limit by \(I\).

In dimension two the reversed directions of both axes distinguish the two irreducible trinomials even up to monomials.
The cleared polynomials in \(Y\) are primitive with no factor \(Y\), so their Bézout identity over \(\mathbb Q(X)\) yields a nonzero integral Laurent polynomial \(J_0(X)\) after clearing denominators.
Choose the first prime \(\ell\) above both exponents and three, avoiding zeros of \(J_0\).
At each prime dividing \(J_0(\zeta_\ell)\) the first polynomial has constant term one and the second is monic.
All nonzero common residue roots thus have finitely many possible orders.
Avoiding these orders and the residue characteristics when choosing \(q\) works at every extension prime, since order one for the reduction of \(\zeta_q\) would force \(q=0\) in the residue field.
The identity excludes common primes everywhere else.

For fixed \(\ell\) the third-root exclusion again makes the circle logarithm continuous.
Taking \(q\) large first gives the primitive \(\ell\)-average of \(\log^+|1+\zeta_\ell^{-i s_1}|\), which tends to \(c\).
As both distinct prime orders grow, a fixed character relation requires each exponent to be divisible by the corresponding prime, giving strictness.
In dimension four the tuple \((z,w^j,z^j,w)\) reproduces these two values for \((1,j)\).
One can choose both primes above \(j^2\) with error at most \(1/j\) for each \(j\) separately.
The congruences for \(i_1+j i_3\) and \(j i_2+i_4\) again force the zero character if persistent.

On these coprime tuples the finite height tends to \(c\).
The continuous bounded minorants in the candidate increase to \(\log^+|B_2/B_1|\) off the Haar-null zeros of \(B_1\), giving lower limit at least \(I-c\) for the infinite height.
The fixed graph limit is therefore at least \(I\).
Together with the upper bound and nonnegativity in (19), this forces the common ideal term to tend to zero.
Both subsequence cases work for arbitrary choices of unequal exponents and initial pair, giving the maximum in (18).

At each instance the missing length is \((r-\max(u_1,u_2))_+\) and the twice represented length is \(\min(r,u_1,u_2)\).
Each is bounded by \(\min(u_1,u_2)\).
Also \(\min(r,b_F)\le\min(u_1+u_2,b_F)\).
Hence (18) controls representation at the actual quotient depth while (17) controls the total length deleted from the factors.
The two conventions can keep different depths.

### Finite collisions and scalar orders

Inverting both roots in the first family and exchanging exponents in the second give two copies of every ordered admissible pair with unequal exponents.
Including equal exponents when testing isolation preserves all previously nonisolated edges.
At fixed \(p,t\) subtraction gives valuation at least \(t\) for the difference of two neighbors.
The same lower-degree assignment therefore costs at most \(4C_p(t)\) ordered edges per copy.
Integration counts the ordered differences in the same integer \(\Delta\) in a single splitting-field embedding at each prime.
This gives \(8\log\Delta/W\) with \(k_0N^2/W=L/(\gamma(L-1))\), hence \(O(\epsilon_L)\).
Every represented nonisolated quotient layer is included at that depth.
The remaining failures of unique isolated representation have mass \(o(1)\) by (18).

The local quotient ring is finite at every positive real depth and the unit and its inverse have the same order.
For a qualifying underlying root there are \(L\) vertices, each with at most one isolated incident edge.
Two orientations and two copies give \(4L\), even allowing both endpoints to qualify.
Summing the indicators for \(1\le j\le J\) majorizes the order test.
Integration over all scalar images gives \((4L/W)\sum_{j\le J}\log C_j\), without another factor of \([K:E]\).
Each represented quotient layer in this test is covered at the identical depth.

For the \(2J+1\) Vandermonde nodes the difference \(j\) has weight \(2J+1-j\).
The extra powers of the conjugate moduli multiply to one since \(x\) is a unit.
All \(C_j\) are positive integers by integrality and nontorsion.
Dropping the nonnegative terms beyond \(J\) and dividing (22) by \(J+1\) gives
\[
  \sum_{j\le J}\log C_j
  \le d\log(2J+1)+4\mu J^2 .
\]
Thus (5) holds even at \(J=1\), with \(4L/W=4/(D(L-1))\).
For \(J=\lfloor\sqrt{DL}\rfloor\) the bound is \(O(\log(2DL)/((n-e)L)+\mu)=o(1)\) since \(D\le d^2\le L^2\).
Adding (20) handles nonisolated edges.
At \(L=d\) the order cutoff is \(d\sqrt{n-e}\) up to the integer floor.
A positive proportion at this cutoff along a subsequence of every shrinking record sequence would contradict the estimate for the full mass averaged over exponents and embeddings.

### One prime and sets of primes

In (23) the \(m_p(z)\) embeddings from the same scalar prime each have reciprocal weight \(1/m_p(z)\), giving exactly one per prime.
For an edge at depth \(t\) the corresponding prime of \(K\) contributes at least \([\mathbb Q_p(z,w):\mathbb Q_p]t\log p\) to the integral trinomial log norm, which is at most \(DC_0\).
The joint local degree dominates \(m_p(z)\), with ramification included.
For each fixed starting vertex this bounds the entire depth interval available to any isolated partners, even if the partner varies.
There is at most one at each depth per copy.
Counting starting vertices already counts both orientations, so (25) has coefficient \(2LD C_0/W=2C_0/(L-1)\) multiplying \(g_p\).

The integrated inequality at each prime follows from \(r\le u_1+u_2\), even when the quotient has unrepresented depths.
Summing the isolated bound over \(S\) requires adding the global nonisolated error only once.
For \(L=\lceil d/\sqrt\mu\rceil\), \(\eta\le\sqrt\mu+\mu/d\) and \(d/L\le\sqrt\mu\).
Consequently \(g_p\le d\) suffices for the stated \(o(\mu^{-1/2})\) assertion.
The lower bound \(\gg\mu^{-1/2}\) concerns the union of reduced supports over the window.

For \(p\le\sqrt d\) put \(h_0=\lfloor\log d/(2\log p)\rfloor\ge1\).
Each root of local degree at most \(h_0\) has residue degree at most \(h_0\), giving at most \(\sum_{j=1}^{h_0}p^j\le2\sqrt d\) possible residues.
Subtracting the diagonal in Cauchy–Schwarz leaves at least \(T_0^2/(2\sqrt d)-T_0\) ordered distinct collisions.
A positive valuation in each compositum is at least \(1/h_0^2\) since its ramification index is bounded by the product of the local degrees.
The discriminant of \(P\) counts these ordered pairs even if they belong to different blocks.
When \(T_0\ge4\sqrt d\) the count is at least \(T_0^2/(4\sqrt d)\), giving \(T_0\ll d^{3/4}(\log d/\log p)^{3/2}\).
Including the smaller case gives \(o(d/\log d)\) uniformly.
The larger degrees contribute at most \(d/(h_0+1)\le2d\log p/\log d\), and for \(p>\sqrt d\) the minimum in (26) exceeds \(1/2\).
This proves (26) through the transition and gives negligible mass at \(L=d\) when \(\sum_{p\in S}\log p=o(\log d)\).

### The split quartic at the charged depth

Taking \(A\) divisible by three and the primes to exclude, a prime dividing \(A^2+A+1\) is new, differs from three and gives order three for \(A\).
This supplies arbitrarily large allowable \(p\).
The derivatives for the lifts of \(\tau\) and \(v\) are units.
Modulo five the two linear factors multiply to \(X^2+1\).
Thus all three prescriptions are reciprocal and compatible by the Chinese remainder theorem on the two coefficients.
Modulo two, order five excludes factors of degrees one and two, giving irreducibility.
A vanishing trinomial with any signed exponents would reduce to a polynomial of degree at most four with at most three terms and value one at one, impossible at a primitive fifth root.

At \(p\) the four roots prescribed modulo \(p\) are distinct units of orders three or six.
Simple lifting preserves all \(k+1\) digits, so the splitting field embeds in \(\mathbb Q_p\) and \(p\) splits completely.
At five the lifted linear roots are inverse, and the remaining quadratic is irreducible since its discriminant reduces to \(2\).
The local involution restricts to a flip of just the remaining inverse pair in the rational splitting field.
Transitivity supplies an interchange of labels and hence the other flip by conjugation.
This gives all eight ordered pairs and \(D=8\).

The coefficients of \(p\) in \(x^3,x^6,y^6\) modulo \(p^2\) are respectively \(3\tau^2,6\tau^2,-3\tau\), the last from cubing \(\tau^2-p\).
Inversion negates the sixth-power coefficients.
Equality between the two signed sets would give \(2\tau=\pm1\), forcing characteristic seven or three.
Thus every sixth power of a root or a quotient of distinct roots differs from one at valuation exactly one.
In (31) the geometric sum is a unit for exponents prime to \(p\), and the linear term in the \(p\)-th power has strictly smallest valuation since \(p\) is odd.
This excludes torsion and gives degree four for each positive power.
Height zero would leave only finitely many monic power polynomials by the coefficient bound, contradicting nontorsion.
Positive height separates different exponents.
At real depth \(t>0\), the exact orders are \(3p^{\lceil t\rceil-1}\) and \(6p^{\lceil t\rceil-1}\).

The extra digit gives \(v_p(1+x+y^2)=k\).
After multiplication by \(xy^2\) the inverse sum is congruent to \(-(x^2+x+1)+(x+1)p^k\) modulo \(p^{k+1}\).
The first term has valuation one by \(x^3-1\) and the unit \(x-1\).
The exchanged sums reduce to \(-2\tau,-2\tau^2\), so for \(R_{2,1}\) one gets \((u_1,u_2,b_F)=(0,k,1)\).
Among signed exponents of magnitude one through four, the complete neighbor lists at depth one are \(y^2,y^{-4}\) for \(x\) and \(x,x^{-2},x^4\) for \(y^2\).
The competitor differences have valuation exactly one by \(y^6-1\) and \(x^3-1\).
Thus the factor edge is isolated precisely on \(1<t\le k\), whereas its isolated reduced portion is \(1<t\le k-1\).
Deleting the bottom unit from the factor would instead retain \(k-1\) isolated units of length.
As an arithmetic cross-check, lifting modulo \(p^{k+1}\) for both primitive cube residues at \((p,k)=(13,3),(19,5),(37,9)\) reproduced the valuations and neighbor lists.
The general conclusion follows from the preceding identities.

The displayed embedding alone contributes \((k-2)\log p/96\) of isolated reduced mass.
The coefficient choice gives \(\mu\le\log(2+30p^{k+1})\le(k+3)\log p\), so the total mass is at most \(2\log 3+4\mu\le9k\log p\).
Since \(k-2\ge k/3\), the isolated reduced fraction is at least \(1/2592\) even at \(k=3\).
Conversely \(k\log p\le\log|\mathrm N_{K/\mathbb Q}A_{1,2}|\le8\log 3+6\mu\) by the displayed embedding and the exponent sum three.
The example disproves a transfer using residue orders alone and is outside (1).

### Source evidence and review limits

I found the source evidence adequate for these uses.
I accept the statements and conventions at the recorded primary-source inspection depths in the units below.
In particular I used Bil97 Theorem 1.1 and Lemma 2.1(d) for weak convergence, BS26 for global heights, and Con26e Theorem 4.1 for simple roots in \(\mathbb Q_p\) and \(\mathbb Q_5\).
I did not re-audit the original source proofs or the upstream classification of permutation actions.
I checked the reviewed block inputs at the fixed bounded-measure interfaces, including the separate classical exclusion on which R562 v270 relies.
The comparisons with cyclic layers and power images supply no further premise.

The 27,255-byte C933 v35 body matches the digest in R1890.
For C904 v274 the present body through its final prose line and newline has 35,751 bytes, while R2192 identifies a 35,696-byte candidate.
I used R2192 only for the arguments matched to its actual coverage and independently checked the current mathematical passages used here.
In particular the current graph argument cites The26b U006 for finite normalization, a reference absent from the source coverage described in R2192.
The cited Nagata property applies on each integral finite-type affine chart, with the trivial extension of its fraction field, and normalization commutes with localization.
This resolves the model input without assuming byte identity or extending R2192 to the new window or the overlap estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v275.md#origin) | Distinction between the earlier result and the new overlap and order questions. |
| [Finding](#finding) | [Estimates](../../claims/Yin_C_G0904_v275.md#statement) | Hypotheses, all scales, normalization, uniformity, actual layers and the three conclusions. |
| [Finding](#finding) | [Long window](../../claims/Yin_C_G0904_v275.md#window) | Nonvanishing, strictness, subsequences and the uniform global limit in (7). |
| [Finding](#finding) | [Complex logarithms](../../claims/Yin_C_G0904_v275.md#pools) | Orbit counts, discriminants, both tails, norm means, Salem maximum and multiplicity in (8)–(15) and the text following them. |
| [Finding](#finding) | [Valuations](../../claims/Yin_C_G0904_v275.md#layers) | Embedding weights, real depths, product cancellation and both total masses in (16)–(17). |
| [Finding](#finding) | [Common denominator divisors](../../claims/Yin_C_G0904_v275.md#overlap) | Ideal sum, fixed graph limits, both coprime calibrations, (18)–(19) and same-depth representation. |
| [Finding](#finding) | [Finite collisions](../../claims/Yin_C_G0904_v275.md#isolation) | Both ordered copies, equal exponents, valuation differences, (20) and unique isolated representation. |
| [Finding](#finding) | [Scalar orders](../../claims/Yin_C_G0904_v275.md#orders) | Endpoint count, (21)–(22), every integer cutoff in (5), the square-root scale and the conditional criterion. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_G0904_v275.md#primes) | Completion multiplicities, (23)–(25), arbitrary sets in (6), the ceiling window and union of supports. |
| [Finding](#finding) | [Small primes](../../claims/Yin_C_G0904_v275.md#small-primes) | Residue count, compositum ramification, discriminant bound, uniform transition in (26) and the logarithmic sum condition. |
| [Finding](#finding) | [Quartic construction](../../claims/Yin_C_G0904_v275.md#quartic) | Prime supply, (27)–(29), irreducibility, nonvanishing, splitting and the eight-element orbit. |
| [Finding](#finding) | [Quartic orders](../../claims/Yin_C_G0904_v275.md#quartic-orders) | Signed sixth powers, (30)–(32), all positive power degrees, distinct vertices and real depths. |
| [Finding](#finding) | [Quartic cancellation](../../claims/Yin_C_G0904_v275.md#quartic-depths) | The extra digit, (33), both full neighbor lists and the separate reduced and factor intervals. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v275.md#scope) | Positive fraction for every allowed \(p,k\), measure growth and the missing implication for shrinking sequences. |
| [Finding](#finding) | [C904 v274 limits](../../claims/Yin_C_G0904_v274.md#statement) | Hypotheses, quotient, normalization and Jensen constant in the original window. |
| [Finding](#finding) | [C904 v274 orbit](../../claims/Yin_C_G0904_v274.md#orbit) | Ordered orbit (5), inversion, joint degree, ideal normalization and (6)–(7). |
| [Finding](#finding) | [C904 v274 genericity](../../claims/Yin_C_G0904_v274.md#generic) | Character test, Galois conjugates of closed subsets and full embedding averages. |
| [Finding](#finding) | [C904 v274 graph](../../claims/Yin_C_G0904_v274.md#graph) | Normalized model, metrics, bigness, minima and sequence independence for each fixed function. |
| [Finding](#finding) | [C904 v274 fixed slopes](../../claims/Yin_C_G0904_v274.md#torsion) | Irreducibility, Bézout identity (8), prime choices, cyclotomic orbit, Jensen and the height value. |
| [Finding](#finding) | [C904 v274 moving slopes](../../claims/Yin_C_G0904_v274.md#slopes) | Four-variable calibration and extraction by reduced ratios. |
| [Finding](#finding) | [C904 v274 degree](../../claims/Yin_C_G0904_v274.md#degree) | Signed factor supports and the two preimages giving degree half the joint degree. |
| [Finding](#finding) | [C904 v274 powers](../../claims/Yin_C_G0904_v274.md#pools) | Counting including equal exponents and the marginal law. |
| [Finding](#finding) | [C904 v274 distances](../../claims/Yin_C_G0904_v274.md#discriminant) | Deleted diagonal and ordinary logarithmic tail. |
| [Finding](#finding) | [C904 v274 translated sums](../../claims/Yin_C_G0904_v274.md#translated) | Edge assignment in (17), matching and finite cutoff before the window change. |
| [Finding](#finding) | [C904 v274 separation](../../claims/Yin_C_G0904_v274.md#separation) | Truncation and conversion of full-square to unequal-exponent means. |
| [Finding](#finding) | [C904 v274 Salem case](../../claims/Yin_C_G0904_v274.md#salem) | Disjoint real events and the positive lower bound for each exceptional modulus. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict drops in (9), Smyth threshold and the norm descent giving (1). |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#statement) | Part D only, the measure identity on a degree drop also proved in C933 v35. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Trivial compression, inverse pairs, independence of two labels and block convention. |
| [Finding](#finding) | [C345 v264 size](../../claims/Yin_C_G0345_v264.md#block) | Two-coordinate degree and height substitution in (2). |
| [Finding](#finding) | [C345 v268 alternatives](../../claims/Yin_C_G0345_v268.md#statement) | Scope of the reviewed alternatives on minimal blocks used in v270. |
| [Finding](#finding) | [C345 v269 exclusion](../../claims/Yin_C_G0345_v269.md#statement) | Uniform classical exclusion covering the other alternative in v268. |
| [Finding](#finding) | [C345 v270 hypotheses](../../claims/Yin_C_G0345_v270.md#statement) | Bounded measure, block count and the alternating factors in (1). |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Growing minimal blocks, independent alternating actions and exclusion of linked blocks. |
| [Finding](#finding) | [C345 v270 relations](../../claims/Yin_C_G0345_v270.md#rank) | Signed projective frames and whole-block support of relations across blocks. |
| [Finding](#finding) | [C345 v274 signs](../../claims/Yin_C_G0345_v274.md#statement) | The two alternatives for the reciprocal unit without torsion quotients. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Even sign corrections or natural alternating action on the two intrinsic halves. |
| [Finding](#finding) | [C904 v55 row estimate](../../claims/Yin_C_G0904_v55.md#index) | Hadamard bound (4) for a monic polynomial with distinct roots. |
| [Finding](#finding) | [C450 v1 comparison](../../claims/Yin_C_G0450_v1.md#statement) | Cyclotomic decomposition of scalar norms for comparison only. |
| [Finding](#finding) | [C904 v58 images](../../claims/Yin_C_G0904_v58.md#images) | Index and cross-resultant comparison only. |
| [Finding](#finding) | [C904 v58 example](../../claims/Yin_C_G0904_v58.md#example) | Precedent for reciprocal congruence lifting only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | ArXiv v2, pp. 322–327, Jensen, primitive leading coefficient, total measure and absolute height. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | ArXiv v5, §2, p. 4, integral ideal valuation, residue norm and local-degree weights. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Published pp. 465–467, Theorem 1.1 and Lemma 2.1(d) for strict small points and bounded continuous tests. |
| [Finding](#finding) | [BS26 U001 metrics](../literature/BS26/Yin_U001.md#adelic-divisors) | Author typescript pp. 13–15 and 20–22, model metrics, positivity, heights and minima. |
| [Finding](#finding) | [BS26 U001 height](../literature/BS26/Yin_U001.md#equidistribution-height) | Theorem 4.22, Proposition 6.4 and Corollary 6.12, global limit for a fixed adelic direction under equal minima. |
| [Finding](#finding) | [BS26 edition](../literature/BS26/readme.md#edition) | Identification and pagination of the 83-page author typescript used by the source unit. |
| [Finding](#finding) | [The26b U006](../literature/The26b/Yin_U006.md#integer-normalization) | Tags 032F, 032R and 0335 in revision ed88ff78, finiteness of normalization for the graph and its model. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | Conrad, page 6, Theorem 4.1 for simple roots including preservation of the specified digits. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, reciprocity below the strict multiplicative threshold in the record reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Primary proof inspection and the coefficient endpoint outside the threshold application. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Section 8, the positive real inverse pair and the remaining unit-circle conjugates. |
| [Finding](#finding) | [AD99 U001](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 in fixed dimension two with the joint degree and logarithmic exponent 212 for C345 v264. |
| [Finding](#finding) | [C904 v274 selection](../../claims/Yin_C_G0904_v274.md#decision-height-and-denominator-under-exchange) | Selected statement, applicable argument sections and R2192 target. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | The records argument and R1890 target. |
| [Finding](#finding) | [C345 v264 selection](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | Label and block arguments and their selected review. |
| [Finding](#finding) | [C345 v268 selection](../../claims/Yin_C_G0345_v268.md#decision-primitive-standard-actions-reviewed) | Selected primitive alternatives and their review. |
| [Finding](#finding) | [C345 v269 selection](../../claims/Yin_C_G0345_v269.md#decision-classical-subspaces-reviewed) | Selected classical exclusion and its separate review. |
| [Finding](#finding) | [C345 v270 selection](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | Partition and rank arguments and their review. |
| [Finding](#finding) | [C345 v274 selection](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Sign alternatives, supported lifts and their review. |
| [Finding](#finding) | [C904 v55 selection](../../claims/Yin_C_G0904_v55.md#decision-multi-prime-order-coverage) | Location of the row estimate in the selected argument. |
| [Finding](#finding) | [R2192 v1](Yin_R_G2192_v1.md#finding) | Original window, orbit, graph, calibrations, multiplicity and tails at the matching mathematical interfaces only. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Record reduction, strict reciprocity threshold and norm multiplicity. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Compression, distinct labels and the two-height block bound. |
| [Finding](#finding) | [R562 v268](Yin_R_G0562_v268.md#finding) | Reviewed statement of the minimal-block alternatives at bounded measure. |
| [Finding](#finding) | [R562 v269](Yin_R_G0562_v269.md#finding) | Separate coverage of the three classical cases required by v270. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Alternating actions and signed relation proof, including the scope of its classical input. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Single-block double flips and uniqueness and transport of supported lifts. |
| [Finding](#finding) | [R562 v1685](Yin_R_G0562_v1685.md#finding) | Hadamard and discriminant calculation in C904 v55 only. |
