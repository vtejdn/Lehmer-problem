---
author: Yin
---

# Independent review of the minimum over logarithmic tests in C147 v255

## Finding

At 2026-12-20T20:22 UTC I found Theorem 1, the first-minimum assertions, both families of tests, the support exclusions and the conditional application of [C147 v255](../../claims/Yin_C_G0147_v255.md#statement) mathematically supported.
I found no gap in the proof or unresolved external premise at this scope.
I checked the count formula of C147 v254 while its separate assessment was pending.
After forming my findings I verified that its later [decision](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) selects R2076 on the same 432-line mathematical input.

I worked for Sheng Yin as a separate Codex reviewer outside proof development and repair.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I checked the entire 400-line working file before any decision append, with SHA-256 `8F84412AC6A3BCB71BE75CCCB2704E4ED5AF0987655EC7CC23D5FC4CF0E6873E`.
I formed my initial findings from the proof and the necessary mathematical bodies before consulting earlier assessments and review conclusions.
I then compared the relevant decisions, findings, relationships, bindings and source records with the uses below.

### The count used in the proof

I checked the relevant argument of C147 v254 directly on the working file with SHA-256 `BEBBFE1F909D7FEF6878321F079B117ABCF69B5D2446721E86E89819BBA4C51B`.
This covers the rank and count interfaces through its (4), independently of the concurrent review, and excludes its separate tower estimates.
For integral degrees the ceiling gives precisely \(\deg H<aW\), including when \(aW\) is integral.
The circle mean and the coefficient bound give \(a m(F)\le m(G)\le\log\ell(G)\), and \(G=F\) at \(a=1\) bounds \(b\) from above.
One strict witness bounds the support and gives \(\sum n_R r_R(s)<W\).
Products of powers approximate any convex combination of two normalized multiplicities with the necessary strict slack, giving convex nonincreasing \(r_R\) and thus concave nondecreasing \(w\).

The forced powers give the rank upper bound.
For the lower bound the common primitive divisor of finitely many witnesses at a common exponent approximates the degree loss from above, since all its factors divide the first cofactor.
Increasing the exponent to the exact order at \(F\) preserves the bounds and cannot raise the other normalized orders.
After division, a member of maximum degree \(m>0\) and a linear combination invertible modulo it give \(m(k+1)\) independent shifted products by successive reduction.
The shift of its \(k\)-th power by \(m\) adds the last degree, and the available shifts eventually exceed \(m\) by the strict margin.
For \(m=0\) constant products suffice.
The bounded exponent remainder costs only a bounded factor in length.

The lower count by independent sums and the upper count by translates in the span of the short vectors have logarithmic error \(O(l\log(2l))\) in rank \(l\).
In the upper bound the coset index cancels the sublattice index in the volume, and Minkowski's product bound applies to the symmetric one-norm section in that span.
The inscribed cube and Hadamard's inequality bound the difference between the sum of log minima and the log covolume by \(O(a\log(2a))\).
Integration of the bounded scaled ranks gives the closed count limit, and continuity of the integral gives the same limit for strict counts.

For prescribed multiplicities the squared modulus of the evaluation determinant integrates to \(l!\) times the Gram determinant.
The separate degree bound \(ad+\lceil aW\rceil-1\) makes the logarithmic error from passing to the supremum and removing the factorial negligible on scale \(a^2\).
Lower truncation at \(-L\) gives the upper limit with diagonal correction \(Ll/(2a^2)\).
Poisson convolution loses at most \(-\log r/2\) per unit of root mass and \(-\log r\) per unit of pair mass at fixed input.
Independent sampling after convolution gives the lower limit with the unordered pair factor \(1/2\).
Thus the log covolume divided by \(a^2\) tends to \(V(t)\) with mass \(w_t\).
Dropping positive parts in the count estimate gives the lower bound \(w_t s-V(t)\) for every finite admissible \(t\).
At \(t=r(s)\) the floored sublattice contains every strict witness and has only \(o(a)\) more dimensions than their span.
Its log minima are \(O_s(a)\) by the shifts of its generator, so removing positive parts costs \(o(a^2)\) there.
This proves the maximizing property needed even for variations introducing a new factor.

### Energy and the maximizing measure

In (6) the upper bound \(\log 2\) gives the upper limit by reverse Fatou, including energy \(+\infty\).
The lower comparison follows from \((1-r)(1-r|u|^2)\ge0\) after squaring.
The absolutely convergent radial series counts each positive frequency once.
Partial sums give lower semicontinuity, and equality in convexity at fixed mass forces all Fourier coefficients to agree, hence equality of the measures.

The bounded-density step uses the conjugation symmetry in the definition of a test pair.
It is essential for the real determinant argument, since (1) alone only tests the even part of the density.
In v225 the diagonal correction at \(r=\exp(-1/(N+1))\) is \(O(N\log(2N))\), and bounded density gives uniform convergence of the potentials.
Expansion of the real rows by conjugation bounds their determinant by the weighted maximum, and row replacement and the strict half-volume argument give the polynomial of degree at most \(N\).
With \(J=-E(\rho)\), the integrated upper bound divided by \(N\) has upper limit at most \(J/2\).
The lower bound is \(-\tau\) after division, including for a multiple of \(F\).
Convolution preserves symmetry and mass, and each reflected root costs at most \(-\log r/2\), with no loss on the leading coefficient.
Lower semicontinuity now gives \(E(\rho)\le2\tau\) for every test pair.
Applying (1) to the cofactor and using \(\deg H<aW\) gives \(H(\rho,\tau)\le b\).

Compactness and upper semicontinuity give a maximum in (7), finite by comparison with \(w_t\sigma\).
All active logarithms and the pair kernel are then integrable at that maximum.
Strict convexity of the energy gives uniqueness and hence conjugation symmetry.
For the two classes of variations, bounded relative densities or uniform circle integrability control all mixed terms.
The derivative is \(w_t(\int\mathcal U_t\,d\xi-c_t)\), giving (8) by normalized restrictions and the defining mean.

### Contacts and variation of multiplicities

Reflection includes the uniform probability for a zero root and direct evaluation for a circle root.
The potential has total generating mass \(w_t+d+\sum n_Rt_R=D\).
Its Poisson average lies between \(\mathcal U_t(z)+(D/2)\log r\) and \(c_t\), so the upper bound is pointwise and the closed contact set carries the support.
At contact the averages tend to \(c_t\).
Integrating the derivative \((P_{\exp(-u)}-1)/2\) from a positive endpoint and using monotone convergence for the positive kernels gives (9).

Over the last half of the integration interval the kernel is at least \(1/(4v)\) on the arc of radius \(v\le1\) in radians.
This gives \(8Dv\) in (10), and at \(v=m_0/(32D)\) permits only \(m_0/4\) against an atom of mass at least \(m_0\).
The exclusions on the support of the normalized measure for \(s>b\) follow with \(m_0=1\) and \(m_0=t_R\).
Centering at a contact in each charged short arc first gives absolute continuity with bounded density.
The averaged Poisson operators converge in \(L^1(\sigma)\) by contraction and uniform convergence on continuous functions.
On the contact set the averages for \(\mu_t\) are bounded by \(D\), so the integral of the positive excess of the limiting density vanishes there.
The measure vanishes off that set, proving the sharp bound.

On a fixed finite set of coordinates this domination controls truncation errors for single logarithms by \(D\) and for the pair kernel by \(D^2\) times the corresponding arclength errors.
Rescaling the old maximizer supplies the reverse comparison of values, so uniqueness implies weak continuity even at vanishing coordinates.
For the two fixed-probability comparisons of difference quotients the masses stay locally positive.
The derivative of the mass contributes \(-n_R c_t\), giving (11).
Thus the right derivative of \(w_t s-V(t)\) is \(-n_R(s-c)-I_\mu(R)\le0\) at \(r(s)\), with equality for positive coordinates.

The identity \(V=wc+E(\mu)/2\) gives \(C=w(s-c)-E(\mu)/2>0\).
The arclength mean gives \(c\ge m(F)+\sum t_Rm(R)\), hence \(0\le c<s\).
Summing the equalities in (12) gives (13), and \(W(s-c)\ge C\) and \(C\le w(s-b)\) give \(I_\mu(F)\ge wb\).
Consequently the normalized pair passes the lower tests also at \(F\), at products with repeated factors and at integral contents.
Dividing by \(w\) in (13) and scaling the energy by \(w^{-2}\) give (3).

### Complementary tests and the minimum

For an inactive primitive irreducible \(A\) distinct from \(F\) up to sign, every prescribed \(P\) is coprime to \(A\).
With \(n=\deg A\) and \(p=\deg P\), the reflected sum is bounded below by \(\log|\operatorname{Res}(P,A)|-n m(P)-p m(A)\).
Across the circle there is equality in the distance comparison, and on the same side the difference of the squared moduli is \((1-|u_\beta|^2)(1-|u_\gamma|^2)\ge0\).
The term \(n m(P)\) cancels on integrating \(g_P\), and the integer resultant has modulus at least one.
The pointwise potential bound applies even to the atoms of \(\omega_A\), and bounded density of \(\mu\) justifies the mixed integral \(I_\mu(A)-w m(A)\).
The total coefficient of \(m(A)\) is therefore \(D\).
Active factors satisfy the upper bound by (12) and \(s>0\), and contents contribute at most \(D\) times their log modulus.
This proves (5) with precisely its stated exception.

For an arbitrary test pair the competitor \(w\rho\) contributes at most \(w(W-w)\tau\) to the upper bound in (14) from the prescribed cofactor.
Completing the square leaves a difference \((s-H-2wq)^2/(4q)\) for \(q>0\).
The constructed pair has \(q=C/w^2>0\) and attains equality.
Equality forces the same maximizing measure in (7), then fixes the charge by any active factor or by \(s-H=2Wq\) when \(w=W>0\).

### The endpoint and the record implication

For \(0<u<v\), concavity and nonnegativity give \(w(b+u)\ge (u/v)w(b+v)\).
Thus \(K\) exists and is positive.
For finite \(K\), integration gives \(C(b+v)\sim Kv^2/2\).
For infinite \(K\), the bounds \(vw/2\le C\le vw\) force both ratios in (15) to zero, including when \(w(b+)>0\).
The charges stay bounded since \(W>0\) and \(H\to b\).
Upper semicontinuity passes every lower test and gives \(H=b\) at a subsequential limit, while lower semicontinuity of energy gives \(q\ge1/(2K)\).
Equation (14) bounds every positive \(q\) on this face in the opposite direction, and zero is allowed in (4).
Strict concavity in the probability and determination of the charge by \(H=b\) give the asserted uniqueness, including uniqueness for \(H\) when \(K=\infty\).
Witnesses approaching \(b\) eventually lie below any fixed \(s>b\), so the nonnegative slack multiplied by \(r_R(s)>0\) must vanish for every maximizing pair.

On a hypothetical shrinking sequence it is the original polynomial that is a strict degree record.
The relative norm argument rules out degree loss under powers, and the first dyadic crossing gives \(1\le 2^j m(P)<2\) for the original record \(P\).
The tower estimate at two has coefficient six, and the pair height per copy is at least one.
Thus v229 (8) applies with \(k=a\) even for extra copies of \(F\).
Since \(\deg G/(ad)<x\) and \(\log\ell(G)>0\), taking the infimum gives exactly \(xb(x)\ge(j+1)\log 2/(6+\log 2)\) for each \(x>1\).
The fixed-input limits give no uniform contradiction as the record varies.
This is a key-step review only and makes no Claim assessment or completion decision for either unrestricted alternative.

### Source coverage

I found the source support sufficient for these uses at the depths below.
I used the recorded source inspections and checked the local arguments and their changes of hypotheses without re-auditing external proofs.
The direct determinant argument requires no orbit realization, and the earlier dual and complementary formulations serve only for comparison.
The reviewed texts of C147 v225, v226, v229, v245, v246, v254 and C933 v35 match the recorded digests at their respective cutoffs.
The later v254 decision records the attribution raised by R2076 to Andréief's formula in For19 (1.7), with the weighted monomials and their conjugates on the probability circle.
The finite permutation expansion supplies the proof.
I could not match the older R1613 digest to a prefix of the current C917 v80 file.
I checked the square Vandermonde identity there directly by the linear factors, degree and leading monomial, and used R1613 only to compare the stated attribution.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active individual scope and the original alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives and their quantifiers over all nonzero integer polynomials. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v255.md#origin) | Opening claims, question, provenance and independence from orbit realization. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v255.md#statement) | Exact hypotheses, strict degree and rank, closed count, (1)–(3), positivity and uniqueness. |
| [Finding](#finding) | [First minimum](../../claims/Yin_C_G0147_v255.md#threshold) | Both extrema in (4), finite and infinite \(K\), uniqueness and equality for forced factors. |
| [Finding](#finding) | [Two tests](../../claims/Yin_C_G0147_v255.md#two-sided) | All of (5), complementary exception and both angular exclusions. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0147_v255.md#energy) | Extended identity (6), strict convexity, real rows, smoothing, charge normalization and the bound on \(H\). |
| [Finding](#finding) | [Prescribed measure](../../claims/Yin_C_G0147_v255.md#proof) | Maximum and uniqueness in (7), finite integrals, both variations and (8). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0147_v255.md#density) | Reflected measures, pointwise contacts, (9)–(10), arc constants, absolute continuity and the sharp density bound. |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_G0147_v255.md#derivative) | Continuity at zero coordinates, mass derivative, extremal signs, (11)–(13) and normalization of the test pair. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_G0147_v255.md#complement) | Reflected distance for every root type, nonzero resultants, mixed integral and all contents and factors. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0147_v255.md#minimum) | All inequalities and equality cases in (14), including empty active support. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0147_v255.md#limit) | Both limits in (15), compactness, semicontinuity, strict concavity and slack on each forced factor. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0147_v255.md#application) | First dyadic entry, constant and infimum for every fixed degree budget and the absence of a uniform conclusion. |
| [Finding](#finding) | [C147 v254 setup](../../claims/Yin_C_G0147_v254.md#statement) | Same irreducible input, one-norm, integer ceiling, infima and strict rank. |
| [Finding](#finding) | [C147 v254 functional](../../claims/Yin_C_G0147_v254.md#energy) | All finite nonnegative multiplicities of weighted degree below \(W\), mass and pair normalization in (2), strict rank limit and concavity in (3). |
| [Finding](#finding) | [C147 v254 count](../../claims/Yin_C_G0147_v254.md#count) | Closed count including zero, integrated rank and attained maximum at the least multiplicities in (4). |
| [Finding](#finding) | [C147 v254 dimension](../../claims/Yin_C_G0147_v254.md#proof) | Strict witnesses, common gcd, product span, full exponent sequence and convexity. |
| [Finding](#finding) | [C147 v254 lattice](../../claims/Yin_C_G0147_v254.md#lattice) | Both volume estimates, logarithmic errors, integration and ties at the threshold. |
| [Finding](#finding) | [C147 v254 determinant](../../claims/Yin_C_G0147_v254.md#vandermonde) | Gram integral, supremum comparison, truncation, smoothing and sampling for the prescribed covolume. |
| [Finding](#finding) | [C147 v254 maximum](../../claims/Yin_C_G0147_v254.md#maximum) | Floor powers, rank deficit and comparison with all admissible vectors through (4). |
| [Finding](#finding) | [C147 v254 selection](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Subsequent selection of the unchanged count argument and the recorded Andréief attribution. |
| [Finding](#finding) | [C147 v225 conventions](../../claims/Yin_C_G0147_v225.md#statement) | Probability arclength, even densities, positive frequencies and total logarithms. |
| [Finding](#finding) | [C147 v225 triples](../../claims/Yin_C_G0147_v225.md#cost) | Degree and pair height of the triple with rows \(G\) and \(1\). |
| [Finding](#finding) | [C147 v225 tower](../../claims/Yin_C_G0147_v225.md#tower) | Theorem 1 at two for power-stable units and arbitrary cofactors. |
| [Finding](#finding) | [C147 v225 tower proof](../../claims/Yin_C_G0147_v225.md#proof) | Signed multiplicities after cancellation, retained resultants and the coefficient six used by v229. |
| [Finding](#finding) | [C147 v225 weights](../../claims/Yin_C_G0147_v225.md#weights) | Comparison of the two test families and their different exceptions only. |
| [Finding](#finding) | [C147 v225 kernel](../../claims/Yin_C_G0147_v225.md#energy) | Uniform convergence for bounded densities and the sign of (14). |
| [Finding](#finding) | [C147 v225 direct estimate](../../claims/Yin_C_G0147_v225.md#direct-energy) | Weighted determinant (15), real row selection and strict volume estimate through the integrated upper bound. |
| [Finding](#finding) | [C147 v225 reflection](../../claims/Yin_C_G0147_v225.md#smoothing) | Equation (17), zero roots and the radial limit for the disk kernel only. |
| [Finding](#finding) | [C147 v226 Poisson argument](../../claims/Yin_C_G0147_v226.md#proof) | Single-root integration and distance comparison, with boundary atoms and nonmonic inputs checked here. |
| [Finding](#finding) | [C147 v226 entry](../../claims/Yin_C_G0147_v226.md#records) | First crossing with full degree, without the avoidance hypothesis. |
| [Finding](#finding) | [C147 v229 definitions](../../claims/Yin_C_G0147_v229.md#statement) | Domain of (1) and the mass and degree conventions of the earlier tests. |
| [Finding](#finding) | [C147 v229 duality](../../claims/Yin_C_G0147_v229.md#dual) | Comparison with its cofactor tests and compactness only. |
| [Finding](#finding) | [C147 v229 convolution](../../claims/Yin_C_G0147_v229.md#source) | Initial radial logarithm comparison at mass one only, excluding exterior realization. |
| [Finding](#finding) | [C147 v229 record bound](../../claims/Yin_C_G0147_v229.md#records) | Equation (8) for all integral multiples, first crossing and the normalization by the squared exponent. |
| [Finding](#finding) | [C147 v245 division](../../claims/Yin_C_G0147_v245.md#proof) | Primitive division and integrality of coprime resultants with both leading coefficients. |
| [Finding](#finding) | [C147 v246 span](../../claims/Yin_C_G0147_v246.md#spanning) | Equation (8) for a finite list with gcd one, including constant quotients. |
| [Finding](#finding) | [C917 v80 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Square Vandermonde with exponents beginning at zero, checked by the current polynomial proof. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease in (9), unit and degree preservation by relative norms, and eventual reciprocity. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded one-variable total logarithm with multiplicities and leading term, excluding the height convention. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded Part I, §1.2, (1.2) after removing monomials, including integrable boundary zeros. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 root product and absolute resultant convention only. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded disk kernel, mass and continuous harmonic reproduction, with singular limits verified locally. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Attribution of the strict half-volume argument in v225 to §1.3, Theorems 1.3.1–1.3.2. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Recorded Theorem 1.3 at statement depth for the one-norm section in each occupied span. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Recorded identification of the determinant integral on preprint page 2, (1.7), for attribution only. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded strict threshold on printed page 169 for eventual reciprocity of the original record only. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent v225 coverage of the direct weighted determinant, symmetry, radial kernel and dyadic tower. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent v226 coverage of the interior Poisson calculation, reflected comparison and first crossing. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent v229 coverage of the smoothing loss, logarithmic tests and (8). |
| [Finding](#finding) | [R2065](Yin_R_G2065_v1.md#finding) | Independent v245 coverage of primitive division and the absolute resultant. |
| [Finding](#finding) | [R2063](Yin_R_G2063_v1.md#finding) | Independent v246 coverage of the real product span used in v254. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent C933 v35 coverage of strict records and the relative norm argument. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Earlier attribution of the square determinant to Kra99 (2.1) only, subject to the digest limitation above. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Subsequent comparison with the independent v254 finding on the same rank, covolume and count inputs and its attribution question. |
