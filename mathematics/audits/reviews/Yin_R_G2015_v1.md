---
author: Yin
---

# Independent review of integral Jacobi completions in C917 v233

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T01:11 UTC I found the full [statement](../../claims/Yin_C_G0917_v233.md#statement), including the arithmetic bounds, the all-length classification and (27), mathematically supported.
The inverse covers the specified squarefree polynomials even when reducible.
The sole success for the affine prefixes is the sextic in (10) at \(r=3,\ q=2\).
I found no unresolved mathematical premise.
The unrestricted Lehmer problem remains open in this argument.

I reviewed for Sheng Yin as a separate Codex agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working file's SHA-256 as `5835047A9AB48BC33339989442B62B347B86C2E413C5E57CBC49C2C4891419C9`.
This finding covers that revision before any assessment append.
I read the assignment, applicable local rules, Task decisions, contracts and allocation, then the candidate, mathematical inputs and relevant source passages.
The text itself identifies earlier reviews of dependencies.
I formed my first findings before opening those reviews or the dependency assessments, then checked their actual bindings and the additional source identifications below.
There was no `mathematics/erratum.md` at inspection.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Prefix, shifted column and spectral window

The form \(G\) is positive since \(4G=B+(4G-B)\).
The last projection in the three-term recurrence needs moments only through \(2m-1\).
Triangular change of basis gives \(h_{m-1}=D/D'\), and the leading coefficient of \(XQ_{i-1}\) gives the positive orthonormal coupling \(\sqrt{h_i/h_{i-1}}\).
Thus the leading determinants are \(Q_i\), and the last cofactor is \(P\).
The Rayleigh bounds are strict.
Backward recurrence and orthogonal diagonalization give simple eigenvalues and strictly positive residues of \(P/Q\) summing to one.
This includes \(m=1\), where \(D'=P=1\).

The adjugates and a combination of the maximal minors equal to one show that \(G\mathbb Z^m+\mathbb Zu=\mathbb Z^m\).
The minors are \(D\) and the signed entries of \(\operatorname{adj}(G)u\), so the order of the class of \(u\) is exactly \(D\).
If \(D\mid nC\), the row \((nu)^{\mathsf T}G^{-1}\) pairs integrally with both summands, giving \(D\mid n\).
Pairing \(e-cu\) with \(u\) and with \(e+cu\) under \(G^{-1}\) gives the two other assertions of (2).
No inversion of \(c\) is needed, and the argument allows \(D=1\).

The coefficient of \(X^m\) in \(H_{a,\beta}\) is \(-e^{\mathsf T}G^{-1}u-a\).
In (14) the shifted column of the monic term is \((s_{m+1},\ldots,s_{2m-1},k)^{\mathsf T}\), just \((k)\) at \(m=1\).
The final pairing is \(k-C/D-\beta h\), so the choice of \(k\) makes that row valid over the reals.
Integral coefficients force \(k\) integral by this same row.
Conversely for integral \(k\), precisely the integral \(f_m\equiv-b-ck\bmod D\) make the entire lower column integral.
Substitution of \(Dk-C=\delta\) gives both directions of (3) and \(\beta>0\) exactly for \(\delta>0\).
The unrestricted steps have area \(D/h=D'\).
Changing \(b,c\) by multiples of \(D\) changes the diagonal by a multiple of \(D\) at each integral \(k\).

The secular function is strictly increasing between poles with opposite infinite limits at the ends of each such interval.
No pole survives as a zero because the residue is positive and \(\beta>0\).
The two outside roots satisfy precisely the three strict signs at \(0,4,t\) in (4).
For \(r=m+1\), the top terms of \(z^{r-i}(z+1)^{2i}\) have distinct degrees \(r+i\) and coefficient one.
Descending through degree \(r\) recovers all \(r\) free coefficients integrally, including the constant of \(H\).
This verifies full arithmetic observation also for reducible lifts.
Each interior trace supplies a pair on the unit circle, and the exterior pair contributes exactly \(\log\tau=\operatorname{arcosh}((\lambda-2)/2)\).
The value of \(t-2\) is the sum of \(1+1/q\) and its inverse, proving the strict bound in (5).

### Inverse and simultaneous primitivity

Evaluation on the \(m\) interior nodes is injective below degree \(m\).
At zero exterior weight the form in (15) is therefore positive definite.
It stays positive for small positive exterior weight, and the finitely many equalities of weighted derivatives cut out proper hyperplanes since each derivative is nonzero.
Interpolation, rational approximation in this open set and positive clearing of denominators preserve all the required strict conditions.
The weights for \(F=1+L_0F_0\) divided by \(L_0\) differ from \(b_i^0\) by \(1/(L_0H'(x_i))\).
For this fixed \(H\) the convergence preserves both strict forms eventually, gives a positive full Gram matrix by evaluation at all nodes and makes \(s_0\) unbounded.
No uniform choice of the starting multiple across polynomials is required.

The trace matrix for \(F_0(T)\) is integral and equals a power matrix times its transpose over a splitting field.
The trace counts diagonal entries with multiplicity after triangularization, including in positive characteristic.
The square of the power matrix determinant is exactly \(M_0\), so a prime with repeated reduced roots or coincident reduced values divides \(M_0\).
At every prime dividing \(L_0\) the new polynomial reduces to one, covering all such bad primes at once.
At every other prime at most one simple node can give zero.
Monic remainders commute with reduction, while the leading coefficient of the interpolation basis gives (16) over the reals.
For a nonzero remainder of \(A\bar F\) of degree \(d\), multiplying by \(X^{m-d}\) tests its leading coefficient in an available column, including the final column when \(d=0\).
Thus a left kernel vector would require \(\bar H/\gcd(\bar H,\bar F)\mid A\) with degree at least \(m>\deg A\).
This proves full row rank at every prime for the same prefix.
Finally (13) gives positive \(\delta\), and matching the next-to-leading coefficient leaves a polynomial below degree \(m\) orthogonal to its whole space by (14) and (16).
It vanishes by positivity, so the construction recovers the prescribed \(H\).

### Separation, translation and the starting moment

For the completed last coordinate the moments of orders one and two are \(a,a^2+\beta\).
The positive weights in (18) therefore give the stated bound \(N\) by Cauchy–Schwarz.
Vanishing at \(\lambda\) when \(y\ne0\) would make it rational by (3), whereas every rational root of the monic integral \(H\) is an integer and \(4<\lambda<5\).
For \(y=0\) the nonzero \(v\) suffices.
After the sign choice, monic division at infinity gives integral power sums with the signed residues at all orders.
The integer trace polynomials, starting with \(D_0=2\), supply the required integral sequence even at zero.
There is one positive expanding weight \(W_*\le N\) at \(\mu\), and the two lifts of each neutral node give total variation at most \(2N\).

I checked the two uses of v221 separately.
The first two entries of the minimum in v221 (1) leave only \(g\le1/16\) and \(Wg\le1/32\) to check.
Bounded rates permit differentiation on compact intervals, \(F''(0)\le2Wg^2\le g/16\), and positive mass away from zero gives a finite crossing of \(g/16\).
Rounding and the final difference cost at most \(1+2g\) in the exponent.
The increment spacing \(g/16\) and block variation estimate give at most \((1+20/\sqrt g)/\lfloor1/g\rfloor\le32\sqrt g\) uniformly in the twist for \(g\le1/16\).
Absolute variation convergence gives the convolution bound \(e^{2\pi V}\), hence the squared constant in (1) of v221.
With \(g=\mu\), every entry of its minimum is at least \(2^{-10}e^{-8\pi N}\), using \(32e^{8\pi N}\ge N\).
Together with \(\mu<1/q\) this gives the strict (6).
In (19) multiplying the lower coefficient column by \(G\) forces \(yh=n\in\mathbb Z\), and \(v\) is integral from the top coefficient.
The class condition gives \(v\equiv cn\bmod D\), and \(\beta h^2=\delta/D'\).
Minimization yields (7) exactly in the stated positive-denominator range.
For two distinct successes the polynomial difference lies in \(\mathbb Z[X]\) and is a nonzero rational linear combination of \(Q,P\) since their degrees differ.
Using the larger squared coupling gives \(N^2<5t^2/4<25\), contradicting (6) whenever \(A_q\ge5\).

For (20), \(R(t)-R(0)\ge4/t\) follows termwise from (11).
In \(\ell(a+L\beta)\) the two terms in \(c\delta/D\) cancel, leaving \(\ell\sigma+p\delta+\ell Dj\).
For \(L\ge R(4)>R(t)\) the strict lower endpoint gives \(a+L\beta>4\), and the strict upper endpoint together with the bound on \(\beta\) gives the upper limit in (8).
After subtracting \(4\ell\) the least positive representative of the residue is a lower bound, including \(D\) for residue zero.
The choice \(p/\ell=(c+R(4)/h)/D\) is rational.
Each denominator \((4-\xi_i)(t-\xi_i)\) is at least \((4-\xi_i)^2\), giving (9) with the correct derivative sign.
These tests impose no prior rationality, integrality or size restriction on the real diagonal and positive squared coupling.

For (27) the initial vector has squared norm \(s_0\).
The first \(m\) powers starting at zero represent the monomials in the compression.
At order \(m\) the new coordinate of \(J_{a,\beta}v_0\) pairs with zero in \(J_{a,\beta}^{m-1}v_0\), including \(m=1\).
Thus the recurrence of order \(m+1\) starts with enough integral moments, and the shift by two preserves them by binomial expansion.
Positive couplings make every eigenvalue visible from the first site.
In v221 (2) even trace powers absorb either exterior sign and double each expansion rate, with coincident neutral lifts counted twice.
Halving gives \(2^{-11}e^{-8\pi s_0}\) for the largest visible rate, bounded by the total log measure.
This allows two exterior signs and roots at the endpoints, and gives the asserted gap when \(s_0=2\).

### The affine prefixes at every length

In v212 (14) the consecutive coprimalities and last divisibilities give the forward and reversed integer recurrences.
Division of the tail numerator by the monic path determinant gives \(3(J_0^{2i+2})_{11}\) integrally.
The successive new even coordinates give \(\det G_j=q_{2j+1}\) through \(j=r\).
Thus \(D=r,\ D'=r-1,\ \delta_*=1\), and expansion along the last row of \(G_r\) proves primitivity.
The odd numerator exponent \(2r+1\) in the original lift leaves neither endpoint after cancellation.
Each new even coordinate is positive at its first appearance, so orthonormalization gives the coordinate basis in order and identifies the original last parameters \(4-1/r,(r-1)/r^2\).
Consequently \(c\equiv-1\bmod r\), and with \(c=-1\) one may take \(\sigma=4\).
The positive determinant values in (3) are then \(1+rn\) with \(n\ge0\), and \(a+h\beta=4+rj\) for every integer \(j\).

The subpath on \(2l+1\) vertices ends within the differentiated determinant range in v212.
The odd block elimination gives \(xQ_l(x^2)\), with (23) polynomial even at zero.
The quadratic coefficient of \(S_{2l+2}\) is \((-1)^l\binom{l+2}{2}\), and \(S'_i(2)=i(i+1)(i+2)/6\) gives the other endpoint.
These yield (24), including \(l=0\).
The last prefix diagonal is \(2-1/[r(r-1)]\), so the probability weights in (11) give (25) by Cauchy–Schwarz.

Here \(h>R(4)\), and strict positivity above four forces \(j\ge1\).
For \(r\ge4\), \(R(t)\ge4/9\) and the upper ratio decreases with \(-R(0)\) since \(h>R(t)\).
The upper bound \(50/7<8\) in (26) contradicts \(4+rj\ge8\).
For \(r=2\) the bound \(32/3\) leaves \(1\le j\le3\).
Writing \(n=2j+d\), the conditions \(a<t\) and \(H(4)<0\) give \(d\ge0\) and \(1+2d<j\).
Only \(d=0,\ j=2,3\) remain, and already \(7/2+(9/4)(3/8)>25/6\).
For \(r=3\) the bound \(175/22\) forces \(j=1\).
The diagonal inequalities give \(5/2<n<13/3\), and \(11/3+(20/9)(3/7)>25/6\) excludes \(n=3\).

At \(n=4\) I obtained \(a=8/3,\ \beta=26/9\) and \(H=X^3-6X^2+8X-1\).
As a check of the shifted column, \(G_3(1,-8,6)^{\mathsf T}=(14,39,128)^{\mathsf T}\) for the completed moments \(2,3,6,14,39,128\), with determinant \(13\).
The lower tests hold since \(8/3>3\beta/4\) and \(H(4)=-1\).
The increasing polynomial \(H(4+y)\) gives \(109/216\) at \(1/6\) and \(-503/1728\) at \(1/12\), hence exactly \(q=2\).
Direct expansion gives \(H(Y+2)=Y^3-4Y-1\) and the full lift \(z^6-z^4-z^3-z^2+1\).
The cubic has no rational root.
At an interior embedding the quadratic \(z^2-Yz+1\) has no real root, so it cannot split over the totally real cubic field.
The exterior root therefore has degree six and the Salem signature.
The earlier sextic classification is unnecessary for this calculation.

### Scope, prior evidence and sources

For any successful pair the minimal polynomial of the unit \(\tau\) has constant term of absolute value one, so it must include the only available root inside the circle, \(\tau^{-1}\).
A quadratic minimal polynomial would have integer trace strictly between two and three.
The other conjugates occur in nonreal unit-circle pairs.
Conversely the distinct inverse pairs of roots of a Salem minimal polynomial give distinct shifted traces, and the triangular coefficient recovery supplies a monic integer polynomial to which the inverse applies.
This proves the equivalence at each fixed \(q\).
The v209 comparison uses its complete hypotheses and \(k>2q\), so \(1+2/k<1+1/q\).
The grid comparison translates the negative intervals and the final interval \((0,1/[q(q+1)])\) by four.
Neither comparison requires that the new prefix preserve the old representation.

The exact negation of the proposed unbounded supply is that some integer \(q_0\ge2\) excludes success for every integer \(q\ge q_0\), every \(m\ge1\), every prefix satisfying (1) and every pair in (3).
That would give a Salem gap.
Exclusion on the affine family alone does not establish this negation.
Unbounded supply would give positive total logarithmic measures tending to zero by (5), whereas even a Salem gap would leave the other signatures in the joint contract to be covered.

The pre-assessment texts of v209, v212, v221 and C910 v16 match the respective digests in R1917, R1920, R1927 and R1668.
I used the earlier findings at the interfaces below.
The path loss and endpoint estimates in v213 and v215 serve only to distinguish hypotheses.
Their current bodies through the last substantive line with one final LF differ from the digests in R1921 and R1922.
The v213 body matches the separate check in R1925, and the current v215 endpoint calculation retains the factor \(5(1-4\delta)\) and the upper bound \(0.0102\delta^2\) checked in R1922.
I checked the cited comparison scopes directly, without transferring whole-proof coverage to different bytes.
The faulty earlier endpoint estimate in v211 supplies no input.

I found the source evidence adequate at the stated uses.
I accepted the finite real symmetric spectral and Rayleigh results of Bin22 after passing to orthonormal coordinates and the distinct-node interpolation formula of Nat26 at the recorded statement scopes.
For the power determinant in the inverse, the relevant attribution is Kra99, (2.1), p. 5, as checked in C917 v80 and R1967.
Transposition and squaring preserve the identity, which holds over the integers before reduction.
The remaining algebra and scalar recurrence conventions are identified below.
I checked the registered preprint editions and the cited passages of VZ26, BHR14 and Kra23 directly.
Deleting boundary eigenvalues preserves containment, the divisor \(x-c\) in BHR14 is negative on the support for \(c\) to its right, and Kra23 assumes nonzero norms throughout the orthogonal sequence.
These are comparisons only.
I did not audit the original external proofs in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v233.md#statement) | All prefixes, real \(a\), positive \(\beta\), (1)–(5), fixed-\(q\) equivalence and unbounded starting moments. |
| [Finding](#finding) | [Arithmetic restrictions](../../claims/Yin_C_G0917_v233.md#bounds) | Strict (6)–(9), thresholds and representative conventions. |
| [Finding](#finding) | [Family statement](../../claims/Yin_C_G0917_v233.md#family-statement) | Every length and both parameters, unique success (10) and the separate mass bound. |
| [Finding](#finding) | [Jacobi compression](../../claims/Yin_C_G0917_v233.md#proof) | Truncated functional, recurrence, determinants, simplicity, (11) and last cofactor. |
| [Finding](#finding) | [Integral coefficients](../../claims/Yin_C_G0917_v233.md#arithmetic) | Cyclic quotient, (2), (12)–(14), real-to-integral implication, both directions of (3) and area. |
| [Finding](#finding) | [Roots and lift](../../claims/Yin_C_G0917_v233.md#transfer) | Strict signs, complete factor count, total logarithm and integral recovery through the middle. |
| [Finding](#finding) | [Reverse construction](../../claims/Yin_C_G0917_v233.md#inverse) | All of (15)–(17), multiple roots modulo primes, simultaneous rank, positivity, limit and coefficient matching. |
| [Finding](#finding) | [Signed residues](../../claims/Yin_C_G0917_v233.md#homogeneous) | Weights (18), nonvanishing, all integer moments, constants in (6), (19) and (7). |
| [Finding](#finding) | [Fixed prefix](../../claims/Yin_C_G0917_v233.md#uniqueness) | Uniform bounds (20), choice of the larger squared coupling and exact uniqueness threshold. |
| [Finding](#finding) | [Affine translate](../../claims/Yin_C_G0917_v233.md#offset) | Integer identity (21), strict residue test including zero class and the equality choice for (9). |
| [Finding](#finding) | [Affine prefixes](../../claims/Yin_C_G0917_v233.md#calibration) | Original moments, determinants, strict compression, representatives and exhaustive parametrization (22). |
| [Finding](#finding) | [Leading block](../../claims/Yin_C_G0917_v233.md#endpoints) | Every subpath in (23), both evaluations (24), last diagonal and (25). |
| [Finding](#finding) | [Length exclusions](../../claims/Yin_C_G0917_v233.md#exclusion) | Progression (26), all \(r\ge4\) and every integer possibility at \(r=2\). |
| [Finding](#finding) | [Length three](../../claims/Yin_C_G0917_v233.md#sextic) | Remaining choices, new moment, determinant, endpoint signs, coefficients, degree and signature. |
| [Finding](#finding) | [Starting moment](../../claims/Yin_C_G0917_v233.md#mass) | Initial conditions through order \(m\), shifted recurrence, visibility, both signs, endpoint roots and (27). |
| [Finding](#finding) | [Equivalence and limits](../../claims/Yin_C_G0917_v233.md#scope) | Both directions for Salem minima, two conditional comparisons, exact negation and joint Task implications. |
| [Finding](#finding) | [Source use](../../claims/Yin_C_G0917_v233.md#sources) | Prior construction, changed parameters, finite-prime comparison and three preprint comparisons. |
| [Finding](#finding) | [C917 v212 data](../../claims/Yin_C_G0917_v212.md#statement) | Original list conditions, moments (4), determinants and squared operator. |
| [Finding](#finding) | [Path recovery](../../claims/Yin_C_G0917_v212.md#proof) | Triangular Gram determinant with the odd powers and its normalization. |
| [Finding](#finding) | [Path arithmetic](../../claims/Yin_C_G0917_v212.md#integrality) | Forward and reversed divisions and integral expansion at infinity. |
| [Finding](#finding) | [Even coordinates](../../claims/Yin_C_G0917_v212.md#lattice) | Identification with the squared path, its characteristic polynomial and starting vector. |
| [Finding](#finding) | [Original example](../../claims/Yin_C_G0917_v212.md#family) | List (14), exceptional weights, differentiated determinants, lift and six original moments. |
| [Finding](#finding) | [Earlier interval](../../claims/Yin_C_G0917_v212.md#interval) | Comparison with varying a representation at fixed moments and polynomial. |
| [Finding](#finding) | [Path selection](../../claims/Yin_C_G0917_v212.md#decision-hankel-parametrization) | Selection of the preceding path data and arguments with R1920. |
| [Finding](#finding) | [R1920](Yin_R_G1920_v1.md#finding) | Independent evidence for the original moment formulas, integral path, explicit family and adjugate convention. |
| [Finding](#finding) | [C917 v221 rates](../../claims/Yin_C_G0917_v221.md#statement) | All indices, positive mass, signed neutral measure and three terms of (1). |
| [Finding](#finding) | [Visible rate](../../claims/Yin_C_G0917_v221.md#operator) | One-vector hypotheses and constant of (2) for the shifted matrix. |
| [Finding](#finding) | [Curvature proof](../../claims/Yin_C_G0917_v221.md#curvature) | Crossing, rounding, second differences, twist bound and absolute convergence. |
| [Finding](#finding) | [Even powers](../../claims/Yin_C_G0917_v221.md#spectral) | Projection weights, doubled exterior rates, signs and coincident circle atoms. |
| [Finding](#finding) | [Rate conventions](../../claims/Yin_C_G0917_v221.md#scope) | Scope of the earlier estimate and visibility restriction only. |
| [Finding](#finding) | [Moment selection](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | Selected proofs of (1) and (2) with R1927. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | Independent evidence for the rate distribution, variation, constants and visible operator estimate. |
| [Finding](#finding) | [C147 v186](../../claims/Yin_C_G0147_v186.md#gap) | One-rate increment and convolution estimates underlying v221. |
| [Finding](#finding) | [Single-rate selection](../../claims/Yin_C_G0147_v186.md#decision-explicit-pisot-return-gaps) | Selection of the first estimate and R1453 only. |
| [Finding](#finding) | [R1453](Yin_R_G1453_v1.md#finding) | Original one-rate constants and uniform twists only. |
| [Finding](#finding) | [C917 v209](../../claims/Yin_C_G0917_v209.md#statement) | Simultaneous list hypotheses (1)–(5), full output and (6). |
| [Finding](#finding) | [Original division](../../claims/Yin_C_G0917_v209.md#proof) | Integral recurrence and triangular coefficient recovery. |
| [Finding](#finding) | [Squared roots](../../claims/Yin_C_G0917_v209.md#transfer) | Compression, pivots, spectral comparison and the unique exterior pair. |
| [Finding](#finding) | [Path transfer selection](../../claims/Yin_C_G0917_v209.md#decision-weighted-path) | Earlier arithmetic and exterior comparison with R1917. |
| [Finding](#finding) | [R1917](Yin_R_G1917_v1.md#finding) | Independent evidence for division, simple squared spectrum and bound (6) only. |
| [Finding](#finding) | [C345 v891](../../claims/Yin_C_G0345_v891.md#statement) | Integral realization and signed grid conditions for the conditional comparison. |
| [Finding](#finding) | [Grid intervals](../../claims/Yin_C_G0345_v891.md#return) | Root count, strict signs and shift by four for the same parameter. |
| [Finding](#finding) | [Grid selection](../../claims/Yin_C_G0345_v891.md#decision-trace-simplex-reviewed) | Selection of the strict root intervals with R562 v1237. |
| [Finding](#finding) | [R562 v1237](Yin_R_G0562_v1237.md#finding) | Independent grid evidence for the strict intervals only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses and limits of the deficient-rank result. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension of the reciprocal coefficient space at fixed even degree. |
| [Finding](#finding) | [Trace coordinates](../../claims/Yin_C_G0910_v16.md#rank) | Integral triangular change of coordinates, with the extra shift checked here. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of full recovery and selection of R1668. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence for the observation space and triangular change only. |
| [Finding](#finding) | [C917 v213](../../claims/Yin_C_G0917_v213.md#paths) | Comparison of path hypotheses for loss estimates (4)–(5) only. |
| [Finding](#finding) | [Loss selection](../../claims/Yin_C_G0917_v213.md#decision-weighted-discrepancy) | Recorded scope of (5), review and refinement attribution. |
| [Finding](#finding) | [R1921](Yin_R_G1921_v1.md#finding) | Original path comparison and attribution limit only. |
| [Finding](#finding) | [R1925](Yin_R_G1925_v1.md#finding) | Separate check identifying the current v213 body for the path specialization (5). |
| [Finding](#finding) | [C917 v215](../../claims/Yin_C_G0917_v215.md#statement) | Comparison of hypotheses and size threshold for the corrected endpoint result. |
| [Finding](#finding) | [Corrected endpoint](../../claims/Yin_C_G0917_v215.md#contradiction) | Factor on the endpoint error and estimate following (16) only. |
| [Finding](#finding) | [Endpoint selection](../../claims/Yin_C_G0917_v215.md#decision-both-cuts) | Scope of the correction and selection of R1922. |
| [Finding](#finding) | [R1922](Yin_R_G1922_v1.md#finding) | Earlier corrected inequality for both orientations, used only to identify the comparison. |
| [Finding](#finding) | [C904 v122](../../claims/Yin_C_G0904_v122.md#hankel) | Monomial compression for an existing discrete measure. |
| [Finding](#finding) | [C904 v122 selection](../../claims/Yin_C_G0904_v122.md#decision-hankel-compression-descent-reviewed) | Identification of the cited comparison and its selected proof review. |
| [Finding](#finding) | [R562 v1775](Yin_R_G0562_v1775.md#finding) | Earlier independent coverage of the C904 v122 comparison only. |
| [Finding](#finding) | [C904 v128](../../claims/Yin_C_G0904_v128.md#arithmetic) | Leading coefficient of the interpolation remainder. |
| [Finding](#finding) | [C904 v128 selection](../../claims/Yin_C_G0904_v128.md#decision-trace-cofactor-denominators-reviewed) | Identification of the cited comparison and its selected proof review. |
| [Finding](#finding) | [R562 v1785](Yin_R_G0562_v1785.md#finding) | Earlier independent coverage of the C904 v128 comparison only. |
| [Finding](#finding) | [C904 v156](../../claims/Yin_C_G0904_v156.md#cuts) | Disjoint reconstruction and rational couplings. |
| [Finding](#finding) | [C904 v156 selection](../../claims/Yin_C_G0904_v156.md#decision-original-trace-torsion-cuts) | Identification of the cited comparison and its selected proof review. |
| [Finding](#finding) | [R562 v1836](Yin_R_G0562_v1836.md#finding) | Earlier independent coverage of the C904 v156 comparison only. |
| [Finding](#finding) | [C901 v462](../../claims/Yin_C_G0901_v462.md#indices) | First displayed sextic and its trace polynomial. |
| [Finding](#finding) | [C901 v462 selection](../../claims/Yin_C_G0901_v462.md#decision-dilation-factors-and-small-sextic-solutions) | Identification of the cited comparison and its selected proof review. |
| [Finding](#finding) | [R562 v1579](Yin_R_G0562_v1579.md#finding) | Earlier independent coverage of the C901 v462 comparison only. |
| [Finding](#finding) | [Earlier prescriptions](../../claims/Yin_C_G0904_v156.md#ranks) | Finite list of primes for a chosen interlacer only. |
| [Finding](#finding) | [Earlier cubics](../../claims/Yin_C_G0901_v462.md#cubics) | Comparison of the two trace cubics, without relying on the classification. |
| [Finding](#finding) | [Bin22](../literature/Bin22/Yin_U001.md#bin22-u001) | Sections 1–2, pp. 1 and 3–4, finite orthogonal decomposition and Rayleigh extrema. |
| [Finding](#finding) | [Smy08 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural log of the full root product with multiplicities and leading coefficient. |
| [Finding](#finding) | [Smy08 Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree at least four, inverse conjugate and remaining unit-circle conjugates. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2, distinct real nodes and leading coefficients of the product basis. |
| [Finding](#finding) | [C43 v2](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | DLMF 18.5.1, first-kind symmetric Laurent normalization only. |
| [Finding](#finding) | [Miy22 recurrence](../literature/Miy22/Yin_U001.md#word-polynomials-and-reversal) | Monic second-kind initial data and recurrence in (23). |
| [Finding](#finding) | [Miy22 locator](../literature/Miy22/Yin_U001.md#definition-recheck) | Published p. 5, scalar convention only. |
| [Finding](#finding) | [MT04](../literature/MT04/Yin_U001.md#mt04-u001) | Theorem 2.1, disjoint-spectra case as used in the earlier comparison. |
| [Finding](#finding) | [Power determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Kra99, arXiv:math/9902004v3, §2.1, (2.1), p. 5, integral identity before reduction. |
| [Finding](#finding) | [R1967](Yin_R_G1967_v1.md#finding) | Prior verification of the Kra99 identity and its reduction only. |
| [Finding](#finding) | [Hun74 divisibility](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.2, 3.9 and 3.11 for integer combinations and cancellation in the polynomial ring over a field. |
| [Finding](#finding) | [Hun74 adjugates](../../literature/pdf/Hun74.pdf#page=379) | VII.3.7–8, pp. 353–354, integral adjugates and nonsingular systems via R1920. |
| [Finding](#finding) | [Hun74 primitive factors](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164, monic factors over the integers via the earlier inspections. |
| [Finding](#finding) | [R1626](Yin_R_G1626_v1.md#finding) | Recorded Hun74 primitive factorization check alone. |
| [Finding](#finding) | [R1975](Yin_R_G1975_v1.md#finding) | Prior Hun74 polynomial gcd and primitive product checks alone. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Registered keys and the three preprint version identifiers. |
| [Finding](#finding) | [VZ26 edition](../literature/VZ26/readme.md#edition) | Title page and identification of arXiv:2412.02321v2. |
| [Finding](#finding) | [VZ26 p. 9](../../literature/pdf/VZ26--arxiv-v2.pdf#page=9) | Section 3, pp. 9–11, paired endpoint deletion and Darboux description. |
| [Finding](#finding) | [BHR14 edition](../literature/BHR14/readme.md#edition) | Title page and identification of arXiv:1402.6256v3. |
| [Finding](#finding) | [BHR14 p. 2](../../literature/pdf/BHR14--arxiv-v3.pdf#page=2) | Equation (1), divisor sign and mass. |
| [Finding](#finding) | [BHR14 p. 6](../../literature/pdf/BHR14--arxiv-v3.pdf#page=6) | Theorem 1, connection formula. |
| [Finding](#finding) | [BHR14 p. 9](../../literature/pdf/BHR14--arxiv-v3.pdf#page=9) | Corollary 1, stated threshold for exterior shifts. |
| [Finding](#finding) | [Kra23 edition](../literature/Kra23/readme.md#edition) | Title page and identification of arXiv:2101.04225v5. |
| [Finding](#finding) | [Kra23 p. 2](../../literature/pdf/Kra23--arxiv-v5.pdf#page=2) | Theorem 1, (1.1), polynomial modification and nonzero norms. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive convention and completion limits. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted domain, total measure and both alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the adopted common question. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 UTC, full arithmetic observation and actual integral outputs. |
| [Finding](#finding) | [Path question](../../strategies/Yin_S_G0021.md#construction) | Two prescribed ends and distinction from the free terminal parameters. |
