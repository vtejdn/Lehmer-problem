---
author: Yin
---

# Independent review of the sum of pole heights over fields of bounded relative degree

## Finding

I find the proof of (1) in [C147 v322](../../claims/Yin_C_G0147_v322.md#statement) complete for every fixed \(D\ge1\) and every number field \(k\) with \([k\mathbb Q^{\rm ab}:\mathbb Q^{\rm ab}]\le D\).
The estimate concerns the entire sum of heights of surviving nonzero nontorsion poles with multiplicities and permits the independent local diagonal scalings in the statement.
It also gives the stated necessary lower bound for the joint height with a cyclotomically padded record denominator.
The existence of a pair of small joint height retaining a pole remains outside this result.
This finding covers the intermediate proof only.

I performed this review at 2026-12-30T10:45 UTC as an isolated Codex reviewer for Sheng Yin, the record author.
I took no part in developing the proof.
I checked the entire working file with SHA-256 `D7052BEA8F92414BB389D4360D231EF6E66536C037EBFB41CAB0D5CD1BADD8A3`.
I received the fixed candidate, the mathematical scope and review instructions, and the main agent's startup information.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant fixed selections, source evidence and the indicated portions of earlier input reviews.
I used no development dialogue, author defense or earlier verdict to derive the finding.

### The places and the two independent normalizations

For a prime above \(p\) of ramification index \(e\) and residue degree \(f\), multiplying the usual local logarithm \(-\operatorname{ord}_{\mathfrak p}(b)\log p/e\) by \(ef\) gives exactly the logarithm in the statement.
Counting both complex embeddings gives the corresponding archimedean weights.
The principal ideal norm gives the product formula including fractional ideals.
In a finite extension the multiplier on each old log maximum is the relative \(ef\), since the minimum of the orders scales by \(e\).
The sum of these multipliers over the primes above one prime is the extension degree, also for nonnormal extensions.
These facts justify extension and common scalar invariance of \(L,\mathfrak m\) and the projective heights in (2).
The term \(c\) alone retains the finite scalar contribution.

I checked the sublevel induction in C904 v276.
For sublevel mass \(\delta>0\), the excluded translates contribute at most \(\delta^2/4\) to the mean intersection \(\delta^2\).
A remaining translate keeps the designated coefficient, deletes another term and bounds the difference polynomial by \(8t/\delta\) on a set of mass at least \(\delta^2/2\).
Thus the next exponent is \(\lambda/(2+\lambda)>0\), which suffices for integrability after scaling.
The log maximum has the same lower tail control from any one entry.
Jensen on successive slices gives a lower bound from a single lexicographic leading coefficient, whose finite maxima dominate its finite moduli.
Gauss multiplicativity follows by reducing locally normalized factors in a domain.
Over a splitting field each linear factor contributes the full height, the leading scalar cancels globally and Laurent monomials cost zero.
This proves (3), including the leading coefficient in the total measure of a primitive integer polynomial.

Taking either member in each maximum gives \(H\ge\max(\mathfrak m(U)+\delta,\mathfrak m(V)-\delta)\ge|\delta|\) with \(\delta\) now denoting the signed mean of the scales in v322.
In (4) the difference at infinity is \(\log|U^\sigma/V^\sigma|+2s_\sigma\), so every real center is available independently even on complex pairs.
The integral is continuous in the center and bounded below by its absolute value minus the integral of the absolute logarithm.
At a prime one can cancel the difference of the two log norms, already zero almost everywhere.
This proves the minimum formula and its invariance under separate algebraic rescalings, since the centers absorb the embedding constants.
A common nonzero polynomial factor adds its full Mahler height and leaves every order difference fixed.

### One orbit over the actual field

In (5) the pole \(\beta\) retains the nonzero infinite-order hypothesis.
A finite abelian subfield of \(E=\mathbb Q^{\rm ab}\) can contain both the finitely many minimal polynomial coefficients over \(E\) and \(\mathbb Q(\sqrt5)\).
Irreducibility over \(E\) implies irreducibility over this subfield, and the extension of the quadratic base is abelian.
Consequently the degree in AD07 is exactly \(j=[E(\beta):E]\) and its discriminant factor is \(5^{-c}\).
Base change gives
\[
 j\le [kE:E]\,[kE(\beta):kE]\le D r,\qquad r=[k(\beta):k].
\]
The reduced denominator contains the entire separable \(k\)-orbit with equal multiplicity and absolute height, so its contribution is at least \(r h(\beta)\).
This argument needs neither an abelian \(k\) nor an upper bound on its absolute degree.
After extracting \(r/j\ge1/D\), the positive ratio \((\log\log(5j))^3/(\log(2j))^4\) is decreasing for sufficiently large \(j\) by differentiation.
Its minimum up to \(De^x\) has the claimed lower bound by comparison at that endpoint and a positive minimum on the bounded initial interval.
This includes \(j=1\).

### Choosing the support before the rows

I checked the construction in C147 v310 through its finite cutoff.
The parity decomposition of two lattice sums pairs points with sum and difference in the same class modulo twice the lattice.
Cauchy–Schwarz gives the geometric mean inequality, and the parallelogram identity preserves it when shifts have components perpendicular to the span.
Summing the arithmetic mean inequality over cosets gives monotonicity under inclusion, with convergent nonnegative sums even at infinite index.
For the kernel of \(g\cdot(u-v)\) the normalized translate mass is precisely the overlap on a nonempty fiber.
The orthogonal sum and difference map on two copies puts the shifted kernel in the product of two rescaled kernels and yields \(A_s(y)\le A_{\sqrt2s}(y)^2\).
Eight such steps give the exponent \(256\) for the width change by \(16\).

Each generator removes mass greater than \(\tau\), and the triangle inequality for translated unit vectors gives overlap at least \(3/4\) on that removed part.
Averaging the geometric weights over the \(\lceil2/\tau\rceil\) stages includes the residual batch and gives a stage with weighted mass at most \(3\tau\).
At that stage the integrated loss from batch \(i\le j\) is bounded per unit mass by \(\sqrt{2\log 2}\,16^{-(j-i)}\).
For \(j<i\le k\), closeness at stage \(k-1\) forces \(k-i\le1\), since otherwise the later point would already have overlap at least \(3/4\).
The two possible indices and both orders give at most \(4\tau v\) in the squared later mass.
The integrated remainder is bounded by an absolute multiple of \(\tau^2\sum_{a\ge1}4^a(15/16)^{256^{a-1}}\) by the overlap bound on intersections.
Dividing on \(v>4\tau\) gives integrated excess \(O(\tau)\).
The Gaussian tail removed by the cutoff has mass at most \(\tau/4\), and each discarded point costs at most two in the exterior sum.
Averaging by remaining cardinality and translating gives a nonempty set, including the singleton case for an empty list.
The portion below the excess threshold contributes at most \(8\tau s\) on any \(2s\) indices.
Thus (6) holds simultaneously for all candidate row sets.

For each embedding the reflected interior factors and the harmonic exterior logarithms give the analytic majorant.
For boundary roots the radial series converges in \(L^2\) by the square summability of the coefficients, which suffices for the Poisson extension.
The two bounded analytic quotients have Taylor square sums at most one each.
Averaging their masses therefore supplies the required single input of total at most two.

Embedding and invertible column scaling preserve every prefix rank.
On the retained rows convolution by \(1/O_\sigma\) has a triangular matrix with diagonal \(e^{-L_\sigma}\), including for a minor with dependent earlier columns.
The column norm bound and the finite determinant expansion give the same signed correction \(-(p_1-p_2)s\) in the upper bounds for the original log minors.
At full rank the correction vanishes and the product formula gives a lower bound \(-2sH\) for the transformed mean.
At least \(s\) rows lie outside \(S\).
Their mean squared norms sum to at most \(C\tau s\), and each remaining mean is at most two.
The row determinant bound and concavity give at most \(s\log(2C\tau)/2=-2sH-s\log(2)/2\) for the chosen \(\tau\).

With deficient column rank, the signed maximal minors of the selected \(p+1\) columns give a nonzero relation over \(k\) on every row.
Independence of the translates within each type forces both coefficient lists to be nonzero.
Omitting a column of a fixed type fixes both counts, so the placewise maximum within each list has projective height at most \(pH-(p_1-p_2)\delta\le2pH\).
Separate normalization to a coefficient one preserves each length and changes the quotient by a nonzero scalar.
Each list has at most \(s\) coefficients, giving individual logarithmic length at most \(2pH+\log s\).
The two individual bounds give \(L\le4pH+2\log s+\log2\), using products of local maxima at the primes.
The box gives \(\log(2s)\ll e^{8H}\), so \(p<2s\) yields all of (8).
A common choice of preimage for every exponent makes the map injective on the union of the two supports.
A zero generator vector would give a quotient of monomials and exclude positive pole sum.

### Common division and extra cancellations

The \(Y\)-width adds under products, so \(g>M\) and coprimality with \(a\) separate monomials of every divisor even for negative \(a\).
This preserves finite coefficient norms and excludes zero specializations.
After taking the full gcd, division by \(C_*\) cancels its orders exactly, even at roots shared with the residual factors.
The Laurent gcd \(J\) then removes precisely the smaller residual order at each nonzero root, giving (10).
For \(M=0\) the specialized Bézout identity and invariance under powering give (9) with zero error.

For \(M>0\), multiplicativity of content over \(k[X]\) descends every common factor of positive \(Y\)-degree over \(k(X)\) to a common primitive divisor.
Coprimality therefore leaves just the syzygies generated by \((B,-A)\), with multiplier degree below \(h_0\).
The rank is \(q=2M-h_0\), including \(h_0=0,M\).
Both residual polynomials cannot vanish identically at one \(X=x\), since then its minimal polynomial would be a common vertical factor.

For \(J\ne1\) reduction of \(\mathcal A\) modulo \(X-x\) amounts to division by \(\gcd(J,t^g-x)\).
All roots here are nonzero and \(t^g-x\) is separable.
At least one residual polynomial on the fiber is nonzero of degree at most \(M-h_0\).
Thus there are at most \(M-h_0\) preimages, with distinct values of \(t^a\), so interpolation in the \(q\) target coordinates maps onto each such fiber.
The cokernel of this evaluation in \(\mathcal A\) is finite dimensional and any nonzero quotient would have an eigenvalue \(x\) of \(X\) and a nonzero quotient modulo \(X-x\).
Hence the evaluation is onto the full algebra with multiplicities.

Every nonsingular square selection of reduced columns thus has cokernel surjecting onto \(\mathcal A\).
Polynomial row and column elimination gives a direct sum of cyclic quotients whose characteristic polynomial for \(X\) is the determinant made monic.
On the local algebra at \(\beta\) the diagonal of multiplication by \(t^g\) repeats \(\beta^g\) exactly \(\operatorname{ord}_\beta J\) times.
Surjectivity gives (11) with all contributions added at coincident powers.
Factoring each original minor through the intermediate space of dimension \(q\) transfers divisibility to a nonzero original minor.
This permits the use of the original coefficient bounds, with \(q!\) at infinity and no factorial loss at finite primes.
Formula (3) and \(h(\beta^g)=g h(\beta)\) give (12) even for nonintegral coefficients, with no division by a coefficient ideal.

### Averaging a divisor and estimating its branches

Scaling \(f_2\) by a coefficient inverse preserves its individual \(L(f)\le L\) and gives \(c(f)\ge0\) and \(\ell(f^\sigma)\ge1\).
The cofactor absorbs that scalar for any chosen divisor.
For each irreducible \(Q\) of positive \(Y\)-degree, \(c(A_Q)\le c(Q)\) and Jensen give \(0\le b_Q\le\mathfrak m(Q)\).
The end coefficients are nonzero, and irreducibility over \(k(X)\) gives a nonzero discriminant that stays nonzero as a polynomial after embedding.
This suffices for analytic branches off finitely many fibers even if \(Q^\sigma\) splits.
The additional zeros of \(W\) lie under zeros of the nonzero \(Q_*^\sigma\).

On \(t^g=X\) the values \(t^a\) exhaust the grid for \(Y^g=X^a\) once.
The product of distances from \(y\) has modulus \(|y^g-X^a|=|W|\).
The grid sum integrates to \(g m(Q_*^\sigma)\), and \(c(Q_*)=c(Q)\) supplies precisely the common correction in both identities (14).
The signed sum is integrable by the product identity, and \(u_+\le\log 2+g\log^+|y|\) makes the positive sum integrable.
Twice the positive sum minus the signed sum costs at most \(2q\log2+2g\mathfrak m(Q)-g(b_Q+\mathfrak m(Q_*))\).
The triangle inequalities for \(T=W+1\) give both sides of (15).
All sign bounds here apply after the appropriate place averages.

The first resultant has \(Z\)-degree \(q\), nonzero constant term in \(Z\) at generic \(X\), and \(X\)-degree at most \(gl+q|a|\).
On the circle the conjugate of \(W\) is \(r^2/W\) at a modulus level and \(e^{-2i\phi}W\) at an argument level.
Reversing \(X\) and conjugating coefficients therefore gives the two stated tests.
A single \(X_0\) avoiding the leading and constant zeros of both polynomials leaves finitely many exceptional products or quotients of roots.
For other levels the resultant degree bound \(2qd_0\), followed by at most \(q\) branch choices, counts coincident values too.
On nonconstant real analytic pieces the critical points are isolated.
Substitution over monotone intervals counts all crossings, including every winding when integrating the argument over one period.
Constant pieces have zero variation and the exceptional levels have zero measure.
The resulting nonnegative variation bound is uniform before averaging.
Concavity on the mass normalized by \(q\) and the bound on \(\langle|u|\rangle\) give (16) with no embedding count.

### The repeated factor and its finite costs

Modulo \(Q\) each copy in \(Q^e\) must receive exactly one derivative.
Divisibility of \(\Delta Q\) by \(Q\) would force a scalar multiple by total degree, hence equal weights on at least two distinct monomials.
Thus \(G\) is nonzero and coprime to \(Q\) over \(k(X)\).
The integer weights imply \(\|G\|_{\mathfrak p}\le\|f\|_{\mathfrak p}\) and \(\ell(G^\sigma)\le\mathcal B^{2e}\ell(f^\sigma)\).
For \(S=\operatorname{Res}_Y(Q,G)\) the Sylvester rows give \(c(S)\le m_G c(Q)+q c(f)\), also for \(m_G=0\).
The signed average is \(m_\infty(S)-m_Gm_\infty(A_Q)\ge-q c(f)-m_G b_Q\).
The positive average is bounded by \(q(\mathbb E_\sigma\log\ell(f^\sigma)+2e\log\mathcal B)+M(\mathfrak m(Q)-b_Q)\).
The signed sum is integrable by the nonzero resultant formula.
Subtraction leaves the term \(-(M-m_G)b_Q\le0\) and combines the finite and infinite costs into \(qL(f)\), proving (17).

The sign in the branch derivative follows from \(XQ_X=i\dot y Q_Y\), giving \(\Delta Q/Q_Y=ig\dot y+ay=iy\dot T/T\).
Both order \(e\) product rules have the same residual factor, so the resulting identity for \(G\) requires no division by a possibly vanishing cofactor.
For \(|W|\le1/2\), the bounds \(|T|^{-1}\le2\) and \(\max(1,|y|)^M\le3/2\) give
\[
 |G^\sigma(X,y)|\le (4M)^e\ell(f^\sigma)|W|^e|\dot W/W|^e .
\]
Outside this region the negative logarithm costs at most \(\log2\).
Using (15)–(17) and \(eq\le M\) gives the absolute difference estimate with left side \(eg|\mathfrak m(Q)-\mathfrak m(Q_*)|\).
Weighting by \(e_P/e\) costs at most \(M\) in the sum of \(e_Pq\) and at most \(\mathfrak m(P)\le L\) in the sum of \((e_P/e)\mathfrak m(Q)\).
The \(X\)-only factors are invariant and scalar factors have zero height.
This proves (13) for every divisor, hence (9) for the residual denominator by (10) and (12).

### Shortening, uniformity and the examples

When a vector is divided by its positive gcd \(m\), the original quotient is the new quotient pulled back by \(t\mapsto t^m\).
The \(m\) preimages of a nonzero pole are distinct, preserve the order and have height divided by \(m\), so the sum is unchanged.
Separate monomial shifts affect only zero and infinity.
For a primitive vector the span of either specialization is at most \(2nRW\), which bounds each surviving relative degree even after cancellation.

The strict inequality \(L_0^{n-1}<W\) supplies two points in one cube.
After division by \(d_0\) the congruence \(v_i\equiv(b/d_0)w_i\bmod g\) gives integral \(u\).
Primitivity excludes \(v=0\), hence \(g>L_0\).
The chosen power of two admits a positive odd \(a'<p\) within one of \(ap/g\).
The last coordinate \(pW/g\) is positive, and the approximation error gives the claimed halving once (18) holds with a sufficiently large constant.
For every difference in the box, \(|v\cdot z|<\min(g,p)\) forces \(v\cdot z=0\) whenever either specialized weight vanishes.
The lift and both substitutions thus preserve the chosen supports and coefficient lists, including their finite maxima.
The same shifted pair and the same reduced divisor \(B\) serve for both applications of (9).

Both logarithmic size parameters are \(O(x)\).
Since \(L+x\le(1+L)x\), (18) gives an absolute error \(O(C_D^{-1}x^{-6})\) in (19).
Each positive endpoint separately costs at least \(c'_D x^{-4}\) by (5) at the larger span.
Increasing \(C_D\) therefore excludes a change between zero and positive and bounds the relative change by \(1/(4x^2)\).
The logarithmic losses sum absolutely with a universal bound since successive \(x\)'s decrease by at least \(\log2\).
At termination, \(W'=1\) covers dimension one, and otherwise \(W'-1<(1+L_0)^{n-1}\) and failure of (18) give the asserted bound with \(\log x'\).
After division by \(n\), the logarithm of \(1+x'/n\) can be absorbed uniformly for large \(x'/n\).
The costs in (8) give \(x'\ll_D n\log(2nR(1+L))\ll_D e^{12H}\).
The derivative sign follows from \(3(1+x)<4(2+x)\log(2+x)\) for \(x\ge1\).
At \(C'_D e^{12H}\) the numerator in (5) is bounded below by a constant times \((1+H)^3\) and its denominator is \(O_D(e^{48H})\), proving (1).

In the example over the field of cube roots of unity the two points both cube to \(8\), giving \((X-8)^2\) in (11), and neither fourth power equals \(8\).
Their two heights total \(2\log2\).
For \(2^{1/m}\) every finite maximum is one and every embedding gives a circle maximum at most three, while the sole pole costs \((\log 2)/m\).
For a record denominator the simple roots of \(P\) each cost \(\mu/\deg P\), and the padding has zero height.
Any nonempty surviving part therefore gives \(0<\Lambda\le\mu\) and \(48H\ge\log(1/\mu)-O_D(1)\), also at the minimum in (4).
The argument tracks a sum and allows the individual locations to change.

### Source evidence and limits

I find the cited inputs sufficient at the indicated scopes.
I checked the local source units for the height conventions, the separable degree sum, the centered Jensen formula including circle roots, content over a unique factorization domain and the resultant product with its leading coefficient.
I also checked the cited ideal norm statements in Sut21c and the Gaussian normalization and translate arguments in RS17 v3 against the retained PDFs.
C147 v304 and C904 v287 describe the comparisons in the introduction.
The estimates allowing local weights, arbitrary coefficient ideals and changing pole orbits have been checked directly above.

I accept the unconditional Theorem 1.3 of Amoroso and Delsinne at the fixed quadratic base.
I checked the ESI 1848 text on manuscript pages 3–4 and 19–23 including the following details of the last estimates.
Write \(B_0=\log(2j)\) and \(b_0=\log\log(5j)\), with \(j\) denoting the source degree \(D\).
On page 21 the immediately preceding lower bound using \(1/E\) with the source cutoff \(E=\lfloor CdB_0/b_0\rfloor\) gives \(b_0^2/(4Cd^2 B_0)\) for \(A_\sigma\).
That step alone does not justify the numerical denominator \(8d^2 B_0\) printed in (5.22) for large \(C\).
Keeping the factor \(C\) and the displayed lower bound for the sum of the \(\lambda_\sigma\) still gives \(\sum_{\sigma\ne{\rm Id}} A_\sigma\lambda_\sigma\gg 5^{C-\rho-3} B_0/C^5\) for \(A=5,d=2\).
This dominates the \(O(CB_0)\) cost in (5.23) for a sufficiently large absolute \(C\).

On page 22 the hypothesis for \(\Lambda_2\) prints \(4\log N\) in the denominator.
The case split on page 20 supplies \(4(\log N)^2\), exactly the weaker threshold used in the lower bound immediately following the repeated (4.16).
The latter inequality contains \(j h(\beta)\).
The main lower bound on page 22 contains \(C^2 5^{C-\rho+1}B_0^5/b_0^4\) up to an absolute factor, and the error has an upper bound with just one power of \(C\) in that prefactor.
For fixed sufficiently large \(C\) the difference dominates \(B_0^5/b_0^4\) up to a constant, and the coefficient of \(j h(\beta)\) is \(O(B_0^9/b_0^7)\) on page 23.
This gives \(j h(\beta)\gg b_0^3/B_0^4\), retaining the degree dropped in (5.26).
The bounds (5.19) and (5.25) suffice as well since \(B_0/b_0\) and \(B_0 b_0\) are bounded below for \(j\ge1\).
These printing issues leave the theorem input used in (5) intact.
My source inspection covers the stated interfaces and these checks of the final estimates.
It excludes a full re-audit of the external determinant, ramification and prime-counting arguments.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v322 comparisons](../../claims/Yin_C_G0147_v322.md#origin) | I checked the two mathematical comparisons and the scope of the proposed extension. |
| [Finding](#finding) | [v322 theorem](../../claims/Yin_C_G0147_v322.md#statement) | I checked the field bound, all scales, pole multiplicities, (1) and the zero-scale consequence. |
| [Finding](#finding) | [v322 all places](../../claims/Yin_C_G0147_v322.md#places) | I checked (2)–(4), extension, common factors, integral powers and both normalizations. |
| [Finding](#finding) | [v322 one orbit](../../claims/Yin_C_G0147_v322.md#orbit) | I checked the finite abelian reduction, the relative degrees and the full range of (5). |
| [Finding](#finding) | [v322 common box](../../claims/Yin_C_G0147_v322.md#box) | I checked (6)–(8), the analytic denominator, both rank cases and the common support lift. |
| [Finding](#finding) | [v322 common division](../../claims/Yin_C_G0147_v322.md#surface) | I checked (9)–(10), noncollision, vertical factors and zero width. |
| [Finding](#finding) | [v322 powered roots](../../claims/Yin_C_G0147_v322.md#minor) | I checked rank, fiber interpolation, the nonreduced quotient, divisibility and both norm bounds in (11)–(12). |
| [Finding](#finding) | [v322 divisor averages](../../claims/Yin_C_G0147_v322.md#fibers) | I checked the scope of (13), exceptional fibers, finite corrections and (14)–(15). |
| [Finding](#finding) | [v322 variation](../../claims/Yin_C_G0147_v322.md#levels) | I checked both conjugate resultants, multiplicities of crossings and uniformity in (16). |
| [Finding](#finding) | [v322 repeated components](../../claims/Yin_C_G0147_v322.md#resultant) | I checked (17), derivative signs, finite places and summation proving (13) and (9). |
| [Finding](#finding) | [v322 two substitutions](../../claims/Yin_C_G0147_v322.md#shortening) | I checked primitive reduction, (18), common support, the same divisor and positivity in (19). |
| [Finding](#finding) | [v322 final exponent](../../claims/Yin_C_G0147_v322.md#iteration) | I checked halving, cumulative error, the final size bound and both powers in (1). |
| [Finding](#finding) | [v322 applications](../../claims/Yin_C_G0147_v322.md#limits) | I checked the two examples and the implication for any surviving part of a padded record. |
| [Finding](#finding) | [v322 external inputs](../../claims/Yin_C_G0147_v322.md#sources) | I checked the cited editions, hypotheses, scope of inspection and degree factor. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | I compared the joint torus and projective coefficient conventions. |
| [Finding](#finding) | [C904 v285 statement](../../claims/Yin_C_G0904_v285.md#statement) | I checked (1) for the absolute polynomial height. |
| [Finding](#finding) | [C904 v276 sublevel](../../claims/Yin_C_G0904_v276.md#sublevel) | I checked the translation induction in (5) and integrability of the logarithms. |
| [Finding](#finding) | [C933 v4 weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked extension of orders, norms and the normalization of every place. |
| [Finding](#finding) | [C995 v1 statement](../../claims/Yin_C_G0995_v1.md#statement) | I distinguished the fields in the earlier degree convention. |
| [Finding](#finding) | [C995 v1 heights](../../claims/Yin_C_G0995_v1.md#heights) | I compared the one-variable estimate (9) and checked the degree conversion in v322 directly. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) for arbitrary mass at most two and every permitted row set. |
| [Finding](#finding) | [C147 v310 affinity](../../claims/Yin_C_G0147_v310.md#affinity) | I checked the kernel lattice, coset summation and change of scale. |
| [Finding](#finding) | [C147 v310 stages](../../claims/Yin_C_G0147_v310.md#stages) | I checked termination and the weighted choice including the residual mass. |
| [Finding](#finding) | [C147 v310 bounds](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the early shifts, close pairs and integrated excess. |
| [Finding](#finding) | [C147 v310 cutoff](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked truncation, nonemptiness, translation and the radius cost. |
| [Finding](#finding) | [C345 v924 correlation](../../claims/Yin_C_G0345_v924.md#correlation) | I checked the parity identity and the two mean inequalities. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked the Poisson majorization and coefficient square sums for the present complex entries. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked prefix ranks and triangular division on every selected minor. |
| [Finding](#finding) | [C904 v289 minor](../../claims/Yin_C_G0904_v289.md#minor) | I compared the full determinant transformation and checked the separate lists in v322. |
| [Finding](#finding) | [C147 v306 minor](../../claims/Yin_C_G0147_v306.md#minor) | I checked the module projection and the adaptation to the two reduced rows. |
| [Finding](#finding) | [C147 v302 fiber](../../claims/Yin_C_G0147_v302.md#fiber) | I checked the power grid identity and its averaging over embeddings. |
| [Finding](#finding) | [C147 v302 direction](../../claims/Yin_C_G0147_v302.md#direction) | I checked repeated differentiation and the new finite resultant costs. |
| [Finding](#finding) | [C147 v305 averages](../../claims/Yin_C_G0147_v305.md#averages) | I checked the signed integral and the averaging of positive and negative parts. |
| [Finding](#finding) | [C147 v305 variation](../../claims/Yin_C_G0147_v305.md#variation) | I checked the complex level count with conjugated coefficients. |
| [Finding](#finding) | [C147 v301 step](../../claims/Yin_C_G0147_v301.md#step) | I checked the integer approximation and congruences for the lift. |
| [Finding](#finding) | [C147 v303 lift](../../claims/Yin_C_G0147_v303.md#lift) | I checked the second coprime pair and halving before primitive reduction. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the record definition and normalization needed for the padded denominator. |
| [Finding](#finding) | [C147 v304 models](../../claims/Yin_C_G0147_v304.md#models) | I compared the rational order classes and the determinant-one change at infinity. |
| [Finding](#finding) | [C904 v287 simultaneous](../../claims/Yin_C_G0904_v287.md#simultaneous) | I compared the height hypothesis for zeros of each scalar combination. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive leading coefficient, all places and the absolute height. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime orders and residue norms in Section 2. |
| [Finding](#finding) | [Tag 09E8](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the degree sum for the localization at each old prime. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with the boundary convention. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for content over the polynomial ring in X. |
| [Finding](#finding) | [JT26 v1](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant product and length conventions in Section 2. |
| [Finding](#finding) | [RS17 v3](../literature/RS17/readme.md#edition) | I checked Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3. |
| [Finding](#finding) | [AD07 edition](../literature/AD07/readme.md#edition) | I checked the pagination and identity of ESI preprint 1848. |
| [Finding](#finding) | [AD07 Theorem 1.3](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the unconditional bound, all logarithms and the last degree factor. |
| [Finding](#finding) | [AD07 base field](../literature/AD07/Yin_U001.md#rational-base) | I checked the discriminant qualification and preservation of the degree over the abelian union. |
| [Finding](#finding) | [AD07 original](../../literature/pdf/AD07--ESI1848.pdf#page=4) | I read manuscript pages 3–4 and 19–23 for the stated theorem and final estimates. |
| [Finding](#finding) | [Sut21c](../../literature/pdf/Sut21c.pdf#page=4) | I checked Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 on pages 4–5. |
| [Finding](#finding) | [RS17 original](../../literature/pdf/RS17--arxiv-v3.pdf#page=1) | I checked pages 1, 3–4 and 8 for normalization, parity and inclusion. |
| [Finding](#finding) | [R2554 v1](Yin_R_G2554_v1.md#finding) | I compared the shift argument through the finite cutoff. |
| [Finding](#finding) | [R1711 v1](Yin_R_G1711_v1.md#finding) | I compared the scope of the parity and translate check. |
| [Finding](#finding) | [R2209 v1](Yin_R_G2209_v1.md#finding) | I compared the lower tail induction. |
| [Finding](#finding) | [R2210 v1](Yin_R_G2210_v1.md#finding) | I compared the normalization and truncation checks. |
| [Finding](#finding) | [R1818 v1](Yin_R_G1818_v1.md#finding) | I checked the scope of the bindings for the norm and degree formulas. |
| [Finding](#finding) | [R2840 v1](Yin_R_G2840_v1.md#finding) | I compared the quadratic base and the degree in the one-variable estimate. |
