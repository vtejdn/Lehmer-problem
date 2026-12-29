---
author: Yin
---

# Independent review of the finite rank test in C986 v26

<a id="finding"></a>
## Rank detection and the shrinking sequence

At 2026-12-29T20:05 UTC I reviewed the full statement and argument of C986 v26 for Sheng Yin in a separate agent context with no role in developing the proof.
The inspected file had SHA-256 `1064B94B4077639C154FEA5A1D5E6294F94CBBD02E0970442C71252A93755563`.
I formed and reported my initial findings from that text before consulting any assessments or earlier findings, then checked the mathematical inputs and retained source evidence.
At 2026-12-29T20:07 UTC I confirmed the selected decisions of C986 v24 and v25 and the applicable bindings of R2742 and R2743.
Both mathematical texts before the appended assessments match the hashes in those findings.
I found no gap or outstanding premise in the test or its stated application.

### Input data and the short multiple

The unit triangular minor in the first \(d\) coordinates makes the shifts of \(P\) a primitive system.
Unimodular completion and duality give equal covolumes for their span lattice and the integral recurrence lattice.
At length \(2d\) the evaluation determinant retains the factor \(\delta^{-d/2}\) in the volume bound, giving at most \(e^{(2d-1)\mu}(2d/\delta)^{d/2}\le u^d\).
The roots are distinct and the nonzero integral discriminant gives \(\delta\ge1\).

Discrete orthogonality preserves the norm of the real coefficient input after scaling by \(1/\sqrt m\) and splitting each value into two real coordinates.
Rounding increases the absolute value in the chosen units by at most a factor of two, including ties.
The logarithm of the number of cells is at most \(d(0.004+256/(e^{10}-1))<d\log 2\).
The cells are measurable and the cube has volume \((2u)^d\), so a cell has volume strictly larger than the covolume.
Its mean count under translation over a fundamental domain exceeds one, giving a nonzero lattice difference of norm at most \(2\sqrt d\,u\).
The bound on each coordinate difference gives the asserted grid maximum.
In the reconstruction formula all frequency differences have absolute value below \(6d\), the kernel coefficients equal one on the polynomial frequencies, and the two nonnegative kernels each have grid mean one.
The resulting maximum is at most \(4800e^2 d/\sqrt\delta<10^5d/\sqrt\delta\).
Removing the initial power preserves both norms and the factor \(P\) because \(P(0)=1\).

Here \(d^9\ge d^5\) and \(T=d^2>H_0=2\sqrt2\,e^2d\) eventually.
The short multiple has degree below \(2d\) and norm at most \(H_0\), so the successive divisibility tests of v25 give \(C\mid G_0\) even with repeated selections.
For its basis construction \(r=j-2k\) is positive with \(k=\deg(G_0/C)<d\).
The loss for shortening by \(2k\) is \(o(1)\) on the logarithmic scale, so the cyclotomic tests are at most \(2T\).
The remaining factors exclude \(t\), and their bound \(b\log 2+\mu-(r-1)/(16d^3)\) is negative for large \(d\).
Thus the basis estimate used there gives \(2j\max(H_0,2\sqrt{k}\,T)\le H\), including a constant cofactor.

### Coordinates, support and exact recovery

Cancelling \(B\) in (3) and using \(\sum_i b_i f_i=1\) recovers \(F=\sum_i b_iW_i\) integrally, without a bound on the \(b_i\).
The identities involving \(A\) imply (3) by cancellation of \(A\ne0\) and then give \(W=aF\).
For \(R=UD\) the inverse form on \(w(v)\) is the inverse form for \(DD^{\mathsf T}\) on \((c_{v-i})_i\).
The substitution \(v\mapsto v+i+k\) interchanges the signs of both lags up to exchanging the factors in each summed product.
This proves (4) with the normalization of v24.
The diagonal bound gives (5) for any tuple passing (2) by applying Cauchy–Schwarz in the positive definite form at each \(v\).
For the least norm solution the pairing with \(t^h A\) is \(\sum_s a_s c_{v-h-s}\) since \(h+\deg a<j\).
Orthogonality on the circle bounds the sum of squares over these \(h\) by the full coefficient sum of squares of the product with \(A(t^{-1})\).
Each coefficient of \(W\) is counted \(L-q\) times, and \(L/(L-q)\le2\) for large \(d\), giving precisely the budget in (6).

