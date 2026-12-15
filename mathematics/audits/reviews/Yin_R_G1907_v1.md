---
author: Yin
---

# Independent review of the quadratic-residue columns in C917 v198 and the exact determinants in J215

<a id="finding"></a>
## Scope and conclusion

At 2026-12-15T15:41 UTC I found the full [comparison and recovery statement](../../claims/Yin_C_G0917_v198.md#statement), the implication and negation in (7), the refutation of (8) and the uniform family estimates (9) supported at their stated scopes.
The last inequality in (7) remains an open requirement on shrinking irreducible minima.
The examples supply neither a sequence of positive total logarithmic measures tending to zero nor a uniform gap.
This finding makes no Claim or Task decision.

Yin is the human record author.
I served as a separate Codex reviewer outside proof development, programming and repair, with no collaborator dialogue or proposer defense.
I received the assignment, fixed locators, digests and research constraints.
I verified the three SHA-256 digests before inspecting the contents.
I read the applicable rules and Task scope followed by the candidate, J215, the mathematical arguments behind their inputs and the relevant source passages.
I formed my first mathematical findings and performed the finite checks before consulting earlier project review records.
The existing source units supplied scoped source evidence during the initial reading.
I used the following working files, independently of the supplied integrated base `0ac28a9651d065890a4c6dba53bc60f11c8c9f0d`.

| Input | SHA-256 |
| --- | --- |
| [C917 v198](../../claims/Yin_C_G0917_v198.md#statement), lines 1–383 before any decision append | `8A305222075317C8E39514685668C9910E193AF54D975B46D02257FA145A79EF` |
| [J215 program](../../computations/programs/Yin_J_G0215/certificate.py), lines 1–183 | `E4070F93C1C6A48025D65795EEA2DC5A6F25F6510530AC7649F2663D58B3BAC4` |
| [J215 entrance](../../computations/programs/Yin_J_G0215/readme.md#statement), lines 1–105 | `0EC83F0DB31A306DD622B292409BD46BEA4184232E97D56DD799E2AA6AFE13CB` |

### Recovery and the determinant estimate

Reciprocity and even degree give constant and leading coefficients one for every full power, including when conjugates coalesce.
Symmetry gives integrality, and the root formula with multiplicities gives \(m(F_e)=e\mu\).
The exclusion \(\beta^{jq}\ne1\) covers both grids even if \(j=q\).
For \(c\notin I\), translating the column back and multiplying by \(z^d\) yields the full \(P^2\) since \(2d<q\).
The monic square root is unique over \(\mathbb Q\).
If \(P=C/b\) in least denominator and the column is integral, then \(C^2\) vanishes modulo every prime dividing \(b\).
This is impossible because \(C\) is primitive and the polynomial ring over each residue field is a domain.
Conversely an integral \(P\) gives an integral column.
This checks the full arithmetic observation in the [allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) at matrix level.
No recovery from \(\Delta\) follows.

The shift convention gives Fourier eigenvalues \(\zeta^r\).
The two Gram matrices commute and have strictly positive spectra.
Left division by \(B^\top B\) leaves identity columns on \(I^c\), so the remaining minor is principal with positive sign.
In Fourier coordinates this minor is \(\det(U^*\operatorname{diag}(e^{2y_r})U)\).
Thus the original integer determinant is positive and the prefactor is exactly \((\det B)^2\).
Centering adds \(2k(a-b)\) to the term \(2qb\) in the logarithm.
In (3) the conjugation on the first factor gives squared moduli, and each row set receives its own product of diagonal weights.
Setting the weights to one and varying a single entry gives total mass one and marginal \((XX^*)_{rr}\), including a zero row.
The bound by the sum of all positive \(y_r\) gives \(\log\Delta\le 2qb+2\sum_r y_r^+=2qH_q\).

For every \(h\ne0\bmod q\), differencing the complete quadratic sum kills every shift except zero since \(2h\) is invertible.
Hence \(2q|K_{rs}|\ge\sqrt q-1\) off the diagonal, with no reality assumption on \(K\).
The tilted columns are orthonormal since \(U^*DU=W\).
The weight ratio on nonzero minors is \(2^{|J\cap E|}/\det W\le 2^k\), and zero minors stay zero.
Convexity therefore gives (5) with precisely the loss \(k\log 2\).
On \(E\) the difference from \(\theta\) uses \(2W^{-1}-I_k\), with eigenvalues \((1-t)/(1+t)\).
On the complement the reversed difference uses \(I_k-W^{-1}\), with eigenvalues \(t/(1+t)\).
Their lower bounds on \([0,1]\) give the two cross sums with factor \(1/2\), which cancels the 2 in (5).
Hermitian symmetry and centering give
\[
  2\sum_r p_rx_r
  \ge \sum_{r\in E,\ s\notin E}|K_{rs}|^2(x_r-x_s)
  \ge \frac{c_q}{q}\left(|E^c|\sum_E x_r-|E|\sum_{E^c}x_s\right)
  =c_q\sum_r x_r^+ .
\]
This includes zero coordinates and the constant case \(x=0\).
The two nonzero integer determinants give \(a,b\ge0\), so \(2\min(\theta,1-\theta)=1-1/q\ge c_q\) implies \(2((1-\theta)b+\theta a)\ge c_q\max(a,b)\).
Together with \(H_q\le\max(a,b)+q^{-1}\sum x_r^+\) this proves the lower side of (1).

### Transfer and quantifiers

In a hypothetical shrinking sequence for the full contract, discard zero roots and pass below \(\log 2\) and Smyth's \(\log\theta_0\), where \(\theta_0^3-\theta_0-1=0\) and \(\theta_0>1\).
Content, leading coefficients and nonzero constant coefficients then have modulus one, and some irreducible factor has positive measure at most the original total.
For \(L=\mathbb Q(\alpha^n)\subsetneq K=\mathbb Q(\alpha)\), all extensions above each embedding of \(L\) give the same modulus of \(\alpha\).
The unit \(\gamma=N_{K/L}\alpha\) has strictly smaller degree and \(m(\gamma)=m(\alpha)/[L:\mathbb Q(\gamma)]>0\).
Descent terminates with all powers preserving degree.
Smyth's bound gives reciprocity at the endpoint, where nontorsion excludes the linear exceptions and all grid zeros.
This uses only the reduction in C911, with no interval boundedness hypothesis.

For fixed \(0<M_0<(\log2)/8\), the prime cutoff \(M_0/\mu_i-1\) tends to infinity, so its largest admissible prime tends to infinity and primes above \(2d_i\) exist independently.
On a subsequence satisfying (7), \(q\ge5\) gives \(c_q\ge1/16\) and \(H_q\le16(Cj+\theta\log2)\).
C147 v52 (2) uses the complete grid including one, the convex maximum with both Lipschitz weights one, measure budget \((j+1)\mu\) and degree budget \(2d\).
Its absolute error is \(O(M_0+2d/q)=O(1)\).
Both logarithms are integrable even at circle zeros, as is the logarithm of the nonzero difference since \(j\mu\ne\mu\).
The integrated triangle inequality gives \(m(F_j-P)\le H+\log2\), hence a bounded quotient by \(j\) on this same subsequence.

I checked the first divergence in C917 v111 (2) with \(p=j\to\infty\), exponent one, \(b=p\) in that proof and both corrections one.
The actual pair is \(F_p,F_1\) with unweighted exterior depth \((p+1)\mu\) and positive signed depth \((p-1)\mu\).
For each exterior occurrence with negative sign, its \(p\)-th power occurs with positive sign.
The surviving pole forces infinitely many occupied indices of \(a_i=f_{pi}\) in the notation of v111.
The quotient exponents \(pa-D_pa\) occupy at most \(2T\) places through the \(T\)-th occupied index \(N\) of \(a\).
Under bounded difference cost divided by \(p\), v24 (1) and v26 (3) give a common variation bound through \(2N\) eventually for each fixed \(T\), since the extra cost is \(O_{M_0}((1+2T)^2/p)\).
For \(p>2\) the missing harmonics there use only earlier columns.
Each unit column has squared norm at most \(\sum_{l\ge1}(pl)^{-2}\), so the triangle inequality bounds the omitted terms in \(\ell^2\) by a constant times \(p^{-1}\sum_{i<N}|a_i|\).
Even reflection and Parseval then give a measure with the same bound up to an absolute factor.
The induction using v95 (4) bounds that earlier mass at each fixed rank before the missing terms are taken to be small.
The first remaining coefficient survives because the clearing multiplier has constant one.
Thus v110 (2) applies with one rank-independent cost and reaches \(N\) from \(2N\) once \(\log p\ge2A\) in its notation.
Choosing a fixed \(T\) above the resulting mass bound contradicts integrality.
No lower bound on \(j\mu\) enters.

For each admissible choice on any infinite subsequence, failure of divergence of \(\log\Delta/(qj)\) gives a bounded further subsequence retaining the first three conditions.
Conversely a bounded choice prevents divergence.
This verifies the exact negation with one shrinking sequence and universal quantifiers over its subsequences and admissible choices.
The contradiction applies to each such hypothetical sequence, without producing one.
The product formula \(\prod_\beta |1-\beta^{eq}|\le 2^d e^{eq\mu}\) would make (8) sufficient since \(2d\log2+q(j+1)\mu=O(q)\) there.

### The fixed computations and the two witnesses

I inspected all of J215 and ran `python -B mathematics/computations/programs/Yin_J_G0215/certificate.py` from the repository root with Python 3.13.15.
It exited successfully.
For each of \(d+1\) nonzero distinct integers \(h\), multiplication modulo \(w^j-h\) is diagonal in evaluation coordinates and has determinant \(\prod_{w^j=h}P(w)=F_j(h)\).
The permutation expansion checks the degree-\(d\) proposals even with repeated powered roots.
The monic divisions produce \(\Phi_{42}\) and \(\Phi_{210}\), and \(T_5=123\) for the quadratic trace recurrence.
The prime and degree tests, column rotations including \(c=0\), dot products, shift of the ordinary square by \(-d\) and both nonzero-square lists agree with the definition.
In the integer elimination each changed row scales the determinant by \(p/g\), so the correction \(g/p\) and the swap signs are correct.
In the rational elimination the removed pivot row at index \(i\) moves past exactly \(i\) rows, accounting for the sign before expansion.
The zero-pivot and zero-tail exits cannot certify a nonsingular case.

I also reconstructed the inputs in memory, using the divisor product through degree 48 for \(\Phi_{210}\), Newton sums at multiples of \(j\) for the full powers, cyclic autocorrelations and the test \(c^{(q-1)/2}=1\bmod q\) for column choice.
Fraction-free elimination with exact division by the previous pivot gave all nine signed integers independently.
I compared them in full with a second run under `-O`.
The triples in order \((\det B,\det A,\Delta)\) for \(j=2\) were
\[
  (1,1,542945)\quad(q=11),\qquad
  (-1,-1,45913993702060581183681)\quad(q=37).
\]
At \(j=5,q=101,d=50\) I obtained \(2-T_{101},2-T_{505}\) and a positive 473-digit determinant congruent to \(276215454\bmod 1000000007\).
With assertions disabled the three documented controls failed respectively at \(h=1\), the period check and primality.
All arithmetic was exact and the inputs were internal to the retained program.
These checks establish only the stated instances.

The roots of \(\Phi_{12}\) have order twelve, excluding a zero on the two grids at \(q=11\), but this polynomial has zero logarithmic measure.
For the degree-ten input I checked the coefficients against Leh33, §13, p. 477 and the Salem identification used in C226.
As a check, its trace polynomial \(x^5+x^4-5x^3-5x^2+4x+3\) has signs \(-,+,-,+,-,+\) at \(-2,-3/2,-1,0,2,3\).
Modulo two it has no linear factor and has remainder \(x\) modulo \(x^2+x+1\), so it is irreducible.
An interior real embedding makes the quadratic discriminant \(x^2-4\) negative, confirming degree ten and the sole expanding conjugate.
The fiber above its \(n\)-th power has size one, equal by separability to the relative field degree for every \(n\ge1\).
Thus \(P_L\in\mathcal P\), and the second row contradicts (8) for every \(C>0\).
Both rows have trivial endpoint cokernels.
I verified \(10^{10}P_L(11/10)=-10741979489\), so \((11/10)^8>2\) puts the second input above the allowed measure budget in (7).

### Uniformity of the squarefree family

For each added order the four distinct primes give the displayed totient and a simple reciprocal factor disjoint from all others and from the quadratic seed.
Each prime minus one is at most the corresponding degree contribution, so \(q>2d\) exceeds every parameter prime.
No added order divides \(jq\).
Prime powering has one preimage of the old order and \(j-1\) of the enlarged order per primitive root, giving \(v_i^{j-1}\) in the full power.
The binomial formula for \(u\) has value one at one.
All powers used in its product and the two successive quotients permute the nonidentity grid, so every added factor has signed grid product one, also after powering.
The two signed endpoints are \(2-\lambda^n-\lambda^{-n}\) at \(n=jq,q\), with absolute value \(\lambda^n(1-\lambda^{-n})^2\).
This gives the first bound of (9).

The reflected linear logarithm at frequency one contributes minus half its reflected base, also on the boundary by the square-summable radial limit.
The linear coefficients of \(u,v_i\) are \(-1,1\), including when one of the primes is two.
Rotation kills the first harmonic after substitution of \(z^j\).
The full multiplicities therefore give \(\lambda^{-1}-\lambda^{-j}+jt/2\) for the quotient.
Its modulus is bounded by the integral of the absolute log ratio, equal to \(2H-(j+1)\mu\), giving \(H\ge jt/4\).

For this family the relevant grid quantity is \(H_q-b=\eta_q(B^{-1}A)\).
In v152 the names of the two circulants occur in the opposite order.
For each \(e=1,j\), the reflected bases \(b_\beta\) satisfy
\[
  \sum_\beta\log^-|1-b_\beta^q|\le d\log2+qe\mu
\]
by the nonzero integral determinant and the bound \(\log2\) on each positive part.
This controls both interpolation errors of C147 v52 (1) at this grid.
Near a singularity the sampled logarithm is controlled by the product factor and the centered singularity is integrable.
Away from it both affine interpolation and centered averaging cancel linear terms, leaving summable inverse-square errors in cell distance.
Convexity on the two partitions gives both directions for the positive part of the log ratio even with torsion away from the grid.
Consequently \(H_q-b=H-\mu+O((j+1)\mu+d/q)\) with absolute constants.
Since \(b\ge0\), \(d/q<1/2\) and \(\mu=\log\lambda\) is fixed, \(H_q\ge jt/4-O(j)\).
The bounds \(1/16\le c_q\le1/4\) control the positive term and the error respectively in (1), giving \(t/64-O(1)\) after normalization by \(qj\).
Taking arbitrarily many distinct auxiliary primes also allows \(j\to\infty\).
This excludes a uniform \(C(qj+\log|\det A\det B|)\) bound on the enlarged class.
All these inputs are reducible with torsion roots and fixed positive measure.

### Sources and limits of reuse

I checked [Hu26](../../literature/pdf/Hu26--hexagon-v2.pdf#page=1) in the retained 42-page copy, SHA-256 `55F20F722FDAED951875946DF7ACDA0EB2458FF0336D9404BF50D2179AE76A4E`.
Page 1 prints `hexagon:2612.01847v2` despite the v1 address recorded in the bibliography.
I inspected pp. 1–11, 28–30 and 37–38 at the passages described in v198.
Theorem 2.1 concerns independent tuples with replacement and rational entries, and (3.2) isolates the error when both new indices separately lie in the sampled spans.
The integer-minor argument in (2.1)–(2.3) averages over both tuples and uses singular values of \(T/q\) in the probability convention.
Theorems 1.2 and 9.1 have the stated upper-bound hypotheses, and §13.1 distinguishes prescribed geometry from aggregate exterior bounds.
The nonintegral transfer example also checks directly at \(5\bmod11\), where \(5^5=1\), \(P_0(5)=0\) and \(F_2(5)\ne0\) in that field.

There is a wording issue in Hu26 on pp. 8 and 10.
With \(g\) constant, (3.6) yields \(\rho\ge(11/60)k m(f)/p\) under \(\rho<1/60\).
For small \(k m(f)/p\) this is compatible with the displayed assumption on p. 8, although p. 10 calls it a contradiction.
For \(m(f)=0\) even the strict comparison there fails.
The non-strict bound already implies the conclusion of Theorem 2.1 in this case of constant \(g\).
This qualification leaves the statement cited in v198 intact.
Hu26 and the Ope26o tensor and circuit comparison are motivational only.
I did not audit the internal inverse-theorem machinery, verify the live URL or repeat the reported literature search.

I found adequate source identification for the uses in v198.
I reused the Kni14 v3 statement checks in R1645 and R1745 for (1) on p. 1 and Theorem 7 on p. 16, checking the full-size substitution \(F=\bar X,\ G=\operatorname{diag}(t_r)X\) and the local alternating expansion directly.
I used the source units below for the other classical inputs at their stated scopes, without a new full audit of their originals.
The current proof bodies of C147 v52 through line 115 and C917 v24, v26 and v110 through lines 246, 612 and 211 match the digests in R1304, R1543, R1545 and R1693 respectively.
The current v111 through line 283 matches R1751's checked version, with the earlier-mass qualification of R1693 present.
I compared the actual v152, v155 and v156 passages with R1751, R1754 and R1755, allowing for their citation and absolute-value clarifications.
I reused the earlier findings only for the interfaces below, keeping the recorded self-reviews distinct.
No applicable local erratum or unresolved indispensable premise surfaced.
This is an agent review of the fixed argument with exact computational reproduction, without a recursive re-audit of every antecedent, proof-assistant verification or a completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v198 statement](../../claims/Yin_C_G0917_v198.md#statement) | Entire statement, full power convention, multiplicities and all claimed conclusions. |
| [Finding](#finding) | [v198 columns](../../claims/Yin_C_G0917_v198.md#columns) | Primes, degree, nonvanishing, Fourier grid, column selection, scales and (1). |
| [Finding](#finding) | [v198 proof](../../claims/Yin_C_G0917_v198.md#proof) | Full proof of (1), positivity, integrality and recovery, including both endpoints of the estimate. |
| [Finding](#finding) | [v198 recovery](../../claims/Yin_C_G0917_v198.md#recovery) | Cyclic shifts, absence of overlap, unique monic square root and exact rational denominator test. |
| [Finding](#finding) | [v198 compression](../../claims/Yin_C_G0917_v198.md#compression) | Principal minor sign, squared denominator, centering, (2)–(3), marginals and upper estimate. |
| [Finding](#finding) | [v198 projection](../../claims/Yin_C_G0917_v198.md#projection) | Complete sum, both odd prime classes, tilted weights, spectral inequalities, cross terms and constants in (4)–(6). |
| [Finding](#finding) | [v198 criterion](../../claims/Yin_C_G0917_v198.md#criterion) | Full-domain reduction, all subsequence quantifiers, prime choices, two-sided interpolation, divergence, sufficiency and exact negation of (7). |
| [Finding](#finding) | [v198 witnesses](../../claims/Yin_C_G0917_v198.md#witnesses) | Implication from (8), both exact examples, Salem and power-degree conditions, endpoint signs, cokernels and measure exclusions. |
| [Finding](#finding) | [v198 family](../../claims/Yin_C_G0917_v198.md#family) | Full analytic proof of (9) for every specified prime and degree, signed products, multiplicities, first harmonic, off-grid torsion, constants and simultaneous growth. |
| [Finding](#finding) | [v198 sources](../../claims/Yin_C_G0917_v198.md#sources) | Hu26 edition, sample law, normalization, inverse hypotheses and limitations, nonintegral quotient, Ope26o comparison and search limits. |
| [Finding](#finding) | [J215 scope](../../computations/programs/Yin_J_G0215/readme.md#statement) | Both unimodular cases and the degree-50 sample with the specified ordering and shift. |
| [Finding](#finding) | [J215 programs](../../computations/programs/Yin_J_G0215/readme.md#programs) | Complete inputs, prime and degree checks, polynomial construction and the two exact algorithms. |
| [Finding](#finding) | [J215 power and columns](../../computations/programs/Yin_J_G0215/readme.md#checking-the-full-powers-and-matrix-entries) | Multiplication norm, interpolation at distinct arguments, rotations and entrywise Gram comparison. |
| [Finding](#finding) | [J215 arithmetic](../../computations/programs/Yin_J_G0215/readme.md#exact-determinant-arithmetic) | Pivot choices, gcd corrections, rational expansion, zero cases and signs. |
| [Finding](#finding) | [J215 reproduction](../../computations/programs/Yin_J_G0215/readme.md#reproduction) | Documented root command, standard library and complete run without persisted outputs. |
| [Finding](#finding) | [J215 outcome](../../computations/programs/Yin_J_G0215/readme.md#outcome) | All nine signed integers, recurrence, digit count and residue, polynomial sign, three negative controls and finite limits. |
| [Finding](#finding) | [J215 native certificate](../../computations/programs/Yin_J_G0215/certificate.py) | Entire fixed file, every routine and embedded input, executed and checked against independent exact arithmetic. |
| [Finding](#finding) | [C917 v152 transfer](../../claims/Yin_C_G0917_v152.md#transfer) | Full lists, determinant products and positive logarithm in (2) with the denominator named B in v198. |
| [Finding](#finding) | [C917 v152 grid](../../claims/Yin_C_G0917_v152.md#grid) | Extension of (3) on one moving grid when torsion is allowed elsewhere. |
| [Finding](#finding) | [C917 v152 comparison](../../claims/Yin_C_G0917_v152.md#volume) | All sizes and positions of minors in the earlier carry argument, for comparison only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Deficient rational linear observations at the original degree, for comparison with recovery. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#observations) | Dimension, invisible denominators and scope of subsequent processing. |
| [Finding](#finding) | [C143 v1](../../claims/Yin_C_G0143_v1.md#quadratic-residue-projection-model) | Section 1 differencing with a nonzero multiplier only, separating its real model from the modulus estimate. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Reduction of a shrinking sequence to reciprocal nontorsion units preserving every degree. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Relative norm, equal extension moduli, degree decrease and positivity in (17)–(19). |
| [Finding](#finding) | [C147 v52 interpolation](../../claims/Yin_C_G0147_v52.md#interpolation) | Both root-kernel errors (1), including logarithmic singularities off the sampled points. |
| [Finding](#finding) | [C147 v52 convex test](../../claims/Yin_C_G0147_v52.md#convex) | Formula (2) at primitive order one, common cells, both weights one and degree cost twice the degree. |
| [Finding](#finding) | [C917 v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | First limit of (2) under (1), growing prime and exponent one with no corrections. |
| [Finding](#finding) | [C917 v111 data](../../claims/Yin_C_G0917_v111.md#data) | Singleton prime set, actual numerator and denominator, signs and full normalization. |
| [Finding](#finding) | [C917 v111 list](../../claims/Yin_C_G0917_v111.md#identity) | Euler indices, trace difference, exterior power pairing and surviving pole. |
| [Finding](#finding) | [C917 v111 omitted harmonics](../../claims/Yin_C_G0917_v111.md#missing) | First bound in (8) through twice the occupied index, restricted to multiples of one prime. |
| [Finding](#finding) | [C917 v111 radial argument](../../claims/Yin_C_G0917_v111.md#radial) | First assertion of (5), integral exponents, earlier mass, common interpolation bound and order of limits. |
| [Finding](#finding) | [C917 v111 specialization](../../claims/Yin_C_G0917_v111.md#prime) | Growing prime case with the full divisor and no extra lower endpoint on the measure window. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Successive integral binomial removal at constant one. |
| [Finding](#finding) | [C917 v24](../../claims/Yin_C_G0917_v24.md#statement) | Integer radial estimate (1) at the actual nonzero difference and bounded occupied count. |
| [Finding](#finding) | [C917 v26](../../claims/Yin_C_G0917_v26.md#reflection) | Reflection in (2) at frequency one and radial interpolation (3) at fixed rank in v111. |
| [Finding](#finding) | [C909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected linear logarithms on the closed disk, Fourier sign and factor two. |
| [Finding](#finding) | [C917 v95](../../claims/Yin_C_G0917_v95.md#cutoff) | Coefficient extraction in (3)–(4) with empty additional list after previous columns are removed. |
| [Finding](#finding) | [C917 v110 statement](../../claims/Yin_C_G0917_v110.md#statement) | Single real even measure in (2), unweighted depth, normalization and trimmed range. |
| [Finding](#finding) | [C917 v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime budget and pairing of negative occurrences. |
| [Finding](#finding) | [C917 v110 product sum](../../claims/Yin_C_G0917_v110.md#weight) | Uniform weighted product sum used for the exceptional angles. |
| [Finding](#finding) | [C917 v110 angles](../../claims/Yin_C_G0917_v110.md#angle) | Angular estimate and contour hypotheses used by the single-measure argument. |
| [Finding](#finding) | [C917 v110 iteration](../../claims/Yin_C_G0917_v110.md#iteration) | Depth gain and total exceptional length in the signed iteration. |
| [Finding](#finding) | [C917 v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Uniform bound independent of rank and applicability at twice the occupied index, using reviewed interpolation inputs. |
| [Finding](#finding) | [C226 v1](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Only the irreducible Salem polynomial and all-power fiber argument. |
| [Finding](#finding) | [C219 v1](../../claims/Yin_C_G0219_v1.md#expanding-prime-count) | Equal embedding fibers and one expanding conjugate. |
| [Finding](#finding) | [C247 v1](../../claims/Yin_C_G0247_v1.md#excess-two-salem-classification) | Exact Lehmer factor identification only. |
| [Finding](#finding) | [C917 v156 construction](../../claims/Yin_C_G0917_v156.md#padding) | Squarefree seed and distinct cyclotomic orders as precedent, with the new period checked independently. |
| [Finding](#finding) | [C917 v156 harmonic](../../claims/Yin_C_G0917_v156.md#large) | Powered multiplicities and first harmonic calculation for comparison with the unrestricted auxiliary primes. |
| [Finding](#finding) | [C917 v156 quotient](../../claims/Yin_C_G0917_v156.md#permutation) | Nonintegrality of the degree-two example by evaluation modulo eleven. |
| [Finding](#finding) | [C917 v155](../../claims/Yin_C_G0917_v155.md#units) | Binomial formula and signed product one under the applicable grid permutations. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, pp. 1–2, total natural logarithm, integrability and root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with boundary roots, after removal of any initial monomial. |
| [Finding](#finding) | [Smy08 edition](../literature/Smy08/Yin_U002.md#smy08-u002) | Survey edition and inspection scope of the nonreciprocal input selected in C911. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Section 5.1 (15), total nonreciprocal gap and reciprocal sign convention. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for the terminal nonzero nontorsion algebraic integer. |
| [Finding](#finding) | [Sou07 U001](../literature/Sou07/Yin_U001.md#sou07-u001) | Notes pp. 10 and 15, complete odd-modulus sum and differencing attribution. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | 2017 notes pp. 3 and 6–7, primitive roots, degree and integral coefficients. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Printed and local page correspondence for the historical example. |
| [Finding](#finding) | [Leh33 scan](../../literature/pdf/Leh33.pdf#page=17) | Printed p. 477, §13, checked the exact polynomial visually. |
| [Finding](#finding) | [MS26 U001](../literature/MS26/Yin_U001.md#ms26-u001) | Retained exact identification of the degree-ten Salem factor in the case (6,5) only. |
| [Finding](#finding) | [Hu26 printed v2](../../literature/pdf/Hu26--hexagon-v2.pdf#page=1) | Printed identifier, title, pages 1–5, Fourier and modal conventions and Theorem 1.2. |
| [Finding](#finding) | [Hu26 local rank](../../literature/pdf/Hu26--hexagon-v2.pdf#page=6) | Pages 6–11, Theorem 2.1, (2.1)–(2.3), (3.2), (3.6), the sparse-case qualification and the statement of Theorem 4.1. |
| [Finding](#finding) | [Hu26 inverse hypotheses](../../literature/pdf/Hu26--hexagon-v2.pdf#page=28) | Pages 28–30, Theorem 9.1, (9.1) and the use of the scale interval. |
| [Finding](#finding) | [Hu26 minor geometry](../../literature/pdf/Hu26--hexagon-v2.pdf#page=37) | Pages 37–38, §13, especially the distinction in §13.1. |
| [Finding](#finding) | [Ope26o U001](../literature/Ope26o/Yin_U001.md#ope26o-u001) | Theorem 2.2 and Lemma 3.1, four-corner tensor and two-block list only. |
| [Finding](#finding) | [Ope26o circuits](../literature/Ope26o/Yin_U001.md#convolution-and-applicability) | Pages 36–39, scope of circuit bounds for comparison only. |
| [Finding](#finding) | [R1645](Yin_R_G1645_v1.md#source-completeness-and-prior-evidence) | Kni14 v3 (1), p. 1, ordinary transpose and maximal minors. |
| [Finding](#finding) | [R1745](Yin_R_G1745_v1.md#source-completeness-and-earlier-findings) | Kni14 v3 Theorem 7, p. 16, top coefficient for a rectangular matrix. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Rank threshold and primitive kernel comparison in C910 v16. |
| [Finding](#finding) | [R802](Yin_R_G0802_v1.md#g0143v1-isolated-whole-finding) | Self-review of the nonzero-frequency calculation in the real model of C143. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Unit selection and power-degree reduction in C911. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the norm product and existence descent in C231. |
| [Finding](#finding) | [R1304](Yin_R_G1304_v1.md#finding) | Both interpolation errors and the two convex inequalities of C147 v52. |
| [Finding](#finding) | [R1751](Yin_R_G1751_v1.md#finding) | C917 v152 transfer and grid extension, and the checked current growing-prime argument in v111. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | C917 v111 difference limit at growing primes, including the earlier-mass qualification and v110 input. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Integral Euler recursion in v22. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Integer radial bound and absorption in v24. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Signed reflection and radial interpolation through twice the endpoint in v26. |
| [Finding](#finding) | [R1483](Yin_R_G1483_v1.md#finding) | Boundary logarithm limit and reflected coefficients of C909 v7. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Clearing multiplier and fixed-rank induction in v95. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure estimate in v110, excluding the separate local norm branch. |
| [Finding](#finding) | [R513](Yin_R_G0513_v1.md#current-joint-minor-finding) | Self-reviewed Salem control and power-degree scope for C226. |
| [Finding](#finding) | [R509](Yin_R_G0509_v1.md#current-finite-prime-finding) | Self-reviewed fiber count of C219. |
| [Finding](#finding) | [R523](Yin_R_G0523_v1.md#current-excess-two-salem-finding) | Exact factor and trace verification for the Lehmer input of C247, without a new run of J1. |
| [Finding](#finding) | [R1754](Yin_R_G1754_v1.md#finding) | Signed unit products of v155 under coprime grid permutations. |
| [Finding](#finding) | [R1755](Yin_R_G1755_v1.md#finding) | Quadratic transfer, squarefree factors and first harmonic of v156, and the distinction between the two minor identities in v152. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected assignment and unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted degree and limits of a counterexample to a sufficient condition. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives, for comparison of scope only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 full arithmetic observation requirement, for context only. |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | Work and edition records for Hu26, Kni14, Den09, Leh33, Sou07, Bel17 and Ope26o. |
