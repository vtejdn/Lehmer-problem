---
author: Yin
---

# Rationality from three small Mahler measures

<a id="finding"></a>
## Independent review of the multivariate criterion

At 2026-12-29T07:25 UTC I found the full argument of [C345 v1026](../../claims/Yin_C_G0345_v1026.md#statement) valid.
For each fixed finite \(r\ge1\), one subsequence satisfying (1)–(2) suffices for convergence on the open unit polydisk and the integer relation (3) with an absolute bound on total length.
The limiting weights may be rationally dependent, and the input polynomials need no degree bound or coprimality assumption.
The signed cone extension gives the same rationality and length conclusions.
The bound is independent of \(r\), even though intermediate convergence estimates and the onset of the bounds can depend on the input.

Yin is the record author.
I worked as an isolated Codex reviewer outside proof development.
I read the unassessed candidate and the necessary mathematical passages and reported my initial findings before consulting the inputs' assessments, source records or prior reviews.
I received no development discussion or defense.
The original SHA-256 was `07187568CE8EB580C86B3404970C610767D897C38421E6DD74787AEB1F27B10C`.
I flagged the interpretation of the final example and checked the clarification at SHA-256 `31154F87969F990C27DADF361F61ED154EBCA212303FD84A96283766A39BA92E`.
Replacing the last three sentences by the original last sentence recovers the first digest.

### The two scales and the first logarithm

After removal of the first monomial, Jensen bounds each log modulus of an initial integer coefficient between zero and \(\mu_n\).
Thus the coefficients are units eventually.
Positivity and integrality of \(d_n\) give a positive lower bound for \(N_n\), so even for bounded \(N_n\) the orders \(J_n\) tend to infinity.
The two constant terms force \(F(0)\in\{0,-1\}\), and the change to \(-1-F\) negates the discrepancy.
The zero series after normalization gives a constant relation directly.
Below each fixed multiple of \(N_n\) the eligible nonnegative exponents form a uniformly finite set.
Their pairwise differences give eventual separation by (1), so one may fix a minimizer \(a\) on a subsequence.
Local finiteness of the weights and \(J_n/N_n\to\infty\) give (4), also when there is no later weight.

In C917 v64 (2) the constant row has a zero entry and zero cost, and the determinant is \(-B_n\) of order \(b_n\).
The high-order case uses the third value \(-1\) for the quotient \(B_n/A_n\) and a scalar bound for the constant row.
At \(H=N_n/\tau\ge1\) the logarithmic cost is \(\log^+(H/b_n)\), and for \(H<1\) monotonicity permits \(H=1\).
Removing \(z^{b_n}\) costs at most \(\tau b_n/N_n\), giving (5).

For fixed \(v\) the cone bounds the norms of all contributors through \(j=d_n\cdot v\) by a constant depending on \(v\).
The logarithm agreement holds through \(j\) eventually, and the coefficients there have bounded total absolute value before proving (6).
Reflection of an interior root preserves the constant by using the factor ratio of C917 v5, whose boundary modulus is the reciprocal root modulus.
Only that identity is needed, with no equality of degrees.
The positive Fourier coefficients of twice the real logarithm recover the reflected analytic logarithm, since circle factors have square summable logarithm coefficients.
For the cutoff of C345 v904 at \(M=j\), truncating each analytic factor through \(2M\) with the smooth plateau preserves every required coefficient.
After division by \(M\), the derivative on the logarithm uses the symbol \(x_+\eta(x)\), whose derivative has bounded variation.
Two differences give kernel bounds \(O(M)\) and \(O(1/(M|1-e^{it}|^2))\), hence a uniform integral bound.
The reflected ratios are uniformly bounded, and the final cutoff divided by \(x\) is smooth away from zero.
This proves (7) for a single coefficient without a gap below it.
Each nonconstant coefficient of \(D\) costs at most \(\|D-1\|_2=o(1)\), so the lower terms give an error tending to zero for this fixed \(v\).
The bound \(R^j\ge e^{-2}\) and the uniform height hypothesis give (6) with a constant independent of \(v\).
For \(C_n/A_n\) the extra cost is at most \(\log 2\).
Absolute convergence on smaller polydisks and formal exponentiation now give a holomorphic \(F\) and a zero-free \(1+F\).

### Translated zeros and the least weight

The character condition gives weak convergence to Haar probability by uniform approximation with trigonometric polynomials.
For a proposed isolated zero, approximation on its boundary circle is uniform in a sufficiently small phase neighborhood for large \(n\).
At scale \(N_n\) the arguments stay in an interior polydisk on compact \(w\)-sets.
At the smaller scale the sum is finite and the infinite ratios in (8) give uniformly vanishing terms there.
Strict boundary comparison therefore gives the model zero on a set of angles of probability bounded away from zero.

The common Poisson denominator applies to the real polynomials scaled to radius \(R\), including common boundary roots by the integrable logarithm limit.
The two normalized errors are uniformly bounded on that disk, using \(d_{n,j}/N_n\to\lambda_j>0\) in the first case.
Dividing out their vanishing powers and applying the maximum principle gives the stated exponential gains since \(s_0/H_n-\tau/N_n\ge s_0/(2H_n)\) eventually.
A relevant zero costs at least \(s_0/H_n\) and excludes angular length \(O(1/H_n)\), also after reduction modulo \(2\pi\).
The excluded probability is therefore \(O(\mu_n)\).
The angular mean of the nonnegative central loss is bounded by the value of the log denominator at zero, even when exceptional angles are included.
Markov's inequality leaves an eligible angle with bounded loss.
The disk Poisson kernel bounds the loss throughout the smaller disk since \(A_n\) has no zero on the larger one for this angle.
The resulting strict comparison forces a zero of the polynomial numerator, contradicting the exclusion since the exponential coordinate never vanishes.

Successive Jensen bounds apply to Laurent polynomials by removing monomials and using the bounded positive log part.
The strict minimum at \(a\) makes the constant term of each phase polynomial a vertex of modulus one, so \(M(w)\ge0\) even for negative real part.
This bounds the integrated negative log parts locally and justifies Fubini in both the mean and submean identities.
At each stage the finite list of limiting ratios is in the image of the real linear map on the retained differences, so translation removes the imaginary part of \(w\).
Almost every phase gives a nonzero value at zero and hence by (8) a zero-free function in the right half-plane.
The mean identity there makes \(M\) harmonic by radial smoothing, and boundedness makes the resulting affine function constant.
At zero reverse Fatou gives \(M(0)\ge M_+\), while the two semicircles in the submean inequality give \(2M(0)\le M(0)+M_+\).
Reverse Fatou at positive infinity gives the claimed upper bound by the next face's measure.
Each new maximum is of smaller order if another step is needed, so omitted ratios stay infinite and at least one exponent drops out at every step.
The final unit monomial gives \(m(P)=0\), including the singleton case.
In any separating primitive direction both extreme coefficients are integer multiples of monomials.
Jensen at both ends forces both moduli to be one and all remaining roots to have modulus one almost everywhere.
The extremes never vanish, so an off-circle root at any exceptional phase would persist on an open set by Rouché.
Taking the primitive direction of \(d_n\) gives the assertions about \(p_n\).

### Multiplicities and specialization

For a fixed torus value of \(\eta\), any loss of multiplicity gives a positive attained maximum \(\rho\) by local finiteness and the bound \(m\) on the numerators.
The path \(\alpha e^{i\epsilon}\) has nonzero derivative at zero, so it preserves each finite order.
The nonzero leading part for small positive \(\epsilon\) excludes an identically zero translated function.
On \(|w|\le R\) the stated tail majorant is summable by absolute convergence at the interior radii \(e^{-\lambda_j}\).
The limit has a nonzero constant term and a nonzero term with a positive rate, with distinct rates indexed by the weights.
Strict boundary comparison on a sufficiently small disk around a hypothetical isolated zero would force zeros of the approximants, so the limit is zero-free.
Its log modulus has an upper bound linear in the radius, and its fixed mean gives the same bound on the mean absolute value.
Poisson coefficients of degrees at least two consequently vanish.
An exponential of an affine function with a nonzero finite limit on the positive ray must be constant, contradicting the slowest decaying nonconstant term.
Division is integral because the leading coefficient is a Laurent unit, and vanishing of the remainder at every torus point implies coefficientwise vanishing by Fourier orthogonality.

In each coordinate the minimum exponent adds under multiplication over a domain.
The resulting bounded negative parts and positive weight gap give a uniform cone for all \(G_\gamma\) and its additive semigroup.
This allows formal logarithms, products and specialization in increasing weight, with only finitely many contributors to any bounded segment.
Both constants in the second application of (6) are \(u^2=1\), the agreement order is \(J_n-b_n\), and multiplying by \(p_n\) adds zero measure and at most \(\log\|P\|_1\) in height.
Exponential decay against polynomial lattice counts gives absolute convergence of the specialized logarithm at every interior radius.
Exponentiation gives the stated factorization and excludes all nonzero interior zeros of \(F_n\).

### The absolute bound and lifting

After dilation the constants of each normalized pair agree and have modulus one.
Its difference has order \(J-r_i-r_j>J/2\) and leading modulus at least \(q^{J-r_i-r_j}\ge e^{-1}\).
Dilation only decreases the weighted nonzero row counts, and the analytic row contributes none.
I checked the holomorphic use of C345 v1024 (5) against C917 v20 directly.
On the enlarged cylinder disks the quotient maps extend meromorphically past the closures.
After cancellation, the three values \(0,\infty,-1\) for row quotients charge row zeros, with common orders added as atoms in the log norm.
The normalized spherical area counts multiplicity and the three-value estimate counts distinct interior preimages with coefficient one.
The Green kernel on the inner quarter has integral \(O(d^2)\) per unit mass for a disk of radius \(d\).
At a point of bounded combined loss the two sum relations give distinct large columns, and Jensen on the disk of radius \(2d\) about that point gives weight at least \(\log(8/5)\) on the original disk.
Thus one area needs only row zeros and a constant, leaving two determinant counts from the target \(1\) for the other cross quotients.

Power substitution preserves weighted counts and \(Js\) at corresponding depths and controls the inner contribution for each fixed input.
Common atoms cost at most \(\mu_n\) per pair.
In (15)–(16) of v20 both the factor at \(1+\eta\) and the inverse lower factor tend to one, while enlargement by \(64\) applies only to row costs.
At depth \(t>16/J\) the exceptional fraction away from denominator zeros is at most \(\min(1,16W(s)/(Jt))\), since the paired constants have modulus one.
Its integral against \(dt/t\) costs \(O(1+\log(2+W(s)))\).
On the other disks the Poisson bound costs \(3Jt/16\) in the exponent, leaving at least \(Jt/4\) of decay and an integrable area bound by Cauchy's estimate.
The shallow disks cost \(O_\eta(1+\log(1/(Js)))\).
These costs leave the determinant coefficient \(2(1+O(\eta))\) unchanged.

Averaging Jensen on the three differences divides the next height by three and adds at most \(\log 2+1/2+1\).
Choosing the coefficient below \(3/4\) before absorbing \(W(s)/8\) gives a strict contraction.
For each fixed input dilation gives \(W(0)<\infty\), so the remainder vanishes before uniform geometric summation.
Restoring each power can only decrease the pair mean.
One cross maximum dominates half the product of the row maxima and each other one dominates half the determinant modulus.
The determinant mean at the dilated radius is at least \(-2\), giving (10) with an absolute constant.

Both heights are nonnegative, so each satisfies the bound separately.
Weak convergence at fixed interior radii gives (11), and separate subharmonicity permits any smaller common radius.
At \(j=\lfloor J/2\rfloor\) we have \(1/j\ge2/J\).
C147 v319 (2) applies with numerator \(B_n\), denominator \(A_n\) and bounded height.
For the local radius \(r_0=e^{-1/j}\), rescaling the Taylor segment costs \(r_0^{-m}\le e\) through \(j\).
The shift estimate allows the independent rows to be chosen after the shift set, and the total exterior variance weight is \(O(\tau|S|)\).
Gaussian entropy comparison then costs \(O(|S|)\) outside and at most \(|S|(2H+\log D_0+O(1))\) inside.
The digit entropy is larger for an absolute \(D_0\).
At the first nonzero integer output through \(s_0+j\) the truncated normalized difference would increase rank and separate the unrounded values by at least four.
Shifting down by \(s_0\) leaves a nonzero constant pair, and \(A_n(0)=1\) forces the denominator constant to be nonzero.
The box dimension and radius and the coefficient bound are absolute at bounded height, so (12) has bounded total length independent of the number of variables.

The diagonal choice has only countably many tests, and distinct fixed vectors cannot represent one position eventually by (1).
The denominator retains its nonzero constant.
For each fixed lattice vector \(w\), even with negative coordinates, \(d_n\cdot w=O_w(N_n)\) lies below \(j_n\) eventually and only finitely many nonnegative series indices can contribute uniformly in \(n\).
The stabilized tests therefore recover the full Laurent identity, including negative degrees where the ordinary coefficients are zero.
Clearing monomials preserves length and undoing normalization costs at most a factor two.

For the signed cone a nontrivial support forces \(\lambda\ne0\).
The transverse simplex gives independent rows with strictly positive coordinates of \(\lambda\) in their basis, stable under rational perturbation and positive rescaling.
Each perturbed row is positive on the nonzero support before clearing denominators by the \(\delta/2\) margin.
The adjugate gives integral transformed vectors and transfers each nonzero character to a nonzero integer character.
The substitution by the determinant modulus multiplies both scale and order by the same factor and preserves measure.
Projection onto an occupied denominator coset commutes with multiplication by the transformed series on its sublattice, so descent keeps a nonzero denominator and cannot increase length.
Support at zero alone is immediate from constant agreement.

The example has \(A_nF_n-B_n=z^{2L-n}(z^{2n}-1)\) and \(n\mid L\) excludes a common zero.
The displayed factorizations give measure zero and reflection with exponent \(2L\).
It shows unbounded \(J_n/N_n\) for a rational model, while \(h_0(A_n,B_n)\le\log 2\).
The clarified text correctly leaves a uniform boundary height estimate open.

### Source evidence and limits

I found the source evidence sufficient for the uses checked.
I accepted the recorded Den09 convention, Hay59 centered formula including circle zeros, Sha23 strict disk comparison with multiplicities and ABR01 disk Poisson formula.
For Ahlfors §21 (B₁), the two finite disk formulations and Cherry–Eremenko §3, Theorems 3.1–3.2, I used the source inspection in R1514 at the metric and disk hypotheses above.
For Gaussian translates I used the RS17 v3 record at Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3.
I checked the perpendicular Gaussian factors by the parallelogram identity and the change of width by the orthogonal sum and difference map.
I did not reopen the original publications or audit their complete proofs.
The mathematical texts before assessment history of C917 v20, C345 v1024, C147 v319 and C917 v64 match the corresponding digests in R1514, R2603, R2604 and R2606 with LF endings and one final LF.
I checked the indicated arguments at their present uses, without reviewing the theta estimates, the other applications of the input claims, development history or any Task for completion.
The criterion requires finite discrepancies on the selected subsequence and gives no conclusion here for infinitely many directions or loss of the strict cone bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1026.md#statement) | All quantifiers, subsequence, convergence and absolute total length in (1)–(3). |
| [Finding](#finding) | [Initial weight](../../claims/Yin_C_G0345_v1026.md#initial) | Normalization, ties, finite separation, gap and (4)–(5). |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0345_v1026.md#coefficients) | Cone estimate, reflection, lower terms, (6)–(7) and the first logarithm. |
| [Finding](#finding) | [Translated disks](../../claims/Yin_C_G0345_v1026.md#disks) | Both scales, phase laws, disk errors, angular losses and (8). |
| [Finding](#finding) | [Least weight](../../claims/Yin_C_G0345_v1026.md#least) | Integrability, nested scales, harmonicity, boundary value and every separating direction. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0345_v1026.md#division) | Full multiplicities, limiting exponential sum, summable tail and integral division in (9). |
| [Finding](#finding) | [Second logarithm](../../claims/Yin_C_G0345_v1026.md#second) | Uniform cone, formal agreement, specialization and omitted values. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0345_v1026.md#comparison) | Dilation, row costs, local and integrated estimates, contraction and both heights in (10). |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0345_v1026.md#rationality) | (11)–(12), absolute constants, diagonal tests, denominator and all lattice coefficients. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v1026.md#limits) | Signed cone reduction, descent, scope and clarified example. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability Haar measure, natural logarithm, singularities and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered means after removing monomials and circle zeros. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 on closed disks with strict boundary comparison. |
| [Finding](#finding) | [Poisson](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, harmonic reproduction, loss and harmonic coefficients. |
| [Finding](#finding) | [Row heights](../../claims/Yin_C_G0917_v64.md#separate) | Integral comparison (2) with the constant row and pointwise product bound for analytic rows. |
| [Finding](#finding) | [Varying radius](../../claims/Yin_C_G0917_v25.md#targets) | High-order case of (19) and identically zero coordinate. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Factor identity and positive Fourier coefficients only. |
| [Finding](#finding) | [Analytic cutoff](../../claims/Yin_C_G0345_v904.md#prefix) | (11)–(13) at a single frequency without vanishing of earlier terms. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization, scaled radius, shared boundary roots and square sum. |
| [Finding](#finding) | [Theta comparison](../../claims/Yin_C_G0345_v1024.md#comparison) | Holomorphic extension of (5), coefficient penalty, contraction and difference in remainder control. |
| [Finding](#finding) | [Two triples](../../claims/Yin_C_G0917_v20.md#determinant) | Jensen weights, minor signs and radial means. |
| [Finding](#finding) | [Spherical area](../../claims/Yin_C_G0917_v20.md#ahlfors) | Ahlfors disk hypotheses, normalization and (6)–(7). |
| [Finding](#finding) | [Local areas](../../claims/Yin_C_G0917_v20.md#local) | Common zeros, Green normalization and two determinant counts in (8)–(9). |
| [Finding](#finding) | [Radial integration](../../claims/Yin_C_G0917_v20.md#radial) | Both alternatives of (10) and the coefficient in (11)–(12). |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | (13)–(14), weighted lifts under powers and central costs. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0917_v20.md#averaging) | (15)–(16), absolute and limiting factors on the cylinder. |
| [Finding](#finding) | [Deep disks](../../claims/Yin_C_G0917_v20.md#deep) | Majorization, (17), exceptional fractions and integrated decay. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0917_v20.md#orders) | High-order row, low-order minors and (18) with the dilation penalty. |
| [Finding](#finding) | [Disk potentials](../../claims/Yin_C_G0345_v904.md#area) | Riesz normalization and integral of the disk Green kernel. |
| [Finding](#finding) | [Local presentation](../../claims/Yin_C_G0147_v319.md#local) | (2)–(3), height, truncation through the first unequal row, entropy, box and coefficients. |
| [Finding](#finding) | [Integer entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison at a free positive parameter. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0147_v293.md#rows) | First nonzero row, rounding and integer second moment estimate only. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v310.md#shifts) | Universal index set in (2), total mass, threshold and size bounds. |
| [Finding](#finding) | [Gaussian overlap](../../claims/Yin_C_G0147_v310.md#affinity) | Lattice inclusion, perpendicular components and scale change. |
| [Finding](#finding) | [Stage selection](../../claims/Yin_C_G0147_v310.md#stages) | Removed masses, overlap decay and choice in (4)–(6). |
| [Finding](#finding) | [Excess](../../claims/Yin_C_G0147_v310.md#bounds) | Early translates, close pairs and remaining integrated mass. |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0147_v310.md#cutoff) | Gaussian tail, translation and finite box. |
| [Finding](#finding) | [Gaussian source](../literature/RS17/readme.md#edition) | Width convention, two translates and monotonicity under inclusion. |
| [Finding](#finding) | [R1514](Yin_R_G1514_v1.md#finding) | Recorded source inspections for the three-value disk bound and disk potentials, and comparison of the radial argument. |
| [Finding](#finding) | [R2603](Yin_R_G2603_v1.md#finding) | Comparison of holomorphic rows at positive depths only. |
| [Finding](#finding) | [R2604](Yin_R_G2604_v1.md#finding) | Comparison of the finite presentation and its shift and entropy inputs only. |
| [Finding](#finding) | [R2606](Yin_R_G2606_v1.md#finding) | Comparison of the integral row estimate (2) and the product inequality only. |
