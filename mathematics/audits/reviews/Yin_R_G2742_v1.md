---
author: Yin
---

# Independent review of the inverse Gram bounds with cyclotomic factors in C986 v24

<a id="finding"></a>

## Scope and conclusion

At 2026-12-29T20:00 UTC I found no mathematical gap in either estimate of [C986 v24](../../claims/Yin_C_G0986_v24.md#statement).
I checked the full working text, lines 1–327, SHA-256 AB74ADD1218910FE0E4A26BD6DD19CB97B01EE93F72C09FF82EFAA5A76754BC4.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, assignment and startup facts and reported my initial findings from the candidate before consulting the cited mathematics, source evidence, assessments and earlier reviews.
I used no development discussions, drafts, strategy documents or author defenses.

Both conclusions hold along every sequence with the stated hypotheses, allowing \(G_0,C,L\) to vary with the input and allowing repeated cyclotomic factors or \(C=1\).
In (1) the only additional restriction on the integral Laurent polynomial is \(P\nmid F\).
In (2) the period can be any \(n\ge L\), including equality, and the conclusion holds for every periodic lift of each \(x\in\ker B(S)\) with \(G_0(S)x\ne0\).
The cofactor used to test the orbit is the same one used in the norm hypothesis.
This intermediate result leaves the construction of a forcing of bounded scaled cost open and gives no Task completion verdict.

### Reduction to a nonzero error

The endpoints of \(B\) permit the bilateral inhomogeneous solution and extension of every internally homogeneous fit.
On the line the row projection uses the reversed coefficients \(c_{-t-i}\), whose products sum to the prescribed autocorrelation by setting \(v=-t-i-j\).
Only finitely many windows meet the forcing in their internal rows.
For \(f=P G_0\), the polynomial \(f/B=G_0/C\) is integral by monic division, so \(w=f(S)y\) is integral on both domains.
The output at a position occurs in \(L-\deg f\) windows, distinct modulo \(n\) on the cycle, and \(\deg f<2d\) while \(L\ge d^9\).
On each window the squared norm of the convolution operator is at most \(\ell(f)^2\le2d\|f\|_2^2=O(d^3)\).
Thus (3) follows from \(\mu R\le K\) and the height bound, independently of the period, span and original lift.

On the line the Laurent polynomial \((G_0/C)F\) remains outside \((P)\) by the degree bound and primality after inverting \(X\).
On a cycle irreducibility and positive measure exclude every root of unity, so \(P(S)\) is invertible on real periodic lists.
An integral periodic preimage of \(w\) would therefore equal \(G_0(S)y\), contradicting the orbit hypothesis.
Each interval erased has length below \(n\) on the cycle, so folding the Laurent identity subtracts precisely the chosen entries and preserves this obstruction.
Every step strictly reduces the support, and at termination a nonzero error survives.

Translation of a deleted interval removes dependence on its location in the division estimate.
Solving from the appropriate end for each root bounds the quotient height by \(U^d\) times the input height, with no division by a small modulus.
The number of entries per quotient is at most \(U\), and (3) bounds both the initial height and the number of deletions.
The same estimate applies to division of \(f\) by \(P\).
At least \(L/2\) windows contain \(J_0\), giving the energy bound in (5).
Although the subtracted real continuation can fail to be periodic, \(f(S)v^*=0\) holds on the whole line.
The periodic corrections remain integral there and give \(P(S)z=w^*\) and \(z\bmod1=G_0(S)\xi\).
The margin of \(a\) entries in \(I^+\) ensures that (5) controls every \(z_i\) needed for the records.

### Separation and averaging

The remainders modulo \(P\) and \(C\) determine the phase because simultaneous divisibility implies divisibility by the monic product over the integers.
This uses coprimality over the rationals and requires no integral Bézout identity.
At fixed remainder modulo \(C\), differences satisfy the \(P\) recurrence modulo one, even when \(C\) has repeated roots.
An intersection of the translated ellipsoids gives a real lift of the difference with modulus at most \(2\rho\) for all \(M+a\) positions.
For the word difference \(Q\), equal floor records give \(|(Q(S)z)_j|<1/2\) at both ends.
Since \(2\ell(G_0)\rho=1/8\), the integral difference vanishes at those ends.
After zero extension its support lies in \([1-m+d,g-1]\), so applying \(P(S)\) only uses \([1-m,g-1]\) as output positions.
There the word accesses \([1-m,g+m-2]\), with both exterior parts empty of errors.
This proves (7) with the forward shift convention.
The block fits inside \(J_0\), hence has length below \(U/2\), and its surviving polynomial is indivisible by \(P\).
Cancellation by primality forces the two residues modulo \(P\) to agree.

For the volume estimate the evaluation determinant has squared modulus equal to the nonzero absolute discriminant of \(P\).
The root row norms are at most \(\sqrt T\max(1,|\beta|)^T\), giving the stated ellipsoid volume by the inscribed cube.
The first \(d\) rows give injectivity, and pairing opposite offsets bounds the cosine loss by \(2\pi^2\rho^2\) even with the phases \(\theta_i\).
Absolute Fourier convergence permits termwise integration, and the triangle inequality on the surviving frequencies bounds the shifted integral by the unshifted one.
These checks justify (8) separately for each record.

The difference of two independent Poisson variables of mean \(\mu/4\) each has characteristic function \(\exp(-(\mu/2)(1-\cos(2\pi s)))\).
Squaring the modulus doubles the exponent, yielding the unconditional residue collision probability \(e^{-m\mu}Z_m(\mu)\) after integration over the coefficient torus.
Requiring the full records to agree can only decrease this probability.
Every observed cosine uses a subinterval of \(I\), so its unconditional expectation is at least \(e^{-\pi^2\mu E_I}\).
The reciprocal series for the reversed \(C\) has at most \((m+1)^c\) summands of modulus one at each required order, counting repeated roots separately.
Together with \(\ell(C)\le2^c\), this bounds the first moments of the \(c\) new integer entries as claimed, with none for \(c=0\).
The other \(2d\) entries use (5), and the probability weights give integrable logarithms at total expected cost \(O_K(d^2\log d)\).
The cosine sums are bounded by \(M\) in modulus and (8) controls the weighted square sum, so Jensen and Cauchy–Schwarz apply to the countable law.
Since \(m\ge d^3\), the cost divided by \(m\mu\) is \(O_K(\log^4(3d)/d)\).
The bounds \(T\le U\), \(M=m+g+d-1\) and \(T-M=a<d\) make the error in (6) uniform even when \(g/m\) varies.

### Subdivision and contradiction

Both choices of thresholds have strict slack and can be fixed before taking the input sufficiently late.
The first missing annulus would leave a block of length at most \(\gamma r/20+1\le\gamma\lfloor r/4\rfloor\) with the required empty flanks.
The two child radii sum to at most \(\gamma r/60\), below the distance between their centers.
A fixed number of generations thus yields a low energy interval still of radius comparable to \(U\).
In the second subdivision \(r\ge100bH\) gives \(m\ge25H\), so the extensions including \(d+a\) fit within the parent.
Two empty intervals on opposite sides would violate the stronger threshold, and alternate occupied intervals on one side give centers separated by at least \(m+1\).
The child radii are at least \(r/(100b)\), so every parent before the last stated generation has radius at least \(100bH\).
The resulting centers are distinct even modulo \(n\) since all lie in \(J_0\).
Their count is bounded below by a fixed positive multiple of \(d^{6\alpha}\), exceeding (3) because \(6\alpha>3\).

### Inputs and limits of inspection

I checked the normalization and Corollary 2 in Voutier's author manuscript arXiv:1211.3110v1, pp. 1, 3–4, against the recorded source unit.
Each root is nonzero, has degree \(d\ge2\) and is nontorsion, so \(d h(\alpha)=\mu>2/\log^3(3d)\).
I accept this external statement without auditing its proof.
I checked the selected decisions and applicable review bindings for C986 v17 and C933 v136, v148 and v167.
Their mathematical texts through the last line before the assessments matched the candidate digests in the cited reviews.
For the reciprocal specialization the covolume bound at \(2d\) in v17 gives (5) there with the indicated constant, and removing initial powers of \(X\) preserves the product norm.
For \(C=1\) the line bound of v167 already allows \(L\ge d\log^{9+\delta}(3d)\) for any fixed \(\delta>0\).
I checked the adaptations of v167 and v148 directly, since v148 assumes the stronger modular recurrence for the original point.
I relied on the accepted first conclusion of v136 (1) and its independent reviews for the single frequency pressure.
Its supremum over lengths bounds both \(Z_m\) and \(Z_M\) at the same input without interchanging length and small measure limits.
I did not repeat the underlying proof of that theorem or re-audit the unrelated conclusions of the earlier Claims.
I found no unresolved source or applicability issue within these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C986 v24 estimates](../../claims/Yin_C_G0986_v24.md#statement) | Both implications for every admissible cofactor, cyclotomic divisor, length, forcing, period and lift, including the reciprocal specialization and the empty product comparison. |
| [Finding](#finding) | [Error support](../../claims/Yin_C_G0986_v24.md#support) | Projection, reversal, convolution, support bound (3) and both obstructions to integral divisibility. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0986_v24.md#erase) | Folding, termination, quotient estimates (4), real extension and all assertions of (5). |
| [Finding](#finding) | [Pressure](../../claims/Yin_C_G0986_v24.md#pressure) | Intervals, uniform estimate (6), choice of classes and reduction to the original recurrence within each class. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0986_v24.md#separation) | Ellipsoid intersections, integral differences, both ends of (7), volume and shifted integral in (8). |
| [Finding](#finding) | [Average](../../claims/Yin_C_G0986_v24.md#average) | Unconditional law (9), repeated roots, weighted sums, integrability and uniform limiting errors. |
| [Finding](#finding) | [Branching](../../claims/Yin_C_G0986_v24.md#branches) | Both thresholds, integer margins, disjoint descendants, generation count and contradiction on each domain. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and distinction from the full positive gap question. |
| [Finding](#finding) | [C986 v17](../../claims/Yin_C_G0986_v17.md#finite) | Existence in (5) for the reciprocal case and preservation of the norm under removal of initial powers. |
| [Finding](#finding) | [C986 v1](../../claims/Yin_C_G0986_v1.md#count) | Reciprocal input class and full solution lattice used in v17. |
| [Finding](#finding) | [C986 v2](../../claims/Yin_C_G0986_v2.md#growth) | Upper volume estimate (1) at length twice the degree. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict constant, degree and height normalization for each root. |
| [Finding](#finding) | [Author edition](../literature/Vou96/readme.md#edition) | Author manuscript version and the relevant passages on pages 1, 3 and 4. |
| [Finding](#finding) | [C933 v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | First assertion of (1), Haar normalization, original columns and supremum over lengths. |
| [Finding](#finding) | [C933 v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | Fixed input order of limits and the resulting bound along shrinking sequences. |
| [Finding](#finding) | [C933 v90](../../claims/Yin_C_G0933_v90.md#elementary) | Single site Poisson formula and concatenation giving the length supremum after normalization. |
| [Finding](#finding) | [C933 v148 hypothesis](../../claims/Yin_C_G0933_v148.md#statement) | Comparison with its stronger recurrence hypothesis and the interval definitions at multiplicity one. |
| [Finding](#finding) | [C933 v148 separation](../../claims/Yin_C_G0933_v148.md#separation) | End records, ellipsoid and identity (5) applied to differences in one remainder class. |
| [Finding](#finding) | [C933 v148 volume](../../claims/Yin_C_G0933_v148.md#volume) | Evaluation determinant, volume and symmetric integration at the new radius and length. |
| [Finding](#finding) | [C933 v148 averaging](../../claims/Yin_C_G0933_v148.md#averaging) | Unconditional mean and collision formulas (7) and (9) and the record weights. |
| [Finding](#finding) | [C933 v167 comparison](../../claims/Yin_C_G0933_v167.md#statement) | Earlier line estimate at shorter lengths for the same Laurent divisibility exclusion. |
| [Finding](#finding) | [C933 v167 projection](../../claims/Yin_C_G0933_v167.md#scales) | Projection (5), reversal and restriction to a contained interval for the new row matrix. |
| [Finding](#finding) | [C933 v167 deletion](../../claims/Yin_C_G0933_v167.md#erase) | Laurent support and folded erasure at multiplicity one. |
| [Finding](#finding) | [C933 v167 subdivisions](../../claims/Yin_C_G0933_v167.md#branches) | Two branching arguments with the present scales and a count of individual positions. |
| [Finding](#finding) | [R2735](Yin_R_G2735_v1.md#finding) | Adopted coverage of v17 (5) and the reciprocal hypotheses. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Adopted coverage of the v136 pressure theorem and its length limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Independent coverage of unrestricted monic inputs and the finite length pressure bound. |
| [Finding](#finding) | [R2246](Yin_R_G2246_v1.md#finding) | Coverage of the original separation, volume and word law in v148. |
| [Finding](#finding) | [R2247](Yin_R_G2247_v1.md#finding) | Coverage of the hypothesis on the point and the unconditional estimates in v148. |
| [Finding](#finding) | [R2292](Yin_R_G2292_v1.md#finding) | Coverage of the line comparison, projection, deletion and subdivisions in v167. |
