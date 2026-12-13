---
author: Yin
---

# Independent review of the three-site Salem trace calibration in C928 v7

<a id="finding"></a>
## Whole-proof finding

**The fixed calibration is mathematically supported at its stated scope.**
I found no failed implication or numerical discrepancy in v7.
This finding supports acceptance of the v7 statement with its seven argument sections and the scoped inputs bound below.
It makes no assessment selection, gives no whole-proof verdict on v8 and leaves the unrestricted Lehmer problem open.

At 2026-12-13T06:37 UTC, I completed this review as an independent Codex reviewer for Yin, outside proof development and without proposer discussion, development notes or a defense of the argument.
I received the fixed candidate, review instructions and J205 identification.
I checked the statement, proofs, actual input arguments, sources and native evidence and formed my findings before consulting the earlier project reviews of the premises.
The object is the 13 December 2026 working copy of [C928 v7](../../claims/Yin_C_G0928_v7.md), lines 1–314, SHA-256 `D767DF254468583AC5ABEB049000C150923B85DFC8C2F580CF3E841B13B222ED`.
The supplied integration base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The hashes identify working inputs without asserting that the base contains them.

### Packet, bounds and comparison

The coefficient recursion for the power sums is integral, and the sum of pairwise products of the powered roots is an integral symmetric polynomial.
This gives the first doubling congruence, including the zero difference at index zero.
C911 v1 (3) agrees for positive indices, while C147 v192 requires an odd prime of squarefree reduction.
The largest label is \((3^l-1)/2=m/2-1\).
Digitwise addition fills \([0,m-2]\) and the digits of a double force both summands, proving (1).
Odd determinant permits inversion over \(\mathbb Z_{(2)}\).
Reduction into the half-open centered range gives the coefficient bound even at \(q=1\), where the representatives are \(-1,0\).
Thus the selected rows of \(HC\) give \(Y\) exactly and those of \(HB\) do so modulo \(2^q\).
A separate unit input in a nonintegral row of \(C\) can retain an odd denominator.

The input has \(m^3/4\) entries, the output has \(K^3\), and \(Y\) has \(K\) unit entries.
For small \(\mu\), \(1/(2\mu)<K\le1/\mu\) and \(m=K^{\log_2 3}+1\).
The maximum moment index is \(2m-2\) in \(H\) and \(2m-3\) in the contraction, explaining the trace cutoff \(4(m-1)\).
Both coordinate projections have norm one.
Applying \(B^\top\) to each selected fiber separately gives the stated sum of squares with all repetitions and operator norm at most \(2^{q-1}\sqrt{mK}\).
The \(d-1\) nongrowing roots each contribute at most one to \(|g_n|\), giving the asserted bound on \(U\).
Before rounding, factoring the two growing powers gives exactly (2) with the indicated sign and half.
Each rounded coordinate changes by at most \(1/2\) even at \(p=0\), which gives both stated leg bounds.
Consequently
\[
 |2^{3p+1}Z_{ijk}|\le 2^{3p+q+3}m\exp(2\mu(2m-3)).
\]
An additive four suffices in the bit bound.
The scaled tensor is integral, its rank is at most two and \(G=Y-U,\ L=U-Z\) have the required sum.
The bound on the number of entries alone gives no degree-independent control of the residual.

