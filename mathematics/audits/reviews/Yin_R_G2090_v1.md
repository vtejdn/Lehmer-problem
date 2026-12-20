---
author: Yin
---

# Independent review of the compulsory cofactor degree in C147 v266

## Finding

At 2026-12-20T21:32 UTC I found both theorems and their stated consequences in [C147 v266](../../claims/Yin_C_G0147_v266.md#statement) mathematically supported under the given hypotheses.
I found no proof gap or unresolved mathematical premise.
The estimates are necessary conditions on short multiples at a strict price.
Neither the existence of the stated price regime on shrinking records nor either alternative of the unrestricted Lehmer problem follows.

I reviewed for Sheng Yin in a fresh isolated Codex context outside the development and repair of the proof.
I checked the entire 391-line working file before any decision append, with SHA-256 `9B52138669BACAE37E329A389457C43EF4F239BE17FC5C4280E6C81D02BE5CC7`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting earlier assessments and review conclusions.
I then compared the selected decisions, findings, relationships, bindings and retained source inspections with the uses below.
The reference to v265 supplies provenance only, and I did not evaluate its proof.
This is an independent key-step review with no Claim adoption or Task completion decision.

### Tower and strict thresholds

The degree hypothesis gives exactly the \(d\) distinct powered conjugates at each level.
Reciprocity at the base makes inversion permute each powered list, and nontorsion excludes fixed points.
Thus the monic minima are reciprocal, their total logarithmic measures are \(2^{i-j}m(F)\), and \(m(P_{j-1})<1\) even at the allowed lower endpoint \(m(F)=1\).
Distinct levels are coprime.
The earlier indices in \(\mathcal E(I)\) are at least \(j-m\), and the other list consists of factors of finitely many \(P_{j+l}(X^{a_i})\).
Each root in the latter list is a conjugate at level \(j+l-i\) times an \(a_i\)-th root of unity, including \(i=l\).
This gives the inclusion in \(\mathcal E_j\) with \(F\) omitted throughout.

The infima for \(r_R(s)\) retain the integer and degree conditions defining \(b\), so the largest allowed cofactor degree is \(\lceil aW\rceil-1\).
The circle mean gives \(1\le m(F)\le b\le\log\ell(F)\), with the upper bound from \(a=1,H=1\).
A witness exists for every \(s>b\) and its cofactor contains the support of \(r(s)\) with total weighted infimum at most \(\deg H/a<W\).
For every witness the integral orders dominate the corresponding ceilings, so primitive factorization gives the simultaneous divisor of degree at least \(a\Delta(s)\).
No common minimizer of the separate infima is required.

### The two maximizations

For any finite admissible weights, the functional of v254 (2) equals that in v255 (7) by the negative sign in the pair identity.
The maximum is finite by compactness, upper semicontinuity and the uniform measure, and energy is strictly convex at fixed mass.
In the measure variation toward \(w\xi\) the derivative is \(w(\int(\phi_v+U_\mu)\,d\xi-c)\), where \(wc=\int\phi_v\,d\mu-E(\mu)\).
The two classes of normalized restrictions in v255 give the arclength inequality and almost everywhere contact for \(\mu\).
The reflected root measures together with \(\mu\) have mass \(d+T(v)+w=D\).
Poisson averaging loses at most \(-(D/2)\log r\) relative to a point value, giving the pointwise inequality and hence contact on the support by upper semicontinuity.
At a contact the averaged Poisson kernel estimate of v255 (9) first bounds the mass of arcs of radius \(u\le1\) by \(8Du\).
This gives a bounded density for \(\mu\), which is supported on the contact set.
By positivity the averages for \(\mu\) alone are at most \(D\) there, and convergence in \(L^1(\sigma)\) gives the same bound on its density.
These conclusions apply to arbitrary \(v\) here, independently of any count maximization.

The domination by \(D\sigma\) controls truncation errors for single and pair logarithms, also as a coordinate vanishes.
Rescaling the old maximizer to the new mass supplies the reverse comparison of values, giving continuity on the finite support for \(w>0\).
At fixed probability \(\rho=\mu/w\) the derivative of \(w\int\phi_v\,d\rho-w^2E(\rho)/2\) is
\[
 I_\mu(R)-n_R\left(\int\phi_v\,d\rho-wE(\rho)\right)=I_\mu(R)-n_Rc.
\]
Comparison at the old and new maximizing probabilities gives this derivative of \(V\) on both sides at a positive coordinate.

Put \(A_0=V(t)+Kdz>0\), using \(V(t)\ge w_t m(F)\) and \(K>0\).
Then \(d\lambda=A_0/(1+p)\) and \((W-dp)h=A_0(1+2p)/(1+p)\), giving both \(Wh/(dK)=y\) and \(Wh/(d\lambda)=(1+2p)/(1-p/X_0)\).
The objective (5) vanishes at \(t\), and its upper limit at zero remaining mass is at most \(-\lambda W\).
The finite-dimensional closed simplex with \(T(v)\le W\) is compact, so a maximum occurs with positive remaining mass.
For empty support the only choice is zero.

Averaging the contact inequality gives \(c\ge m_v\ge1\), since the mean of \(U_\mu\) vanishes.
Substitution of \(V(v)=wc+E(\mu)/2\) in (5) gives (7), in particular \(h\ge c\).
For \(v_R>0\) the derivative of (5) is
\[
 -n_Rh-I_\mu(R)+n_Rc-n_R\lambda-Kn_R\mathbf1_{\mathcal E(I)}(R)=0.
\]
Both directions are feasible locally, even when \(v_R\) exceeds the original weight.
This gives (8) without imposing a stationarity equality at any zero coordinate.
Writing \(T=T(v)\) and \(J=\lambda T+KT_{\mathcal E}(v)\), integrated contact gives
\[
 I_\mu(F)=wc+E(\mu)+(h-c)T+J\ge0.
\]
Since \(E(\mu)+J\le2w(h-c)\), the upper bound is \((2w+T)h-Wc\le2Wh\).
Each term of \(J\) is bounded by \(Wh\), giving both inequalities in (9).

### Factor tests and coincidences

For inactive \(R\) the reflected probability at a circle root is a point mass and at zero is uniform.
The polynomial \(F\) and all active factors are coprime to this \(R\).
Take \(A\) equal to \(F\) or an active factor and put \(u_\beta=\beta/\max(1,|\beta|)^2\).
For roots \(\beta\) of \(A\) and \(\gamma\) of \(R\), the reflected distance comparison is an equality across the circle and has squared excess \((1-|u_\beta|^2)(1-|u_\gamma|^2)\) on the same side.
Summation includes both leading coefficients in the resultant and cancels \(n_Rm(A)\) against the constant in \(g_A\).
Thus the loss is \(n_A m(R)\) per polynomial \(A\).
The potential contributes \(I_\mu(R)-wm(R)\) by bounded density and the reflected representation.
As \(\omega_R\) has mass \(n_R\), the total loss coefficient is \(d+T+w=D\), and discarding the active nonnegative log resultants leaves (11).
For active \(R\), (8) gives \(\mathcal L(R)=-n_R(h+\lambda+K\mathbf1_{\mathcal E(I)}(R))-Dm(R)\).
The contribution of nonzero integral content \(u\) is \((w-D)\log|u|\le0\), and \(\mathcal L(F)\le I_\mu(F)\).
Additivity therefore proves (10) with repetitions.

For an active \(P_{j-r}\) on the first list, the penalty in (8) alone gives \(\mathcal L(P_{j-r})\le-dK\).
Otherwise v252 (7) at prime two and levels \(j-r<j\) gives valuation at least \(d(j-r+1)\), hence log absolute resultant at least \(dK\) by integrality and \(r\le m\).
This proves (12) whether the factor is absent from the allowed support or simply has zero maximizing weight.

The resultant in \(Z\) has leading factor \(\operatorname{lc}(R)^a\), degree \(b'n_R\) in \(Y\) and integral coefficients.
The \(b'\) roots above each nonzero \(\gamma^a\) contribute \(a\log^+|\gamma|\) in total, and a zero contributes zero with its full multiplicity.
Thus the measure is \(a m(R)\), and reversing the product over the \(a\) roots of \(z^a=y^{b'}\) affects only a sign.
For \(R=F\), full degree gives \(P_{j+i}(Y^{a_l})\).
Off the diagonal it contains \(P_{j+i-l}\) and cannot contain \(F\), since \(P_{j+i}\) and \(P_{j+l}\) differ.
On the diagonal \(F\) occurs once by separability and the nonvanishing derivative at nonzero roots.
Removing the indicated factor leaves an integral quotient coprime to \(F\), so (10) and (12) give (13).

For any other irreducible \(R\), divisibility of \(B_{a_i,a_l}(R)\) by \(F\) forces some \(\gamma^{a_i}\) to be an \(a_l\)-th power of a root of \(F\).
By conjugacy the powered list then runs over the roots of \(P_{j+l}\).
For fixed \(R,i\) this determines \(l\) uniquely, including the possibility \(l=i\).
Transitivity gives equal fibers of size \(n_R/d\), and the substitution at an \(F\)-root preserves that multiplicity.
Each such \(R\) belongs to the second list and contributes at most \(v_R n_R/d\) in a given upper triangular row.
Rowwise summation counts each such \(R\) once per affected row, even when it occurs in several rows.
Other shared factors within or between products have nonpositive contributions individually by (10) after extracting \(F\).
Hence (14) controls every positive overlap, including several different \(R\) in one entry.

### The Gram matrix and constants

The power maps preserve \(\sigma\), so each image has mass \(w\) and density bounded by \(D\).
The logarithmic kernel is absolutely integrable for the resulting pairs, including the diagonal entries.
Polarizing v255 (6) gives the real inner product of positive-frequency moments weighted by \(1/k\), without another factor of two.
In (15) the mean in \(y\) vanishes for each fixed \(z\), so replacing the second original measure by \(\nu=D\sigma-\mu\) changes the negative kernel integral to the displayed positive-sign integral.
This complement has mass \(D-w=n\).
The monic factorization in \(z\) gives a sum over \(a\) distinct roots on the circle, hence an upper constant \(anc\) after integration.
The product identity gives one logarithm of each \(B\) with the indicated weight.
Exceptional zeros of these polynomials form a finite \(\nu\)-null set.
For each such polynomial,
\[
 -\int g_B\,d\nu=I_\mu(B)-Dm(B)=\mathcal L(B)+c\deg B.
\]
The weighted degrees sum to \(b'(d+T)=b'n\), giving exactly the other \(b'nc\) in (15).

The all-ones quadratic form is nonnegative.
The sum of the degree terms is \(2Lnc\sum_i a_i\), the off-diagonal loss is \(L(L-1)dK\), and the diagonal base coefficient of \(I_\mu(F)\) is \(L\).
The triangular row bounds add at most \(2Ly\) to this coefficient after reflection, since the diagonal is counted only once and all \(q_{il}\ge0\).
Using \(I_\mu(F)\ge0\), dividing by \(LdK\) and substituting \(c\le h,\ h/K=y/X_0\) gives (3) by (9) and the upper bound on \(I_\mu(F)\).
For \(p\le X_0/2\), the degree ratio is at most \(3+4p\).
The geometric sum under the second restriction of (4) gives a product after division by \(X_0\) bounded by \(2(3+4p)/(1+p)\le8\).
Also \(V(t)=d(X_0-p)H(t)\) and \((1+2p)/(1+p)\le2\), giving the coefficients \(2,4\) and the constant \(9\) in (4).

### Applying the estimate

At \(t=r(s)\), v254 (4) gives \(w_ts-V(t)=C(s)>0\) for each fixed input.
I checked the change from the strict span to the closed count.
The product and shift construction approximates the degree lost to the common factor using a fixed finite list before taking the exponent to infinity.
The rank deficit in the sublattice prescribed by the floor powers is \(o(a)\), and shifts of its generator bound its log minima by \(O_s(a)\).
Thus dropping the positive parts costs \(o(a^2)\), and the integral of the limiting rank is continuous in the price, giving the same limit for strict and closed counts.
The prescribed determinant uses mass \(w_t\), the factor \(1/2\) for unordered pairs and logarithmic errors \(O(a\log(2a))\) at fixed data.
These facts justify \(H(t)<s\) without a uniform count limit along the towers or a derivative at \(s=b\).

In part 2, \(j,X_0\to\infty\) and \(X_0s\le B j\) imply \(X_0\le Bj\) eventually.
For fixed \(0<\theta<1\), the hypothesis \(p\le X_0^\theta\) eventually gives \(p\le X_0/2\), and the choice \(m=\lfloor\log_2(X_0/(1+p))\rfloor\) gives
\[
 (1-\theta)\log_2 X_0-2\le m\le\log_2 X_0\le j/2 .
\]
Thus \(m\ge1\) eventually, \(L=m+1\), \(2^m\le X_0/(1+p)\) and \(K\ge(j/2)\log 2\).
Consequently
\[
 \frac{\sqrt{81+4m}-9}{4}\le y\le \frac{4B}{\log 2}+4z .
\]
This forces \(z\gg_\theta\sqrt{\log X_0}\) with the stated dependence, and the full exceptional sum is at least \(dz\).
Taking \(\theta=1/2\) and using \(\Delta(s)>d\sqrt{X_0}\) in the other case proves (2).

For (1), \(X_0\asymp j\) and v252 uses degree charge \(\deg(F^aH)/(ad)<1+X_0\) and height charge \(1\le\log\ell(F^aH)/a<s\le C\).
Its first estimate in (4) requires no extra smallness condition on the sum of the charges.
Since \(i+1\ge j/2\) on the first list, its degree per copy is \(O(d(1+X_0)s\log(2s)/j)=O(d)\).
There the orders in the product equal the cofactor orders.
For a torsion rotation on the second list let \(e\) be the order of the multiplier.
Both powered lists at exponent \(e\) map onto the same conjugacy class with equal fiber sizes within each list.
Both minimal polynomials are monic since the roots are algebraic units, so averaging \(\log^+\) of the powered moduli and dividing by \(e\) gives \(m(R)/n_R=2^rm(F)/d\ge1/d\), including \(r=0\).
Thus the second list costs at most \(dm(H)/a\le ds\) in degree per copy, even with content or extra copies of \(F\).
Both upper estimates survive taking separate infima since the terms are nonnegative and each infimum is bounded by the value for any one witness.

With fixed comparison constants and \(C\), failure of a uniform positive lower bound on \(p/X_0\) would give a sequence with \(j\to\infty\) and \(p/X_0\to0\).
Then \(X_0/(1+p)\to\infty\), so the same floor gives \(m\to\infty\) with \(m\le\log_2 X_0=O(\log j)\) and both restrictions in (4) eventually satisfied.
Now \(X_0s/j\) and \(z\) are bounded by the stated data, contradicting the lower bound on \(y\).
Hence \(\Delta(s)\gg dj\), and the \(O(d)\) exceptional sum can be subtracted uniformly.
The complement may still include cyclotomic factors and much earlier powers.

### Source coverage and limits

I found the recorded sources sufficient for the uses below.
The mathematical prefixes of v252, v254, v255, v258 and C933 v35 match the SHA-256 values in their selected independent findings through lines 521, 432, 400, 535 and 438 respectively.
I checked the relevant arguments and used those findings only for the indicated unchanged inputs.
For v252 the depth bound gives \(b_z H_i(b_z)\ge i+1\) and Frobenius transport compares the fibers even at ramified primes.
In its unequal-power estimate the forward telescope leaves at least \(1/4\) and \(1-q\ge1/(2\lceil\log_2(4h)\rceil)\), yielding the required uniform logarithmic factor.
The coprime rows after primitive cancellation have positive degree sum by the last occupied level, as required by C345 v366 (1).
For v254 the square evaluation determinant is the Vandermonde product times the row weights, by alternation, degree and leading coefficient.
Integrating its squared modulus by permutation expansion gives the factorial times the Gram determinant directly.
The v254 decision records the Andréief attribution raised in R2076, and the argument needs no identification of the older C917 digest discussed in R2077.

I used the retained source inspections at their recorded depths without a new audit of the original publications or their foundational references.
Powers of \(X\) may be removed before applying the centered circle formula, and logarithms at boundary zeros are integrable.
The resultant product applies as a polynomial identity in the substitution variable by the integral Sylvester determinant.
The role of the strict-record citation is limited to identifying hypothetical inputs.
This review makes no priority claim and supplies no independent completion review for the unrestricted question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive total logarithmic gap or arbitrarily small positive values and the separate review requirements. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the question on forced factors, without a change of objective. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, leading coefficient, multiplicities and full-chain completion boundary. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0147_v266.md#origin) | Direct reliance on v252, v254 and v255 and the introductory scope of the comparison. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v266.md#statement) | All hypotheses, strict infima, exceptional lists, both parts of (1), (2), its refinement and the common divisor. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v266.md#matrix) | Arbitrary finite admissible weights, both lists, indices and all parameters and constants in (3) and (4). |
| [Finding](#finding) | [Penalties](../../claims/Yin_C_G0147_v266.md#proof) | Existence including empty support, both variations, contact, (5)–(9) and the two bounds for the designated integral. |
| [Finding](#finding) | [Factor tests](../../claims/Yin_C_G0147_v266.md#test) | All factors, contents and active or inactive predecessors in (10)–(12), including nonmonic inputs. |
| [Finding](#finding) | [Power preimages](../../claims/Yin_C_G0147_v266.md#pullback) | Degree, leading coefficient, measure, simplicity, multiplicity and every overlap in (13)–(14). |
| [Finding](#finding) | [Gram matrix](../../claims/Yin_C_G0147_v266.md#gram) | Pushforwards, integrability, real polarization, all signs and coefficients in (15), summation and constants in (3)–(4). |
| [Finding](#finding) | [Actual thresholds](../../claims/Yin_C_G0147_v266.md#threshold) | Strict and closed counts, both index ranges, the refined alternative, both exceptional bounds and uniform subsequence argument. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v266.md#scope) | Possible remaining factors, conditional prices on shrinking records and the unrestricted gap left open. |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_G0147_v265.md#images) | Role of this citation in the provenance of v266 only, without reliance on or review of the v265 argument. |
| [Finding](#finding) | [Tower conventions](../../claims/Yin_C_G0147_v258.md#statement) | Full-degree conjugate lists, reciprocity, first entry and scaling of the total measure only. |
| [Finding](#finding) | [Earlier estimates](../../claims/Yin_C_G0147_v252.md#statement) | Prime two, arbitrary integral cofactors and exponents, Theorem 2 and the first estimate in (4). |
| [Finding](#finding) | [Depth bound](../../claims/Yin_C_G0147_v252.md#proof) | Residue transport, initial depths, iteration and (7) for the earlier and designated levels. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0147_v252.md#branches) | Integral remaining rows and the maximum integral after cancellation as used for unequal powers. |
| [Finding](#finding) | [Earlier orders](../../claims/Yin_C_G0147_v252.md#multiplicities) | Degree and height normalization, retained cross-resultants, telescopes and the unconditional weighted sum. |
| [Finding](#finding) | [Strict lattice](../../claims/Yin_C_G0147_v254.md#statement) | Ceiling convention, same witness class, separate infima and finite support in (1). |
| [Finding](#finding) | [Prescribed functional](../../claims/Yin_C_G0147_v254.md#energy) | Mass, degree budget and pair factor in (2) and the strict rank limit in (3). |
| [Finding](#finding) | [Count identity](../../claims/Yin_C_G0147_v254.md#count) | Positive limit in (4) and equality at the actual forced multiplicities for strictly larger prices. |
| [Finding](#finding) | [Rank proof](../../claims/Yin_C_G0147_v254.md#proof) | Common exponents, primitive gcd, shifts and limiting dimension at fixed input. |
| [Finding](#finding) | [Count proof](../../claims/Yin_C_G0147_v254.md#lattice) | Minima in the actual span, logarithmic errors and integration of strict ranks. |
| [Finding](#finding) | [Covolume proof](../../claims/Yin_C_G0147_v254.md#vandermonde) | Fixed-support determinant, factorial, truncation, Poisson averaging and sampling at mass equal to the remaining degree. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_G0147_v254.md#maximum) | Floor powers, rank deficit and comparison with the strict count at the same price. |
| [Finding](#finding) | [Attribution](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Recorded resolution of the attribution raised in R2076 and selection of that independent finding. |
| [Finding](#finding) | [Energy conventions](../../claims/Yin_C_G0147_v255.md#statement) | Same mass and degree parameters, count normalization and positive Fourier frequencies. |
| [Finding](#finding) | [Pair formula](../../claims/Yin_C_G0147_v255.md#energy) | Sign and normalization of (6), finiteness for bounded densities and strict convexity at fixed mass. |
| [Finding](#finding) | [Equilibrium](../../claims/Yin_C_G0147_v255.md#proof) | Arbitrary finite prescription in (7), existence, uniqueness and the two classes of variations in (8). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0147_v255.md#density) | Everywhere potential inequality, support contact and domination by total degree times probability arclength. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0147_v255.md#derivative) | Continuity including zero coordinates, mass derivative in (11) and integrated contact for general weights. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_G0147_v255.md#complement) | Inactive factor comparison only, retaining the designated resultant and using the new stationarity for active factors. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Strict bounded-degree minima in (9) and eventual tower hypotheses for the closing scope discussion only. |
| [Finding](#finding) | [Sylvester inequality](../../claims/Yin_C_G0345_v366.md#statement) | Coprime rows of positive degree sum, including one constant, in the proof of v252 (3). |
| [Finding](#finding) | [Boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | Exterior zeros and analytic root for the integral maximum estimate only. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncated multiplication, column norms and passage to the integral maximum. |
| [Finding](#finding) | [Primitive division](../../claims/Yin_C_G0147_v245.md#proof) | Integral quotients, primitive factorization and Sylvester determinant with leading coefficients. |
| [Finding](#finding) | [Product span](../../claims/Yin_C_G0147_v246.md#spanning) | Equation (8) through the last shift, including the case of constant quotients in v254. |
| [Finding](#finding) | [Boundary limit](../../claims/Yin_C_G0147_v225.md#energy) | Radial convergence in arclength for the singular logarithm. |
| [Finding](#finding) | [Poisson comparison](../../claims/Yin_C_G0147_v226.md#proof) | Single-root reproduction at interior points and reflected distance inequality, with point masses handled directly in v255. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pp. 1–2, total natural logarithm, probability arclength and root product, excluding the disputed height sentence. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, centered (1.2) and boundary integrability after removing zero roots, subject to the electronic display qualification. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions for the root product, both leading coefficients and multiplicities only. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | Section 1, p. 246, unramified coefficient ring with odd-order Teichmüller representatives at two in v252. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC and 09ED for residue Frobenius lifts at possibly ramified primes, without a recursive audit. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3 for full rank in the actual span of the symmetric body in v254, at statement depth. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Preprint p. 2, (1.7), attribution for the directly expanded integral in v254 only. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Printed pp. 12–15, disk reproduction for continuous data, with the singular limit justified locally. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for eventual reciprocity in the record context only. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded coverage of printed pp. 169–175 and the constant-function qualification, outside the two estimates. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Selected independent coverage of v252 (7), the unequal-power comparison and the first bound of (4). |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent coverage of v254 through the attained count formula, with the attribution qualification addressed in the decision. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of the v255 equilibrium, energy, density, variations and inactive tests, including its direct check of the v254 determinant. |
| [Finding](#finding) | [R2082](Yin_R_G2082_v1.md#finding) | Independent coverage of the initial v258 tower normalization only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of C933 v35 on strict records and degree preservation for context only. |