By integrality there are at most \(jH^2LX\) occupied positions.
A gap of exactly \(L\) already separates the supports after multiplication by any \(G_i\).
Each block therefore satisfies (3), the recovered polynomials sum to \(F\), and (4) adds over the disjoint supports.
Some block retains nondivisibility and costs at most \(X\).
After translation, \(s\) occupied positions have last index at most \((s-1)(L-1)<jH^2L^2X\), also bounding the degree of the recovered polynomial.
The extra \(2d\) places cover multiplication by \(a\) and all \(d\) shifts.
The zero list causes no exception, and at most \(\lfloor Y\rfloor\) nonzero entries can each be specified by one index and one integer of modulus at most \(\sqrt Y\).
Since \(M=O(d^{51})\) and \(Y=O(d^3)\), this gives the stated list count.

The leading coefficient of \(A\) survives and (5) bounds each true quotient coefficient by \(H\sqrt{LX}=O(d^{33/2})<p/2\).
Conversely the centered lifts satisfying (2) have the same bound in Euclidean norm per list.
Each coefficient of the possible error has modulus at most \(H\sqrt Y+\|A\|_2 H\sqrt{LX}=O(d^{35/2})<p\).
Thus congruence implies integer equality before applying (3) and (4).

### Rank and quantifiers

In the divisible case reduction of the multiplier modulo the monic \(C\) leaves at most \(g\) dimensions, including zero when \(C=1\).
This argument allows common factors after reduction.
Otherwise a rational dependence between the \(d\) shifted classes would imply \(P\mid F D_0\) with \(0\ne D_0\) of degree below \(d\), impossible by irreducibility and monic division.
The \(M\) added shifts are independent and the number of rows \(M+\deg A\) is at least the number of columns \(M+d\).
One nonzero maximal minor chosen before reduction has logarithmic absolute value \(O(M\log d)\) by the column norms.
Away from its prime divisors any dependence modulo \(A\) would lift to a column dependence because a multiple of degree below \(M\) requires a multiplier of degree below \(M\).
The bound on exceptional primes holds for each fixed admissible choice of data and budget.
At modulus one the count in the interval is asymptotic to \(d^{54}/(54\log d)\), which dominates \(M\log d\).
One rank above \(g\) already rules out the divisible case.

The constant term excludes zero roots, and irreducibility with \(\mu>0\) excludes torsion roots.
Voutier gives \(1/\mu<\tfrac12\log^3(3d)\), so \(d\to\infty\) as \(\mu\to0\) and \(1\le K/\mu\le d\) eventually for every fixed \(K>0\).
Infinitely many nondivisible witnesses of cost at most \(K/\mu\) would give a subsequence contradicting v24 (1) with these very cofactors and \(L=d^9\).
Failure of the full gap would supply strict record minima tending to zero by the finite coefficient bounds in C933 v35.
Below \(\log 2\) strict decrease excludes a nonunit leading coefficient, a zero root and reducibility, and Smyth's strict threshold gives reciprocity with constant term one eventually.
Thus reaching \(g+1\) on a subsequence of every such sequence would suffice.
For \(F=B\) the autocorrelation matrix is \(DD^{\mathsf T}\), so the trace gives \(j/L\) while \(W=A\) represents zero.
The test supplies no construction attaining the rank threshold and no conclusion settling the Task.

### Sources and limits

