---
author: Yin
---

# Independent review of simultaneous prime exponents in compulsory cyclotomic orders

## Finding

At 2026-12-20T22:10 UTC I found the uniform bound (3) and both consequences in [C147 v271](../../claims/Yin_C_G0147_v271.md#statement) mathematically supported under the stated strict witness hypothesis.
I found no proof gap or unresolved mathematical premise in the assigned argument.
This is a key-step review for Sheng Yin and makes no Claim assessment or Task completion decision.

I worked in a fresh isolated Codex context outside development and repair of the proof.
I checked the entire 285-line working file before any decision append, with SHA-256 `4ADBF2DFFD19989A74F3988590D80E93B8F5E2250C06BCA594936D96BDA06406`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting the earlier accepted inputs' assessments and review findings.
I then compared those decisions, relationships, bindings and source inspections with the uses below.
I verified the indicated arguments of C147 v269 directly on the mathematical text with SHA-256 `85766C7BC811BB55DD291A2A967F3A57D8FA1167015414DE618AE353E92250FA`.
I used no assessment or concurrent review outcome for v269 and give no whole-proof verdict on it.

### The strict threshold and the two operations

A witness places \(s\) strictly above the price infimum of v269, whose symbol \(b\) is reused in v271 for the width parameter.
The integer cofactor degree is at most \(\lceil aW\rceil-1\).
Every witness dominates all the separate infima at that same \(s\), so one witness bounds their support and total degree even if the infima are never attained together.
Integral factors and content have nonnegative total logarithmic measure, hence \(m(B)\le m(G)/a\le\log\ell(G)/a<s\).
Extra copies of \(F\) cause no loss.

In the product of rotations of \(R\) the linear factors give \(R_{[u]}(X^u)\) up to sign, with the leading coefficient raised to \(u\).
For integral \(R\) the coefficients of the product are algebraic integers fixed by every Galois automorphism, hence integers.
Substitution preserves length and rotations preserve absolute coefficient values, proving the length bound by submultiplicativity.
Applying the product again to \(R_{[u]}\) gives (4) even for \(\gcd(u,v)>1\).
The weight \(1/v\) cancels the substitution degree \(v\), and the measure multiplier is \(uv/v=u\), including for nonmonic inputs and zero roots.

A primitive orbit maps onto the primitive orbit of order \(n/\gcd(n,u)\) with equal fibers by conjugacy, including order one.
When \(v_p(n)\le l_p\), powering by \(H\) removes the entire \(p\)-part, so the difference at \(p\) cancels identical root lists.
When \(v_p(n)>l_p+2b\), every powered order still has exponent at least \(b+1\).
Adding a multiple of \(n'/p^b\) preserves the primitive residue classes modulo that order \(n'\), so the average also cancels identical lists.
These arguments use powers before averages and leave both allowed endpoints \(l_p+1\) and \(l_p+2b\) available.
For an omitted polynomial, powers coprime to \(M\) preserve the full rotation symmetry of its root multiset.
Averaging that multiset preserves its weighted factorization, so the optional cancellation holds before estimating degrees.
The number of expanded terms is at most \(2^{2\#\mathcal P+1}\), proving (6) by the triangle inequality and giving absolute measure cost \(O(Q)\) including contents.

### The designated factor and the other levels

All positive powers of \(\alpha^Q\) have full degree, and inversion still permutes their conjugates without fixed points.
Thus the \(D_i\) are distinct reciprocal unit minima of degree \(d\) with \(m(D_i)=2^{i-j}Qm(F)\).
A root that rotates to a root of \(D_i\) is a unit, and equality of their \(v\)-th powers gives equal measure per degree by constant fiber size within each powered conjugate list.
The \(v\)-th powers of the \(D_i\) roots are distinct, so each input root accounts for at most one match.
Dividing by \(vd\) in the root count yields the bound in v269 (13) applied to \(P^{[u]}B\).
The term \((Q,1)\) contains at least one full copy of \(F'\).
Each omitted power or included average contributes a factor \(p^{-b}\) to \(u/(vQ)\), with a further choice of \(1/M\) in the optional case.
Thus the total possible adverse weight is at most the left side of (1), whose limit as \(b\) increases is zero or \(C/M<1/8\).
Doubling leaves \(\lambda>1\) and no \(F'\) in either residual list.
The measure bound on \(U\) and the lower measure per degree \(Q/d\) give the asserted \(O(d)\) on all later rotations, including level \(j\).

For each term, \(F_{[Q]}=F'\) and the second factor of \(J\) supplies the required domination after division by \(av\).
The two factors have degree \(v\deg G\) each and combined log length at most \(v(Q+u)\log\ell(G)\).
Thus \(D'=O(j)\), \(h'\le2QC\), and the later orders satisfy \(s_{j+r}\le h'/(2^r Q)\le2C\,2^{-r}\).
This cancellation of \(Q\) is essential for a fixed telescope length.

For \(q=r/t\in(0,1)\) the substitution \(X^2\) preserves the multiplicity at each nonzero preimage, so primitive cancellation leaves the two opposite positive parts with multiplier \(avt\).
The integral rows are coprime over \(\mathbb C\) and their degree sum is positive since \(2t>r\) and \(J\) is nonconstant.
Division subtracts the gcd log modulus almost everywhere, with nonnegative integral even for circle zeros.
The original logarithmic maximum is at most \(t\log\ell(J)\).
The integrated Sylvester bound and the degree sum therefore give \((q+2)D'h'\) after division by \(d(avt)^2\).
Every discarded resultant has absolute value at least one, and the finite support is fixed as \(q\) varies.

The weights \(q^{j+L-1-k}\) for \(j\le k<j+L\) give the later lower bound \(1/2-2C\,2^{-L}\ge1/4\).
For \(i<j\le k\), v252 (7) uses the unit and full dyadic degrees without any upper measure bound.
Indeed the matching residue depths are transported by a Frobenius lift, and each fiber of size \(b_z\) has depth at least \(H_i(b_z)\) with \(b_z H_i(b_z)\ge i+1\).
Summing over the fibers gives valuation at least \(d(i+1)\), hence the stated logarithmic bound by integrality.
The earlier signed sum is \(js_j-\sum_{i<j}s_i+(1-q)\sum_{i<j}(i+1)s_i\).
The sum with positive parts is at most \(12D'h'/\log 2\) by retaining just the indicated rectangle of pairs.
Since \(1-q\) depends only on \(C\), the weighted order sum is \(O(jQ)\).
The indices in (8) have weights at least \(j/2\), and summing the termwise bounds with the factor two costs only a fixed multiplier.

### Signed integrals and the two optimizations

For the original \(B\), v254 (4) gives \(w_ts-V(t)=C(s)>0\) at the actual infima.
Here the count limit is used separately for each input, with no uniform convergence in the tower or lower bound on the strict slack required.
By v255 the maximizing \(\eta\) has bounded density, pointwise upper potential bound \(c_t\) and \(V(t)=w_t c_t+E(\eta)/2\).
Averaging gives \(c_t\ge m(B)\ge0\), hence \(c_t<s\le C\) and \(E(\eta)\le2WC\), exactly the inputs of v269 (11).

The adjoint average keeps only frequencies divisible by \(v\).
Under the next adjoint, moment \(k\) moves to \(uk\) with multiplier \(u\), so the density norm grows by at most \(u\) and the energy norm by at most \(\sqrt u\).
The triangle inequality gives the stated bounds for \(2S^*\mu\).
Adding \(K_0QD\sigma\) gives a positive measure without changing nonconstant moments.
Polarization of the negative logarithmic pair integral bounds the potential contribution by \(K_0\sqrt{2WCQ E(\mu)}\).
Subtracting the nonnegative uniform contribution to the integral of \(g_B\) and using \(\lvert\kappa\rvert\mu(\mathbb T)=O(QD)\) in (7) proves (9).
Both \(K_0QD\sigma\pm2S^*\mu\) satisfy the same positivity, mass and energy bounds.
All logarithms in these pairings are integrable against the bounded densities.

The small-\(R_0\) case permits both degree restrictions by a single fixed choice of \(c_0\).
For \(F'\) the prescribed-weight maximum of v255 requires only positive measure and the stated polynomial hypotheses.
The mass \(w\ge3W/4\) and the density bound \(D\sigma\) give continuity up to zero coordinates on the finite box, including empty support.
At the minimum the derivative \(I_\mu(R)-n_R c\) is nonpositive when a decrease is allowed and nonnegative when an increase is allowed.
Consequently \(I_\mu(F')\ge(w-n(v))c+E(\mu)>0\) by contact and \(I_\mu(2U-v)\ge0\).
The identity \(2(F'+U)=F'+(F'+v)+(2U-v)\) gives the first comparison.
For an absent factor \(R\) of \(Z\), the reflected root measures in v255 give nonzero integral resultants against \(F'\) and every active factor.
Including both leading coefficients, the total loss multiplying \(m(R)\) is \(d+n(v)+w=D\).
This gives the second comparison, with the decrease inequality sufficient at positive coordinates.
Since \(n(Z)/w\le1/12\), the left side of (9) is at least \(5V(v)/12-Dm(Z)\).
Using \(E(\mu)\le2V(v)\) gives a quadratic bound on \(\sqrt{V(v)/(QD)}\), proving (10).

### The matrix bound and the boxes

I checked v266 (4) from its argument for \(F'\), whose measure can exceed the window in its original statement.
With \(v\) as the input prescription, the separate penalized maximum there has value at least zero and negative upper limit at zero remaining mass because its penalty coefficient is positive.
Uniform arclength gives \(V(v)\ge w m(F')>0\).
In v266's notation the unrestricted positive coordinates at this second maximum give (8) there, hence \(0\le I_\mu(F')\le2Wh\) and both bounds (9) there.
For a predecessor \(D_{j-r}\), the active penalty or the inactive resultant from v252 (7) gives the same loss \(d(j-m_0+1)\log 2\).
Full degree gives one designated copy on the diagonal and none off it, where the designated pullback contains the predecessor.
For each other irreducible and fixed row, conjugacy permits at most one upper triangular column with a designated copy, with multiplicity \(n_R/d\) by equal fibers and nonzero roots.
These are exactly the possible positive overlaps charged to the second exceptional list.

The complementary density in v266 (15) has mass \(n\), giving the two terms \(a_i n c\) and \(a_l n c\) from contact and degree respectively.
In the nonnegative Gram form on the vector of ones, the sum over \(L=m_0+1\) rows counts the predecessor loss \(L(L-1)\) times and bounds the designated integral coefficient by \(L(1+2y)\).
The geometric sum divided by \(X_0\) is at most \(2/(1+p_0)\), and its product with \(3+4p_0\) is at most eight.
These checks recover the constant nine and the coefficients two and four in v266 (4) independently of the size of \(m(F')\).

Here \(X_0/(1+p_0)\ge X_0/(1+X_0/4)\ge2\) eventually and \(\log_2 X_0\le j/2\) eventually.
The exceptional degree divided by \(d\) is \(O(Q)\) by (8), the later rotation estimate and \(v\le2U\).
Thus \(V(v)/w=O(Q)\), \(y=O(Q)\) and \(m_0=O(Q^2)\).
The floor costs less than one, so \(W\le d(1+p_0)\exp(O(Q^2))\).
Since \(d(1+p_0)\ll R_0\), \(Q/H\) is fixed and \(H\ge1\), a single \(K\) absorbs all constants and the case \(R_0>c_0 W\), uniformly in \(l\).

For fixed \(l\) the exponential is a positive constant, so \(d/W=O(1/j)\) and \(N=o(W)\) leave \(Y(l)\gg_l W\).
In the case without removal, taking \(l_p=e-1\) for each required prime power \(p^e\) ensures divisibility by their product under that same smallness hypothesis on \(N\).
The divisor one imposes no restriction.
For the grid in the proof, \(H^2\le(\log j)^{4bc_3\sum_p\log p}=o(\log j)\) uniformly.
Since \(0<\epsilon<1\), subtracting \(d+N=O(Wj^{-\epsilon})\) from \(Wj^{-\epsilon/4}\) leaves at least \(Wj^{-\epsilon/2}\) eventually.
Distinct grid vectors differ in a coordinate with disjoint half-open intervals, giving \((1+\lfloor c_3\log\log j\rfloor)^{\#\mathcal P}\) disjoint boxes.
Distinct vectors also give distinct integers \(H\), so the exponential lower bounds relative to \(W\) are summable.
The proof gives necessary conditions and leaves witness existence and both unrestricted alternatives open.

### Source coverage and limits

I found the recorded source evidence sufficient at the scopes below.
I used the source units at their recorded inspection depths without new audits of external originals or foundational proofs.
The cited strategy supplies provenance only and was outside the review.
The mathematical prefixes of v252, v254 and v255 match the selected independent findings through lines 521, 432 and 400 respectively.
For v266 I verified that omitting only the empty TeX group at the end of line 54 from the digest calculation reproduces the reviewed 391-line digest, with unchanged mathematical meaning.
Those earlier findings cover the original inputs, and I checked the changes of scale and hypotheses here.
The v254 decision records the Andréief attribution raised in R2076, and the finite permutation expansion proves the identity with the required factorial directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0147_v271.md#origin) | Comparison with the single-prime argument and change of designated polynomial, with no reliance on a strategy record. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0147_v271.md#statement) | Full tower and strict witness hypotheses, optional omission, (1)–(3), uniformity, fixed divisors and both asymptotic consequences. |
| [Finding](#finding) | [Orders and operations](../../claims/Yin_C_G0147_v271.md#proof) | List actions (4)–(5), order thresholds, exact factor cancellation, contents, degree and measure estimates (6). |
| [Finding](#finding) | [Largest power](../../claims/Yin_C_G0147_v271.md#largest) | Full powers, normalized measures, all collisions and the signed coefficient and costs in (7). |
| [Finding](#finding) | [Earlier levels](../../claims/Yin_C_G0147_v271.md#earlier) | Later rotations, polynomial domination, both normalized costs, unequal rows, real limit, telescopes and (8). |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0147_v271.md#dual) | Adjoint estimates, original equilibrium, minimizing box, contact, directional signs, complementary bound and (9)–(10). |
| [Finding](#finding) | [Dyadic images](../../claims/Yin_C_G0147_v271.md#matrix) | Applicability beyond the original measure window, both exceptional lists, matrix constants, floor and uniform recovery of (3). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v271.md#boxes) | Fixed and moving boxes, disjointness, cardinality, degree subtraction, summability and unresolved scope. |
| [Finding](#finding) | [v269 hypotheses](../../claims/Yin_C_G0147_v269.md#statement) | Strict price, degree budget, separate infima and tower assumptions, with the retained set defined in v271. |
| [Finding](#finding) | [v269 lists](../../claims/Yin_C_G0147_v269.md#lists) | Weighted integral factor convention, (4) and signed pairing, without invoking the asymptotic proposition as a black box. |
| [Finding](#finding) | [v269 operations](../../claims/Yin_C_G0147_v269.md#operators) | Direct verification of (10), (11), adjoint moments and the positive measure argument with variable power costs. |
| [Finding](#finding) | [v269 rotation count](../../claims/Yin_C_G0147_v269.md#rotation) | Root counting and measure per degree in (13) for the new designated factor and later levels. |
| [Finding](#finding) | [v269 comparison](../../claims/Yin_C_G0147_v269.md#proof) | Direct check of (7)–(9) under the box bounds with no negative designated copies and with measure allowed to exceed the original window. |
| [Finding](#finding) | [v269 prime selection](../../claims/Yin_C_G0147_v269.md#divisible) | The preimage measure bound (16) identifies the comparison in the introduction only. |
| [Finding](#finding) | [v252 hypotheses](../../claims/Yin_C_G0147_v252.md#statement) | General prime-power tower for (7) and the separate measure restriction in the dyadic theorem. |
| [Finding](#finding) | [v252 depths](../../claims/Yin_C_G0147_v252.md#proof) | Frobenius transport and the unrestricted mixed valuation (7) at two for both uses. |
| [Finding](#finding) | [v252 unequal powers](../../claims/Yin_C_G0147_v252.md#multiplicities) | Cancellation, multiplicities and telescoping rechecked at the new measure with a length depending only on the price bound. |
| [Finding](#finding) | [C345 v366 inequality](../../claims/Yin_C_G0345_v366.md#statement) | Equation (1) for nonzero coprime complex rows with positive degree sum, including a constant row. |
| [Finding](#finding) | [C345 v366 multiplier](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive Laurent polynomial, exterior roots and zero-free analytic root. |
| [Finding](#finding) | [C345 v366 determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Triangular truncation, column norms, determinant and vanishing logarithmic error. |
| [Finding](#finding) | [v254 strict lattice](../../claims/Yin_C_G0147_v254.md#statement) | Exact degree rounding, price and common orders for the original polynomial. |
| [Finding](#finding) | [v254 functional](../../claims/Yin_C_G0147_v254.md#energy) | Positive mass and the half pair integral in (2) with the stated rank limit. |
| [Finding](#finding) | [v254 count](../../claims/Yin_C_G0147_v254.md#count) | Positive value of (4) at the vector of actual infima for each strict threshold. |
| [Finding](#finding) | [v254 rank](../../claims/Yin_C_G0147_v254.md#proof) | Strict rank from finite approximations and products, including the constant cofactor case. |
| [Finding](#finding) | [v254 lattice estimates](../../claims/Yin_C_G0147_v254.md#lattice) | Minima in the actual span, logarithmic errors and integrated rank at fixed input. |
| [Finding](#finding) | [v254 prescribed weights](../../claims/Yin_C_G0147_v254.md#vandermonde) | Gram integral, truncation, regularization and sampling in (8) at fixed finite support. |
| [Finding](#finding) | [v254 maximum](../../claims/Yin_C_G0147_v254.md#maximum) | Floor powers, rank deficit and strict versus closed count comparison at the actual vector. |
| [Finding](#finding) | [v254 attribution](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) | Recorded For19 page 2 formula (1.7) and specialization for the Gram identity raised in R2076. |
| [Finding](#finding) | [v255 hypotheses](../../claims/Yin_C_G0147_v255.md#statement) | Positive total measure, reciprocal irreducible polynomial and strict count domain. |
| [Finding](#finding) | [v255 original test](../../claims/Yin_C_G0147_v255.md#two-sided) | Density and contact parameter in (5) at the original threshold only. |
| [Finding](#finding) | [v255 energy](../../claims/Yin_C_G0147_v255.md#energy) | Negative sign and normalization in (6), polarization for bounded densities and convexity at fixed mass. |
| [Finding](#finding) | [v255 equilibrium](../../claims/Yin_C_G0147_v255.md#proof) | Maximization, uniqueness and variations in (7)–(8) for arbitrary admissible prescriptions. |
| [Finding](#finding) | [v255 density](../../claims/Yin_C_G0147_v255.md#density) | Pointwise contact, reflected root masses and the sharp density bound with total mass parameter \(D\). |
| [Finding](#finding) | [v255 variation](../../claims/Yin_C_G0147_v255.md#derivative) | Finite support continuity, one-sided derivatives, mass correction and the original count identity. |
| [Finding](#finding) | [v255 absent factors](../../claims/Yin_C_G0147_v255.md#complement) | Reflected distances, boundary atoms, leading coefficients and nonzero resultants for absent irreducibles. |
| [Finding](#finding) | [v266 tower](../../claims/Yin_C_G0147_v266.md#statement) | Original hypotheses and distinction between preceding minima and rotations. |
| [Finding](#finding) | [v266 arbitrary prescription](../../claims/Yin_C_G0147_v266.md#matrix) | Both exceptional lists, finite real weights, index restrictions and (3)–(4) for the changed tower. |
| [Finding](#finding) | [v266 penalties](../../claims/Yin_C_G0147_v266.md#proof) | Positive parameters, maximum away from zero mass, stationarity and (5)–(9). |
| [Finding](#finding) | [v266 integral tests](../../claims/Yin_C_G0147_v266.md#test) | General factor loss and (12) in the active and absent cases. |
| [Finding](#finding) | [v266 multiplicities](../../claims/Yin_C_G0147_v266.md#pullback) | Diagonal and earlier factors, substitution multiplicities and the bound in each triangular row. |
| [Finding](#finding) | [v266 Gram estimate](../../claims/Yin_C_G0147_v266.md#gram) | Real energy pairing, complementary mass and signs in (15), summation and constants in (4). |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original total measure question and distinction between key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the active individual question only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted alternatives including arbitrary degree and coefficients, for scope comparison only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Version 1, Section 1, total natural logarithm with multiplicity and leading coefficient, excluding the height sentence. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Electronic Part I, Section 1.2, centered formula and boundary integrability after stripping monomials, subject to the recorded display issue. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Author notes, pages 3 and 6–7, primitive roots, degree and integral coefficients, with irreducibility at statement depth only. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Version 1, Section 2 convention for absolute resultants retaining multiplicities and leading coefficients. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | Section 1, page 246, unramified coefficient ring with the recorded odd-order Teichmüller convention at two. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | October 2026 Stacks snapshots 09EC and 09ED for residue surjectivity even at ramified primes, without the ancestor proofs. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | Preprint Theorem 1.3 at statement depth for the symmetric coefficient ball in each occupied span in v254. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Author survey page 2 for scalar Fejér–Riesz attribution in C345 v366, with the needed strictly positive case proved locally. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent coverage of v252 (7) and the original unequal-power argument only at its recorded scope. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent coverage of the analytic inequality of C345 v366, excluding its arithmetic applications here. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent coverage of v254 rank, count, Gram and maximum arguments with its attribution qualification. |
| [Finding](#finding) | [R2077](Yin_R_G2077_v1.md#finding) | Independent coverage of the v254 count interface and v255 equilibrium, variation and complementary estimates. |
| [Finding](#finding) | [R2090](Yin_R_G2090_v1.md#finding) | Independent coverage of the original v266 prescription, penalty, coincidence and Gram arguments in their stated window. |
