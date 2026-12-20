---
author: Yin
---

# Independent review of the resultant limits and large roots in C147 v260

## Finding

At 2026-12-20T20:54 UTC I found Theorems 1 and 2, the conclusions (6)–(8) and the conditional application to strict records in [C147 v260](../../claims/Yin_C_G0147_v260.md#statement) mathematically supported.
I found no proof gap or unresolved mathematical dependency at this scope.
The assessment of v259 was available when I checked the evidence and selects [R2081](Yin_R_G2081_v1.md#finding) on the same mathematical input.

I reviewed for Sheng Yin as a separate Codex agent in an isolated context with no role in proof development or repair.
I received the fixed input and Task requirements without proposer discussion or defenses.
I verified the working-file SHA-256 E9CB41B38FC00DA1BA8CEE2768A48493B833F731763469B7562627D13855D9A1 and reviewed all 352 lines before any later decision.
I formed my initial findings from the candidate and the necessary mathematical bodies, including v259, before reading prior assessments and review conclusions.
I then compared the selected findings, their relationships and bindings, and the source evidence with the uses below.

### The fixed allowance and the energy equality

I checked v259 with the same monic reciprocal irreducible \(F\), \(d\ge2\), \(m(F)>0\) and fixed \(W>0\).
For integral degrees the strict cofactor condition \(\deg H<aW\) agrees with \(\deg H<\lceil aW\rceil\), including at integral \(aW\).
The probability, symmetry and lower tests in v260 agree with v259 (1), including the tests on multiples of \(F\).
The maximum of \(I_\rho(F)-W\tau\) equals the infimum over these strict witnesses.

In particular I checked why the energy bound is an equality at every maximizer.
In v255 the count optimizer has probability \(\rho_s^c\le (D/w)\sigma\), exact lower tests on the active factors and constant total potential on its support.
The count identities give \(H_W=s-2C/w\to b\) and \(q=\tau-E(\rho)/2=C/w^2\to q_*\), the maximum difference on the face \(H_W=b\).
The integrated rank and its concavity give \(q_*=1/(2K)\) in the notation of v259 (9).
Bounded charges, upper semicontinuity of each logarithmic integral and lower semicontinuity of energy identify each cluster point with the unique maximizer of that difference.
Convergence of the differences and charges gives convergence of energies, hence strong convergence of the weighted Fourier vectors in v259 (11).

If the right limit of the rank is positive, \(K=\infty\) already.
In the vanishing case the squarefree product \(A\) has simple roots and summing the active equalities once each gives \(I_{\rho_s^c}(A)=-N\tau_s^c\).
For \(N>0\) at \(u=w/(ND)\), the mean-zero change per root has negative part bounded by \(u/2\), so either sign of the integrated error costs at most \(NDu/(2w)=1/2\) for the product.
With \(L=\log(1/w)\), the bound in v259 (14) would give \(m(A)=o(L)\) if \(N=o(L)\), also for the empty product.
Then \(T=FA\) has degree \(l=o(L)\) and \(\log\ell(T)=o(L)\).
Individual reversal excludes nonreciprocal active factors, so the real angular derivative in v259 (17) has numerator \(iS\) with \(\operatorname{lc}(S)\ge1\).
On the support the potential identity and bounded energy put mass at least \(3/4\) within \(C_0w\) of the stated level of \(\phi_s\).
Cutting at zeros and derivative thresholds gives at most \(3l+1\) intervals, and each piece of this level band where the absolute derivative exceeds \(\sqrt w\) has length at most \(2C_0\sqrt w\).
The nonnegative kernel \(\log(2/|z-y|)\) bounds their total mass by \(O(\sqrt{l/L})\).
Restricting to the remaining mass of at least \(1/2\) gives bounded energy while the monic normalization of \(S\) is bounded by \(\exp(-L/3)\).
In v259 (16) the degrees \(kl+i\) give a triangular monic basis, and the expected log modulus of the Vandermonde determinant is \(-\binom{lm}{2}E(\lambda)\).
For fixed \(l\), the quotient \(\log((lm)!)/\binom{lm}{2}\) tends to zero as \(m\to\infty\), giving the contradictory lower bound \(L/(3l)\) here.

Thus \(L=O(N)\) and the varying smoothing has bounded energy by v259 (14).
A separate fixed smoothing in (12), then removal of that smoothing at each finite Fourier cutoff, gives \(E(\eta)\le2m_0\) for a weak limit with \(m(A)/N\to m_0\).
The pairing in (13) passes to the limit by strong convergence of one vector and weak convergence of the other, with error at most \(1/(2N)\) after division.
It gives \(m_0+\tau_*=\langle\rho_*,\eta\rangle_E\le E(\rho_*)/2+m_0\).
Since \(q\ge0\) on all tests, both rank cases give \(q_*=0\), hence v255's uniqueness at maximum difference applies to the whole maximizing face.
This justifies both uniqueness and \(E(\rho_W)=2\tau_W\) without presuming them for a resultant limit.
Local boundedness of the maximizing charges and continuity of the finite convex supremum give continuity of the optimizer by the same compactness argument.
The secant slope for \(W'>W\) lies between \(-\tau_W\) and \(-\tau_{W'}\), proving the continuous derivative used in (1).

### Strict inequality, endpoint limits and the change of price

For (9), v259 (12) applies to integral irreducibles of growing degree because the estimate uses only distinct roots and an integral discriminant.
Taking \(v=1/n_R\) gives an upper bound \(2m(R)/n_R+O(\log(2n_R)/n_R)\) for the smoothed probability energy.
The discriminant term can be discarded because the polynomial discriminant is a nonzero integer.
Each fixed positive moment loses only the factor \(\exp(-k/n_R)\), so (9) follows by uniform trigonometric approximation.

The circle mean of \(a^{-1}g_{F^aH}\) is \(m(F)+m(H)/a\), and its upper bound is \(a^{-1}\log\ell(F^aH)\).
If the latter tends to \(m(F)\), the integral of the nonnegative difference from that upper bound tends to zero.
This proves the claimed \(L^1\) limit and \(m(H)/a\to0\) without assuming \(a\to\infty\).
In the reflected expansion a linear factor contributes the Poisson moment times \(-1/(2|k|)\) to the corresponding nonzero Fourier coefficient, by the radial series and its boundary \(L^1\) limit.
The bounded masses converge to \(d+w_0\), proving (10).

A fixed irreducible of positive measure has multiplicity \(o(a)\) by additivity.
A fixed irreducible of positive degree and zero measure other than \(\pm X\) has unit leading coefficient in absolute value and every root on the circle by its nonzero integral constant term.
Any positive limiting multiplicity per copy would give a positive atom in (10), by the upper limit inequality on a closed singleton.
The monomial contributes only arclength and scalar content contributes no roots.
Failure of the uniform estimate at a fixed \(k,\epsilon\) would contradict (9) by taking \(N\to\infty,\eta\downarrow0\).
The high normalized measures cost at most \(m(H)/\eta\) in degree and the remaining bounded degrees give a finite list by the coefficient bound.
The large degrees left over cost at most \(W\epsilon\) in the absolute normalized moment.
Thus \(\omega_H/a\to w_0\sigma\), forcing \(g_F\) constant almost everywhere and \(|F|\) constant everywhere.
The degree \(d\) Fourier coefficient of \(|F|^2\) is nonzero since \(F\) is monic reciprocal, a contradiction.

Zero charge would force arclength by the energy bound, contradicting strict inequality.
At infinity, \(W\tau_W\le\log\ell(F)-m(F)\) gives energy tending to zero.
Upper semicontinuity at arclength squeezes \(b(W)\) to \(m(F)\), and integrating the derivative on finite intervals before taking the limit proves (1).
For the limit at zero, each reflected root logarithm has mean zero and positive part at most \(\log2\), so the integral of its negative part is at most \(\log2\).
A bounded symmetric probability density \(f\) therefore passes all tests with charge \(\|f\|_\infty\log2\).
Taking the allowance to zero before shrinking the symmetric arcs around a maximum gives \(M_F\), since the maximum is away from zeros.

For the price formula, approximation within each strict budget gives one inequality and taking \(W\) down to \(\deg H/a\) for each witness gives the other, including constant cofactors.
Strict decrease and the two limits give the unique crossing for \(0<\lambda<M_F\) and the endpoint infimum \(\lambda\) for \(\lambda\ge M_F\).
For \(a<1\) the v229 constraints become exactly the probability tests after division by \(1-a\).
At the crossing, subtracting \(b(W)\) from the objective gives \((1-a)(I_\rho(F)-W\tau-b(W))\), since \(db(W)/\lambda=d+W\).
This gives (2) and excludes \(a=1\) there.
For \(\lambda>M_F\) the required mean \(\lambda\) is impossible, and equality at \(M_F\) requires support on the finite maximum set of a nonconstant trigonometric polynomial.
Such a probability has infinite energy by the diagonal, whereas every test has \(E(\rho)\le2\tau<\infty\).
This leaves exactly \((1,0)\).

### The two tail suprema and the optimizing sequences

In (11) the distance comparison is equality across the circle and follows on the same side from the nonnegative difference \((1-|u_\beta|^2)(1-|u_\gamma|^2)\) of the squared moduli.
Summation subtracts \(n m(P)+n_P m(Q)\) from the log resultant, including both leading coefficients.
Poisson reproduction restores the \(m(P)\) term after division by \(n\).
The boundary case uses direct evaluation at a circle root of \(Q\), with no shared zero, and the zero root has reflected probability \(\sigma\).
This use needs coprimality alone, so reciprocal \(Q\) are included.
Integrality gives the lower bound and nonzero constants give \(\log|P|\) on both sides of the upper bound.

I checked the degree tails in v229 (2).
For the upper bound fix the integral multiple first, so that every irreducible of larger degree is coprime to it.
The score \(J_\lambda\) is bounded by the maximum of the two charges of this witness, and the infimum comes after the tail.
For existence, the smoothed and radially moved part in v229 loses at most \(p\epsilon\) on a test of degree \(p\).
The mass \(t\) on the outer circle contributes at least \(pt\log R=p(a\lambda/d+\epsilon)\), exactly sufficient for all tests after normalization.
The symmetric compact union contains the full circle of radius \(R>1\) and thus has transfinite diameter greater than one.
I checked the retained Orloski–Sardari v2, pages 1–3, and accept Definition 1.1, condition (3) and Theorem 1.2 at statement and applicability depth.
Eventual containment of the complete orbits in bands avoiding the zeros of \(F\) and lying strictly outside the unit circle permits both continuous logarithm tests.
Distinctness and bounded roots force the degrees to tend to infinity by coefficient finiteness.
In the notation of v229 the denominator after clearing the mass tends to \(1+a/b\) on sending \(s\downarrow0\) before \(r\uparrow1\).
Letting the outer parameter \(b\) approach the band limit and then increasing that limit gives the full lower bound.
The sign normalization and exclusion of \(F\) leave both degree tails unchanged.
Only this existence step uses orbit realization.

The identity in (12) follows from \(db(W)/\lambda=D\).
An unbounded subsequence of charges has a further subsequence tending to infinity, along which \(S_W\) tends to minus infinity and \(\limsup(J_\lambda-b(W))\le-W\lambda/d<0\).
Thus either convergence forces bounded charges and then the two convergences are equivalent.
Any excess of \(S_W\) above \(b(W)\) by a fixed positive amount also bounds the denominator, so would give a corresponding excess of \(J_\lambda\).
Together with the realizing sequences this proves both tail assertions.

For each fixed nonzero integral \(P\), irreducibility and \(n\to\infty\) ensure eventual coprimality.
Truncation from below gives upper semicontinuity of \(I_\xi(P)\) even at circle zeros.
Consequently every joint cluster point of the reflected probabilities and charges passes each lower test and retains conjugation symmetry.
The first inequality of (12) makes its objective at least \(b(W)\), so uniqueness identifies the entire limit.
A tight test in (4) makes the upper limit in (11) at most zero, including the constant units.

With \(r=\exp(-2v_n)\) the Fourier weights in v225 (21) are the squares of the smoothing multipliers.
The ordered off-diagonal loss divided by \(n^2\) is \((1-1/n)v_n\), and the diagonal loss is \(n^{-1}\log(1/(1-e^{-2v_n}))=o(1)\) under the stated condition.
The coefficient of \(\gamma(Q)\) is \(2(1-1/n)\).
Finite Fourier sums bound the lower limit of the smoothed energies from below by \(E(\rho_W)=2\tau_W\), leaving zero for the nonnegative normalized log discriminant.
Convergence of the norms and weak convergence of the bounded Fourier vectors give the squared difference limit in (3).
No finite energy of an unsmoothed atomic probability is presumed.

Distinct primitive irreducibles with positive leading coefficients are coprime.
The two Poisson integrals give the pair kernel in (5), using direct evaluation for distinct boundary points and the integrable radial limit against a bounded kernel when just one point is on the boundary.
Weak convergence of the product probabilities follows by uniform approximation with finite sums of products on the compact square.
Truncation from below then gives upper limit at most \(2\tau_W-E(\rho_W)=0\), without a restriction on the relative degrees.
Once \(Q(0)\ne0\), reversal preserves degree, primitivity, irreducibility and total measure.
Simultaneous reversal preserves the absolute resultant and \(F^*=F\), so the sign-normalized reversal optimizes as well and is distinct in the nonreciprocal case.

### Radial loss and scope

The singleton list in v257 has weight one on \(F\) and no additional multiplicity condition.
The strict budget admits an approximating sequence by definition.
Allowing time zero as well as \(1/D\) in the pointwise supremum gives the positive part in (13) with penalty \(Dt/2=1/2\).
The radial inequality makes every individual summand nonnegative.
For a counted root one has \(1-|u_\beta|\le1/(64D)\), and on its arc the angular contribution to the distance is at most another \(1/(64D)\).
Since \(D>2\), the numerator is at least \(1/(2D)\), giving a ratio at least \(16\).
At a point covered by \(j\ge1\) arcs, \(j\log16-1/2\ge j\).
Each arc has probability \(1/(64\pi D)\), so integration against the dominated mass \(v\sigma\) gives exactly the asserted lower bound \(v\kappa_D\).

The minimum Poisson density is \((1-|u|)/(1+|u|)\), with lower bound zero for a point mass.
For nonzero roots \(|u_\gamma|=\exp(-|\log|\gamma||)\), giving the hyperbolic tangent in (6).
The possible irreducible \(X\) disappears on every degree tail.
Domination passes to weak limits by nonnegative continuous tests, and at the maximizer the left side of (13) vanishes.
Thus \(k_D>0\) forces every subsequential limit of \(v_Q\in[0,1]\) to be zero.

Outside every fixed annulus about the circle the summand in (6) is bounded away from zero.
Also \(1-|u|\le2(1-|u|)/(1+|u|)\), so the error at angular frequency \(k\) is at most \(2kv_Q\).
Uniform continuity near the circle and boundedness on the remaining vanishing fraction give the stated weak convergence on the plane.
For \(0<\delta<L\), the truncated positive logarithm contributes at most \(\delta\) per root in the narrower annulus and at most \(L\) per exceptional root below the cutoff.
Sending \(\delta\downarrow0\) proves (7) by (3), since monicity leaves no leading-coefficient contribution.

For the bounded-root family, monicity gives \(\gamma(Q)\in[0,L]\).
Concavity on \([0,L]\) gives \(\tanh(t/2)\ge t\tanh(L/2)/L\), applied to \(t=\log^+|\gamma|\).
Every subsequence realizing the upper limit has a further joint limit which is a test by (11), whether or not it optimizes.
Domination and (13) give the bound \(b(W)-c_L\tau\), and testing the same pair at \(W+h\) gives \(b(W+h)+h\tau\).
The stated weights cancel \(\tau\), and \(h,c_L>0\) and strict decrease give the strict loss for every fixed \(h>0\).
A circle root ensures \(k_D>0\).
The absolute radial logarithms of \(F\) sum to \(2m(F)\), so at most \(128Dm(F)\le d/2\) roots miss the window under the small-measure hypothesis.
This gives \(\kappa_D\ge1/(128\pi x)\).

The strict record condition in C933 v35 excludes a degree drop under any positive power by the relative norm argument.
Each embedding of the smaller field has extensions with the same modulus on the original unit, so that norm has positive total measure at most the record value in smaller degree.
By minimality and Smyth's strict threshold, sufficiently small records are monic reciprocal irreducible polynomials of algebraic units.
The minimal polynomials of the \(2^j\)-th powers retain these hypotheses and have total log measure \(2^j\) times the original by degree preservation.
The radial criterion therefore applies at each indicated early level with \(D=dx\).
The limits fix \(F,W\), and (8) supplies no uniform lower bound on the loss along varying inputs.
This key-step review gives no Claim adoption or completion decision and establishes neither alternative for all nonzero integer polynomials.

### Sources and limits of verification

The evidence for the invoked results is adequate at the scopes below.
I checked the source conventions and the local adaptations, without auditing the original external proofs.
I used the total logarithm with multiplicities and leading coefficient, removing powers of \(X\) before the centered circle formula.
The normalized height is \(m(R)/n_R\) for a root of a primitive irreducible \(R\).
The separate normalization issue recorded for Den09 does not enter the calculation.

For attribution, (9) is also a reflected consequence of Bilu's Theorem 1.1 in dimension one, as identified through JT26 Theorem 2.1 and the [Bil97 inspection](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures).
Degrees tending to infinity imply strictness since each proper algebraic subgroup of the one-dimensional torus is finite.
The reflected moments use bounded continuous functions \((z/\max(1,|z|)^2)^k\) on \(\mathbb C^\times\).
The discriminant calculation in v260 proves (9) directly, so no additional equidistribution premise enters.
The monic polynomial attribution question raised in R2081 is addressed by the [v259 decision](../../claims/Yin_C_G0147_v259.md#decision-zero-difference-and-unique-test) through Saf10 with the same energy sign.
I checked the square Vandermonde identity directly by its linear factors, degree and leading monomial.

I compared the mathematical prefixes of C147 v225, v226, v229, v253, v254, v255, v257, v259 and C933 v35 through lines 605, 436, 354, 177, 432, 400, 587, 363 and 438 respectively with their selected reviews.
All nine SHA-256 digests match.
The earlier findings are used only for the indicated unchanged steps, and the fixed comparison in v253 supplies context alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted question and separate key-step and full-chain review requirements. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the fixed review on integral multiples. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total log measure, unrestricted degree and coefficients, and both completion alternatives. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v260.md#origin) | Opening claims, fixed input and the comparison with v253. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v260.md#statement) | Definitions, strict degree condition, test domain, (1)–(2), both endpoint limits and all positive prices. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v260.md#resultants) | Both families of degree tails, equivalence, all limits in (3)–(5), reversal and the extent of realization. |
| [Finding](#finding) | [Radial statements](../../claims/Yin_C_G0147_v260.md#escape) | Root window, all quantifiers and constants in (6)–(8), circle roots and the small-measure consequence. |
| [Finding](#finding) | [Positive charge](../../claims/Yin_C_G0147_v260.md#proof) | Discriminant bound, Fourier convergence in (9)–(10), factor split, contradiction, derivative, integral and endpoints. |
| [Finding](#finding) | [Change of price](../../claims/Yin_C_G0147_v260.md#price) | Infimum, unique crossing, mass and charge conversion, equality and the endpoint maximizer. |
| [Finding](#finding) | [Resultant proof](../../claims/Yin_C_G0147_v260.md#limit) | Leading terms and boundary roots in (11), (12), degree tails, compactness, energy, discriminants, tight tests, pairs and reversal. |
| [Finding](#finding) | [Radial proof](../../claims/Yin_C_G0147_v260.md#radial) | Singleton variation, arc overlaps in (13), Poisson minima, weak limits, escape of the logarithmic sum, concavity and (8). |
| [Finding](#finding) | [Tower scope](../../claims/Yin_C_G0147_v260.md#scope) | Early dyadic levels at fixed ratio and absence of a uniform conclusion for varying records. |
| [Finding](#finding) | [v259 optimum](../../claims/Yin_C_G0147_v259.md#statement) | The same strict witnesses and arithmetic tests, uniqueness, energy equality and continuous derivative in (1)–(4). |
| [Finding](#finding) | [v259 forced factors](../../claims/Yin_C_G0147_v259.md#rank) | Rank, count, finite squarefree product and the two rank regimes needed for Theorem 1. |
| [Finding](#finding) | [v259 count tests](../../claims/Yin_C_G0147_v259.md#proof) | Contact equality, charge bounds, limiting difference and strong Fourier convergence in (9)–(11). |
| [Finding](#finding) | [v259 discriminant](../../claims/Yin_C_G0147_v259.md#product) | Distinct-root justification of (12) for (9) of v260 and the smoothing and size estimates for the optimizer proof. |
| [Finding](#finding) | [v259 small values](../../claims/Yin_C_G0147_v259.md#small) | Monic determinant estimate (16), integrability and the fixed-degree limit. |
| [Finding](#finding) | [v259 degree growth](../../claims/Yin_C_G0147_v259.md#oscillation) | Reciprocity, number of intervals, energy of restrictions and contradiction for sublogarithmic degree. |
| [Finding](#finding) | [v259 equality](../../claims/Yin_C_G0147_v259.md#equality) | Both rank cases, fixed and varying smoothing, pairing and uniqueness at zero difference. |
| [Finding](#finding) | [v259 derivative](../../claims/Yin_C_G0147_v259.md#continuity) | Moving positive allowances, both secant inequalities and formula (4). |
| [Finding](#finding) | [v259 selection](../../claims/Yin_C_G0147_v259.md#decision-zero-difference-and-unique-test) | Actual selection of R2081 and subsequent attribution of (16). |
| [Finding](#finding) | [v225 radial limit](../../claims/Yin_C_G0147_v225.md#energy) | Integrable boundary series and bounded-density convergence in (14). |
| [Finding](#finding) | [v225 determinant](../../claims/Yin_C_G0147_v225.md#direct-energy) | Weighted determinant, real rows and unrestricted lower test used in the test energy bound. |
| [Finding](#finding) | [v225 expansion](../../claims/Yin_C_G0147_v225.md#smoothing) | Equation (17), all root types and the Fourier multipliers of Poisson convolution. |
| [Finding](#finding) | [v225 discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Equation (21), ordered pairs, nonmonic leading coefficient, integrality, degree one and the substituted damping. |
| [Finding](#finding) | [v226 Poisson identity](../../claims/Yin_C_G0147_v226.md#proof) | Interior reproduction, singular radial limit and normalized distance for a pair of roots, extended in v260 to distinct boundary atoms. |
| [Finding](#finding) | [v229 prices](../../claims/Yin_C_G0147_v229.md#statement) | Definitions in (1), exterior and unrestricted degree tails in (2) and the mass and tests in (3). |
| [Finding](#finding) | [v229 duality](../../claims/Yin_C_G0147_v229.md#dual) | Strict separation of truncated moments, symmetry, attainment and endpoint masses without realization. |
| [Finding](#finding) | [v229 comparison](../../claims/Yin_C_G0147_v229.md#upper) | Root calculation in (6) and upper bound for arbitrary degree tails, separate from the single nonreciprocal case. |
| [Finding](#finding) | [v229 realization](../../claims/Yin_C_G0147_v229.md#source) | Two exterior circles, simultaneous lower tests, neighborhoods, degree growth, logarithm averages and ordered limits. |
| [Finding](#finding) | [v253 fixed comparison](../../claims/Yin_C_G0147_v253.md#loss) | Only the comparison with the loss in (4) for one fixed expanding input. |
| [Finding](#finding) | [v254 strict lattice](../../claims/Yin_C_G0147_v254.md#statement) | Ceiling convention, positive rank and finite support of forced multiplicities. |
| [Finding](#finding) | [v254 rank](../../claims/Yin_C_G0147_v254.md#energy) | Mass and pair integral in (2) and the limiting rank and concavity in (3) used through v255. |
| [Finding](#finding) | [v254 count and price](../../claims/Yin_C_G0147_v254.md#count) | Count maximum in (4) used through v255 and the price comparison following (5) with \(x=1+W/d\). |
| [Finding](#finding) | [v254 maximum](../../claims/Yin_C_G0147_v254.md#maximum) | Use of the strict span and the closed count at the maximizing vector. |
| [Finding](#finding) | [v255 tests](../../claims/Yin_C_G0147_v255.md#statement) | Normalization and the two count identities at positive rank. |
| [Finding](#finding) | [v255 threshold](../../claims/Yin_C_G0147_v255.md#threshold) | Maximum at fixed allowance and uniqueness at maximum difference in (4). |
| [Finding](#finding) | [v255 energy](../../claims/Yin_C_G0147_v255.md#energy) | Extended pair formula (6), signs, strict convexity and the bound on all conjugation-invariant tests. |
| [Finding](#finding) | [v255 contact](../../claims/Yin_C_G0147_v255.md#density) | Reflected logarithms and their means, support equality and density control. |
| [Finding](#finding) | [v255 variation](../../claims/Yin_C_G0147_v255.md#derivative) | Mass derivative, active equalities and normalization of the count pair. |
| [Finding](#finding) | [v255 endpoint](../../claims/Yin_C_G0147_v255.md#limit) | Limiting energy difference and its identification on the maximizing face. |
| [Finding](#finding) | [v257 local test](../../claims/Yin_C_G0147_v257.md#statement) | Normalization of the pointwise supremum in (2) with the singleton list. |
| [Finding](#finding) | [v257 fixed budget](../../claims/Yin_C_G0147_v257.md#fixed-width) | Inequality (6) for the full test class with \(M=d+W\). |
| [Finding](#finding) | [v257 radial inequality](../../claims/Yin_C_G0147_v257.md#proof) | Nonnegative single-root change, boundary data, time zero and measurable local choices. |
| [Finding](#finding) | [v257 rescaling](../../claims/Yin_C_G0147_v257.md#fixed-proof) | Strict degree threshold, common sequence and division by the mass of the circle measure. |
| [Finding](#finding) | [v246 reversal](../../claims/Yin_C_G0147_v246.md#proof) | Individual exclusion by reversal and powering, including the monomial, for the use in v259. |
| [Finding](#finding) | [C917 determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Direct polynomial verification of the square Vandermonde identity only. |
| [Finding](#finding) | [C933 records](../../claims/Yin_C_G0933_v35.md#records) | Strict degree minima, eventual reciprocity of units and preservation of degree under all positive powers. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Natural log integral and the one-variable product with all leading and root terms. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#height-normalization-finding) | Scope of the recorded normalization issue on page 1, excluded here. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, centered (1.2) with integrable boundary zeros after removing monomials. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 resultant product, degree, absolute value and leading-coefficient convention only. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 polynomial discriminant convention in degree at least two, with integrality established locally. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, probability and reproduction of continuous data, with boundary logarithms handled locally. |
| [Finding](#finding) | [OS23 record](../literature/OS23/readme.md#realization) | Retained v2, scope of the realization theorem and the neighborhood condition. |
| [Finding](#finding) | [OS23 diameter](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Definition and circle value, applied by inclusion of the outer circle. |
| [Finding](#finding) | [OS23 orbits](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1, complete distinct orbit measures with eventual containment in every fixed neighborhood. |
| [Finding](#finding) | [OS23 theorem](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3) and Theorem 1.2 for the symmetric union at statement and applicability depth only. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169 strict multiplicative threshold used on the original record. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Recorded primary inspection and exclusion of the constant endpoint issue. |
| [Finding](#finding) | [BV04 U001](../literature/BV04/Yin_U001.md#bv04-u001) | Section 2.5.1 strict point separation used in the v229 duality argument. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3 at statement depth in the lattice span for the v254 count. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Recorded attribution for the Gram integral in v254, with a direct permutation proof there. |
| [Finding](#finding) | [Saf10](../literature/Saf10/readme.md#monic) | Recorded energy convention, Lemma 1.14 and Theorem 1.18(a) for attribution of v259 (16) only. |
| [Finding](#finding) | [JT26 equidistribution](../../literature/pdf/JT26--arxiv-v1.pdf#page=7) | Theorem 2.1 identifying the small-height result for attribution of (9). |
| [Finding](#finding) | [JT26 source link](../literature/JT26/Yin_U001.md#external-inputs) | Identification of the checked Bilu statement only. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Theorem 1.1 in dimension one, full orbit, strictness and bounded continuous tests for attribution only. |
| [Finding](#finding) | [Bil97 original](../../literature/pdf/Bil97--published.pdf#page=1) | Printed page 465, statement and definitions read with the recorded inspection for mathematical symbols. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height of a root of a primitive irreducible, including the nonmonic case. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent review of v259 covering the optimizer, energy equality, product calculation and derivative, with its original attribution limit. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent v225 coverage of the radial series, direct determinant, reflection and (21). |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent v226 coverage of the Poisson formula and root comparison at the original domain. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent v229 coverage of both tails, duality and the two-circle argument at the stated source depth. |
| [Finding](#finding) | [R2075](Yin_R_G2075_v1.md#finding) | Independent v253 coverage of the fixed loss only for comparison. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent v254 coverage through the count maximum and the strict price comparison. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent v255 coverage of the test domain, energy, density, variations and threshold. |
| [Finding](#finding) | [R2079](Yin_R_G2079_v1.md#finding) | Independent v257 coverage of (2) and the fixed degree corollary, with no use of its later comparison. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent C933 v35 coverage of strict records and the relative norm argument. |