I checked the required interfaces in C928 v8 at SHA-256 `CE06F98D187A8D5C187DBBF43A542953044C0F41CB67769668AD0913BDC6B5FA` directly.
For the cut argument write \(s=\alpha+\beta\).
Only \(s<1\) needs proof, and then \(\rho<1/3\).
On any singleton cut the equal-index columns give \(A=I-L'=Z'+G'\) of rank \(k\ge(1-\rho^2)K>0\), since \(L'\) fixes the kernel.
If the flattening of \(Z\) has rank \(u\), at most \(u\) columns from \(Z'\) occur in a nonzero term of a \(k\)-minor.
A nonzero minor therefore has absolute value at least \(2^{qk-(q+b)u}\) by dyadic integrality and at most \(((1+\rho)\sqrt{K/k})^k\) by the column norm bound.
For \(\delta=\tfrac12\log_2((1+\rho)/(1-\rho))\), the endpoint chords give \(\delta\le3\rho/2\) and \(\alpha\ge3\rho\).
Thus \(\rho^2+\delta/q\le\alpha\) and \(u/K\ge(1-\beta)(1-\rho^2)(1-\delta/q)\ge1-s\).
Since \(u\le2\), the claimed bound follows also at \(\rho=0\), with no choice of decoder needed.
The v8 examples referring back to v7 are dispensable to this argument and to the wire upper bound.

### Native evidence and independent arithmetic

I read both files of J205, including the embedded inputs, and ran `python -B mathematics/computations/programs/Yin_J_G0205/verify.py` from the repository root with Python 3.13.15.
A second run with `-B -O` gave identical stdout.
The inspected SHA-256 values are `9A348D5A8732336E28BB15D31CC078C59CBE0DEB85F07ACF0B4695F2B3AA0FE6` for the README and `DF5BC3FE1ACA27CF1818A1F3307B9D9ABFB0C271C198F8CBE49B5289E6960C10` for the verifier.
It uses exact integers and fractions, explicit exceptions, no generated inputs, external dependencies, random choices or tolerances, and reports only after all three controls finish.
I compared the printed sequences, ranks, determinants, heights, costs and comparisons to the underlying calculations.
The README's explicit `reproduction` anchor and its heading count twice under the local anchor rule, so the file binding below covers lines 22–37 directly.
This is a locator issue only.

The degree-ten coefficients match C147 v72.
For C147 v156, \(1-2z+z(1-z^2)=F^*\) and the completion uses \(p+h=d\) in that source's notation.
I verified the lifts independently using \(C_0=2,C_1=X,C_{i+1}=XC_i-C_{i-1}\) for the reciprocal pairs and expanding back.
I checked primality by trial division through the integer square root, including the primes in the determinant factorizations below.
For each \(j=1,\ldots,\lfloor d/4\rfloor\) I computed \(X^{p_0^j}-X\) by binary powering modulo \(\bar f_d\) and took the determinant of multiplication by this difference in the power basis.
The table lists the residues in increasing \(j\) and the initial sign on each trace grid.

| \(d\) | \(p_0\) | Determinants modulo \(p_0\) | Sign at first trace point |
| --- | --- | --- | --- |
| 10 | 2 | 1, 1 | negative |
| 28 | 7 | 2, 6, 1, 5, 5, 4, 2 | positive |
| 40 | 107 | 61, 12, 23, 66, 105, 46, 105, 71, 71, 65 | positive |

All are units, confirming the verifier's repeated Frobenius and Euclidean gcd tests.
A proper factorization would have an irreducible factor of one tested degree, impossible since the corresponding difference vanishes in its residue field.
A monic rational factorization would have monic integral factors whose degrees survive reduction.
Clearing positive denominators confirmed strict alternation on all three listed grids and negative then positive signs at the two listed exterior endpoints in each case.
The \(d/2-1\) interior roots and one trace above two exhaust the degree.
The negative discriminant at any interior embedding excludes a square in the trace field, giving full degree after the lift.
The unique exterior conjugate is alone in its power fiber, so all fibers are singletons by transitivity.
Since \(e^{1/8}<\sum_{j\ge0}8^{-j}=8/7\), all three use \(K=4,m=10\) and the indicated labels.

The native Newton recursion and the diagonal of multiplication by \(z^n\) agree through 36.
I independently expanded \(-xA'(x)/A(x)\) through degree 36 by geometric inversion of the reversed monic polynomial \(A\).
All three printed lists \(g_0,\ldots,g_{18}\) agree.
Fraction-free determinants and column replacement for \(HC=J\) gave the following values.

| \(d\) | \(\det H\) | Least denominator of each selected column | Largest absolute numerator at that denominator |
| --- | --- | --- | --- |
| 10 | \(-4940116089\) | \(3\cdot1646705363\) | 746897800 |
| 28 | \(-11226440937\) | \(3\cdot29\cdot129039551\) | 15875206840 |

For each column the gcd of its ten replacement determinants with \(\det H\) is one.
I checked the rational diagonal, lifted each decoder entry one binary digit at a time and verified all ten rows and all 64 output coordinates at each precision.
The native elimination accounts for row interchange signs and skipped pivots, returning no inverse in the singular case.
The native signed endpoint sums after 600 bisections enclose the rounded leg inputs.
For true powers the moment function \((x^{2n}-x^n)/2\) is nondecreasing for \(x>1\).
The verifier takes the lower bound zero for the square of a residual whenever its interval contains zero.

Separately I isolated each nonsingular exterior root in \([1,2]\) to a dyadic interval of width \(2^{-730}\).
For each polynomial \(f(x)=\sum c_i x^i\) evaluated at the lower end, the derivative bound on \([1,2]\) gives absolute error at most \(2^{-730}\sum_{i\ge1}i|c_i|2^{i-1}\).
This certified strict rounding cells for all the legs and both eight-bit roots.
For the unrounded checks I applied the same bound to the expanded sum of squares of the contracted residuals after clearing twice the decoder denominator.
The first-site pair differs at label one and agrees at zero with value one.
A two-row minor including coordinate zero of the third-site pair is nonzero in each test.
The second site repeats the first.

Put \(N=2^{73}Z,\ S=\sum(2^{73}U-N)^2\).
I compared the eight full integers \(S\) with the native calculation and found equality in each case.
Here \(\rho^2=S/2^{148}\), and the last column uses \(j=0\) for \(q=1,8\) and \(j=q\) otherwise.

| \(d\) | \(q\) | Maximum bits of \(B,U,N\) | Odd entries of \(N\) | \(v_2(S)\) | \(\lfloor10^6\,2^{-j}\rho\rfloor\) |
| --- | --- | --- | --- | --- | --- |
| 10 | 1 | 1, 8, 81 | 27 | 0 | 11916165 |
| 10 | 8 | 7, 15, 88 | 28 | 2 | 2446228323 |
| 10 | 160 | 159, 167, 240 | 17 | 0 | 6466764 |
| 10 | 512 | 511, 519, 592 | 5 | 0 | 9221302 |
| 28 | 1 | 1, 19, 92 | 22 | 1 | 17322631 |
| 28 | 8 | 7, 25, 98 | 4 | 2 | 1724555249 |
| 28 | 160 | 159, 177, 250 | 18 | 1 | 7496696 |
| 28 | 512 | 511, 530, 603 | 12 | 3 | 8295571 |

The minimum entry valuations of \(B,U,G,Z,L\) are respectively \(0,0,q,-73,-73\) throughout.
In particular \(b=73\) is minimal.
For last-column value \(t\) and \(a=\lfloor\alpha\rfloor\), I checked
\[
 t^2 2^{148+2j}\le10^{12}S<(t+1)^2 2^{148+2j},
 \qquad
 (2^a-1)^2 2^{148}\le9S<(2^{a+1}-1)^2 2^{148}.
\]
In increasing \(q\) the two degrees both give \(a=5,12,164,516\) and \(\beta=73/74,73/81,73/233,73/585\).
All \(S>2^{148}\), and both final values exceed \(10^{310}2^{148}\).
Thus every \(\rho>1\), both final errors exceed \(10^{155}\), and none satisfies the small-error hypothesis \(s<1\).

For degrees 10 and 28 respectively, I obtained \(\lfloor 10^6\rho\rfloor=936734,1770739\) with true powers and \(C\), then \(11916165,17322596\) with true powers and centered \(B\) at \(q=1\).
These comparisons require no dyadic assumption.
For \(301/256,375/256\) the floors were \(12350692,4606091320\).
At labels \(4,4\) and output coordinate zero, \(B_{9,0}=-1\) for both degrees.
Only the exponent 34 term survives modulo two after scaling by \(2^{8\cdot34+1}\) because the root numerators are odd.
This witnesses the exact denominator \(2^{273}\) in both cases.

### Singular completion and the two calibration tests on enlarged classes

The cubic has no rational root, takes negative values at \(0,2/3,8/7\) and has a single real zero \(\theta>8/7\).
The remaining pair has squared modulus \(1/\theta\), and \(F\) and \(F^*\) are coprime.
In C147 v140, for \(R=-F^*/F\) and order \(r\), the conjugating exponents \(2,2+r/2,1+r/2\) apply respectively to odd \(r\), \(r\equiv2\bmod4\) and \(4\mid r\).
Each is a unit in its case.
The resulting equations with arguments \(z^2,-z^2,-z\) have a pole mismatch at \(\theta\), and clearing denominators gives nonzero polynomials of degree at most 12.
Hence there are finitely many torsion orders.
As a cross-check, \(\varphi(r)\le12\) gives \(r\le288\) by \(\varphi(r)^2/r\ge1/2\) from the prime powers.
I formed \(\Phi_r\) by dividing \(X^r-1\) by the earlier proper-divisor factors and reduced \(X^nF+F^*\) for every \(0\le n<r\) with \(\varphi(r)\le12\).
Of 403 pairs the only zeros \((r,n)\) were \((2,0),(4,3),(6,5),(10,8),(18,13)\).
Thus \(Q=180\) works, consistently with the torsion-free delay \(25\) at degree 28.

For \(n=d-3\) the circle winding of \(z^nF/F^*\) is \(n+2-1=d-2\), giving at least \(d-2\) distinct preimages of \(-1\).
At fixed endpoints sufficiently close to and on opposite sides of \(\theta\) above one, \(z^nF\) eventually dominates \(F^*\).
The resulting positive exterior root converges to \(\theta\).
It and its inverse exhaust the remaining degree.
Unit norm puts the two in the same factor.
Any remaining monic irreducible factor has nonzero constant and all roots on the circle.
The monic integer polynomials of its successively squared roots have fixed degree and binomially bounded coefficients, so repetition forces every root into a finite squaring orbit.
This verifies the Kronecker criterion used here and makes the factor cyclotomic.
Agreement at all possible torsion points with \(P_{28}\) excludes such factors on the progression.
This uses the pointwise argument of v140, independently of its proportion of good delays.

For \(d\ge40\), \(36<d-3\) gives equality of the positive traces through 36 before any factor removal.
The zero differences also agree.
The squared roots of \(F\) have elementary symmetric functions \(1,-2,1\).
Multiplication of the two annihilators gives \((1,2,2,0,-1,-2,1)\) in increasing order.
I checked every start from 0 to 12, covering all four windows in all ten columns.
The leading principal minor of order six is \(-961\), proving rank six over both \(\mathbb Q\) and \(\mathbb F_2\).
The first requested output must start with \(1,0,\ldots,0\) on the seven consecutive sums, contradicting the constant coefficient one of this same recurrence over either field.
The obstruction concerns the specified selections only.

For C910 v10 the fixed first 36 descending coefficients include zeros beyond the original degrees.
In the interpolation proof, subtract the contributions of the exterior root and its inverse from the prescribed power sums.
Dividing the remainder among \(M\) blocks makes the first \(h\) nonleading coefficients of each block small by Newton inversion.
The \(h+1\) simple interior trace roots of each reference block persist, and distinct middle coefficients separate the blocks.
The triangular lift fixes the prescribed prefix and leaves the constant of the degree \(g=M(h+1)+1\) trace polynomial free.
The v5 approximation works with modulus one.
After fixing all nonconstant coefficients, the admissible constant numerators prime to \(\ell_0\) have gaps at most two.
Thus one can keep the simple real roots in their required intervals and the logarithmic radius within tolerance while choosing constant valuation \(-J\) with \(J\) arbitrarily large and coprime to \(g\).
All other nonleading coefficients lie strictly above the valuation chord.
At a root of valuation different from \(-J/g\) the leading or constant term alone would have minimal valuation.
Thus the constant of a monic rational factor forces degree divisible by \(g\), and a negative discriminant at an interior embedding again gives the full quadratic lift.
The middle coefficient of the lift retains valuation \(-J\), as all other contributions have greater valuation.
The least clearing denominator is therefore \(\ell_0^J\), adding \(J\ln\ell_0\) to the monic measure after primitive normalization.
Uniqueness of the exterior conjugate preserves degree under powers.

These checks apply for every prescribed odd prime.
The prefix preserves \(g_0,\ldots,g_{18}\) and therefore \(H,C,B,U\).
The strict rounding cells and \(\mu>1/8\) give one common open neighborhood preserving the finite rounded tests, hence \(Z,G,L\).
This does not identify the true exterior powers or promise one neighborhood for infinitely many precisions.
For the shrinking monic measures the closed interval has positive lower endpoint, so one can fix the trace cutoff before interpolation.
The series \(-x((1-x)^2)'/(1-x)^2=2x/(1-x)\) makes every required positive trace two.
Here the observed difference array vanishes and there is no inverse decoder.

Squaring permutes each odd-order orbit, even with repeated factors.
For the positive pairs of C147 v125 (6), primes above 36 give primitive sums \(1\) and \((-1)^j\) at \(1\le j\le36\).
Indeed the odd conductors each have two distinct large prime factors, giving primitive sum one by inclusion–exclusion, and negation gives the second orbit.
The extra difference is \(R\) on odd indices and zero elsewhere, including zero.
For even \(R\) at \(q=1\), the mod-two inverse and rounded exterior tensor stay fixed.
For degree ten at \(q=1\) I verified the zero even rows, sums \((-4,-4,-2,-3)\) and shifts for all five counts \(2,4,8,16,128\).
Only odd rows of \(B\) contribute, so the shift is \(R\) times the column sums precisely on pairs of equal parity.
The eight such ordered pairs give squared normalized change \(8(16+16+4+9)R^2/4=90R^2\).
Both triangle inequalities give the stated bounded remainder for all even \(R\).
Adding the change back to the new congruence term restores the old residual, so no optimal-error lower bound follows.

### Multiplication, wire accounting and source completeness

In the monomial bases the integral maps select distinct coordinates and have norm one.
The condition \(d\ge m-1\) places every product exponent below \(d\), so (1) applies even to a reducible monic modulus.
Below this threshold the degree argument ceases to apply.
For the field statement, applying \(u_i\) and then \(\pi\) detects the \(i\)-th coefficient in any relation among the \(v_j\).
The diagonal outputs make \(\pi\) onto and force \(u_0\ne0\).
Multiplication by \(u_0\) embeds the span of the other \(K-1\) independent \(v_j\), \(j\ne0\), in \(\ker\pi\), so \(d-K\ge K-1\).
Conversely, the degree \(2K-2<d\) ensures that evaluation after multiplication of the interpolants recovers exactly the desired diagonal.

I checked [Chen and Ye, arXiv:2409.04034v4, pp. 7–8](https://arxiv.org/pdf/2409.04034v4#page=7), diagram (9) and the evaluation map, with base \(\mathbb Q\), tensor order three and extension degree \(d\).
Their proof uses inputs of degree at most \(\lfloor(d-1)/2\rfloor\), allowing the required \(K\) nodes.
The [printed Proposition 3.1(b)](https://arxiv.org/html/2409.04034v4#S3) includes the field cardinality in a maximum, which cannot hold literally since any cut has rank at most the finite extension degree.
This source defect does not enter v7, which correctly cites and supplies the construction alone.
The signed factorials follow from the differences of nodes.
Each denominator divides \((K-1)!\), attained at the leading coefficient for node zero, and the sum of the absolute coefficients of the product in the numerator is \(K!/(i+1)\).
Truncated output evaluation has maximum \((K-1)^{2K-2}\) for \(K\ge2\).
This gives the stated bit cost and the squared factorial after clearing both inputs, with an odd factor for \(K\ge4\).
The complex interpolation columns require distinct roots, available for the field in characteristic zero.
Evaluating \(P(z)/((z-\alpha)P'(\alpha))\) gives one at \(\alpha\) and zero at all other roots.
Their denominators \(P'(\alpha)\) give no separate lattice or norm guarantee.

I compared Ope26j-U001 with the 9 December 2026 preprint, pp. 1–4, including Theorem 1.1 and (1.1).
On the unit triangle the diameter is one and the half-perimeter is \(3/2\).
Under the stated axioms \(Y\) costs \(\tfrac32\log_2 K\).
Absorbing the two nonzero scalars in one leg realizes \(Z\) from a two-state diagonal, and independent pairs provide local left inverses, giving equality at \(3/2\) in all eight tests.
At \(K=4\) the resulting gap \(3/2\) is less than \(\tfrac32\log_2 3\).
Neither spectral existence nor the two-error stability theorem was used as a proof input or independently audited.

Disjoint blocks at all sites give \(RK\) states and \((RK)^3\) entries.
An additional size-\(R\) wire contributes \(R^2\) entries as a factor and conditional cost \(\log_2 R\).
Both constructions multiply the original norm by \(\sqrt R\).
The summation over \(t\) contracts one site and requires the actual contracted norm.
For v8's upper bound the multiplicative functional of a wire product is \((a_i b_i c_i)^{2/3}\).
Summing is a restriction of the block direct sum, and taking the \(N\)-th root before the logarithmic conversion gives precisely \(\tfrac32\log_2 B_N\) for the upper bound.
No slice-rank lower bound or asymptotic obstruction from v8 is required here.

**Attribution follow-up.**
The v8 cut argument used at v7 line 135 also matches Ope26j, Theorem 2.1, p. 6, beyond the cited U001 scope.
I checked the statement and proof there, including the identity block, the two minor bounds and the case where the rank of the approximation exceeds the order of the minor.
For \(r=K,\epsilon=\rho<1/3\), its logarithmic loss \(\log_2(1+\rho/\sqrt{1-\rho^2})\) is at most \(\delta\) above, so it already implies the required cut estimate.
The source discussion in C928 v8 should cite this comparison for the diagonal application.
The local minor proof is sufficient independently.
The Chen–Ye statement caveat should be retained in any source record for reuse of Proposition 3.1(b).
These are source distinctions, with no unresolved mathematical premise in the calibration.

### Scope of reuse

After the fresh checks I compared [R1394](Yin_R_G1394_v1.md#finding) and [R1278](Yin_R_G1278_v1.md#finding) on the Pisot completion, [R1247](Yin_R_G1247_v1.md#finding) and [R1237](Yin_R_G1237_v1.md#finding) on interpolation and its arithmetic perturbation, and [R1378](Yin_R_G1378_v1.md#finding) on the paired traces.
The relevant portions of [R1126](Yin_R_G1126_v1.md#finding), [R1466](Yin_R_G1466_v1.md#finding), [R1325](Yin_R_G1325_v1.md#example) and [R1410](Yin_R_G1410_v1.md#finding) agree on the comparisons and input polynomials.
No earlier verdict substitutes for a v7 check.
The evidence covers the three controls, the specified infinite and enlarged classes and the stated general implications only.
It establishes neither a shrinking family of integral Salem minima nor a uniform positive gap.
It gives no successful S13 comparison or obstruction for arbitrary targets.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C928 v7](../../claims/Yin_C_G0928_v7.md) | Entire fixed statement, argument, examples and limitations at the hash above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v7.md#statement) | All calibration assertions, hypotheses, parameter ranges and comparison to the unrestricted objective. |
| [Finding](#finding) | [Packet](../../claims/Yin_C_G0928_v7.md#packet) | Integrality, labels, decoder, exact and congruent restrictions, exterior terms, rounding and both errors. |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0928_v7.md#costs) | Dimensions, trace cutoff, operator and entry bounds, bits, Frobenius normalization, spectral conditions and rank implication. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0928_v7.md#controls) | All polynomial certificates, power degrees, exact arithmetic, eight tests, all decoder and rounding comparisons. |
| [Finding](#finding) | [Singular case](../../claims/Yin_C_G0928_v7.md#singular) | Progression, degree-40 rank, full recurrence range and failure over the rationals and modulo two. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0928_v7.md#denominator) | Both arbitrary-prime uses, prefix length, strict neighborhoods, zero array and primitive measure. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_G0928_v7.md#padding) | Odd orders, paired shifts, even counts, exact growth coefficient and freedom to split again. |
| [Finding](#finding) | [Multiplication](../../claims/Yin_C_G0928_v7.md#multiplication) | Integral degree threshold, field equivalence, interpolation heights, complex splitting, blocks and wires. |
| [Finding](#finding) | [J205 entrance](../../computations/programs/Yin_J_G0205/readme.md) | Entire inspected README including files and reproduction command, lines 16–37, with runtime and output limits. |
| [Finding](#finding) | [J205 scope](../../computations/programs/Yin_J_G0205/readme.md#scope) | Actual inputs, degree and precision selection. |
| [Finding](#finding) | [J205 root checks](../../computations/programs/Yin_J_G0205/readme.md#roots) | Every prime, sign grid, endpoint, trace check and enclosure method. |
| [Finding](#finding) | [J205 results](../../computations/programs/Yin_J_G0205/readme.md#results) | All reported ranks, denominators, bit counts, floors, comparisons and five padding controls. |
| [Finding](#finding) | [J205 native verifier](../../computations/programs/Yin_J_G0205/verify.py) | Entire program at the recorded hash, lines 1–342, embedded data, exact checks, replay and independent arithmetic comparison. |
| [Finding](#finding) | [C928 v8 data](../../claims/Yin_C_G0928_v8.md#data) | Diagonal, bases, dyadic hypotheses and cost variables only. |
| [Finding](#finding) | [Cut argument](../../claims/Yin_C_G0928_v8.md#cuts) | Minor estimate and singleton cut ranks through the rank-two implication. |
| [Finding](#finding) | [Wire costs](../../claims/Yin_C_G0928_v8.md#wires) | Grouping, direct sums and conditional spectral upper bound only. |
| [Finding](#finding) | [Pisot seed](../../claims/Yin_C_G0147_v26.md#seed) | Three torsion substitutions and the order bound for the cubic. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0147_v140.md#torsion) | Finiteness for the fixed positive completion over all delays. |
| [Finding](#finding) | [Roots](../../claims/Yin_C_G0147_v140.md#roots) | Winding, endpoint dominance, reciprocal pair and factor allocation. |
| [Finding](#finding) | [Trace comparison](../../claims/Yin_C_G0147_v140.md#comparison) | Equality before factor removal for positive indices below the delay. |
| [Finding](#finding) | [One-prime interpolation](../../claims/Yin_C_G0910_v10.md#interpolation) | Arbitrary fixed prefix, exterior tolerance, degree, signature, irreducibility and preservation under powers. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_G0910_v5.md#arithmetic) | Free trace coefficients, valuation separation, inverse lift and genuine denominator. |
| [Finding](#finding) | [Paired traces](../../claims/Yin_C_G0147_v125.md#tests) | Positive sign of (6) for the trace window through 36, fixed exterior pair only. |
| [Finding](#finding) | [Frobenius comparison](../../claims/Yin_C_G0911_v1.md#digits) | First doubling at positive indices in (3). |
| [Finding](#finding) | [Support comparison](../../claims/Yin_C_G0147_v192.md#cost) | Odd-prime hypothesis excludes this use at two. |
| [Finding](#finding) | [Lehmer input](../../claims/Yin_C_G0147_v72.md#lehmer) | Polynomial and first trace lift only. |
| [Finding](#finding) | [Completions](../../claims/Yin_C_G0147_v156.md#attainment) | Positive reciprocal expression before removal only. |
| [Finding](#finding) | [Kronecker criterion](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure-one classification for nonzero constant monic integer factors. |
| [Finding](#finding) | [Root squaring](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Bounded integral coefficient box and repetition argument for the same criterion. |
| [Finding](#finding) | [Spectral conventions](../literature/Ope26j/Yin_U001.md#ope26j-u001) | Theorem 1.1 definitions, binary logarithms, hypotheses and conditional costs. |
| [Finding](#finding) | [Ope26j original](../../literature/pdf/Ope26j.pdf) | 9 December 2026 edition, pp. 1–4 for conventions and p. 6 for the separate cut attribution. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | CY25 and Ope26j edition identification only, with the precise original passages checked above. |
| [Finding](#finding) | [S13 test](../../strategies/Yin_S_G0013.md#target-and-mechanism) | Unit triangle target and normalization only. |
| [Finding](#finding) | [S12 filters](../../strategies/Yin_S_G0012.md#calibration-gates) | Denominator, reducibility and dimension comparisons only. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and distinction from the full unrestricted objective only. |
