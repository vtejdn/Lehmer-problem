---
author: Yin
---

# Independent review of the reduced denominator estimate in C986 v28

<a id="finding"></a>

## Conclusion and scope

At 2026-12-29T20:20 UTC I found no mathematical gap in the full statement and argument of [C986 v28](../../claims/Yin_C_G0986_v28.md#statement).
I reviewed all 369 lines of the candidate, 23,828 bytes, SHA-256 35C3FD8A6AC111B2FC8D978F9CC65DF7F8A6884ABA0B3A9DCA26325684EFBD95.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context with no role in proof development or repair.
I received the fixed candidate, assignment and startup facts and reported my initial findings from the candidate before reading the cited mathematics, assessments, source records or prior findings.
I used no development discussions, author defenses, drafts or strategy documents.

In (2) all data in either range of (1) may vary, including the cancelled factors, multiplicities and the span of the nonzero integral Laurent input.
The shrinking positive measure is that of the reduced denominator.
In (3) the threshold on \(D\) is uniform and the additional hypotheses are zero denominator measure and \(R\le D\).
The consequence for shrinking positive \(m(A)\) requires bounded \(m(A)R\).
These estimates leave the upper construction for strict records open and supply no Task completion verdict.

## Projection and change of length parameter

The reduced denominator \(T\) divides \(A\) over the rationals and is primitive, so \(J=A/T\) is integral by the content lemma.
Primitivity of \(A\) makes \(J\) primitive as well, so \(J\mid W\) integrally after clearing a Laurent monomial and cancelling it using \(J(0)\ne0\).
The shifted rows are independent by their successive leading positions.
The recurrence extends in both directions, and its row projection on a window starting at \(v\) uses the outputs \(c_{-v-i}\).
Substituting \(-v-i-j\) in the sum exchanges the two factors in the autocorrelation, giving (4) even for a solution with infinite tails since only finitely many output windows are nonzero.
A fitted \(A\) solution satisfies every internal equation for \(GA\), and the same forcing solution gives \(GW\), proving (5) with unchanged reduced fraction.

For a factor \(t-\beta\), the absolute maximal minors on length \(r\) are the powers of \(|\beta|\) from zero through \(r\).
Recovering from the indicated end bounds the Euclidean inverse norm on the image by \(r/\max(1,|\beta|)\) using a sum of shifted lists.
Dividing the full volume by the lower bound for the smallest \(r-s\) singular values leaves at most \(N^{r-s+1/2}\max(1,|\beta|)^s\).
The exponents of \(N\) sum to \(q^2/2\), and the leading scalar contributes its absolute value to power \(s\).
This verifies (6) on complex spans, including repeated factors, with the same Gram volume for the real input.

With \(s=D^2\), one has \(N\le 2D^2\) and \(a^2/(2s)\le1/2\).
A cube of side \(2D\sqrt{2D^2}\) in orthonormal coordinates has volume exceeding the covolume of the shift lattice.
Averaging its translated count over a fundamental cell gives two points differing by a nonzero lattice vector of norm \(O(D^3)\).
Removing content and initial powers retains an integral multiple, of degree below \(2D^2\) and coefficient length \(O(D^4)\).
The new parameter \(D^5\) permits exactly the lower length \(D^{45}\).
The new cost is at most \(R\), so divergence transfers upward and the support estimate transfers by cancellation.
For the original recurrence, each of the \(a\) orthonormal solution directions contributes at most \(\ell(H)^2\) to the summed complementary projection by the triangle inequality for translates.
Dividing by \(L\) and using \(\ell(H)^2\le4R\|H\|_2^2\) gives the claimed bounds with the original \(a\).

## Long gaps and the zero measure case

Applying the internal operator to each residual costs at most \(\ell(A)\) in norm, and each output appears \(L-a\) times.
Integrality gives (7), so for \(R\le D\) any subcollection has length at most \(2D^3\) and every block has span at most \(2D^6\).
The zero measure criterion applies to each irreducible factor since the constant term excludes zero and the power permutation forces each nonzero root to have finite order.
Thus \(J_0\mid W\) precisely when \(m(T)=0\), including \(J_0=\pm1\).

In the gap argument of v27, a nontorsion root of degree at most \(D\) has absolute height \(\lambda\gg 1/(D\log^3(3D))\).
At a nonvanishing cut the two expressions for the common value give the bound \((v-u)\lambda\le\log M\) by the product formula, with coefficient cost zero at finite places even for nonmonic factors.
At each Euler derivative order below the required multiplicity, the previously vanishing orders eliminate the offsets of the blocks.
The remaining logarithmic coefficient cost is \(O(D\log D)=o(D^3\lambda)\) since only local spans occur.
Hence every cut separates vanishing pieces at each such order.
This works for any union of the original blocks and all required prime powers since both degree and multiplicity are at most \(D\).
Exact division stays inside the occupied span by the two nonzero ends.
At most \(D\) linear divisions each cost at most \(D^9\) on the stated intervals, giving the asserted exponential bound.

If \(J_0\mid W\), the monic cyclotomic recurrence starting at zero gives integer values.
After \(D\) zeros each needed inverse coefficient through the next \(D^8\) entries has at most \((1+D^8)^D\) unit modulus summands.
The bound also holds when \(C=1\).
The at most \(5D\) selections per component have span at most \(25D^7\), so the margins lie in the preceding zeros and the controlled range, and different components have disjoint intervals.
The divisor bound in v27 excludes \(O(D^{5/2})\) moduli by counting the positive divisors of the \(O(D^2)\) nonzero differences of size \(O(D^7)\).
Thus a common step per component separates the selected positions.

Writing \(n=D^3\), all displacements are below \(2D^6\).
Each earlier nonzero sample would be another selection in that residue, so the integral Hankel determinant has modulus at least one.
For the same best fit on the component interval, the sampled rank \(r\le a\) follows from bilateral translation.
Rotating the rows to put the fitted matrix \(V\) in its first \(r\) rows and bounding the determinant of the integral matrix \(Y\) by row norms gives
\[
  \|Y-V\|_{\mathrm F}^2\ge(n-r)
    \exp\!\left(-\frac{2r\log\|Y\|_{\mathrm F}}{n-r}\right)\ge n/2 .
\]
Here \(r\log\|Y\|_{\mathrm F}=O(D^2\log D)\).
Each entry occurs at most \(n\) times, giving a cost of at least \(1/2\) per disjoint residue.
Restriction of a window fit bounds the sum of errors over its contained intervals.
Summing first for any finite collection and using at least \(L/2\) windows per interval gives at most \(4R<5D\) selections altogether.
This excludes an infinite component as well as infinitely many components and proves the finite quotient assertion.

## The local denominator and the real solution

If positive \(\nu\) tends to zero then \(\deg T\to\infty\), since a bounded degree and bounded measure would bound every integer coefficient by the root product.
On a subsequence with \(\nu R\le K\), a positive measure irreducible factor of \(T\) gives \(R=O_K(\log^3(3D))\) by Voutier's Corollary 2, using \(\log 2\) in degree one.
This justifies \(R\le D\) eventually and bounds the number of marks by \(O_K(D^2\log^3(3D))\).
At least one block must be marked.
The containing windows give (8) by restriction.
The quotient of the unmarked part by \(J_0\) has disjoint block spans, so solving with zero initial data for \(C\) on \(I_0\) gives an integral \(z\) within the stated bound even if a block crosses an endpoint.
Composing with \(J_0(S)\) needs only the internal equations for \(C\).

Both empty margins have length at least \(2D^3-1\), so the tested portion contains whole marked blocks.
If \(J_0\) divided their sum it would divide each of them by the gap argument.
Every noncyclotomic multiplicity cancelled globally is cancelled in each block, so (9) holds even if additional cyclotomic multiplicities occur in \(P\).
The leading and constant coefficients of \(P\) have absolute values at most \(e^\sigma<2\) eventually.
Also \(b\ge1\) and \(1/\sigma=O(\log^3(3D))\) by the same individual factor bound.
Division by \(A/P\) confines \(F_*\) to the indicated index interval.
Solving each linear recurrence from its stable end on the finite interval costs at most \(U\) in maximum norm.
Taking real parts preserves the equation for \(P\).
The internal \(A\) outputs on \(I\) run from \(1-m\) through \(g+m-2\), so the two margins ensure \(A(S)u=A(S)(x-z)\) there.
The size bounds and (8) give the asserted bound on \(s=x-z-u\).

## Recording, separation and averaging

For a word of degree below \(m\), the last input position needed on \(J_1\) is \(g+m+b-2\), within \(I\).
A word difference divisible by \(P\) has quotient of degree at most \(m-1-b\) when nonzero, so its action on \(u\) is integral on \(J_1\).
The modular recurrence and the first \(b\) entries therefore give the point \(p_r\) and its full list in the ascending basis.
The translate of \(s\) lies in the \(a\)-dimensional solution space on \(J_1\).
Rounding its orthonormal coordinates costs at most \(\sqrt a/D\) in Euclidean norm and hence \(2\pi\sqrt{Ma}/D=o(M)\) in the cosine sum.

The first \(b\) rows of the residue matrix form the identity, ensuring injectivity of the projected ellipsoid.
For an intersection at fixed record the offset difference gives a real \(P\) solution bounded by \(1/8\) in absolute value.
On both recorded ends the word difference applied to \(u\) has modulus below \(1/2\), so subtracting that solution gives integer zeros.
Zero extension confines \(P(S)l\) to \([1-m,g-1]\), exactly the internal positions on which it equals \(Q(S)f_*\).
The same support bound on the right gives the full Laurent identity.
Coprimality forces \(P\mid Q\) over the Laurent rationals, and \(P(0)\ne0\) and monicity give divisibility over the ordinary integers.
The separation argument uses only the endpoint floors and is independent of the rounding of \(Q(S)s\).

The solution columns form an integral basis by the initial coordinates and monic recurrence.
The \(M-b\) shifted rows have a unit triangular minor in the last \(M-b\) coordinates.
Completing by the first \(b\) coordinate vectors and taking the complementary dual basis proves equality of the two lattice volumes.
Applying (6) at \(s=M-b\), with \(M\le U\), and inscribing the stated cube gives the lower volume estimate even at repeated roots.
Opposite offsets lose at most \(2\pi^2/256\) in the mean cosine sum.
Convexity gives a lower bound for each translated integral, while absolute Fourier convergence and nonnegative unshifted coefficients give the upper bound \(Z_M\) for the integral over the torus.
Disjointness at fixed record now yields (11).

The difference of two Poisson draws of mean \(\sigma/4\) has characteristic function \(\exp(-\sigma(1-\cos(2\pi t))/2)\) in the frequency convention used here.
Squaring its modulus and integrating the product gives \(e^{-m\sigma}Z_m\) for residue collision, which dominates joint collision.
For each output the unsquared product is at least \(e^{-\pi^2\sigma E_I}\), and the rounding error is uniform over all words.
The expected coefficient length is at most \(m\sigma/2\).
The endpoint floors and scaled orthonormal coordinates thus have expected absolute values bounded by \(\exp(O_K(D\log D))\).
The product weights have finite expected negative logarithm \(O_K(D^2\log D)\), so Jensen applies, and the second squared norm in Cauchy–Schwarz is bounded by (11) averaged with these weights.
The first conclusion of C933 v136 gives both \(\log Z_m=o(m\sigma)\) and \(\log Z_M=o(M\sigma)\) for these monic inputs without a rate or a restriction on the lengths.
Since \(D^2\log D/(m\sigma)=O(\log^4(3D)/D)\), division yields (10) using \(m/M=m/(m+g)+o(1)\) and \(\sigma\le\nu\).
All errors are uniform over admissible blocks since any violating sequence would still have \(0<\sigma\le\nu\to0\).

## Subdivision and consequences

The strict choices of \(\gamma,\epsilon\) give fixed margins in (10), and the torus energy is at most the ordinary squared norm.
In the first subdivision an empty annulus gives \(g\le\gamma r/20+1\le\gamma\lfloor r/4\rfloor\) eventually.
The test and both children fit inside the parent, and twice their radius is below the separation of the centers.
The number of generations needed to exceed \(2K/\epsilon\) is fixed, so one disjoint interval has scaled energy at most \(\epsilon\) and radius bounded below by a fixed positive multiple of \(U\).
In the second subdivision the radius threshold ensures \(m\ge2D^3\).
Two empty side intervals would leave \(g\le2qm+1\) and the extra \(m+a\) positions still fit.
On a full side, alternating intervals give separation at least \(m+1\), and \(\lfloor m/3\rfloor\ge r/(100q)\).
Before each of the stated generations the parent radius is at least \(100q\cdot2D^3\).
The resulting count is bounded below by a constant times \(D^{6\alpha}\), contradicting the mark bound and excluding every bounded subsequence of \(\nu R\).

When \(0<m(A)\to0\) with bounded \(m(A)R\), (2) excludes a positive denominator measure on any subsequence.
Voutier applied to a root of an irreducible factor of \(A\) of positive measure gives \(R=O(\log^3(3D))\), and (3) then gives absolute norm loss \(O(aR^2/L)=o(1)\).
A strict decrease of the degree minimum below \(\log 2\) forces irreducibility by additivity and nonnegativity and excludes zero roots by degree minimality.
Failure of the full gap would give infinitely many such decreases by bounded degree finiteness.
For these monic records, cancelling \(G\) leaves denominator \(P\) whenever \(P\nmid F\), even if \(P\mid G\).
Thus the proposed bounded product along a subsequence of every shrinking record sequence would suffice for the gap.

## Evidence and limits

I checked the direct mathematical inputs and their selected decisions and matched the relevant review bindings to their uses.
The mathematical texts before the assessments matched the cited review digests for C986 v17, v19, v24, v25 and v27 and C933 v35, v136 and v167.
For C917 v156, omitting only the added attribution to Fukshansky at line 51 in memory reproduced the 17,721 bytes and digest in R1755.
The current attribution agrees with that finding.
I checked the fundamental cell calculation directly.
I used the accepted pressure result with its two independent reviews, including the supremum over lengths and the order of the fixed input limits.
I checked the adaptations of the earlier arguments directly without assuming their more restrictive polynomial hypotheses here.

I found no unresolved source or applicability issue at this scope.
I used the recorded source inspections for the content lemma, height normalization, Voutier's Corollary 2 and the attribution of the fundamental cell argument.
I did not reopen the external originals, re-audit their proofs, repeat the full proof chain of the pressure theorem, or review unrelated results of the cited materials.
This is a mathematical review of an intermediate result without formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C986 v28 statement](../../claims/Yin_C_G0986_v28.md#statement) | All hypotheses, both length ranges, (2), (3) and the eventual conclusion with shrinking original measure. |
| [Finding](#finding) | [Projection and short multiple](../../claims/Yin_C_G0986_v28.md#projection) | Equations (4)–(6), general roots, lattice argument, transfer to the second range and the original norm estimate. |
| [Finding](#finding) | [Separated blocks](../../claims/Yin_C_G0986_v28.md#blocks) | Equation (7), zero criterion, multiplicities in all subcollections, exact divisions, integral lift and the count in (3). |
| [Finding](#finding) | [Local reduction](../../claims/Yin_C_G0986_v28.md#local) | Marks, (8), removal of the unmarked part, interval endpoints, both bounds of (9) and the real solutions. |
| [Finding](#finding) | [Real translate](../../claims/Yin_C_G0986_v28.md#offset) | Modular recurrence, residue dependence, orthonormal coordinates, size of the record and uniform phase error. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0986_v28.md#separation) | Both recorded ends, the Laurent identity, coprimality, complementary lattices, shifted integral and (11). |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0986_v28.md#cost) | Unconditional collision and mean, integrability of the weights, weighted inequality and all errors in (10). |
| [Finding](#finding) | [Subdivision](../../claims/Yin_C_G0986_v28.md#branches) | Both thresholds, integer radii, containment, disjointness and lower count through the last generation. |
| [Finding](#finding) | [Record consequence](../../claims/Yin_C_G0986_v28.md#scope) | Cancellation with arbitrary additional factors, divergence and the conditional sufficiency of the upper construction. |
| [Finding](#finding) | [C986 v24 estimates](../../claims/Yin_C_G0986_v24.md#statement) | Form normalization and the earlier scope with a cyclotomic factor. |
| [Finding](#finding) | [C986 v24 pressure](../../claims/Yin_C_G0986_v24.md#pressure) | Comparison of the earlier exact remainder record with the new real translate. |
| [Finding](#finding) | [C986 v24 separation](../../claims/Yin_C_G0986_v24.md#separation) | End records, identity (7), opposite offsets and shifted integral in (8). |
| [Finding](#finding) | [C986 v24 average](../../claims/Yin_C_G0986_v24.md#average) | Poisson normalization, residue collision and product weights adapted to the new record. |
| [Finding](#finding) | [C986 v24 subdivisions](../../claims/Yin_C_G0986_v24.md#branches) | Both branching arguments with the new minimum length and mark count. |
| [Finding](#finding) | [C986 v27 estimate](../../claims/Yin_C_G0986_v27.md#statement) | Earlier hypotheses and comparison with the finite sparse quotient assertion. |
| [Finding](#finding) | [C986 v27 gaps](../../claims/Yin_C_G0986_v27.md#gaps) | Nontorsion factors through degree D, Euler derivatives, arbitrary translations and repeated divisors. |
| [Finding](#finding) | [C986 v27 lift](../../claims/Yin_C_G0986_v27.md#lift) | Directed linear division and the monic inverse series after zeros, including repeated unit roots. |
| [Finding](#finding) | [C986 v27 progressions](../../claims/Yin_C_G0986_v27.md#progressions) | Common step, divisor count, integral Hankel determinant and rank bound for each component. |
| [Finding](#finding) | [C986 v27 norm](../../claims/Yin_C_G0986_v27.md#norm) | Summation for arbitrary collections and complementary projection for every finite quotient. |
| [Finding](#finding) | [C933 v167 projection](../../claims/Yin_C_G0933_v167.md#scales) | Line formula (5), reversed indices and restriction to contained intervals. |
| [Finding](#finding) | [C986 v25 linear factors](../../claims/Yin_C_G0986_v25.md#length) | Singular value calculation on the unit circle and its extension to arbitrary moduli. |
| [Finding](#finding) | [C917 v156 lattice count](../../claims/Yin_C_G0917_v156.md#fiber) | Translation over a fundamental cell and the strict volume comparison after a linear change of coordinates. |
| [Finding](#finding) | [C986 v19 zero measure](../../claims/Yin_C_G0986_v19.md#other) | Zero measure specialization of (5), power permutation and exclusion of zero roots. |
| [Finding](#finding) | [C986 v17 completion](../../claims/Yin_C_G0986_v17.md#finite) | Unit triangular minor and equality of complementary lattice volumes in arbitrary dimensions. |
| [Finding](#finding) | [C933 v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | First conclusion of (1) at the total positive measure for all monic inputs and every finite length. |
| [Finding](#finding) | [C933 v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of the two limits at a fixed polynomial and the unrestricted sequence conclusion. |
| [Finding](#finding) | [Selected pressure decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Adoption of the precise theorem and both independent findings. |
| [Finding](#finding) | [C933 v90 length formula](../../claims/Yin_C_G0933_v90.md#elementary) | Poisson normalization and concatenation giving the supremum for the unnormalized cosine integral. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), attainment, strict decrease, irreducibility and existence under failure of the full gap. |
| [Finding](#finding) | [C345 v250 cuts](../../claims/Yin_C_G0345_v250.md#cuts) | Lenstra, Proposition 2.3, pp. 270–271, and the integral unit comparison in the gap argument. |
| [Finding](#finding) | [C345 v929 local bounds](../../claims/Yin_C_G0345_v929.md#gap) | Product formula with coefficient cost one at the finite places. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 and integral divisibility after clearing monomial factors and content. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, root multiplicity, absolute height, local weights and the zero measure convention. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for individual nonzero nontorsion roots of degree at least two, including nonintegral roots. |
| [Finding](#finding) | [Author edition](../literature/Vou96/readme.md#edition) | Identification of arXiv 1211.3110v1, normalization on p. 1 and corollary on p. 4. |
| [Finding](#finding) | [Fukshansky](../literature/Fuk19/readme.md#edition) | Attribution of the fundamental cell argument in §1.3, pp. 10–11, for strict volume inequality. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and the scope of the record implication only. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Independent coverage of C933 v136 (1), normalization and length limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of unrestricted monic inputs, multiplicities and uniform finite length conclusion. |
| [Finding](#finding) | [R2745](Yin_R_G2745_v1.md#finding) | Exact C986 v27 coverage for the gap, lift, progression and norm arguments. |
| [Finding](#finding) | [R2742](Yin_R_G2742_v1.md#finding) | C986 v24 normalization, separation, averaging and branching coverage. |
| [Finding](#finding) | [R2292](Yin_R_G2292_v1.md#finding) | Digest and projection binding for C933 v167. |
| [Finding](#finding) | [R2743](Yin_R_G2743_v1.md#finding) | Digest and linear factor binding for C986 v25. |
| [Finding](#finding) | [R1755](Yin_R_G1755_v1.md#finding) | C917 v156 lattice proof, original text digest and subsequent attribution to Fukshansky. |
| [Finding](#finding) | [R2737](Yin_R_G2737_v1.md#finding) | Digest and power permutation binding for C986 v19. |
| [Finding](#finding) | [R2735](Yin_R_G2735_v1.md#finding) | Digest and complementary volume binding for C986 v17. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Digest and strict record binding for C933 v35. |
