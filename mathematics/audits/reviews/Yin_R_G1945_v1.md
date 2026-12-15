---
author: Yin
---

# Independent review of the last normalized derivative with an exterior root and its arithmetic denominator

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-15T18:28 UTC I found [C934 v8](../../claims/Yin_C_G0934_v8.md#statement) mathematically supported at its stated scope.
This includes the upper estimates and strict positivity in (1), optimality in (2), the uniform implication (3), the arithmetic assertions (4)–(10), the conditional reduction and the three exact rows of (12).
The existence of a common bound in (11) remains open.
Neither alternative of the unrestricted Lehmer problem follows from the examples.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, a development summary or a proposer defense.
I verified SHA-256 `ED338CBDBBDB40C4175EFCB820A4BFC9EA4ABB8309DEE581B738991C3F9D976A` before inspecting the 31,048-byte working file.
This finding covers that input before any decision append.
I read the assignment, local rules, Task and allocation, then the candidate, mathematical inputs and source evidence.
The candidate itself identifies earlier dependency reviews.
I formed my first findings before consulting those verdicts, selections and bindings, then compared their actual coverage with the uses below.
No local mathematics erratum file was present.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Positivity and both upper bounds

The factorial normalization gives leading coefficient one at every degree and divides each derivative by its actual degree.
The root formula and Pri08 give \(0\le m(R_{j-1})\le m(R_j)\), from \(R_0=1\) through \(R_N=H\).
Thus \(A\) has no exterior root, so no exterior root of \(R\) is multiple and \(B\) cannot vanish identically.
The monic factors \(G,A_0\) of \(A\) each have zero measure.
Removing \(G\) subtracts \(m(G)\) from the height and preserves the quotient almost everywhere.

Zero excess would imply domination on the entire circle by continuity, including at a denominator zero.
Coprimality would then exclude such a zero of \(A_0\).
For \(t<1\) in the stated interval, strict Rouché comparison with \(zA_0\) counts the full degree \(\deg A_0+1\) inside the disk.
The leading term cannot cancel because \(\deg B_0\le\deg A_0\).
On a small circle isolating an exterior root at \(t=1\), the positive boundary minimum for \(R/G\) exceeds \((1-t)\max |B_0|\) there for \(t\) close enough to one.
This contradicts the preceding count.
The argument includes \(n=1\), when \(A=1\).
For real reciprocal or anti-reciprocal \(H\), at \(n=N\) we would have \(B(z)=\pm z^{N-1}A(1/z)\), contradicting strict positivity for either sign by equality of the boundary moduli.

The unsigned binomial symbol is \((1+z)^{n-1}(1+uz)\) since \(j\binom nj/n=\binom{n-1}{j-1}\) for \(j>0\).
Its multiplicative measure is one for each phase, including coincident symbol roots.
The output has degree \(n\) and leading coefficient \(u\), so the composition bound gives an upper bound \(m(R)\) for every phase.
The logarithm of the modulus of the joint polynomial is integrable.
Tonelli on its two nonnegative parts justifies both orders of integration on the probability circles.
The inner linear formula gives \(\log\max(|B|,|A|)\) also when exactly one entry vanishes, and the simultaneous zeros occur over a finite set of \(z\).
The average therefore equals \(\delta\), with no degree factor or limiting interchange.

### Optimal height and the uniform comparison

Over \(\mathbb Q[z]\) the monic gcd is unchanged by extension to \(\mathbb C\).
The leading coefficient of \(qA_0\) is \(q\), so a common content prime would allow division of \(q\) by that prime.
After a common Laurent shift, cross multiplication and coprimality give a single rational polynomial multiplier of the reduced integer pair.
Gauss's lemma forces the scalar denominator of this multiplier in primitive form to divide both contents, hence to be one.
The multiplier adds its nonnegative logarithmic measure to the height.
This proves attainability and minimality even among unreduced Laurent presentations.

I checked the one-circle comparison through the length bound of C147 v199.
The common analytic denominator has constant term \(e^h\), and reflection of interior zeros and the square-summable logarithm series at circle zeros yield combined coefficient energy at most two.
The first nonzero integer coefficient of the numerator is divided by \(e^h\), giving separation \(c=e^{-H_0}\).
For the rounding mesh \(c/4\), the second and fourth moment estimates give respectively the large-coordinate entropy bound and a bound linear in the squared weight \(v\), using \(v\log(1+1/v)\le1\) for \(v>0\).
Zero weight costs nothing.
Choosing the digit bound before the energy tolerance makes (5) there strict.
Polynomial sumset growth bounds the shift count before the next cutoff is chosen, and disjoint bands give the required small energy outside the enlarged shifts.
The entropy deficit forces a collision, and the total error from rounding and the two restored tails is less than \(3c/4\) per coefficient.
Separation forces an exact relation with both differences nonzero, uniformly in the exponents.

In v4 a strict violation survives removal of finitely many zeros.
The inequality \(1-1/t\le\log t\) for \(t\ge1\) bounds the integrated positive difference in the short presentation by the length bound times the excess.
On a subsequence the integer coefficients are fixed and each exponent relation stabilizes.
Finite generation lets one choose a violating point satisfying all eventual relations before choosing the kernel power.
Since the surviving Fourier terms have phase one, the integral of the kernel of power \(J\) in \(s\) coordinates is at least its constant coefficient \((4^{-J}\binom{2J}J)^s\ge(2J+1)^{-s}\) for all sufficiently late indices at fixed \(J\).
Choosing \(J\) large makes the exponentially small tail outside a fixed neighborhood less than half this lower bound, forcing positive mass there uniformly in those indices.
This contradicts vanishing excess at fixed height.
Thus (5) of v4 applies to \(qB_0,qA_0\) without a content restriction.
Their height is \(\log q+\delta\le\log Q+M\) and domination would give zero excess.
The strict threshold gives \(\mu\ge\delta\ge\eta(\log Q+M)\), with no monotonicity assumption on \(\eta\).

### Cancellation, prime powers and coefficients

In characteristic zero the gcd with the derivative removes exactly \(e_i-1\) copies of each distinct factor.
The remaining pair is equivalent for clearing denominators to \(D/L,U/(nL)\).
Primitivity of \(D\) forces a multiple \(Lt\), and the residual condition is precisely \(n\mid t\operatorname{cont}U\).
The factor multiplying \(U\) in \(V'\) is primitive, so the same \(b\) works before cancellation with \(\lambda\) in place of \(L\).
The integral divided derivative \(Y_k\) has leading coefficient \(\binom Nk\), giving the asserted divisibilities.
In the degree-sixteen example I obtained \(G=z-1/2,\ A_0=z-1,\ B_0=5/8-3z/4\) and \(\operatorname{cont}V'=24\), confirming the drop from 16 to 8.

The real part of each reciprocal factor's logarithmic derivative on the circle, after multiplication by \(z\), is half its degree.
Each remaining root in the closed disk contributes at least \(1/2\) away from the finite exceptional set.
If this covered all factors, the expanded difference of squared moduli would give domination.
Hence some exterior factor is nonreciprocal and occurs once.
If monic, it would give a nonzero algebraic integer other than one with multiplicative measure at most \(e^{1/5}<5/4<\theta_0\), contradicting Smy71.
The other normalized factors have nonnegative log measures, and \(x^3-x-1\) is increasing above one and still negative at \(5/4\), below its root \(\theta_0\).

The coefficients \(jf_j\) give the truncated minimum in (5), even with missing terms.
A nonzero constant reduction passes the derivative test, and each finite multiplicity is the sum with weights \(e_i\), including collisions and degree losses.
A squarefree reduction of \(D\) with \(p\nmid L\) preserves a simple root from an exterior factor.
For squarefree \(n\) the extra prime is counted independently of \(L\), including the empty product at \(n=1\).
The quartic gives \(V=2z^2+z+4\) with odd derivative content and \(q=4\).
For \(z^{p^2}+pz+2\), the root product forces an exterior root, the normalized derivative has all roots strictly inside and the derivative content is \(p\), so only one power cancels.

The identity \(u_kV'=(k+1)Y_{k+1}\) gives the integral content ratio for all primes.
For \(p\mid n,\ p>k\), both \(k!\) and \(\binom Nk\) are units at \(p\).
Modulo \(p^c\), reversing the \(k+1\) factors gives the sign \((-1)^{k+1}\), including zero products at the endpoints.
At most one factor can carry the prime, even when \(k=p-1\).
This gives (7), the equivalence (8) at exponent one and the stated necessary support restriction at higher powers.
Translation over the algebraic closure preserves that support by Frobenius, so the first surviving exponent gives the multiplicity constraint.
No converse from support alone at higher powers is used.

Direct differentiation gives (10).
Division at infinity gives the second term \(2r_2/n-(n-1)r_1^2/n^2\), which becomes (9) by \(2h_2=a_1^2-T_2\).
The constant ratio at \(n=1\) also handles \(N=1\) without dividing by \(N-1\).
Division with leading denominator coefficient \(q\) gives denominators dividing \(q\) and \(q^2\), respectively.
For nonzero \(a_1\) this gives \(q\ge N/\gcd(N,a_1)\ge N/|a_1|\), proving the stated divergence.

### Records and the full observation

At multiplicative measure at most two, the coefficient bound \(2\binom ji\) at degree \(j\) gives finiteness and the constant two ensures attainment.
For any positive log measure at most \(1/5\), the least degree attaining the minimum up to the input degree is positive and gives a strict decrease.
The leading and nonzero constant coefficients have absolute value one, and deleting a zero root or selecting a proper positive-measure factor would contradict the decrease.
After a sign change Smyth's theorem gives reciprocity, and inversion has no fixed root, giving \(d=2g\).
This covers all competitors, including reducible and nonprimitive inputs.
Cyclotomic factors preserve measure and reciprocity up to sign, including repetitions, \(z-1\) and the empty product.
Applying (3) with \(M=1/5\) and the same \(Q\) for all these records gives the claimed minimum bound for the full domain.

With \(P\) fixed, take \(C=z^l-1\) and let \(l>d\) tend to infinity.
The finitely many lower coefficients of \(R_g\) tend to zero by (10).
Once their absolute sum is below one, the leading term dominates at every modulus at least one.
Monotonicity then gives \(n>g\).
For fixed \(d,C,n\) with \(n\ge g\), the logarithmic derivative recovered from the ratio retains all distinct roots and their multiplicities as poles and residues, even after cancellation.
Monicity determines \(R\).
The first \(g\) coefficients after the leading one have triangular dependence on the reciprocal coordinates with diagonal \(\binom ni/\binom Ni\ne0\) for \(1\le i\le g\).
This verifies rank \(g\) before the quotient and recovery from the full ratio with the specified data.
No recovery from \(q\) alone follows.

The admissible paddings are nonempty for each record, so their positive integer denominators have an attained minimum.
Negation of (11) requires for every \(Q\) some eligible record for which every padding has \(n<g\) or \(q>Q\).
Unbounded minima give no estimate forcing the record measures to zero.
Conversely, on any shrinking sequence of records, each fixed \(Q\) is eventually excluded by (3), proving divergence of the minima.
Failure of the unrestricted gap would supply such a sequence by the strict decreases, so a bounded subsequence of minima on every such sequence would suffice for the gap.

### Finite calibration and evidence

I checked the catalogue header and coefficient rows through degree ten and reran only the record check in J194 with its retained helpers.
There is one row through degree nine, of measure above \(1.280\), and only the stated polynomial among the seven degree-ten rows lies below \(6/5\).
The integer root squarings raise the cutoff to the same power as the measure, using the coefficient sum above and the binomially scaled coefficients below.
Sign substitution and substitution of a power preserve measure, and positive measure descends to an irreducible factor of no larger measure or degree.
I accept the reported exhaustion only as needed through degree ten.
For the specified polynomial the trace polynomial \(t^5+t^4-5t^3-5t^2+4t+3\) has signs \(-,+,-,+,-\) at \(-2,-3/2,-1,0,1\).
Together with the opposite signs of \(P\) at \(1176/1000,1177/1000\) this accounts for all ten roots and gives \(0<m(P)<1/5\) independently of exhaustion.

For all three rows I recomputed both divided derivatives, the \(J_\ell\) and \(W_\ell\) lists and every used sign by exact arithmetic.
The values \(J_\ell(1)=-5,-11,-4\) give exterior roots.
The leading coefficients of \(W_\ell\) are \(11,5,7\), excluding \(K_\ell(-1)=0\).
The sign changes for \(E_\ell,O_\ell\) occur in separate alternating intervals and exhaust their degrees, giving respectively \((4,3),(4,4),(5,4)\) simple positive roots.
The partial fraction numerators \(-O_\ell(x_j)/E_\ell'(x_j)\) are positive and the constant terms in the decompositions are \(0,5/87,0\).
The two reciprocal terms for each pole have nonnegative real parts throughout the closed right half-plane off the poles.
Hence \(\operatorname{Re}(W_\ell(s)/E_\ell(-s^2))\ge1\) off the poles in that half-plane, and at the poles the odd part is nonzero.
The inverse change of variable thus puts all \(K_\ell\) roots strictly inside the disk.
The removed factors contribute only \(-1\), proving \(n=9,10,16\), respectively.

Modulo three I obtained \(J_0'=z^3\) and \(J_1-(z+1)J_1'=-z^3\), with \(J_0(0)=1\) and \(J_1'(0)=2\).
The monic remainders modulo seven have the displayed coefficients and degrees \(8,7,1,0\), ending at one.
The leading coefficients survive at the respective primes and \(J_8(-1)=28\), so the only nontrivial gcd is \((z+1)^5\) in the last row.
The three derivative contents of \(V\) are \(2,2,3\), giving \(b=1,2,1\).
This agrees with (8) at two and five in the middle row and the nonzero derivative modulo two in the last.
The reduced denominators are \(90,55,2448\), independently confirmed by clearing the reduced coefficients.
In the last row \(9^2-2\cdot36=9\) gives the coefficients \(1/2,-(n-1)/68\) in (9).
For \(5\le n<18\), the numerator \(n-1\) is prime to 17, forcing \(34\mid q\) together with the first coefficient.
These three paddings give no lower bound for the minimum over other paddings.

The displayed finite certificates suffice for (12).
I used exact rational and modular arithmetic in memory to check them, with no numerical root approximation or separate program needed as proof evidence.
The catalogue identification retains its existing dependence on J194, its helpers, the native table and the reported external classification.

### Review and source limits

I checked the current one-circle proof directly.
Replacing only its renamed heading in memory by the former heading “One variable” reproduces R1938's digest on the original 19,365 bytes.
The current C147 v199 matches the full-file digest recorded there.
I used R1473 at the matching mathematical passages without assuming its earlier candidate bytes were identical.
The pre-assessment prefixes of C933 v35 and C917 v193 match R1890 and R1897 respectively.
The latter comparison concerns only the multiplier convention.
The integral derivative classification in C875 supplies no premise here.

I reused the retained inspections of Den09, Sha23, Smy71 and Pri08 at statement and applicability depth.
The author-hosted Pri08 PDF was unavailable to my reader, so I used its precise retained statements in L461.
I checked the cited passages in the local Hun74 and Tao11 editions.
I also checked [LS13, Lalín and Smyth, pp. 85–87](https://webhomes.maths.ed.ac.uk/~chris/papers/Lalin_Smyth2013.pdf#page=2) for Cohn's criterion and Theorem 1 with \(h=A\) and delay one, and [ES17, Ellard and Šmigoc, arXiv:1701.07912v1, Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/1701.07912#page=1) for the positive leading signs and interlacing after taking square roots.
These two attributions match the direct arguments.
I found no unresolved source dependency for this argument.
I did not re-audit external proofs or rerun the exhaustive classification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0934_v8.md#statement) | All complex, real and integral hypotheses, definitions, conclusions (1)–(3) and scope of the arithmetic and conditional assertions. |
| [Finding](#finding) | [Stopping and bounds](../../claims/Yin_C_G0934_v8.md#proof) | Monicity, exterior simplicity, cancellation, strict positivity, all phase bounds, both integration orders, reciprocity and the Cohn attribution in LS13, pp. 85–87. |
| [Finding](#finding) | [Minimum height](../../claims/Yin_C_G0934_v8.md#height) | Joint content, every Laurent presentation, attainment, unchanged excess and strict threshold in (3). |
| [Finding](#finding) | [Exact denominator](../../claims/Yin_C_G0934_v8.md#denominator) | Formula (4), divisibility, both minima before and after the gcd and the degree-sixteen example. |
| [Finding](#finding) | [Exterior factor](../../claims/Yin_C_G0934_v8.md#nonmonic) | Logarithmic derivative comparison, multiplicity, the small-measure threshold and nonunit leading coefficient. |
| [Finding](#finding) | [Prime tests](../../claims/Yin_C_G0934_v8.md#primes) | (5)–(6), prime powers, all finite multiplicities, constant reductions, squarefree cases and both examples. |
| [Finding](#finding) | [Original coefficients](../../claims/Yin_C_G0934_v8.md#coefficients) | Both contents at every prime, units for primes above the derivative order, (7)–(8), support and translated multiplicities. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_G0934_v8.md#leading) | (9)–(10), degree-one cases, denominator powers, divisibility and divergence. |
| [Finding](#finding) | [Conditional transfer](../../claims/Yin_C_G0934_v8.md#criterion) | All records, padding limit, full recovery, rank, (11) as a hypothesis, minimum bound, exact negation and both sequence implications. |
| [Finding](#finding) | [Calibration](../../claims/Yin_C_G0934_v8.md#calibration) | Polynomial, record qualification, exterior interval, all entries of (12) and the necessary factor 34. |
| [Finding](#finding) | [Root locations](../../claims/Yin_C_G0934_v8.md#location) | All lists and used signs, interlacing, partial fractions, poles, disk map, removed factors and Hermite–Biehler attribution in ES17, Theorem 1.1. |
| [Finding](#finding) | [Reduced arithmetic](../../claims/Yin_C_G0934_v8.md#arithmetic) | Three primitivity and squarefreeness certificates, modular remainders, gcds, contents and denominators. |
| [Finding](#finding) | [Inputs and scope](../../claims/Yin_C_G0934_v8.md#scope) | Actual dependence, attribution, comparison-only claims and open existence question. |
| [Finding](#finding) | [v4 selection](../../claims/Yin_C_G0934_v4.md#decision-integrated-positive-expansion) | Adoption of the comparison and its one-circle proof with R1938. |
| [Finding](#finding) | [v4 conventions](../../claims/Yin_C_G0934_v4.md#statement) | Integer Laurent ring and probability normalization only. |
| [Finding](#finding) | [v4 comparison](../../claims/Yin_C_G0934_v4.md#comparison) | Pair height and excess, (5) for one circle, uniformity at fixed height and no content assumption. |
| [Finding](#finding) | [v4 proof](../../claims/Yin_C_G0934_v4.md#one-variable) | Entire proof on one circle including (6), stabilized relations and the kernel lower bound. |
| [Finding](#finding) | [Scalar integrability](../../claims/Yin_C_G0934_v1.md#scalar) | Zero sets, integrability and integer nonnegativity in the comparison. |
| [Finding](#finding) | [Short presentation selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of (2) and the review through the exact relation. |
| [Finding](#finding) | [Short presentation](../../claims/Yin_C_G0147_v199.md#height) | Height identity and (2) for arbitrary nonzero integer pairs. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Common denominator, coefficient energy and separation at the first surviving order. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding bounds, small weights, fourth moments and choice of parameters. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Size bound independent of exponent locations, recursive thresholds and the energy band. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy bound, restored tails and nonzero short presentation. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of (9) and R1890 only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Degree-bounded minima, strict decreases, irreducible reciprocal units, even degree and the shrinking sequence implication. |
| [Finding](#finding) | [Reciprocal coordinates](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine observations and dimension of the perturbation space only. |
| [Finding](#finding) | [Record pair selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selection of the finite record input and R562 v1494 only. |
| [Finding](#finding) | [Record polynomials](../../claims/Yin_C_G0901_v377.md#statement) | Identification of the degree-eight and degree-ten polynomials. |
| [Finding](#finding) | [Record identification](../../claims/Yin_C_G0901_v377.md#records) | Exhaustion through degree ten, exact comparisons, trace location and rational intervals. |
| [Finding](#finding) | [Reduced competitors](../../claims/Yin_C_G0901_v163.md#rows) | Subplastic record reduction for the finite comparison only. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | Retained finite record check and coefficient data only. |
| [Finding](#finding) | [Record verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Inspected and reran `verify_records()` with Python 3.14 and SymPy, excluding the separate quotient and lift routines. |
| [Finding](#finding) | [Cutoff helper](../../computations/programs/Yin_J_G0188/radial_cores.py) | Exact comparison against the powered rational cutoff. |
| [Finding](#finding) | [Trace helper](../../computations/programs/Yin_J_G0187/small_cores.py) | Reconstruction from reciprocal coefficient halves. |
| [Finding](#finding) | [Source parser](../../computations/programs/Yin_J_G0185/pole_catalogue.py) | Degree and coefficient parsing and reflection of each half. |
| [Finding](#finding) | [Root squaring](../../computations/programs/Yin_J_G0144/pilot.py) | Even and odd coefficient products in the Graeffe step. |
| [Finding](#finding) | [Mos26 scope](../literature/Mos26/readme.md#complete-small-cores) | May 2026 full catalogue and its stated completeness as used through degree ten. |
| [Finding](#finding) | [Native table](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header, degree-eight row and seven degree-ten coefficient rows. |
| [Finding](#finding) | [MRW08](../literature/MRW08/Yin_U001.md#mrw08-u001) | Author manuscript pp. 2–3 and §3, primitivity, published coverage and degree-ten example at statement scope. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | §1, probability measure, logarithmic integrability, monomial invariance and root formula with boundary zeros. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Retained reading of pp. 255–256, (1.1), Theorem 1.1 and Corollary 1.2 for complex coefficients. |
| [Finding](#finding) | [Normalized differentiation](../../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | Degree normalization including constant output and the resulting log bound. |
| [Finding](#finding) | [Multipliers](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned Szegő coefficient rule and measure-one bound, with source scope on lines 14–21. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, both strict disk comparisons with multiplicities. |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, printed pp. 200–201, both orders for nonnegative Borel functions on finite measure spaces. |
| [Finding](#finding) | [Hun74 field division](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial Euclidean division, gcd and Bézout over fields. |
| [Finding](#finding) | [Hun74 derivatives](../../literature/pdf/Hun74.pdf#page=187) | III.6.9–6.10, pp. 161–162, derivative and multiplicity criteria with the field hypotheses. |
| [Finding](#finding) | [Hun74 content](../../literature/pdf/Hun74.pdf#page=188) | III.6.11, pp. 162–163, multiplicativity over the integers up to units. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold in the exterior factor and record arguments. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Definition, factorization of \(z^l-1\) and integral coefficients, pp. 3 and 6. |
| [Finding](#finding) | [Earlier convolution](../../claims/Yin_C_G0917_v193.md#transfer) | Matching unsigned convention only, with no heat or factor assumption. |
| [Finding](#finding) | [Earlier classification](../../claims/Yin_C_G0875_v1.md#statement) | Comparison only with the integral first normalized derivative hypothesis. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Independent coverage of the v4 comparison, one-circle proof and current short presentation argument. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent evidence through the exact short relation, compared by mathematical passage. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent coverage of the scalar integrability passage only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 (9) through the reduction to even reciprocal records. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Checked the observation-space binding only. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent coverage of the finite record comparison and J194 with external exhaustion retained. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent coverage of the earlier multiplier convention and the same finite record comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, unrestricted degrees and both alternatives for comparison of scope. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the distinction between a conditional transfer and completion. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 full coefficient requirement as context for checking recovery. |
