---
author: Yin
---

# Independent review of the determinant bound with loss of power degree

<a id="finding"></a>
## Scope and finding

At 2026-12-28T08:02 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0933_v197.md#statement), equations (1) through (13), or the consequences for the common list.
I checked the entire working candidate before assessment at SHA-256 `B167344240CACDF150FD704867BC3A492B2DE6CF40DC242D29F6062E73885DD9`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in an isolated context and took no part in developing the proof.
I formed and reported my initial findings from the candidate and the necessary mathematical passages with assessment histories and earlier review findings withheld.
I then checked the applicable input decisions, review bindings and source evidence.
This finding covers the intermediate Claim and makes no Task determination.

### Powers and the simultaneous determinant

For each positive integer \(a\), every embedding on \(\mathbb Q(\alpha^a)\) extends \(r_a\) times, and integrality of both \(\alpha^a\) and its inverse gives a monic integral unit polynomial \(Q_a\).
Dividing the sum of positive log moduli first by the multiplicity and then by \(d_a\) gives \(a\mu/d\).
Its strict increase in \(a\) separates the irreducible moduli even when their degrees change.
The products of the two successive power bases give \(d\) independent columns with integer coordinates in the original power basis.
Their determinant is a nonzero integer.
The indices \(i+aj\) stay distinct up to \(j=N-1\) because \(r_a\le a\).
The selected Gram determinant therefore contains the factor \(D_N(Q_a)^{r_a}\) and the squared basis determinant.
Adding columns preserves the lower bound.
When \(r_a=a\), the basis indices exhaust \(0,\ldots,d-1\), proving equality in (2), also at \(N=d_a\).

