---
author: Yin
---

# Failure of the two-copy bound for Lehmer's polynomial

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T15:01 UTC I found [C917 v194](../../claims/Yin_C_G0917_v194.md#statement) supported in full, including the strict inequality in (1) for every sufficiently large window and the finite certificate on which the proof relies.
For this one admissible \(P\), the Rayleigh quotient in the direction of \(\mathbf 1\) exceeds \(17/2\) at some even order \(2k\le n/4\) for each such \(n\).
The order can vary with \(n\).
This disproves the eventual scalar and operator bounds with constant eight on the full domain.
The conditional implication of C917 v192 survives.
Neither alternative of the unrestricted Lehmer problem follows.

I worked for Yin as a separate AI reviewer outside proof development, with no collaborator dialogue or contribution to a repair.
I received the assignment and fixed inputs, verified all three SHA-256 values before inspecting their contents, and read the applicable rules and Task scope.
I checked the claim, the computation and the necessary mathematical passages before opening the prior project reviews.
The texts themselves identify earlier dependencies and review relationships.
After forming my own findings I compared the decisions and applicable review evidence with the exact passages used here.
This finding covers the following working files before any subsequent decision or revision.

| Input | SHA-256 |
| --- | --- |
| C917 v194 | `ABDCE45F67EA288FD147C138E600805016A5F71427B7E55308AEEC91531C09FB` |
| J214 certificate.py | `AB1667C00117C5B50DDC360A46625C2104DB08435358A6307C68C09D5A60D819` |
| J214 readme.md | `D9B7ECEF87DE25ED355BAF12E89C5D0F39B38E481E25656D27E87B3A155D192F` |

### Arithmetic and the return comparison

At index eight, multiplication gives \((z-1)P=z^8f-f^*\) for \(f=z^3-z-1\).
The discriminant \(-23\), root product one and \(1<\theta<4/3\) put the two nonreal roots strictly inside the disk.
On the circle \(|tf^*|<|z^8f|\) for \(0<t<1\), so Rouché counts ten interior roots with multiplicities.
Continuity at \(t=1\) allows at most one exterior root.
The numerator \(z^8f-f^*\) has derivative \(-1\) at one and is positive at \(\theta\), giving a simple exterior root and its reciprocal inside.
These two roots belong to one monic unit factor by the product of moduli, and Kronecker makes every remaining factor cyclotomic.
I expanded all three eliminants in C345 v131 over the integers and checked the primitive substitutions for odd orders, multiples of four and twice odd orders.
The respective exponents \(2,1+d/2,2+d/2\) are units modulo the relevant order \(d\).
After removing the simple root at one, the only possible orders are \(3,5,12,30\).
Exact remainders for a full period give the singleton forbidden classes \(1,2,4,6\), whereas eight gives \(2,3,8,8\).
Thus \(P\) is irreducible, with \(m(P)=\log\beta\).
Monic division identifies vanishing at \(\beta\) with the full integral return.
The column of \(v_{10}\) recovers all coefficients below the leading term and has rank five on reciprocal perturbations.
This assertion concerns the input to the calculation.

I separately evaluated \(P(a)<0<P(b)\) by rational Horner evaluation and checked the strict exponential series bound on \(b\) in (3).
For the quadratic truncation of \(e^{rz}\), the omitted absolute terms have ratio at most \(r/4\).
The sum of the moduli of the exponential and its truncation is at most \(2/(1-r)\), leaving slack \(92/18153125\) below \(\delta\) in the squared-modulus error bound.
The coefficients of \(|H|^2+\delta\) at \(0,1,2\) are \(51496597/51200000,9627/128000,9/3200\), each below \(1.0058w_d\).
The pointwise majorants are nonnegative.
After multiplication, Haar integration keeps precisely the zero sums with nonnegative weights, which justifies the coefficient comparison in (4).
Reading digits in descending order gives their polynomial at \(\beta\) after the last step, with no normalization of the weights to probabilities.

### Exact reproduction and endpoints

From the repository root I ran `python -B mathematics/computations/programs/Yin_J_G0214/certificate.py` with Python 3.13.15.
It completed successfully.
I also reconstructed the entire vector in memory independently with arbitrary-precision integers and rational endpoints.
For each cell I took the two floors by rational division, shifted by each \(dN\) and enumerated every index including both ends.
I used the index \(\lfloor |2j+1|/2\rfloor\) obtained from the absolute midpoint in grid units and assigned value zero to every index at least \(M\).
This gave 98,847 two-index and 21,153 three-index ranges before digit shifts.
I took separate maxima for the five digits, with no moving windows, and used negated floor division for both ceiling formulas.
After 250 simultaneous updates from \(10^9\), the two final updates increased 14 entries and then one.
I compared every resulting coordinate with `construct`, recomputed all margins and passed the independent vector to `verify`.

All 120,000 coordinates agreed, with 113,462 positive entries, \(f_0=36670304066\), maximum \(36675283382\), sum \(13715629675092\) and one-based weighted sum \(62923434468034455\).
All 6,538 zero entries had zero margin.
The minimum positive-cell margin was \(16075\) at index \(56045\).
With assertions disabled the verifier rejected the zero vector at the indicator and the first unit vector at index \(8500\) with margin \(-150000\).
There the digit \(-1\) covers signed cells \(-2,-1\), contributing \(240\) through cell zero.
The retained generator and verifier suffice to reconstruct the evidence without saved outputs.

For \(x\in I_i\) the scaled successor lies between \(ai+dN\) and \(b(i+1)+dN\), so taking both floors inclusively covers every transition, including a shared input endpoint.
For \(j=\lfloor Ny\rfloor<0\), the reflected coordinate satisfies \(-Ny\in(-1-j,-j]\), so an integral negative image belongs to the right endpoint of the chosen closed cell.
Zero uses cell zero.
At \(j=-M\) the reflected last cell includes 12, and \(j=M\) already lies in the escape region.
Both signs at modulus 12 escape since \(12a-2>12\), and every subsequent modulus stays above 12.
The generator's padding starts at signed cell \(-2N\) and extends through the last possible triple for digit two.
Evenness and \(f_0\ge1\) start the comparison from \(1_{\{0\}}\).
Summing the successor bounds with weights \(b_d/3200\) proves the induction without dividing by any \(f_i\).
The fixed factor \(f_0\) disappears after taking logarithms and dividing by \(n\), and the two logarithms in (6) sum to less than \(0.0058+0.0016\).

### The truncation and the limiting functions

In (7) the multinomial factor cancels the Taylor factorial, leaving the two counts at every label distinct.
The positive series dominates the signed one term by term.
For \(n\ge200\), \(L/n\ge0.12\), so \(t|S|\le2L\).
For \(u>0\) the remainder after order \(L-1\) of \(e^{-u}\) has sign \((-1)^L\) and modulus at most \(u^L/L!\).
Subtracting gives (8) for either parity, since the preceding positive term is at least half the last one for \(0<u\le2L\).
At zero the polynomial is one.
Splitting by sign gives \(V-U\le1+2(U+V)/3\), hence \(V\le5U+3\) and \(\mathbb E T(tS)\le13U/3+3\).
The paired occurrences in (7) contribute the indicated binomial sum.
Its missing probability is at most \(2z/((1+z)0.12)\le75/317<1/2\) for \(z=t^2/4\).
Thus \(U\) grows uniformly at least as a fixed positive multiple of \((1+t^2/4)^n\) for large \(n\), while \(U\le Z_n\le e^{tn}\).

For the truncated weights the mean \(ul'(u)\) has derivative equal to the variance divided by \(u>0\).
The mass \(\lambda\) at \(L\) therefore satisfies \(\lambda'=\lambda(L/u-l')\ge0\), using the upper bound \(L\) on the mean.
This gives concavity and \(0\le l'+ul''\le1\).
For \(u\ge L/2\) we get \(l''\ge-1/u\ge-2/L\).
Below \(L/2\) the comparison for \(\lambda'\) uses exactly \(\lfloor L/4\rfloor\) factors at most \(2/3\), giving the other half of (11) for large \(L\), including zero by continuity.
In (12) the coefficient of \(L\) in the relative tail exponent has derivative \(-\eta\) at \(\theta=0\).
A fixed small positive \(\theta\) absorbs any fixed \(p\) for large \(L\), giving both estimates uniformly, first relative to \(e^u\) and then to \(T(u)\).

Negating (1) supplies an unbounded sequence of windows satisfying (2) simultaneously at every allowed order.
The even part of the square has nonnegative coefficients and degree \(2L\le n/4\), giving (13) on this sequence.
Concavity yields (14), and convexity of \(l(u)+u^2/L\) gives the midpoint loss \((u-v)^2/(2L)\).
On the strip in (15) the exponent is at most \(0.24^2R^2 n/(2L)\) by the reverse triangle inequality.
Off the strip, (13) bounds the contribution to \(D\) by \(\mathbb E[B^2W]/(R^2n)\le CD/R^2\).
Fixed \(R^2>2C\), independence and (9) now give \(U^2/2\le D=O(U^2)\) uniformly.

The two in the independent-copy variance denominator cancels the two from (14), giving (17).
Differentiation of the positive tilt yields the displayed variance and curvature terms.
The map \(s\mapsto sl'(ts)\) is 1-Lipschitz by (11), so (17) bounds the variance term before normalization.
Since \(0\le s\le n\), the normalized curvature term is at least \(-2n/L\).
Thus (18) gives uniform Lipschitz bounds for both functions.
Boundedness, simultaneous extraction on a dense set and finite meshes give a common uniformly convergent subsequence.
The integral identity passes to this limit, so \(g'=q\) and \(0\le q\le1\).

### Removing the cutoff and controlling the sign

At \(t_*<0.24\) with \(t_*q(t_*)<h\), continuity gives a common \(c,\epsilon,\sigma\) as in the proof, also at the left endpoint in the relative topology.
The slack \((t+\epsilon)c<h-\sigma\) gives a fixed relative gap below \(L\) for large \(n\), despite the floor.
Integration of \(g_n'\) gives \(U(t+\epsilon)/U(t)\le e^{n\epsilon(c-\sigma)}\).
The mean monotonicity in (11) gives the nondecreasing polynomial ratio in \(s\), whose value at \(cn\) is at least \(e^{n\epsilon c}/2\) by (12).
Using \(V(t+\epsilon)\le5U(t+\epsilon)+3\) leaves exponential decay relative to \(U(t)\) in (20).
For \(c>1\) the tail is empty.
Splitting there and applying (12) below it gives (21) for each fixed \(p\).
In (22) the last term bound in (8) with \(p=0\) suffices.

The block involutions in (23) preserve the return because the nine selected signs represent \(z^jP\).
The parity of the minimum identifies a unique lower member, so exchanging any chosen block preserves the eligible set, including the first \(r_0\) choices.
An ineligible block consumes at least four positions in either state.
The lower bound on the number eligible grows with coefficient \(1/11-1/32=21/352>0\).
The disjoint exchanges act before truncation, change the parity of the length and have independent multiplicative ratios in \([(t/8)^9,(t/2)^9]\).
All ratios are at least \(10^{-18}\) and strictly below one.
In each complete class the absolute signed sum divided by the unsigned sum is the product of \((1-\rho)/(1+\rho)\) over the chosen blocks, at most \(\theta_0^{r_0}\).
Every retained term of an incomplete class lies within \(9r_0\) of the cutoff.
Its unsigned contribution summed over such classes is bounded by the positive return sums at those orders, hence by the absolute moments in (21).
By (9) the upper limit of \(|\mathbb E T(-tS)|/U\) is at most \((13/3)\theta_0^{r_0}\) for each fixed \(r_0\).
Only now does \(r_0\) tend to infinity.
Equation (22) on \(S\ge0\) then gives \(V=o(U)\), without imposing symmetry on \(S\).

Choosing \(0.24\alpha<\log(1+0.08^2/4)\) with \(0<\alpha<c\) suppresses the small positive values by (10).
Together with (20) and (25), this leaves \(o(U)\) of the absolute weight outside \([\alpha n,cn]\).
Inside the square the three positive arguments are uniformly below the cutoff and the midpoint is at least \(0.08\alpha n\).
The last term estimate and (12) make the alternating square negligible, while the positive square divided by \(T(ts)T(ts')\) tends uniformly to one.
For fixed \(R>\sqrt C\), (15) makes the rest on the strip \(o(U^2)\).
Absorbing the off-strip term gives a limiting upper bound \(1/(2(1-C/R^2))\) for \(D/U^2\), against the lower bound \(1/2\).
Letting \(R\) grow proves (19) locally uniformly.
Finite covers allow integration of (18) on each indicated closed interval, giving the one-sided slope bound \(C/2=17/4\) in (26).

### Strict continuation and contradiction

The integral of \(q(t_2)-K(t_2-t)\) gives (27) with \(K/2=17/8\).
The initial strict interval reaches \(0.12<h\) since \(q\le1\).
Monotonicity of \(g\) and (6), (10) give \(q(0.12)\le27/100\).
At a putative first contact with \(tq=h\), taking the limit from below in (26) is valid by continuity.
The first upper bound through \(0.15\) leaves slack \(523/8000\) below \(h\).
The lower estimate \(0.0036-0.0036^2/2>0.0035\) then gives \(q(0.15)\le31/160<0.194\).
The next first-contact bound through \(0.23\) leaves slack \(109/50000\).
Integration yields \(g(0.23)\le913/25000=0.03652\).

For this fixed separable \(P\), the real block contraction keeps all iterates \(0\le j<n\) in the unscaled product, including the unit-modulus blocks.
The common change of basis and scaling give \(c_P\epsilon^{10}\), and the block determinants give \(e^{-nm(P)}\), counting nonreal pairs twice.
Projection to the torus is injective on the body for \(0<\epsilon<1/4\).
The first coordinate of each iterate is \(\langle y,v_j\rangle\), of modulus at most \(\epsilon\), so the last Taylor term supplies the stated lower bound on \(U\).
Integral comparison gives the \(O(\log L)\) error in \(\log L!\).
For fixed \(\epsilon\), division by \(n\) and \(L/n\to h\) leave
\[
 h\big(1+\log(0.23\cos(2\pi\epsilon)/h)\big)-m(P)
\]
as a lower bound for \(g(0.23)\).
Only then may \(\epsilon\) decrease to zero.
The bound for \(e^{0.60}\) sums the tail from degree five with ratio at most \(0.60/6\) and equals \(45553/25000<1.84\).
Together with (3) this gives \(g(0.23)>37/1000\).
I independently checked the rational comparisons, including the separation \(37/1000-913/25000=3/6250\).
The contradiction excludes every unbounded sequence of windows satisfying (2) at all allowed orders, proving precisely (1).

### Effect on v192 and on the Task

In v192 each ordered word has mass \(2^{-2k}\) per signing at order \(2k\).
The sine product contributes \(D_J(i,j)/2\) per copy.
The sum and difference map on two tori is onto by halving and sends product Haar to product Haar.
It converts \(A,B\) to \(2F,-2G\), so the common factor \(2^{-2k}\) in v192 (16) cancels.
The numerator retains the odd mixed moments.
The denominator is positive by continuity at the identity, also at order zero where \(K_0=I\).
Division by \(n=\|\mathbf 1\|_2^2\) gives the claimed quotient and hence the operator obstruction.

The exact negation of the universal eventual scalar premise at eight needs one fixed eligible polynomial with arbitrarily large windows admitting a violating even order.
Equation (1) gives this with a stronger threshold and frequency.
The imbalance of selected words in v192 alone gives no such conclusion.
I checked the conditional deduction in v192 with its premise still imposed.
For \(0\le t\le T<1/8\) with \(T>0\), the retained even orders cost \(4n\) and the tail costs \(4n^2 e^{-nc_T}\), where \(4c_T=8T-1-\log(8T)>0\).
The opposite-tilt derivative is nonnegative by the sum of squares in (13) of v192.
In the notation of v192 the weight of \(u''\) is therefore at least \(1/2\), giving \(D''\le u''\le2A_n\).
Integration against \(2D'\ge0\) gives \((D')^2\le4A_nD\).
The tail of the integral of \((-w')\sqrt q\) covers the endpoint in (14), and the whole integral is at most \(3/4\).
The correction in (15) vanishes after division by \(n\), leaving \(2t^2\).
The symbol \(2(n-S_n)\) and the same small-phase volume give the spectral upper bound and \(m(P)\ge t-2t^2\), respectively.
Letting \(t\uparrow1/8\) gives \(-3/32+\eta/16\) for the spectral exponent and \(3/32\) for the measure bound.
The uniform implication still follows by removing zero roots, using \(m(f)\ge\log 2\) when either remaining endpoint is a nonunit and factoring the remaining monic unit case.
The threshold in \(n\) may depend on \(P\).
The first 23,983 bytes of v192 match the pre-assessment SHA-256 recorded by R1893.
I used its independent coverage at that scope, including the separate determinant conventions, without extending it to v194.

### Sources and limits

I found the source coverage adequate for these uses.
I visually checked Leh33 §13 on printed pp. 476–477 and the cited passages in KPV22 v3.
The former identifies the polynomial.
The latter supplies the cellwise supremum method and interval comparison.
Its probability and strict positivity hypotheses for the dimension criterion are unnecessary here because (4)–(5) prove the comparison directly for the five weights and the indicator of zero.
I also verified \((z^2-z+1)P=z^{12}-z^7-z^6-z^5+1=q_{6,5}\) for the MS26 comparison.
The classification and the unrelated computations in C226 play no role in the root proof.
I accepted the disk count, Kronecker characterization and abelian Fourier convention at the recorded source scopes without a new audit of the foundational proofs.
The project reviews below apply only to their indicated inputs.
I found no applicable erratum.

The exact computation establishes the finite inequalities and scalar comparisons.
The analytic proof supplies the quantifiers in (1).
The argument gives no effective first window and does not establish an unbounded quotient.
It leaves open a larger absolute constant and a test restricted to strict degree records of sufficiently small positive measure.
This is an independent mathematical review for Yin, with no proof-assistant verification, adoption or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v194 statement](../../claims/Yin_C_G0917_v194.md#statement) | Fixed polynomial, independent Haar copies, all quantifiers of (1), normalization and consequences for both proposed bounds. |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_G0917_v194.md#proof) | Entire contradiction from (2) to (29), including the exact cutoff, fixed input, unbounded sequence and limits. |
| [Finding](#finding) | [Weighted return bound](../../claims/Yin_C_G0917_v194.md#certificate) | Equations (3)–(6), root bracket, Fourier error and coefficients, full return, cell induction and growth rate. |
| [Finding](#finding) | [Taylor weights](../../claims/Yin_C_G0917_v194.md#weights) | Equations (7)–(12), factorials, both signs, uniform growth, derivative and tail estimates. |
| [Finding](#finding) | [Derivative bounds](../../claims/Yin_C_G0917_v194.md#compactness) | Equations (13)–(18), strip, variance, both Lipschitz bounds, subsequence and derivative of the limit. |
| [Finding](#finding) | [Interior estimates](../../claims/Yin_C_G0917_v194.md#interior) | Region of (19), local slack, monotone ratio, absolute tail and last orders in (20)–(22). |
| [Finding](#finding) | [Return classes](../../claims/Yin_C_G0917_v194.md#parity) | Equations (23)–(25), eligible involutions, complete and truncated classes, fixed block count and uniform cancellation. |
| [Finding](#finding) | [Half factor](../../claims/Yin_C_G0917_v194.md#curvature) | Positive square, strip complement, iterated limits, compact intervals and (26). |
| [Finding](#finding) | [Continuation](../../claims/Yin_C_G0917_v194.md#continuation) | Equation (27), both strict first-contact tests and the upper bound (28). |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0917_v194.md#volume) | Real blocks, Haar mass, factorial comparison, order of limits, (29) and contradiction. |
| [Finding](#finding) | [Sources and scope](../../claims/Yin_C_G0917_v194.md#provenance) | Actual arithmetic inputs, earlier identities, comparison examples, adaptation of the operator and unresolved questions. |
| [Finding](#finding) | [J214 record](../../computations/programs/Yin_J_G0214/readme.md) | Complete hashed computation record, including reproduction conditions and limits. |
| [Finding](#finding) | [J214 statement](../../computations/programs/Yin_J_G0214/readme.md#statement) | Digits, normalization, bracket, signed closed cells, reflection, starting indicator and all inequalities (1). |
| [Finding](#finding) | [J214 programs](../../computations/programs/Yin_J_G0214/readme.md#programs) | Inputs, 250 updates and two corrections, direct verifier separate from the generator and reproducibility from empty outputs. |
| [Finding](#finding) | [J214 run](../../computations/programs/Yin_J_G0214/readme.md#reproduction) | Root command run with Python 3.13.15, exact arithmetic and no external data. |
| [Finding](#finding) | [J214 outcome](../../computations/programs/Yin_J_G0214/readme.md#outcome) | All table entries, full vector and margins, both rejection controls with assertions disabled and finite scope. |
| [Finding](#finding) | [J214 certificate](../../computations/programs/Yin_J_G0214/certificate.py) | Entire hashed program, actual execution, rational comparisons, simultaneous maxima, endpoints, ceilings and independent coordinate check. |
| [Finding](#finding) | [C917 v192 statement](../../claims/Yin_C_G0917_v192.md#statement) | Monic irreducible unit domain, nontorsion root, quotient, Haar law and range of application. |
| [Finding](#finding) | [Signed counts](../../claims/Yin_C_G0917_v192.md#counts) | Ordered labels, repetitions, sign weights, empty word, even denominators and matrix definitions. |
| [Finding](#finding) | [Prior premise](../../claims/Yin_C_G0917_v192.md#operator) | Constant eight, eventual simultaneous quantifier, norm implication and precise conditional conclusions. |
| [Finding](#finding) | [Conditional proof](../../claims/Yin_C_G0917_v192.md#proof) | Dependence of (3) on (2), including the unrestricted implication. |
| [Finding](#finding) | [Quotient and trace](../../claims/Yin_C_G0917_v192.md#arithmetic) | Power basis, full column, divisibility, Haar symbol and total measure convention. |
| [Finding](#finding) | [Quadratic form](../../claims/Yin_C_G0917_v192.md#rayleigh) | Equation (6), factors of four, even positivity, zero order and the direction of the ones vector. |
| [Finding](#finding) | [Product Haar](../../claims/Yin_C_G0917_v192.md#duplication) | Surjectivity, signs and factors in (8)–(10), including the two tilted variances. |
| [Finding](#finding) | [Prior truncation](../../claims/Yin_C_G0917_v192.md#tail) | Relative bound on omitted even orders and the constant in (12) for each fixed upper endpoint below one eighth. |
| [Finding](#finding) | [Prior tilt comparison](../../claims/Yin_C_G0917_v192.md#positive-tilt) | Sign, integrated correction and limiting exponential estimate in (13)–(15). |
| [Finding](#finding) | [Prior transfer](../../claims/Yin_C_G0917_v192.md#transfer) | Spectral inequality, real coordinates, uniformity at fixed polynomial, cosine bound and factor reduction. |
| [Finding](#finding) | [Scalar test](../../claims/Yin_C_G0917_v192.md#moment-test) | Equation (16), both powers of two, odd moments and exact negation of the eventual hypothesis. |
| [Finding](#finding) | [Selected words](../../claims/Yin_C_G0917_v192.md#switching) | Scope of (17)–(19) and distinction from the weight of all returns. |
| [Finding](#finding) | [Prior provenance](../../claims/Yin_C_G0917_v192.md#provenance) | Roles of the volume construction, scalar conventions and earlier checks. |
| [Finding](#finding) | [Prior decision](../../claims/Yin_C_G0917_v192.md#decision-two-copy-transfer) | Selected conditional implication, unconditional identities and exact prior review. |
| [Finding](#finding) | [C345 v131](../../claims/Yin_C_G0345_v131.md#statement) | Only the index-eight minimal polynomial and Salem root. |
| [Finding](#finding) | [Exterior root](../../claims/Yin_C_G0345_v131.md#minus) | Cubic, strict disk count, root limit at parameter one, reciprocal pair and exact division. |
| [Finding](#finding) | [Cyclotomic exclusions](../../claims/Yin_C_G0345_v131.md#torsion) | Conjugate choices, all three eliminants, full-period remainders and simplicity at one. |
| [Finding](#finding) | [Arithmetic decision](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Selection and independent coverage for the negative completion at eight. |
| [Finding](#finding) | [C222 v1](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Cubic root location and nonreal moduli only. |
| [Finding](#finding) | [Cubic decision](../../claims/Yin_C_G0222_v1.md#decision-complete-retained-proof-adoption) | Selected proof and review of the Pisot seed. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the degree and observation comparison only. |
| [Finding](#finding) | [Reciprocal observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational perturbation space and rank of the full column. |
| [Finding](#finding) | [C277 v1](../../claims/Yin_C_G0277_v1.md#statement) | Fixed algebraic unit and normalized continuous torus. |
| [Finding](#finding) | [Companion model](../../claims/Yin_C_G0277_v1.md#argument) | Power basis, multiplication and character coordinates. |
| [Finding](#finding) | [Continuous body](../../claims/Yin_C_G0277_v1.md#linear-moment-necessary-cost) | Equation (3), injective projection and phase estimate in (4) only. |
| [Finding](#finding) | [Body decision](../../claims/Yin_C_G0277_v1.md#decision-complete-retained-proof-adoption) | Selected construction and scope of self-review. |
| [Finding](#finding) | [C275 v1](../../claims/Yin_C_G0275_v1.md#statement) | Fixed unit, companion action and unnormalized total logarithmic measure. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0275_v1.md#primitive-fourier-setting) | Identification of the constant vector with the first basis vector. |
| [Finding](#finding) | [Block volume](../../claims/Yin_C_G0275_v1.md#actual-core-pointwise-fourier-obstruction) | Equation (19) only, independently of any finite quotient witness. |
| [Finding](#finding) | [Block decision](../../claims/Yin_C_G0275_v1.md#decision-complete-retained-proof-adoption) | Coverage of the original real-block volume argument. |
| [Finding](#finding) | [C226 v1](../../claims/Yin_C_G0226_v1.md#lehmer-joint-prime-control) | Identification of the degree-ten control only. |
| [Finding](#finding) | [Control decision](../../claims/Yin_C_G0226_v1.md#decision-complete-retained-proof-adoption) | Exact scope of the MS26 reference for this polynomial. |
| [Finding](#finding) | [C247 v1](../../claims/Yin_C_G0247_v1.md#excess-two-salem-classification) | Polynomial identity identifying the same control. |
| [Finding](#finding) | [Identification decision](../../claims/Yin_C_G0247_v1.md#decision-isolated-whole-review-adoption) | Selection of the MS26 check and its review for this comparison. |
| [Finding](#finding) | [J164 reference](../../computations/programs/Yin_J_G0164/readme.md#boyd-descent-search) | Identification of the degree-ten target as row one only. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Page correspondence and scope of the historical search. |
| [Finding](#finding) | [Leh33 original](../../literature/pdf/Leh33.pdf) | Local scan, PDF pp. 16–17, printed pp. 476–477, §13 and the exact degree-ten polynomial. |
| [Finding](#finding) | [Sha23 edition](../literature/Sha23/Yin_U001.md#sha23-u001) | May 2023 notes, Corollary 7.44 and the zero count convention. |
| [Finding](#finding) | [Disk count](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison with multiplicities for the cubic completion. |
| [Finding](#finding) | [Smy08 edition](../literature/Smy08/Yin_U001.md#smy08-u001) | Recorded inspection of printed p. 322. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure-one criterion for residual irreducible monic factors with nonzero constant term. |
| [Finding](#finding) | [Den09 edition](../literature/Den09/Yin_U001.md#den09-u001) | Scope of the Fourier identification in the preprint, pp. 4–5. |
| [Finding](#finding) | [Fourier conventions](../literature/Den09/Yin_U001.md#group-fourier-convention) | Haar probability, trace and inversion for the v192 spectral comparison. |
| [Finding](#finding) | [MS26 control](../literature/MS26/Yin_U001.md#ms26-u001) | Retained v1 identification and scope of the corrected evidence only. |
| [Finding](#finding) | [MS26 factorization](../literature/MS26/Yin_U001.md#independent-exact-terminal-verification) | Definition and exact product for the pair (6,5). |
| [Finding](#finding) | [KPV22 edition](../literature/KPV22/readme.md) | Identification of the retained preprint. |
| [Finding](#finding) | [KPV22 inspection](../literature/KPV22/Yin_U001.md#kpv22-u001) | Version and prior inspection limits, excluding the numerical algorithms. |
| [Finding](#finding) | [Probability operator](../literature/KPV22/Yin_U001.md#symmetric-diffusion-criterion) | Source normalization and positivity conditions for the dimension criterion, for comparison only. |
| [Finding](#finding) | [KPV22 original](../../literature/pdf/KPV22--arxiv-v3.pdf) | arXiv:2102.07714v3, title page, Definition 3.1 and (14) on p. 13, comparison on p. 14 and §3.3.1 on p. 16. |
| [Finding](#finding) | [R1893](Yin_R_G1893_v1.md#finding) | Independent v192 coverage, checked pre-assessment hash, normalization, conditional argument and limits of the switching example. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent coverage of C345 v131 at index eight, including root count and torsion exclusions. |
| [Finding](#finding) | [R510](Yin_R_G0510_v1.md#current-salem-delay-finding) | Self-review of the cubic and its conjugates. |
| [Finding](#finding) | [R533](Yin_R_G0533_v1.md#current-primitive-fourier-finding) | Self-review of C275 real and complex volume factors. |
| [Finding](#finding) | [R534](Yin_R_G0534_v1.md#current-moment-poisson-finding) | Self-review of C277 continuous volume and projection. |
| [Finding](#finding) | [R513](Yin_R_G0513_v1.md#current-joint-minor-finding) | Self-review of the arithmetic control identification in C226. |
| [Finding](#finding) | [R523](Yin_R_G0523_v1.md#current-excess-two-salem-finding) | Independent MS26 and C247 coverage for the exact degree-ten identification only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation convention, without invoking a perturbation result. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research scope. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted objective and exclusion of stronger sufficient tests as completion. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure, both unrestricted alternatives and completion boundary. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC direction and full coefficient requirement only. |