I checked the cited source identifications and applicability using the retained evidence, including the modulus-one specialization of Kedlaya's Theorem 4, Voutier's Corollary 2 in total logarithmic measure and Smyth's multiplicative threshold in the strict record argument.
Fukshansky's notes supply the Blichfeldt attribution, and the strict volume argument follows directly by tiling.
I found no outstanding source issue in these uses.
I did not re-audit the original external proofs, the full earlier Claim chains, the other assertions of v25 or the cycle estimate of v24.
This review covers the intermediate result and its implication only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rank test](../../claims/Yin_C_G0986_v26.md#statement) | All stated polynomial, basis, length, budget and prime conditions, list count, both alternatives and the single-prime threshold. |
| [Finding](#finding) | [Short multiple](../../claims/Yin_C_G0986_v26.md#short) | Lattice, grid, rounding, strict inequality, interpolation and both bounds in (1). |
| [Finding](#finding) | [Lists](../../claims/Yin_C_G0986_v26.md#lists) | Integral recovery in (3), normalization in (4), the independent use of (5) and the pairing estimate (6). |
| [Finding](#finding) | [Width](../../claims/Yin_C_G0986_v26.md#width) | Support, block identities, additive costs, nondivisibility, shift margins and enumeration. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0986_v26.md#rank) | Centering, exact recovery, both dimension bounds and the common minor for the exceptional primes. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0986_v26.md#scope) | Every fixed positive budget constant, subsequences, auxiliary choices, strict records and the trace example. |
| [Finding](#finding) | [Full gap](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and the unrestricted gap used for comparison. |
| [Finding](#finding) | [Terminal data](../../claims/Yin_C_G0986_v25.md#statement) | Applicable ranges, degree, monic cyclotomic product, forced divisibility and short basis. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0986_v25.md#selection) | Successive divisibility of the short multiple and termination at a divisor of its cofactor. |
| [Finding](#finding) | [Shortening](../../claims/Yin_C_G0986_v25.md#length) | Use of (4) for a loss of at most twice the cofactor degree. |
| [Finding](#finding) | [Basis](../../claims/Yin_C_G0986_v25.md#basis) | Integral basis of the entire lattice at the same length and the bound on its rows. |
| [Finding](#finding) | [Selection decision](../../claims/Yin_C_G0986_v25.md#decision-selection) | Adoption of selection, width control and the terminal basis. |
| [Finding](#finding) | [R2743](Yin_R_G2743_v1.md#finding) | Independent coverage of the v25 results used here at the matching proof text. |
| [Finding](#finding) | [Cost and divergence](../../claims/Yin_C_G0986_v24.md#statement) | Inverse Gram normalization, Laurent divisibility, cofactor and length hypotheses and the quantifiers of (1). |
| [Finding](#finding) | [Cost decision](../../claims/Yin_C_G0986_v24.md#decision-extra) | Adoption of the Laurent polynomial implication. |
| [Finding](#finding) | [R2742](Yin_R_G2742_v1.md#finding) | Independent coverage of v24 (1) at the matching proof text. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Coefficient order, lattice, total logarithmic measure and polynomial discriminant root. |
| [Finding](#finding) | [Integral basis bound](../../claims/Yin_C_G0986_v17.md#statement) | Width and constant of (1) as used by v25. |
| [Finding](#finding) | [Noncyclotomic factors](../../claims/Yin_C_G0986_v19.md#other) | Bounds (4) and (5) applied in the terminal basis construction. |
| [Finding](#finding) | [Orthogonal lattice](../../claims/Yin_C_G0986_v17.md#finite) | Primitive system, unimodular completion and equal covolumes in length twice the degree. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0986_v2.md#growth) | Upper bound of (1) with the full discriminant factor. |
| [Finding](#finding) | [Evaluation estimate](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) with all distinct roots and the squared Vandermonde modulus. |
| [Finding](#finding) | [Fundamental domain](../../claims/Yin_C_G0917_v156.md#fiber) | Tiling mean and translated differences for a measurable cell of strict excess volume. |
| [Finding](#finding) | [Blichfeldt](../literature/Fuk19/readme.md#edition) | Spring 2019 notes, §1.3, pp. 10–11, attribution of the fundamental cell argument. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, at modulus one with absolute error of order at most the argument divided by its squared logarithm. |
| [Finding](#finding) | [Height](../literature/Vou96/Yin_U001.md#height) | Author manuscript, Section 1, Corollary 2, nonzero nontorsion root of degree at least two and total logarithmic normalization. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decreases and eventual membership in the reciprocal class if the unrestricted gap fails. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published 1971 edition, p. 169, strict multiplicative threshold for the record minimizers. |
