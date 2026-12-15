---
author: Yin
---

# Independent review of polynomial directions and the cost of one exterior factor

<a id="finding"></a>
## Finding on C934 v20

At 2026-12-15T20:03 UTC I found the full [statement and argument of C934 v20](../../claims/Yin_C_G0934_v20.md#statement) mathematically supported at the stated scope.
The prescribed localization and strict interpolation tests are jointly exact when the degree may vary.
For the degree-ten input the minima at norm strictly below \(4/5\) are two for nonreciprocal exterior factors and six for linear exterior factors, with unrestricted rational coefficients.
The uniform assertion (17) remains open.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, a development summary or a proposer defense.
I received the task scope, fixed path, digest and requested checks.
Before inspecting the claim I verified SHA-256 `5333163C33F93BBD0FA23DC74729AE7347A2E84145ACB42100E3130474D38B5E` for the working file of 36,581 bytes, before any assessment append.
I read the applicable rules and Task materials, then the candidate and the mathematical inputs.
The candidate identifies earlier reviews and their intended uses.
I formed my first findings, including the arithmetic checks, before consulting the prior verdicts.
I then compared the selected decisions, earlier findings and bindings, checked the allocation and completed the source checks.
I found no local erratum or applicable outstanding source objection.
This is a mathematical review without proof-assistant verification, adoption or Task completion.

### Reversal, divisibility and poles

Positive measure and irreducibility separate \(P\) from all cyclotomic factors.
The multiplicity drop in \(H'\) gives \(G=P^{r-1}C/J\), and \(A(\xi)=a_\xi L'(\xi)\ne0\) at each of the \(s\) distinct roots of \(L\).
Thus \(H'/H=A/L\) has exactly those simple finite poles with residues \(a_\xi\).
The identity \(zA+B=NL\) gives coprimality over the field, even when integer content is shared.
After dividing the reciprocal identity for \(H'\) by \(G\), the sign is \(L(0)=J(0)\), including when the multiplicity of \(z-1\) changes the sign of \(H\).
The equal boundary moduli therefore never vanish.

At grade \(M=s-1+\ell\), reversal without complex conjugation interchanges \(A,B\) up to that sign and changes \(\phi(1/z)\) to \(\phi(z)\).
The possible pole at zero has order at most \(\ell\).
Since \(|h_1|\le rd+\deg C=N\), the leading coefficient \(N+h_1\phi(0)\) has positive real part for norm below one.
In particular \(F_\phi(0)\ne0\).
Zeros at zero of \(W_\phi\) cause a degree drop in \(F_\phi\) and leave all nonzero inverse pairs and their orders intact.

An exterior root excludes \(D(0)=0\) by irreducibility.
The primitive reversal is irreducible of the same degree, with simple roots.
A circle root would give a common root by conjugation and force \(D^*=\pm D\).
Thus there is at least one disk node and none on the boundary.
Equation (9) follows by inversion, and a zero of \(A\) on the prescribed orbit would preclude divisibility by coprimality of \(A,B\).
Nonvanishing at one node already gives coprimality with \(D^*\) over the field.
Every root \(\beta\) of \(D\) avoids \(L\) since all irreducible factors of \(L\) are reciprocal up to sign.
At \(t\beta=1\) the term \(tNL(\beta)\) is nonzero.
Away from this pole, solving the original equation gives precisely (10), including \(t=0\).

### The arithmetic class and strict interpolation

If \(D^*\) divides an integer polynomial over the rationals, primitivity and the content formula force the quotient to have integer coefficients.
Clearing a common denominator supported on \(S\) gives the same descent to \(R_S\).
Over \(\mathbb Q[w]\) the Bézout identity for \(A,D^*\), multiplied by \(B\), gives a nonzero integer in (5) after clearing denominators.
The integers in (5) form an ideal, so its positive generator divides every common denominator of a solution by applying descent to \(qB+(q\phi)A\).
Clearing a representation in (3) and conversely using \(-U/b\) prove the prime support equivalence.
Cancellation of \(A\) modulo \(D^*\) over the field followed by descent proves the entire coset (11), also for a nonmonic reversal.
No cancellation over a residue ring modulo a prime is assumed.

For distinct nodes the first \(k\) powers already separate all vectors in the geometric series for \(G_0\) by Lagrange interpolation.
For a witness, scaling by \(1/a\) with \(\|\phi\|_{\mathbb T}<a<\rho\) puts the entire disk image in the open disk.
Transposing McCarthy's Hermitian matrix and multiplying by \(a^2\) preserves semidefiniteness.
Adding \((\rho^2-a^2)G_0\) makes it definite.
Conversely the strictly positive minimum on the finite-dimensional unit sphere persists for \(a<\rho\) sufficiently close to \(\rho\).
The diagonal then gives \(|v_i|<a\).
For \(c_i=v_i/a\) and \(M_0=\mathcal K_a/a^2\), the identity
\[
  1+u_i\overline{u_j}(M_0)_{ij}=c_i\overline{c_j}+(M_0)_{ij}
\]
is the Gram identity of C917 v207.
The two spans are isometric and of equal dimension, so the unitary extension exists.
Its lower block is contractive, the inverse in the construction exists for \(|w|<1\), and norm preservation gives the asserted rational Schur function.

After cancellation a boundary pole would contradict the disk bound on a radius.
Reflection averaging preserves every value by conjugation symmetry and preserves the bound.
After scaling, \(f-\phi_0\) cancels each simple interior zero of \(D^*\).
The remaining zeros of \(D^*\) and all remaining poles of \(f\) lie strictly outside the closed disk.
The finite product of geometric approximants for the reciprocal denominator therefore converges uniformly on the closed disk, with repetitions allowed.
Symmetrization gives a real polynomial approximant.
Once its coefficient count \(n\) is fixed, any chosen \(p\in S\) gives total rounding error at most \(n/(2p^j)\).
The two strict errors below \((\rho-a)/(2\|D^*\|_{\mathbb T})\) leave a strict norm margin after multiplication.
Adding \(D^*g_1\) to \(\phi_0\) preserves divisibility at every conjugate and gives a denominator dividing \(bp^j\).
The construction gives no uniform degree or exponent bound and requires no common prime set for different inputs.
For empty \(S\) the integral coefficients have modulus below one by Fourier extraction, leaving only zero.

### Exterior logarithms, counts and recovery

At fixed grade the two series in (12) are absolutely and uniformly dominated on \(|\lambda|\le t<1\) by \(\sum_{j\ge1}t^j/j\) each.
The scalar term subtracts the change in the logarithm of the leading modulus.
Termwise integration yields harmonicity, and the root formula gives nonnegativity.
Adding a positive constant, applying the two-dimensional ball inequality and sending the constant down to zero gives the factors \(\kappa(\sigma)^{\pm1}\).
At zero direction multiplication by \(z^\ell\) preserves \(e(A)\).
C934 v13 applies since \(H\) is monic reciprocal up to sign and \(m(H)=r\mu>0\).
In its normalized derivative inequality subtraction of \(m(G)=(r-1)\mu\) leaves \(\mu\), independently of repetitions.
The two directions may use separate grades because the common reference is \(e(A)>0\).
Additivity gives the upper bound for a divisor, while its positive lower bound in (7) uses the separate nonreciprocal gap of v13 with \(D(0)\ne0\) and \(c(D)\le K\).

The strict comparison of \(F_\phi\) with \(B\) counts interior zeros with multiplicity even if their degrees differ.
Reversal gives the exterior count of \(A\).
Both \(zA\) and \(V_t\) have degree \(s\), and the strict comparison for \(0<t<1\) gives equal interior and hence exterior counts.
As \(t\downarrow0\), disjoint circles about all simple roots of \(L\) account for all \(s\) roots.
The displacement divided by \(t\) tends to \(-a_\xi\xi/N\) at a circle root, so the squared modulus has strictly negative first variation \(-2a_\xi/N\).
Only the exterior roots of \(P\) remain exterior.
This also checks the count at repeated roots before reduction by adding the common multiplicities in \(G\).

The determinant in (13) is nonzero on the circle by the product bound \(\sigma^2<1\).
Thus inversion over the rational function field recovers both entries and then \(P\), up to a common scalar removed by monicity if necessary.
For the whole reciprocal affine space the formal divisor \(P^{r-1}C/J\) gives the displayed linear formulas even when additional gcd factors occur.
The reversal must keep grade \(M\) on a degree drop.
The left inverse on differences gives rank \(g\) over \(\mathbb Q\) for rational directions before normalization.
This checks full observation of the original coefficients for fixed parameters, with no inference of recovery from one selected factor.
For any positive clearing denominator the numerator of (14) is positive and the gcd removes exactly the content.
A primitive divisor then has integral cofactor by Gauss's lemma, so its leading coefficient divides (14).

### The degree-ten calculation

I recomputed the displayed examples by exact integer and rational arithmetic, including polynomial multiplication, Euclidean remainders and reduction in the indicated finite fields.
The trace expansion reproduces \(P_0\).
The five trace values in v13 are \(-1,3/32,-1,3,-1\), and \(P_0(1)=-1\), \(5^{10}P_0(6/5)=6762031\).
Four distinct interior trace roots and the real inverse pair exhaust degree ten.
Modulo two both linear tests give one and the quadratic remainder is \(y\).
A reducible quintic would have a factor of degree at most two.
The quadratic at an interior trace root has negative discriminant in the given real embedding, and its root recovers that trace, giving degree ten.

For the cubic the evaluations modulo three at \(0,1,2\) are \(1,2,2\), with degree preserved.
The endpoints \(9/8,7/6\) give \(-35/256,11/54\).
The cubic is primitive and its coefficients exclude both reciprocal signs.
I obtained all twelve coefficients in (15) on both sides and their reversal for \(2411W_{\phi_0}\).
The content is two, giving primitive leading coefficient \(12042\).
The strict margin is \(4\cdot2411-5\cdot1919=49\).
The exterior count leaves exactly the simple root \(\beta\) and gives \(e(W_{\phi_0})=\log\beta\).

In ascending order I obtained the remainders modulo \(D^*\)
\[
 A\ \mapsto\ (-13/2,-4,31/8),\qquad B\ \mapsto\ (19/8,23/16,1).
\]
The remainder of \(2411B+UA\) is zero.
Since \(A\) is invertible modulo \(D^*\) over \(\mathbb Q\), the remainder of \(Y\) in the claim is exactly \(aU/2411\).
Division of an integral polynomial by this reversal introduces only powers of two.
The constant coefficient \(-26a/2411\), with \(\gcd(26,2411)=1\) and \(2411\) odd, forces \(2411\mid a\).
Together with (15) this proves \(b=2411\).
Trial division by the primes from two through \(47\) in increasing order gave
\[
  1,2,1,3,2,6,14,17,19,4,24,6,33,3,14 .
\]
These exhaust primes up to \(\lfloor\sqrt{2411}\rfloor=49\).
Thus the single required prime is \(2411\), and the one-node Pick test is exactly the strict inequality in the claim.
The degree-two remainder is unique even after extension to real coefficients, so vanishing at \(\beta\) alone for a real constant cannot give divisibility by the cubic.

For both real signs the derivative of the individual cyclotomic real part with respect to \(y\) has numerator \(R^2-1>0\) over the squared denominator.
Averaging with the positive weight \(rd/N\) on \(v_P\) preserves the closed interval whenever \(v_P\) belongs to it.
The two decreasing branches of \(u/(u-1)\) on \((-R,R)\) miss that interval, including its endpoints.
The pole is excluded directly.
For \(R\ge6/5\), \(P_0\) has no root there and \(|v|\ge R|1-v|\) is precisely membership in the interval.
I reproduced all four coefficient lists by binomial expansion at \(1+h\) and \(-1-h\).
The second row truncated through degree five gives \(225/3125\) at \(1/5\) and has derivative at least \(416h-45>0\) thereafter.
The remaining coefficients there and the other three rows give the required strict signs.

For any real direction of norm below one the sole exterior root is real and hence has modulus strictly below \(6/5\).
Any monic irreducible integer divisor containing it would have multiplicative measure below \(6/5<\theta_0\), forcing reciprocity by Smyth.
For a primitive linear divisor with an exterior root, that root has modulus at least \(1+1/c\), excluding \(c\le5\).
The upper witnesses both use \(r=1,C=1\).
At \(7/6\) the scaled values are \(217822996,-276596477\), with \(4\cdot276596477-5\cdot217822996=17270928>0\).
Thus the minima hold in the unpadded test and also in the minimum over all allowed repetitions and paddings.
The upper bounds are existential over these choices.
They impose no attainment for each prescribed padding or prime set, and the cost two does not establish an optimum for constant directions alone.

### Separation and the unrestricted quantifiers

For an even input, \(0<v<1/2\) gives \(-1<c<0\), and \(\beta\phi(1/\beta)=c\) at both signs.
Evenness makes the data rational for rational \(x^2\).
A single real constant has a sign with \(t\beta\ge0\), giving a nonpositive value, a pole or a value above \(x/(x-1)\).
The padded quantity stays positive and at most that endpoint.
Thus this is a separation for the specified pair of roots.

For the quartic the two choices of constant terms in a monic quadratic factorization would require an integer square equal to six or two, and neither rational root candidate works.
The exterior pair gives \(m(P)=\log(2+\sqrt3)\).
I obtained \(P(x)=-11/4,\ xP'(x)=-3\) and the coefficients \((-3/2,0,-5,0,4)\) on both sides of the output identity.
For the degree-twenty example a degree-ten minimal polynomial and its reflection would be distinct, since evenness would give a degree-five relation for \(\alpha\).
I obtained \(P_0(17),P_0'(17)\equiv0,3\bmod 23\) and the stated square list excluding \(17\).
The invariant irreducible quadratic would occur at least twice in that product but occurs exactly once by the simple root.
This proves degree twenty.
The two square roots of each root preserve the total logarithmic measure, excluding a strict degree record.
At \(21/20\) I obtained the scaled values \(-11943792978179,-636676585210\), giving the stated \(v\) and \(c\).
In both quadratic examples \(x^2>1\) is a rational nonsquare and the displayed divisor is primitive with unequal end moduli.
Both directions meet the specified localization and strict norm bounds.

The cost set for each record is nonempty by v13 at zero direction and has a positive integer minimum.
The constant-direction comparison uses \(\eta<\rho\) so that its closed cutoff fits the strict one.
At each bounded degree the coefficient bounds at multiplicative measure at most two give attainment.
Taking the first degree attaining the bounded-degree minimum below or at \(1/5\) excludes degree zero since \(\mathfrak m_0=\log 2\).
Content or leading modulus above one costs at least \(\log 2\), and removing zero roots or selecting a proper positive-measure factor would give a lower-degree competitor.
The constant term has modulus one.
Smyth applies since \(e^{1/5}<5/4<\theta_0\), and inverse pairing gives even degree.
The integer root sum has modulus below \(d+1\) by v13, hence at most \(d\).
These reductions cover the original integer input with multiplicities and leading scalar retained.

With the same record supplying the factor and the comparison, (7) gives the claimed lower bound \(\min\{1/5,\delta(K)/\kappa(\rho)\}\) conditionally on (17).
Fixed \(K,\rho\) on a subsequence of each putative shrinking sequence suffice because that subsequence still tends to zero.
Negation requires for each \(\rho,K\) one record defeating every \(r,C\) and every eligible factor of cost at most \(K\) by a vanishing denominator at a node or failure of strict positivity.
No prescribed prime set enters that negation.
It gives no upper estimate tending to zero for the measures of those records.
Neither (17) nor either alternative of the unrestricted Task is established here.

### Dependency and source limits

I matched the pre-assessment bytes of C934 v13 and v18, C917 v207, C910 v16 and C933 v35 to the digests in R1951, R1960, R1915, R1668 and R1890 respectively.
I checked the uses against their independent findings and the actual selected passages.
In v13 the height bound applies to the coprime pair \(D,D^*\) for \(0<e(D)\le1\) at height at most \(\log K+1\).
The short cyclotomic multiple preserves the leading coefficient.
The specialization argument fixes a unique leading term of modulus \(c\), and persistence of one exterior root for an open set of twists contradicts equality of the average with \(\log c\).
I rely on R1951 for the underlying height, descent, specialization and normalized derivative inputs, without repeating those upstream reviews.
The C917 input is only the finite unitary construction, independent of the measure representation and neutral limits discussed in R1915.
C910 supplies the rank convention and C933 supplies the bounded-degree reduction, without a deficient-rank hypothesis or a code estimate here.
The v18 comparison supplies no lower bound for variable directions by itself.

I found adequate identification and support for the source uses.
I checked the cited pages and retained inspections below at statement and applicability depth.
The total logarithm avoids the unrelated normalized-height issue in Den09.
For the classical count I checked [Diamantis and Rolen, Theorem 5.1, p. 21](https://nottingham-repository.worktribe.com/index.php/OutputFile/4333680#page=21) in the manuscript dated 14 April 2020.
Real coefficients remove the conjugation and reciprocity equates the two strict counts for \(H\).
The [Ancochea transcription, §3, p. 900](https://paperzz.com/doc/7051157/------%C2%AB-l----j--.) is imperfect and serves only as a comparison.
The local count is self-contained given the disk comparison.
I did not re-audit the external proofs, assume catalogue completeness or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C934 v20](../../claims/Yin_C_G0934_v20.md) | Entire pre-assessment working file, including the opening summary, at the digest above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0934_v20.md#statement) | All hypotheses, definitions, (1)–(5), strict equivalence, unrestricted rationals and denominator quantifiers. |
| [Finding](#finding) | [Exterior comparison](../../claims/Yin_C_G0934_v20.md#comparison) | Complex directions, exact degree and count, (6), separate grades, and the factor hypotheses in (7). |
| [Finding](#finding) | [Reversal and poles](../../claims/Yin_C_G0934_v20.md#proof) | Sign after gcd removal, multiplicities, leading term, (8)–(10) and the excluded pole. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G0934_v20.md#ideal) | Primitive division, both directions of the prime condition, compulsory denominators and all solutions in (11). |
| [Finding](#finding) | [Strict interpolation](../../claims/Yin_C_G0934_v20.md#strict) | Both matrix implications, rational realization, reflection, removable poles, uniform approximation, rounding and the empty set. |
| [Finding](#finding) | [Logarithms and count](../../claims/Yin_C_G0934_v20.md#harmonic) | All terms and limits in (12), (6)–(7), both Rouché comparisons and motion of every boundary root. |
| [Finding](#finding) | [Recovery and content](../../claims/Yin_C_G0934_v20.md#recovery) | Inversion in (13), perturbations at fixed grade, rank, scalar normalization, content and divisibility in (14). |
| [Finding](#finding) | [Cubic](../../claims/Yin_C_G0934_v20.md#cubic) | Trace, irreducibility, endpoints, (15), content, unique exterior root, remainders, prime 2411 and exact cutoff. |
| [Finding](#finding) | [Degree-ten minima](../../claims/Yin_C_G0934_v20.md#minima) | Both signs and endpoints, all real directions in the exclusion, both rational witnesses and both optimization domains. |
| [Finding](#finding) | [Prescribed factors](../../claims/Yin_C_G0934_v20.md#separation) | Equation (16), constant obstruction for all paddings, quartic and degree-twenty arithmetic, irreducibility and measure. |
| [Finding](#finding) | [Uniform proposal](../../claims/Yin_C_G0934_v20.md#transfer) | Record selection, constant comparison, (17), conditional transfer, subsequence formulation and exact negation. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_G0934_v20.md#sources) | Dependency roles, classical count attribution, comparison boundaries and limits of the source evidence. |
| [Finding](#finding) | [C934 v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Adopted proofs of Theorems 1 and 2, record and example passages and R1951. |
| [Finding](#finding) | [Exterior gap](../../claims/Yin_C_G0934_v13.md#statement) | Theorem 1 with nonzero constant term, nonreciprocity and bounded positive leading coefficient. |
| [Finding](#finding) | [Short presentation](../../claims/Yin_C_G0934_v13.md#proof) | Uniform bound (5) with primitive leading coefficient preserved, using R1951 for the upstream inputs. |
| [Finding](#finding) | [Separation above the leading modulus](../../claims/Yin_C_G0934_v13.md#face) | Fixed support after descent, specialization, exposed leading term and twist contradiction in (6)–(7). |
| [Finding](#finding) | [Passage to a factor](../../claims/Yin_C_G0934_v13.md#gap) | Reversed pair, height bound and dependence of the gap on the leading coefficient bound alone. |
| [Finding](#finding) | [Polar theorem](../../claims/Yin_C_G0934_v13.md#polar) | Ordinary direction, reduced notation, positivity and existence of a nonreciprocal exterior factor at zero. |
| [Finding](#finding) | [Reduced derivative](../../claims/Yin_C_G0934_v13.md#harmonicity) | Reversal signs, coprimality, normalization, (8) and factor selection at zero. |
| [Finding](#finding) | [Record hypotheses](../../claims/Yin_C_G0934_v13.md#records) | Repetitions, squarefree part, measure and integer root sum for the threshold in (12)–(13). |
| [Finding](#finding) | [Constant-direction cost](../../claims/Yin_C_G0934_v13.md#transfer) | Repeated minimum with a closed cutoff and the same admissible input. |
| [Finding](#finding) | [Degree-ten input](../../claims/Yin_C_G0934_v13.md#calibration) | Trace polynomial, sign intervals, squarefreeness and exterior root only. |
| [Finding](#finding) | [Constant witness](../../claims/Yin_C_G0934_v13.md#direction) | Scaled evaluations at \(7/6\) and the rational direction giving the linear divisor. |
| [Finding](#finding) | [C917 v207 selection](../../claims/Yin_C_G0917_v207.md#decision-two-functions) | Selection of the finite interpolation argument and R1915. |
| [Finding](#finding) | [Schur construction](../../claims/Yin_C_G0917_v207.md#representation) | Finite Gram isometry, block inverse, rationality, norm and symmetry only. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of R1668 and the observation convention. |
| [Finding](#finding) | [Rank context](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses distinguishing the perturbation theorem from the definition used here. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal space of dimension \(g\). |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the reduction (9) and R1890 only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, reduction for arbitrary integer competitors, reciprocity, parity and shrinking sequences. |
| [Finding](#finding) | [C934 v18 selection](../../claims/Yin_C_G0934_v18.md#decision-prescribed-polar-factor) | Earlier example and its adoption of R1960. |
| [Finding](#finding) | [Earlier real test](../../claims/Yin_C_G0934_v18.md#linear) | Degree-ten trace irreducibility, interval and constant-direction exclusion as antecedents. |
| [Finding](#finding) | [Finite hull](../../claims/Yin_C_G0934_v18.md#statement) | Comparison of prescribed-factor settings only. |
| [Finding](#finding) | [C872 v2](../../claims/Yin_C_G0872_v2.md#multipliers) | Universal diagonal multiplier setting for comparison only. |
| [Finding](#finding) | [C917 v208 operator](../../claims/Yin_C_G0917_v208.md#operator) | Differential description of the multiplier as motivation only. |
| [Finding](#finding) | [Earlier interpolation](../../claims/Yin_C_G0917_v208.md#statement) | Different prescribed real divisibility problem as motivation only. |
| [Finding](#finding) | [C934 v17](../../claims/Yin_C_G0934_v17.md#statement) | Total polar leading coefficient as a comparison only. |
| [Finding](#finding) | [C934 v19](../../claims/Yin_C_G0934_v19.md#statement) | Correlated deletion setting as a comparison only. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | The exterior gap including its upstream inputs, polar estimates, strict records, trace and constant witness. |
| [Finding](#finding) | [R1915](Yin_R_G1915_v1.md#finding) | Finite Gram realization and reflection only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation space and rank convention only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Bounded-degree minima and reduction through (9) only. |
| [Finding](#finding) | [R1960](Yin_R_G1960_v1.md#finding) | Earlier irreducibility and real exclusion for constant directions only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, integrability, monomials and circle roots. |
| [Finding](#finding) | [Root formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading modulus, multiplicity, product identity and distinction from absolute height. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, factorization, integrality, primitive roots and irreducibility over the rationals. |
| [Finding](#finding) | [Polynomial Bézout identity](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 over the rational field, including the distinction from a gcd over a nonfield. |
| [Finding](#finding) | [Distinct nodes](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF §3.3(i), (3.3.1)–(3.3.2) for complex nodes. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with multiplicities on disks with strict boundary inequality. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold for monic irreducible polynomials in the minima and record reduction. |
| [Finding](#finding) | [Derivative source](../literature/Pri08/readme.md) | Retained statement of Corollary 1.2 for complex polynomials as used in v13, without a new reading of the chapter. |
| [Finding](#finding) | [Derivative normalization](../../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | Division by the actual degree before subtracting the gcd measure in v13, with the Pri08 source scope on lines 14–21 of this ledger for printed pp. 255–256. |
| [Finding](#finding) | [Integral](../../literature/pdf/Den09.pdf#page=1) | Section 1 of v1, Haar probability and integrability of the logarithm. |
| [Finding](#finding) | [Gauss's lemma](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–13, pp. 162–163, primitive products, contents and passage to the fraction field. |
| [Finding](#finding) | [Maximum modulus](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52 on p. 88 for nonconstant holomorphic functions, with constants immediate. |
| [Finding](#finding) | [Rouché's theorem](../../literature/pdf/Sha23.pdf#page=83) | Corollary 7.44 on p. 83, disk and strict boundary conditions. |
| [Finding](#finding) | [Pick necessity](../../literature/pdf/McC03.pdf#page=1) | Theorem 1 and (2), printed p. 36, open disk maps and the transposed convention. |
| [Finding](#finding) | [Harnack inequality](../../literature/pdf/ABR01.pdf#page=54) | Inequality 3.4 on p. 47 for positive harmonic functions in dimension two. |
| [Finding](#finding) | [Smyth's theorem](../../literature/pdf/Smy71.pdf#page=1) | Printed p. 169, algebraic integer and strict inequality hypotheses. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Cited work identities including [DR21, Theorem 5.1, p. 21](https://nottingham-repository.worktribe.com/index.php/OutputFile/4333680#page=21) for Cohn's count and the [Anc53 transcription, §3, p. 900](https://paperzz.com/doc/7051157/------%C2%AB-l----j--.) for comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and authority only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original total measure and completion criteria for comparison. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain, both alternatives and limits of a sufficient test. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 single-factor question and full coefficient requirement as context only. |
