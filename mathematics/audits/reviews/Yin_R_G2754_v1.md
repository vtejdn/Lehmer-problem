---
author: Yin
---

# Independent review of the rows retained in rounding a quotient

<a id="finding"></a>
## The rank estimates and the two tests for a shift set

At 2026-12-29T21:03 UTC I found the full statement and argument of [C988 v2](../../claims/Yin_C_G0988_v2.md#statement) valid at SHA-256 `EEFC2E8124DF217BBDAA353559078C593227F6C8439E674EAD0A3696183451B7`.
I worked as an isolated Codex reviewer for Sheng Yin and had no part in developing the proof.
I reported my first findings from the unassessed candidate before consulting the cited inputs, their decisions and review evidence or the source notes.
I received no draft, development discussion, author defense or earlier verdict on this candidate.
This review covers the intermediate claim, including (1)–(4) and the comparisons in its introduction.
The Task and strategy links identify the setting only.

### The row set and its scale

For a nonconstant quotient of integer polynomials the homogeneous Vandermonde product in C147 v293 is nonzero and integral, so its logarithmic integral gives \(H\ge0\) on letting the matrix size tend to infinity.
The Poisson majorant in C147 v199 uses only real coefficients before the integer separation step.
Common circle zeros cause only integrable logarithmic singularities, so the boundary modulus holds almost everywhere.
The disk bounds give \(\sum w\le2\) by radial Parseval.
The first nonzero coefficient in a column shifted by \(s\) occurs at \(s\) for at least one member of each pair.
Thus every \(s\in S\) increases rank, and an invertible change in each column pair preserves all prefix ranks.
In C147 v310 the exterior logarithm has \(D=128K_0^2 e^{4H}\) for the real pair.
Its uniform entropy bound permits the later choice of the absolute digit constant \(K_0\).
C986 v31 uses that presentation separately for the two sections.

### Intervals, minors and support

For fixed \(y>0\) the fraction of shifts landing in the second block is the triangular weight in (1).
The lengths above or equal to \(y\) contribute at most two by geometric summation and at most one smaller length contributes, while \(y=0\) contributes nothing.
Nonnegativity permits infinite sums.
After the second block at most \(K-m_K\) pivots remain, each costing at most \(\log(1+2D)\).
Averaging over the specified \(\alpha D\) or more lengths gives \(6/\alpha+B\) under the stated size and rank restrictions.

For \(m=m_K>0\), restricting to a nonsingular set of columns preserves every earlier row relation.
Division by \(O\) therefore acts on the selected rows by a triangular matrix with diagonal \(e^{-H}\).
The reduced lattice basis in C147 v293 has area one and projection at most half the shorter length, giving \(l_1l_2\le2/\sqrt3\).
Nonnegativity of the logarithmic Mahler measures of the integer polynomials in (6) gives \(l_i\ge e^{-H}/\sqrt2\).
Consequently removing \(K-m\) columns raises the possible product of length divisors by at most \((\sqrt2e^H)^{K-m}\).
The normalized squared row norms are at most \(2v_x\), and the first \(K\) are at most four.
Squaring the minor bound and applying Hadamard gives exponent \(-2(K+m)H-2(K-m)H=-4KH\) and denominator \((4/3)^K2^{K-m}4^K2^m=(32/3)^K\).
The selected \(m\) masses sum to at most \(Kb_K\), giving (2) by arithmetic and geometric means.
With all columns present the determinant-one change gives squared norms \(v_x\) directly and the sharper bound \(b_K\ge e^{-4H}/2\).
For the near-full condition the extra exponent \(4H(K/m-1)\) is at most two, so (1) gives both stated counts even at \(H=0\).
No positive minor estimate is needed for \(m=0\).

Taking differences removes the support translation because \(0\in\Lambda\).
The interval cover in each coordinate survives projection even with repeated representations, so multiplying the \(k\) successive growth ratios gives at most \(2^n\).
Since \(S+\Lambda\) lies in the enlarged translate, the selected ratio bounds the number of retained rows outside \(S\) by \(O(n|S|/k)\).
With \(k=\lceil n\log(1+2D)\rceil\) this pays for the maximal row cost and gives radius \(2jR<4kR\).
For arbitrary row lists the same argument requires the mass support condition.
When \(O\) is constant, each nonzero coefficient vector has an independent partner with integral nonzero determinant and norm at most \(\sqrt2e^H\).
This gives \(|\Lambda|\le4e^{4H}\), hence the claimed box cost at \(D\ge e^{4H}\).
Increasing \(k\) by a fixed factor depending on \(C\) also permits any prescribed positive cost per shift in this support argument.

### The example and its quantifiers

C988 v1 supplies (1) for every sufficiently large real \(Q\), with \(0<\epsilon<1\), for all finite nonempty integer sets simultaneously.
I checked the Poisson tail and injectivity bounds, the energy identities and the passage to the finite probability.
In particular \(E_S\le s/3\), and subtracting the low-value and two time tails leaves at least \(s/10\) on the exterior set in (6) of v1.
The exceptional fraction \(\eta/a^2=2^{-18}\) leaves more than \(\delta s\) persistent points out of at least \(s/400\).
Truncation loses less than \(1/(2Q)\) and the added atom bounds the loss under translation.
The resulting support bound permits \(\log q\asymp Q^2\) by enlarging \(q\) as needed.

The cosine sum has second moment at most one even with the constant mode.
On \(|X|\le2\) the reversal moves \(X\) by at most two, so the positive quadratic remainder in the increment is at least \(2b_j^2 17^{-3/2}\cos^2(j\theta)\).
The integral of the squared cosine over the complement is at most \(1/4\), leaving at least \(1/4\) on \(|X|\le2\).
Maximality gives the stated pairing for positive \(b_j\), and a zero \(b_j\) needs no division.
Evenness identifies the pairing with a real Fourier coefficient.
The multiplier at \(|j|\le q\) is at least \(1/2\), and the extra factor \(1/2\) gives the claimed constant after shifting the frequencies to \([2,4q]\).
Rounding at most \(4q-1\) coefficients outwards and adding \(z\) costs at most \(4q/P\), preserves the lower bounds and keeps the modulus below one.
Thus \(P=16L\) gives the constant outer function and height \(\log P\).

The mass at \(L\) covers \((S+L)\setminus S\), which has the same size as \((S-L)\setminus S\).
Hence at least half the exterior count survives, and truncating to \(2|S|\) still leaves more than \(\epsilon |S|/2\) points.
For each fixed \(C>0\), choosing \(J\) first gives \(Q=c_0D/(2J)\asymp_C D\) and a cost above \(C|S|\) whenever \(\log|S|\le cQ^2\).
The actual pivots for one shift are \(0,1\), with exterior mass \(P^{-2}\).
This proves (4) at \(H\asymp_C D^2\) and leaves the rounding regime \(D\asymp e^{4H}\) distinct.

### Source coverage and limits

I checked the sign argument against pages 6–7 of the retained English manuscript of Nazarov.
The first display on page 7 prints a plus for the quadratic term in the original value minus the perturbed value, which requires a minus.
The local calculation takes the opposite increment and uses the correct sign.
I checked the Fejér normalization against the retained text of Tao's Proposition 9 with \(t=\theta/(2\pi)\) and \(R=2q\).
The finite calculation uses neither the general coefficient theorem nor a Lipschitz approximation rate.
The attributions suffice at this scope.
I did not check the published translation against the manuscript or audit either external work in full.

The mathematical texts preceding the assessments of C988 v1 and C147 v293 and v310 match the hashes in R2752, R2523 and R2554 respectively.
I checked their relevant review scopes after my initial findings.
For C147 v199 I checked the current denominator argument directly.
I could not reproduce the earlier whole-file hash in R1473 from the text before its assessment.
I found no unresolved premise for v2.
I did not repeat the construction of the general shift set in C147 v310 or review Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0988_v2.md#origin) | Comparison of arbitrary lists with the lists in the two presentations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0988_v2.md#statement) | Integral pairs, real matrix, height, analytic mass, prefix ranks, both tests and all three conclusions. |
| [Finding](#finding) | [Intervals](../../claims/Yin_C_G0988_v2.md#intervals) | Triangular weights, separated lengths, (1) and the conditional averaging bound. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0988_v2.md#determinant) | Minor, normalization, (2), full rank and both counting bounds. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0988_v2.md#support) | Projected boxes, retained rows, mass support, constant denominator and cost in (3). |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0988_v2.md#example) | Quantifiers, height scale and both assertions of (4). |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0988_v2.md#signs) | Maximization, real coefficients, lower bounds, frequency range and uniform norm. |
| [Finding](#finding) | [Integral pair](../../claims/Yin_C_G0988_v2.md#integral) | Rounding, exterior count, choice of parameters and actual pivots. |
| [Finding](#finding) | [Arbitrary masses](../../claims/Yin_C_G0988_v1.md#statement) | Real parameter, common finite probability, support size and uniform lower bound (1). |
| [Finding](#finding) | [Walk](../../claims/Yin_C_G0988_v1.md#walk) | Finite time, injectivity, atom bounds and tails. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0988_v1.md#energy) | Differentiation, symmetry and bounds (4)–(5). |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0988_v1.md#boundary) | Clipping, time tails, persistence and exterior count. |
| [Finding](#finding) | [Probability](../../claims/Yin_C_G0988_v1.md#mass) | Both boundary cases, truncation, translation and normalization. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0986_v31.md#rows) | Separate applications of the presentation to two pairs. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0147_v293.md#upper) | Nonconstant quotient, determinant one and nonnegative height. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real Poisson construction, value at zero and energy before integer separation. |
| [Finding](#finding) | [Adapted basis](../../claims/Yin_C_G0147_v293.md#digits) | Unimodularity, length bounds in (6) and analytic mass. |
| [Finding](#finding) | [Row selection](../../claims/Yin_C_G0147_v293.md#rows) | Rank selection, second moments and entropy cost. |
| [Finding](#finding) | [Shift estimate](../../claims/Yin_C_G0147_v310.md#shifts) | Scope of (2) in the entropy comparison. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v310.md#rounding) | Exact logarithmic scale, uniform constants and the choice of digit size. |
| [Finding](#finding) | [Box comparison](../../claims/Yin_C_G0147_v203.md#shifts) | Two translates per coordinate before projection. |
| [Finding](#finding) | [Nazarov edition](../literature/Naz97/readme.md#edition) | Identity and limits of the English manuscript used. |
| [Finding](#finding) | [Nazarov signs](../literature/Naz97/readme.md#signs) | Maximization and Taylor sign on pages 6–7. |
| [Finding](#finding) | [Fejér kernel](../literature/Tao10/Yin_U001.md#fejer-rate) | Kernel and multiplier in the proof of Proposition 9. |
| [Finding](#finding) | [R2752](Yin_R_G2752_v1.md#finding) | Prior coverage of the lower bound and finite probability in v1. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Prior coverage of the height, basis, analytic denominator and row selection. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Prior coverage of the shift estimate and entropy comparison. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Recorded denominator scope only, with the current argument rechecked directly. |
