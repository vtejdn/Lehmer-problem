---
author: Yin
---

# Independent review of the minimum number of shifts for widely separated exponents

<a id="finding"></a>
## Rows selected by rank at the rounding scale

At 2026-12-29T21:35 UTC I found the full statement and proof of [C988 v3](../../claims/Yin_C_G0988_v3.md#statement) valid at SHA-256 `24D6840DEC678B92D6901070AF616E84B1664F416A19C05A6D0FE648B2A7D786`.
I worked as an isolated Codex reviewer for Sheng Yin and had no part in developing the argument.
I formed and reported my first findings from the unassessed candidate and the necessary mathematical passages of its inputs before consulting their assessments, earlier reviews or source records.
I received no draft, development discussion, author defense or prior verdict on this candidate.
The strategy and Task links identify the setting only.
This review covers the intermediate claim and its comparisons, without auditing development history or Task completion.

### Height, pole and order of choices

Both original constant coefficients equal one, the quotient is proper and reduced, and the displayed matrix has determinant one and gives the stated real rows.
On \([0,1]\) the sum of the powers increases strictly from zero to \(N\).
At a root of \(1-F\) of the smallest possible modulus, equality in the triangle inequality forces every summand to be positive real, including the first power.
The resulting pole is simple, lies strictly inside the circle and cannot share its \(k\)-th power with a different pole for any integer \(k\ge1\).

The boundary logarithm is continuous and even, and its correction \(h_B\) has mean between zero and \(N/b^2\) by orthogonality.
Thus \(e^{4H}=a^2N\exp(4\int h_B\,d\nu)\) and \(D\asymp_A N\) uniformly in \(a,B\).
For prescribed \(D\), the choice \(N=\lfloor D/(100A)\rfloor\) gives \(64e^{1/16}N<D/A<144N\) for large \(D\).
Continuity supplies \(a\) after \(B\) without any monotonicity assumption.

### Coefficients and phases

The analytic Poisson construction for real rows applies before any use of integrality.
Here \(O=\sqrt b\exp V(h_B)\) is zero-free, and radial Parseval for the two bounded quotients gives total mass at most two.
For nonnegative data the two analytic exponents \(V\) take values in the closed right half-plane.
The derivative of the negative exponential has modulus at most one throughout the joining segment.
Orthogonality on increasing radii bounds the squared coefficient norm of the difference of the two exponentials by four times the squared \(L^2\) distance of the data.
Convolution with the \(N\) distinct powers then costs at most \(2\sqrt N\epsilon\) per coefficient at uniform error \(\epsilon\).

The function of \(y\) used in the approximation is continuous even at zero.
For fixed \(N,a\), splitting the binomial expectation at distance \(\delta>0\) from its mean costs at most the modulus of continuity at \(\delta\) plus \(2\|h\|_\infty/(4m\delta^2)\).
The polynomial is nonnegative, so the same replacement estimate applies after specialization.
For any finite list of nonzero exponent differences, the highest nonzero coordinate determines the sign of the specialized difference for all sufficiently large \(B\).
Apply this first to the frequencies of \(p\), then to the differences from each requested frequency in a fixed truncation of the exponential.
The uniform truncation error bounds the error in every Fourier coefficient both before and after specialization.
This justifies (4) without interchanging an uncontrolled infinite sum and the limit.

In a sum of positive frequencies reaching \(e_i-e_j\) with \(j<i\), a largest occupied coordinate above \(i\) would have positive sum.
At coordinate \(i\) all entries are therefore nonnegative and exactly one equals one.
Factoring the exponential gives the coefficient from \(-2X_i p_{i,1}\exp(-V_{<i})\), with the factor \(X_j\) in (5) selecting the required negative coordinate.
The case \(i=1\) has no cross term.
The real part of \(V_{<i}\) is a nonnegative conditional mean.
Removing \(X_i\) changes the logarithmic cutoff by at most \(1/b\) and removes its first Fourier mode.
Thus the sum of the cross terms in (4) has modulus at most \(2\sqrt{i-1}(1/b+\epsilon)\).
The mean of \(p\) is at most \(a^{-2}+\epsilon\).
Letting \(B\) tend to infinity before sending \(\epsilon\) to zero leaves the common lower bound \(e^{-1/64}-1/4>1/2\).
The \(2\sqrt N\) Lipschitz bound in \(\log a\) gives a finite net for each fixed \(N\), independently of \(B\).
Taking the largest threshold over that net and the \(N\) indices proves (3) after division by \(b\) and squaring.

### Incidences and the kernel

The identity columns force precisely their own rows to supply their pivots.
Among exterior rows, dependence on earlier rows can use no identity row with nonzero coefficient.
Thus the retained exterior rows form a basis for the projected multiplication matrix.
Each tree path closed by one edge uses at most \((N+1)s<B\) signed steps in the restricted size range.
Successive reduction modulo \(B\) forces every coordinate of the discrepancy to vanish.
Within each component the scalar products recover differences, and the components can be translated apart including every target vertex.
Since each source already has a target for every direction, this introduces no extra incidence.
The ordering of the rows remains the original one.

Doubling the \(i\)-th monomial scales occupied entries by \(2^{x_i}2^{-y_i}\), preserving the same row basis \(J\).
On \(V\) the changed matrix tests only the exterior coefficients of \(X_i f\), so keeping \(X_i f\) inside \(U\) costs at most \(r_i\) dimensions.
Once this holds, the original basis tests membership in \(V\) through coefficients of \(Tf\) at \(x-e_i\).
These vanish off \(E\), leaving at most another \(r_i\) conditions.
Multiplication by \(X_i\) identifies the resulting subspace with \(X_iV\cap V\).
Hence the dimension gained on adjoining \(X_iV\) is at most \(2r_i\).

Finite elimination gives \(s-r\) leading exponents, and translation invariance puts their union with their shift among the leading exponents of the sum.
The last point of every nonempty coordinate fiber supplies a distinct new exponent.
For \(r<s\), the uniform law on \(W\) has entropy \(\log(s-r)\).
In the chain rule for the projections, each full conditional entropy occurs in \(N-1\) lower bounds because dropping conditioning can only increase entropy.
Each projected entropy is at most the logarithm of its support size.
Taking arithmetic and geometric means now gives
\[
 N(s-r)^{1-1/N}\le\sum_i |W_{\hat i}|\le 2\sum_i r_i=2\sum_{x\in J}d_x .
\]

### Size and box estimates

Each selected exterior row has at least one incident generator, with distinct incident generators contributing separate weights in the original coordinates.
By (3) and \(e^{4H}\ge a^2N\), each contributes at least \(A/4\) after multiplication by \(D\).
The hypothesis \(\log(1+A/4)\ge2C\) gives \(r\le s/2\), including equality.
The chord bound on \([0,N]\) and (6) yield \(s^{1/N}\ge\log(1+AN/4)/(4C)\).
Since \(A,C\) are fixed before \(N\), taking logarithms proves the lower estimate in (1).

For each \(i\), choose a term of a nonzero kernel element \(f\) with maximal \(i\)-th coordinate.
Only multiplication by \(X_i\) attains the next coordinate value, so that shifted term survives in \(Tf\).
Its target lies in \(E\), so the corresponding original difference is \(g_i\).
If \(n<N\), clearing a nonzero maximal minor of rank \(k\) gives a relation with coefficients bounded by \(k!(2R)^k\le(2nR)^n\).
The vectors cannot all vanish since their scalar products are positive.
For cost at most \(2N\log N\) the coefficient bound is at most \(N^{2N}<B\), impossible by successive reduction.
For \(n\ge N\), counting at most \((3R)^n\) vectors gives the additional \(N\log(2N/3)\) in (2).
The discarded cost range already suffices since \(\log\log D=o(\log N)\).
For \(s>N^{3N}\) counting alone covers both lower bounds, with loss at most \(\log(3/2)\) when \(n=1\).

The next simplex still projects injectively once \(B>m+1\), a threshold attainable uniformly since \(D=O_A(N)\).
Only the top layer contributes to exterior rank before deletion, a fraction \(N/(m+N)\) of the columns.
For a fixed coordinate the deleted fraction is at most \((m/(m+N))^{R_0+1}\) by the binomial ratio, also when the deletion is empty.
The union bound costs at most \(N^{-3}\) by \(1-u\le e^{-u}\).
Deleting columns cannot increase the old exterior rank, and each deleted position adds at most one row.
The top layer costs at most \(C/4\) per original shift and the deleted fraction costs \(o(1)\), leaving the bound \(C\) after division by \(1-\eta\).
The origin survives.
The binomial bound and \(R_0=O_{A,C}((\log D)^2)\) give the asserted upper bounds, so both minima have nonempty feasible sets.

### Comparisons and sources

The adapted integral basis changes each column pair invertibly, preserving the prefix ranks.
For the given real matrix the rounding logarithm in C147 v310 has \(D=128K_0^2 e^{4H}\).
The example concerns the exterior logarithmic sum at the stated fixed \(A,C\), without claiming necessity for every method of obtaining a collision.
The estimate for arbitrary masses in v310 applies to this mass and to the at most \(2s\) retained rows.
Taking \(\tau=c_C/D\) with \(c_C>0\) sufficiently small gives the comparison for each fixed \(C\) by \(\log(1+t)\le t\).
The Gaussian overlap argument uses the parity decomposition and Cauchy–Schwarz for the translate inequality, then lattice inclusion to change scale.
Its bound on the integrated excess includes the residual batch, and truncation preserves a positive integral of the cardinality.
The earlier lower bound in C988 v1 tests all short lists, and the example in v2 has \(H\asymp_C D^2\) and actual pivots \(0,1\) for the singleton.
In v2 the sign reversal uses the positive quadratic remainder for the increment, and the convolution needs only the Fejér multiplier on the indicated finite range.
The generator examples in C147 v293 minimize over presentations allowing a common multiplier.
None of these comparisons identifies the optimal general cost for the actual rows.

The mathematical texts preceding the assessments of C988 v1 and v2 and C147 v293 and v310 match the digests in R2752, R2754, R2523 and R2554 respectively.
I checked those findings at the comparison scopes below.
The current text before the assessment of C147 v199 did not reproduce the digest in R1473.
I verified the current analytic denominator directly and used no inference of byte identity from that review.

The recorded inspection of Enc26, revision 56911, identifies the Bernstein approximation on \([0,1]\).
I checked Madiman, Marcus and Tetali, arXiv:0901.0055v3, pages 2, 8 and 15, for the projection convention, the fractional covering condition and Corollary 3.4.
Taking the finite coordinate ranges of \(W\) and weight \(1/(N-1)\) on each projection omitting one coordinate gives precisely the product bound proved above.
Both references give attribution for steps proved locally.
I found no unresolved mathematical or source premise for this claim.
I did not re-audit the general external proofs, the full upstream chains of the comparison examples or historical priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0988_v3.md#origin) | The actual rows, earlier height comparison and the role of the pole. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0988_v3.md#statement) | All hypotheses, both minima in (1)–(2), uniformity, prescribed scale, pole and comparison with presentations. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0988_v3.md#coefficients) | Height, analytic stability, specialization, phases in (4)–(5) and uniform (3). |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0988_v3.md#lift) | Large sets, prefix ranks, component translations and preservation of every incidence. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0988_v3.md#kernel) | Diagonal scaling, both restrictions, leading exponents, entropy and (6). |
| [Finding](#finding) | [Lower bounds](../../claims/Yin_C_G0988_v3.md#lower) | Rank fraction, chord estimate, generator differences, minor bound and counting. |
| [Finding](#finding) | [Simplex](../../claims/Yin_C_G0988_v3.md#simplex) | Injectivity, exterior rank before and after deletion, entropy cost, size, radius and final comparisons. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real Poisson majorant, positive normalization and radial energy before integer separation. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison for the logarithmic cost of an integer variable. |
| [Finding](#finding) | [Presentation cost](../../claims/Yin_C_G0147_v293.md#cost) | Common translated boxes and minima over integer presentations. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0147_v293.md#transfer) | Bounded relations, lifted terms and the scope of the generator minimum. |
| [Finding](#finding) | [Family](../../claims/Yin_C_G0147_v293.md#family) | Full variation in the lifted variables and the minimizing multiplier. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0147_v293.md#upper) | Real determinant-one setting and the meaning of the common multiplier. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0147_v293.md#digits) | Unimodular change of the integer rows and the same analytic mass. |
| [Finding](#finding) | [Row selection](../../claims/Yin_C_G0147_v293.md#rows) | Prefix ranks, row count and rounded second moment. |
| [Finding](#finding) | [Generator comparison](../../claims/Yin_C_G0147_v293.md#sharp) | Varying matrix and generator count for the quotient after multiplication. |
| [Finding](#finding) | [Shift set](../../claims/Yin_C_G0147_v310.md#shifts) | Universal short-list estimate (2), total mass and quadratic box cost. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0147_v310.md#affinity) | Gaussian fibers, inclusion and scale inequality for the upper comparison. |
| [Finding](#finding) | [Stages](../../claims/Yin_C_G0147_v310.md#stages) | Removed masses, common stage and residual batch. |
| [Finding](#finding) | [Excess](../../claims/Yin_C_G0147_v310.md#bounds) | Early contributions, close pairs and integrated excess. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0147_v310.md#cutoff) | Gaussian tail, nonempty intersection and translation. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v310.md#rounding) | Exact coefficient of the logarithmic weight and ordering of the digit choice. |
| [Finding](#finding) | [Arbitrary masses](../../claims/Yin_C_G0988_v1.md#statement) | Scope and quantifiers of the quadratic lower bound for all short lists. |
| [Finding](#finding) | [Walk](../../claims/Yin_C_G0988_v1.md#walk) | Finite time, injective range and maximum atom bound in the comparison. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0988_v1.md#energy) | Energy and exterior mass estimates (4)–(5). |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0988_v1.md#boundary) | Small boundary case and persistence in (6)–(7). |
| [Finding](#finding) | [Probability](../../claims/Yin_C_G0988_v1.md#mass) | Both boundary cases, truncation, translation and normalization. |
| [Finding](#finding) | [Actual rows](../../claims/Yin_C_G0988_v2.md#statement) | Definitions of mass, height, rank selection and the two tests. |
| [Finding](#finding) | [Bounded polynomial](../../claims/Yin_C_G0988_v2.md#example) | Earlier example at the larger height and its singleton conclusion. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0988_v2.md#signs) | Finite sign reversal, convolution and coefficient support in that example. |
| [Finding](#finding) | [Integral pair](../../claims/Yin_C_G0988_v2.md#integral) | Constant denominator, height and actual singleton pivots. |
| [Finding](#finding) | [Bernstein approximation](../literature/Enc26/readme.md#uniform) | Recorded identification of the binomial mean and uniform convergence for continuous data. |
| [Finding](#finding) | [Projection inequality](../literature/MMT12/readme.md#projections) | Corollary 3.4 in v3 with the fractional cover omitting one coordinate at a time. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0345_v924.md#correlation) | The two Gaussian sums over congruent pairs and the translate inequality used in the upper comparison. |
| [Finding](#finding) | [Gaussian translates](../literature/RS17/readme.md#edition) | Recorded v3 normalization and scope of the inclusion and translate estimates. |
| [Finding](#finding) | [Sign reversal](../literature/Naz97/readme.md#signs) | Orientation of the quadratic remainder in the earlier example. |
| [Finding](#finding) | [Fejér kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Recorded multiplier formula only, without an approximation rate. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Historical scope of the analytic denominator and the digest limitation. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Independent coverage of the generator example, adapted rows and rank selection. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Independent coverage of the shift estimate and the logarithmic rounding comparison. |
| [Finding](#finding) | [R2752](Yin_R_G2752_v1.md#finding) | Independent coverage of the probability and the uniform short-list lower bound. |
| [Finding](#finding) | [R2754](Yin_R_G2754_v1.md#finding) | Independent coverage of the two tests, the bounded example and its actual rows. |