Frobenius acts on the elementary symmetric functions of the full root list, including repetitions after powering.
Thus \((Q_p^{r_p}-P)/p\) is integral and has nonzero resultant with \(P\) by the separation above.
Evaluation gives (3) with \(p^d\), including at \(p=2\).
The stack has \(b'=dk+\sum_p d_p\le N\) rows.
Successive products of the preceding monic moduli times powers of \(X\) give a unit triangular basis change on the first \(b'\) columns.
The repeated first modulus contributes an identity block and each later multiplication block is evaluated on simple roots.
The pairwise factors involving \(P^k\) give at least \(dkL\) in the logarithm.
Cauchy–Binet gives a lower bound of \(2dkL\) for the log Gram determinant, and orthogonal projection bounds the squared volume by the product of the separate Gram determinants.
Dividing by \(d\) and applying (2) to each powered block leaves precisely \(B_{pN}/r_p\) in (4).

### Lengths and the two choices of weights

The shift and remainder determinants agree since the bottom square block of the shift columns is unit triangular and the columns have zero remainder.
In the Fourier expansion for \(P^k\), the factor \(N^{-n}\binom Nn\) is at most \(1/n!\).
The positive summand selected for the upper bound has no zero evaluation.
Sampling one point in each consecutive group keeps a given point with probability \(1/k\) and each pair from different groups with probability \(1/k^2\).
The squared distances within groups cost at most \(n(k-1)\log(2\pi/\ell)\) in logarithms by the sum of their angular spans.
Together with the sampled determinant bound this leaves
\[
 nk\log(d+\ell)+n(k-1)\log(2\pi/\ell)-\log(n!)
\]
above \(k^2\log D_{d+\ell}(P)\).
Here \(n=du=k\ell\) and \(d/\ell=k/u\le1\), giving the absolute error \(O(ku)\) after division by \(d\).
Thus the proof of (5) uses neither evenness of \(k\) nor the special prime count in C933 v178.

The nonincreasing log ratios give \(B_s\le(s/d-1)B\) for \(s\ge2d\), and adding columns gives \(B_s\le B\) for \(d\le s\le2d\).
For \(s\ge256d\) the radial comparison costs at most \(2(s-1)\mu\) before division by \(d\), since the log radii sum to zero.
For the projected polynomial the first \(d\) log ratios average at most \(B\).
Consequently \(A_{256d}\le255dB\) and \(\log E_d(P^\circ)\le B\).
The repeated-node estimate yields \(K_{256d}\le256dB\).
Using the first comparison in C933 v181 (2) at this grid proves (6) even for coincident projected roots.
There is no need to divide by \(\log 256-12\), which is negative.

The first partial sum reaching \(u/2\) is at most \(u/2+1\le u\).
Since \(\log y\sim 2T/3\), this gives \(L\gg uT\).
In (8) the powered lengths cost \(O(uTB+yu(k+u)/x)\) because \(\sum 1/r_p\le u\) on the selected set.
For \(k=u=\lfloor T\rfloor\) the largest possible radial term is \(O(x^{-1/3}T^3)\), and \(ku=O(T^2)\).
For \(k=\lfloor\epsilon x^{1/3}\rfloor\), \(u=k^2\), the last error relative to \(kuT\) before the absolute constant is \((1+k)x^{-1/3}\).
Choosing \(\epsilon\) small enough for absorption and \(\epsilon^2<c\) leaves a coefficient \(O(k^2T)\) on \(B\).
Both choices are valid eventually, with \(0<\mu\le2/x\) and no upper bound on the degree.

### Fiber volumes and removing prime factors

In (10), separating the second tensor coordinate divides the absolute determinant by \(|\det V_{d_p}(Q_p)|^r\).
The remaining Vandermonde blocks contribute the squared distances inside each fiber to the squared determinant.
Writing these as absolute distances over ordered pairs gives \(d(r-1)\) quotients.
Each first root occurs \(r-1\) times, so its modulus factors cancel globally.
Galois invariance gives equal multiplicity to every primitive \(p\)-th root.
Evaluating the cyclotomic polynomial at one gives \(p^{d(r-1)/(p-1)}\) for the full product, also correct for \(r=1\).

Projecting off the larger tensor space decreases the residual Gram matrix.
The product of the squared norms of the ordinary residuals is \(|\operatorname{disc}Q_p|D_N(Q_p)\) for every \(N\ge d_p\).
Each squared norm enters \(r\) times.
The selected Fourier rows are orthogonal with squared norm \(p\) before scaling.
The least squared diagonal scale in a fiber is \(\min(1,|z_C|)^{2(p-1)}\), so the total logarithmic loss is \(2(p-1)\mu\).
After (10), the remaining power of \(p\) has exponent \(d(p-r)/(p-1)\), and the factor \(|\det M|^2\) is at least one.
This proves (9) including full fibers.
At \(r=(p-1)/2\) the gain is at least \(\tfrac12\log p\) before the loss.
The choice \(N=2d_p\) gives \(pN/d=4p/(p-1)\le6\) for odd \(p\), so the linear ratio bound suffices.

Removing the maximal substitution preserves the measure by the root formula and \(B\) by equality in (2).
If \(r_p=p\) persisted, degree and divisibility would force another substitution.
For \(1<r_p<p\), Bézout applied to the relative norm and \(\alpha^p\) puts a nontrivial twist of \(\alpha\) in the smaller field.
Adjoining \(\zeta_p\) then recovers exactly the original field, so restriction embeds the relative Galois group into the group of order \(p-1\).
An automorphism sending \(\alpha\) to \(\zeta_p\alpha\) must act nontrivially on \(\zeta_p\), since fixing it would give the full fiber by iteration.
If the \(p\)-part of the order of \(\eta\) is \(p^j\) with \(j\ge2\), the same \(p\)-part survives in \(\sigma\eta/\eta\) since the action exponent minus one is prime to \(p\).
Multiplication by \(\zeta_p/\tau\zeta_p\) and application of \((\tau\sigma)^{-1}\) preserve that \(p\)-part.
The commutator fixes every root of unity in the splitting field, so iteration realizes every \(p\)-th twist and contradicts \(r_p<p\).

Raising the \(r_p\) twists to a power coprime to \(p\) keeps them distinct.
The tower law therefore gives \(r_a\ge\prod_{p\mid a}(p-1)\) for any selected subset of primes with \(r_p=p-1\).
The log of the upper bound for \(a/r_a\) is \(O(1/\log y)\) uniformly over subsets, including the empty one.
Since \(a\) is squarefree, a new collision for a selected \(p\) would require a quotient of order divisible by \(p^2\).
Thus the selected primes contribute weight one apiece for \(Q_a\).
Its measure is at most \(2/x\) eventually and its determinant satisfies (12), so (7) applies with the original \(x\) and interval.
Splitting the stronger hypothesis between its two classes loses at most a factor two in the count.

### Sieve and the quotient

I accepted the Siegel–Walfisz estimate at the recorded statement depth of Kedlaya's spring 2007 lecture, Theorem 4 on page 3.
The two endpoint errors are uniform in the reduced class, and the Chinese remainder theorem gives one such class modulo \(4m\) with \(\varphi(4m)=2\prod_{q\mid m}(q-1)\).
This gives (13) and the modulus-one estimate supplies the prime count used above.
Ford's grouping on page 16 is methodological attribution.
The lower bound follows from the local argument.

Partial summation bounds the group sum of \(1/(q-1)\) by an absolute constant because \(\int_{\sqrt v}^v dt/(t\log t)=\log 2\) for \(v>1\).
For \(n_j>0\) the even truncation is \(\binom{n_j-1}{m_j}\), at most \(\binom{n_j}{m_j+1}\), and at zero the truncation is exact.
The nonnegative upper approximations therefore allow the telescoping lower bound.
Under independence the relative correction is bounded by the sum of the factorial tails divided by the respective \(V_j\), which are uniformly bounded below.
Choosing \(M\) once makes this sum at most one half.
Every squarefree modulus occurs at most once in the expansion since a correction has exactly one group over its truncation.
The finite constant \(D=\sum_{j\ge0}(m_j+1)2^{-j}\) bounds all moduli by \(z^D\).
Taking fixed \(A>3D+3\) makes the total absolute error negligible even after the loss \((\log z)^C\).

For each surviving prime, \(v_2(p-1)=1\).
The complementary divisor \((p-1)/r_p\) is one, two, or larger than \(z\).
The second case gives (1) directly from a single fiber.
In the remaining cases at least half the primes either give full weight after taking their product as exponent or give total weight \(\gg T^2/(\log T)^C\) before that step.
Both bounds eventually exceed \(T\), completing the uniform conclusion.

On the cyclic quotient the periodic part contributes zero measure and the integral automorphism has unit determinant in absolute value.
The cost bound gives \(0<\mu\le\tfrac12\log(1+h)\), and (5) of C958 v1 gives \(N\ge2r\) eventually.
The first \(r\) orbit vectors give the power basis, and adjoining the same periodic basis cancels \(\delta\) from every normalized minor, irrespective of signs or lattice index.
Thus \(2\log\Delta\ge r(B(P)-\log4)\), with \(d=r\) in the determinant estimates.
Both stated lower bounds follow since their scales diverge.
The comparison with C933 v181 uses \(B(P)=G+2\mu\) and the prime count when all powers preserve degree.
The old class-product descent can change the columns in a nontrivial collision.
The extra term from a single prime in (9) is at most \(\log p\), and the sieve lower bound on weight in the small-degree case can fall short of the second threshold in (7).
The present estimate supplies no upper bound for the unrestricted reversal construction and makes no corresponding deduction for reducible quotients.

### Evidence and limits

I checked the selected prior findings for the [shift and sampling arguments](Yin_R_G2303_v1.md#finding), [length comparison](Yin_R_G2306_v1.md#finding) and [common list](Yin_R_G2452_v1.md#finding).
Their recorded hashes agree with the corresponding mathematical bodies through the final sentence before assessment, retaining one final newline.
I also checked the applicable findings for [class products](Yin_R_G0562_v61.md#four-exterior-radii), [relative norms](Yin_R_G0562_v866.md#finding) and [Frobenius](Yin_R_G1126_v1.md#finding).
I used the established comparison in C933 v181 at its checked scope without reauditing the underlying arc and grid lemmas of C917 v80.
I used the retained source inspections and did not recheck original source proofs or obtain an effective threshold.
I checked the mathematical comparisons in the origin, leaving development history and administrative authority outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v197.md#origin) | Comparison with the previous minor bound and the change of columns under class products. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v197.md#statement) | All shrinking sequences of irreducible units and the stronger hypothesis for fixed positive c after maximal substitution. |
| [Finding](#finding) | [Power bases](../../claims/Yin_C_G0933_v197.md#powers) | Every positive exponent, the entire range of N in (2), and equality for a full fiber. |
| [Finding](#finding) | [Simultaneous remainders](../../claims/Yin_C_G0933_v197.md#arithmetic) | Full-list congruence, unequal block sizes, the resultant lower bound and both weights in (3) and (4). |
| [Finding](#finding) | [Length bounds](../../claims/Yin_C_G0933_v197.md#lengths) | All permitted multiples u of k in (5) and all lengths at least the degree in (6). |
| [Finding](#finding) | [Weighted interval](../../claims/Yin_C_G0933_v197.md#weights) | Selection of a subset, both parameter choices and uniform absorption in (7) and (8). |
| [Finding](#finding) | [Fiber volume](../../claims/Yin_C_G0933_v197.md#fibers) | Discriminants, Galois multiplicities, projection direction, radial loss and the half-degree case in (9) and (10). |
| [Finding](#finding) | [Removal of collisions](../../claims/Yin_C_G0933_v197.md#stripping) | Maximal substitution, divisibility, exclusion of a second prime power, arbitrary subsets in (11) and (12), and the stronger bound. |
| [Finding](#finding) | [Prime count](../../claims/Yin_C_G0933_v197.md#sieve) | The uniform absolute error in (13), group truncation, independent expectation and accumulated error. |
| [Finding](#finding) | [Uniform estimate](../../claims/Yin_C_G0933_v197.md#uniform) | All three complementary divisor cases and restoration of the original determinant in (1). |
| [Finding](#finding) | [Minor bounds](../../claims/Yin_C_G0933_v197.md#minors) | The irreducible quotient, both rates as h tends to zero and the limits of the deductions. |
| [Finding](#finding) | [C345 v61](../../claims/Yin_C_G0345_v61.md#fibers) | Measure and change of degree for nontrivial torsion classes in the earlier reciprocal setting. |
| [Finding](#finding) | [C345 v726](../../claims/Yin_C_G0345_v726.md#primes) | Relative norm and Bézout argument over the rational base for a proper nontrivial prime fiber. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) at base exponent one on the full powered list. |
| [Finding](#finding) | [C933 v178 shift identity](../../claims/Yin_C_G0933_v178.md#inputs) | Monic complex polynomials, arbitrary multiplicities and the empty determinant. |
| [Finding](#finding) | [C933 v178 resultants](../../claims/Yin_C_G0933_v178.md#powers) | Triangular basis in (5) with repeated first modulus and simple later moduli. |
| [Finding](#finding) | [C933 v178 sampling](../../claims/Yin_C_G0933_v178.md#sample) | Equations (6) through (8) and the factorial estimate before substituting the original lengths. |
| [Finding](#finding) | [C933 v181 comparisons](../../claims/Yin_C_G0933_v181.md#statement) | Finite hypotheses of (1) and (2) and the separate degree-preserving comparison in (7). |
| [Finding](#finding) | [C933 v181 ratios](../../claims/Yin_C_G0933_v181.md#shifts) | Nonincreasing prediction minima in (9) and the average at twice the degree. |
| [Finding](#finding) | [C933 v181 radii](../../claims/Yin_C_G0933_v181.md#radii) | Both radial comparisons with total log measure and unit constant modulus. |
| [Finding](#finding) | [C933 v181 grid](../../claims/Yin_C_G0933_v181.md#grid) | One assignment of the projected labels and the common volume factor. |
| [Finding](#finding) | [C933 v181 row estimates](../../claims/Yin_C_G0933_v181.md#rows) | Cancellation at fixed grid and arbitrary comparison length in (11) and (12). |
| [Finding](#finding) | [C933 v181 repeated nodes](../../claims/Yin_C_G0933_v181.md#repeats) | The arc estimate (13) at 256 times the degree and continuity for coincident projected labels. |
| [Finding](#finding) | [C958 v1 earlier bounds](../../claims/Yin_C_G0958_v1.md#records) | Earlier power-degree hypothesis and order of growth in (11). |
| [Finding](#finding) | [C958 v1 cost](../../claims/Yin_C_G0958_v1.md#statement) | Normalization of h and inequality (2) for the full characteristic polynomial. |
| [Finding](#finding) | [C958 v1 exterior powers](../../claims/Yin_C_G0958_v1.md#bound) | Singular value bound and product of exterior eigenvalues. |
| [Finding](#finding) | [C958 v1 common list](../../claims/Yin_C_G0958_v1.md#columns) | Signed occurrences, periodic part, integral quotient and orbit coordinates. |
| [Finding](#finding) | [C958 v1 chain length](../../claims/Yin_C_G0958_v1.md#length) | Equation (5) and eventual availability of twice the quotient dimension. |
| [Finding](#finding) | [C958 v1 normalization](../../claims/Yin_C_G0958_v1.md#minors) | Determinant ratio for any selection of orbit columns in the quotient basis. |
| [Finding](#finding) | [C958 v1 reversals](../../claims/Yin_C_G0958_v1.md#chain) | Unrestricted reversal construction and absence of an imposed bound on its minors. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms and the monic root formula with multiplicity. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Absolute monic resultant by evaluation. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at statement depth for modulus one and the reduced classes modulo four times an odd squarefree number. |
| [Finding](#finding) | [For23](../literature/For23/readme.md#sieve) | Separate truncation in groups on page 16 as attribution only. |
