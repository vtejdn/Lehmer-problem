---
author: Yin
---

# Independent review of moment separation and angular counts in C933 v186

## Finding

At 2026-12-27T12:17 UTC I found no mathematical gap in [C933 v186](../../claims/Yin_C_G0933_v186.md#statement), including (1) through (13) and the stated consequences for powers and corrections.
The same cutoff and density serve both moment conventions for every allowed family at fixed \(P,D\).
The lower bound \(E(U)\gg G^2\) uses the smallness of at least one correction cost and gives no upper bound for the cost of a minimizing correction.
This is an intermediate proof review and gives no Task verdict.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I checked the entire 15,159-byte working file `mathematics/claims/Yin_C_G0933_v186.md` at SHA-256 `91682022D1B72FB7D7353F01818C1695360F1AC0DE942079C2C48928339806AD`.
I formed my initial findings from the candidate and the cited mathematical bodies with assessment histories and selectors withheld.
I then checked the relevant input decisions, review evidence and local source inspections.
I used no development dialogue or author defense.

### Determinant scale and admissible inputs

Irreducibility and positive measure exclude roots of unity, so inversion pairs the roots without fixed points and \(d\) is even.
In v181 the determinant has exactly \(d\) shifts at length \(2d\), and the next normalized log ratio lies between zero and \(G\).
Putting its upper bound into v181 (7) and dividing by \(1+(512+o(1))\log k\) gives the lower bound in (1), since rounding \(k\) to an even integer changes its ratio to the original value by \(o(1)\).
In C345 v989 (9) the determinant at width \(s=d\) is the same one.
The absolute discriminant is at least one, so after subtracting \(2\mu\) the upper bound is \(\log(2d)+(2-2/d)\mu\).
These estimates force \(G,d\to\infty\), \(G/d\to0\) and \(\mu=o(G)\).

On a shrinking strict record below \(\log 2\), the leading coefficient has modulus one and removing a zero root or taking a positive measure proper factor would contradict the strict degree drop.
The nonzero constant coefficient also has modulus one by the root formula.
For the monic choice, \(e^\mu\) eventually lies below Smyth's strict threshold, giving reciprocity and constant coefficient one.
For any positive integer \(e\), extensions of a given embedding of \(L=\mathbb Q(\alpha^e)\) to \(K=\mathbb Q(\alpha)\) agree on the modulus of \(\alpha\).
Thus the unit \(\eta=\mathrm N_{K/L}\alpha\) has total measure \(\mu/[L:\mathbb Q(\eta)]>0\) in its minimal polynomial.
A proper subfield \(L\) would give a lower degree competitor of measure at most \(\mu\), which verifies the simultaneous degree assumption.

### Complex roots and the common density

A monomial shift preserves \(J\) since the product of the moduli of the roots of \(P\) is one.
After centering, a root \(\beta\) contributes \(\log|1-\bar w z|\) with \(w=\beta/\max(1,|\beta|)^2\).
The positive coefficient at \(j\) is \(-\bar w^j/(2j)\), also for \(|w|=1\) by square summability and radial convergence almost everywhere.
This calculation allows complex coefficients, repeated roots and an arbitrary nonzero scalar.
With \(r=\exp(-|\log|\beta||)\) and \(|v|=1\), the identity \(|1-rv|^2-r|1-v|^2=(1-r)^2\) bounds the angular excess by half the absolute logarithmic radius.
The difference has mean zero, so twice the integral of its positive part gives (5).
The two endpoint coefficients contribute \(\log|\operatorname{lc}(F)F(0)|\) to \(2m(F)-2b(F)\), which is nonnegative for integral inputs and zero for \(P\).
For an integral nonmultiple, monicity and irreducibility make the absolute resultant a positive integer after the shift.

Reflection pairs each exterior root with the interior root \(1/\bar\beta\), so the folded list has the identical pairs and conjugation symmetry required for the constrained minimum.
Set \(B=100(1+D)\) and take \(t=Bd\).
The v180 bounds give \(\|\phi\|_\infty\le4(1+B)\), \(\sigma\le5A/B\) and \(G\le A+\sigma\).
For the same constraints, minimizing \(A+B\sigma\) costs at most \(B\inf(A+\sigma)\) by nonnegativity.
The v183 comparison at length \(2d\) bounds this by \(B(51199G+1/32)\).
The Poisson coefficients are \(d^{-1}\sum_i\bar b_i^j\), so the logarithmic series for \(dA\) gives the exact sum \(A/d\) in the density estimate.

For each numerator the exterior evaluations use the conjugate reversal with cost \(n_F\mu/d\), and the Poisson estimate costs \(n_F\sigma/(2d)\) without a span restriction.
Centering subtracts \(m(F)\).
For the denominator the Poisson mean of the displaced logarithm is \(-A\) and its comparison costs \(\sigma/2\).
Only the numerator bounds are multiplied by the nonnegative weights, and the denominator is subtracted once.
Thus the three aggregate constraints suffice even with negative individual measures, arbitrary total weight, zero weights, monomials or an empty family.
The angular comparison loses at most \(2C'_D(c_DG+\mu)\).
Since \(A-(1+D)\sigma/2\ge39A/40\ge13G/14\) and \((1+2C'_D)c_D\le1/50\), the remaining loss \((D+2C'_D)\mu=o(G)\) leaves at least \(G/2\).

Evenness moves the smoothing convolution to the logarithms.
In v183 (14) the first absolute moment of the kernel is \(O(1/m)\) and the integrated absolute second difference of a single factor at step \(y\) is \(O(|y|)\), including boundary roots.
Constants disappear and projection preserves span, so the error is at most \(CC'_D(1+D)d/m\) in either comparison.
For \(x=C''_D d/G\), \(m=\lceil x\rceil\) gives \(2m-2\le\lfloor2x\rfloor=N\).
Choosing \(C''_D\) once makes the error at most \(G/4\).
The nonnegative probability kernel preserves the mean, bounds the supremum and has multipliers of modulus at most one, proving (8).

### The two pairings, rotations and powers

The coefficient of \(V\) at \(-j\) is \(E_j/(2j)\) for \(j>0\).
The mean vanishes and pairing opposite frequencies of real functions gives exactly (9), including the conjugation for complex lists.
Squaring the pairing and using Cauchy–Schwarz bounds it by \((A/d)\sum |E_j|^2/j\) and separately by \(C'_D\sum |E_j|^2/j^2\) over \(1\le j\le N\).
The latter uses \(\int\psi^2\,d\nu\le\|\psi\|_\infty\int\psi\,d\nu\).
Together with (6) and (8) these give (3).

For every \(q\ge2\) the \(d\) conjugates still have distinct \(q\)-th powers, excluding a common zero with any nonidentity rotation.
The product of all \(q-1\) rotated polynomials has rational algebraic integer coefficients by Galois invariance.
Its absolute resultant is the product of the individual \(J\)'s and is at least one, as required for their average logarithm.
The mean span is \(d\) and both mean costs are \(\mu=o(G)\).
Summing \(\zeta^{-j}\) over the nonidentity roots gives the multiplier \(1\) after averaging for \(q\mid j\) and \(-1/(q-1)\) otherwise.
The surviving factor \(q/(q-1)\) lies in \((1,2]\), proving (4) with one cutoff even for \(q=2\) or \(q>N\).

Full degree makes \(P_a\) monic irreducible integral, and \(m(P_a)=a\mu>\mu\) implies coprimality with \(P\).
Inversion symmetry, constant term one and \(b(P_a)=a\mu\) persist by the product formula for the powered roots.
Folding and angular projection commute with positive integral powers, giving both claimed comparisons when \(a\mu\le c_1G\).

### Signed binomials and the zero mode

Every \(f_m\) has mean zero and its only nonconstant frequencies are nonzero multiples of \(m\).
Thus \(b_m=0\) for \(m>N\) regardless of the coefficient size, and \(\widehat W(j)=-(2j)^{-1}\sum_{m\mid j}m e_m\) for \(j>0\).
Pairing the two signs cancels the factor two in this denominator, so Cauchy–Schwarz gives \(|\int\psi W\,d\nu|\le\sqrt{C'_D}T_N(W)\), including cancellation of all retained coefficients.

For \(1-X^m\) and the geometric sum with \(j\) terms, all zeros are torsion, the logarithmic mean is zero and the absolute resultant is at least one.
For span \(n\), (7) and smoothing give a lower bound \(-n(\mu+\sigma/2)/d-O_D(nG/d)\ge -O_D(n/N)\).
This proves (11) and gives \(b_{jm}\ge b_m-O_D((j-1)m/N)\), with equality for \(j=1\).
The difference of the logarithms agrees almost everywhere with the logarithm of the geometric sum since shared zeros form a finite null set.

The Vandermonde row lengths are \(\sqrt{h+1}\) and each gap \(j\) occurs \(h+1-j\) times.
The upper bound still holds with log determinant \(-\infty\) at collisions, and the logarithms are integrable against the bounded nonnegative density.
The total weight is \(h(h+1)/2\) and the weighted sum of \(j-1\) is \(h(h+1)(h-1)/6\).
Division gives \(b_m\le\log(h+1)/h+O_D((h-1)m/N)\).
For \(x=N/m\ge1\) the chosen ceiling satisfies \(h\asymp\sqrt{x\log(2x)}\) and \(\log(h+1)\ll\log(2x)\), proving (12) also at \(m=N\).
The lower bound controls positive coefficients and the upper bound controls negative ones.
Using the better of this bound and the Fourier estimate gives
\[
 G/4\le C'_D\|V+W\|_1+O_D\bigl(\min\{R_N(W),T_N(W)\}\bigr).
\]
This proves (10) even if both costs vanish and implies both necessary lower bounds for an \(o(G)\) residual.
Finite divisor inversion of \(X^n-1=\prod_{r\mid n}\Phi_r(X)\) gives the claimed expansion on taking log moduli almost everywhere, including \(n=1\).

### Angular counts

The two products have equal even degree and constant term one.
Each projected real inverse pair contributes two copies of one endpoint, and the original endpoint multiplicities are even by the root product and degree.
A pair at \(\varphi\in[0,\pi]\) contributes boundary argument \(\theta-\pi\mathbf1_{\varphi<\theta}\) off the nodes for \(0<\theta<\pi\).
Equal pair counts cancel the linear terms, and simultaneous jumps subtract with multiplicity.
Thus the imaginary part is the odd extension of \(-\pi U\).
The real part is \(V+W\) because projection fixes the cyclotomic factors.
Each analytic factor logarithm has square-summable coefficients and zero constant term.
For each finite pair of products, positive frequencies alone give equal real and imaginary squared norms, hence \(\|V+W\|_1\le\pi\|U\|_{L^2(d\theta/\pi)}\).
This gives (13) with no degree bound on the corrections and includes both empty products.
If either cost is \(o(G)\), squaring the resulting lower bound and subtracting at most one for parity yields \(E(U)\gg G^2\).
For \(P_b\) the full degree hypothesis holds at every exponent \(be\) and \(b\mu\to0\) restores the shrinking hypothesis.
With the recomputed \(G,N\), \(b=2h\) and \(a=2\) satisfy the measure budget eventually when \(h\mu\to0\).

### Evidence and limits

I checked the selected decisions and relevant finding bindings for the fixed Claim inputs at the uses below.
In particular, [R2307](Yin_R_G2307_v1.md#finding) covers the length comparison and smoothing in v183 and leaves the shrinking sequence application conditional on v181 (7).
I checked that input separately against v181 and [R2306](Yin_R_G2306_v1.md#finding).
Both pre-assessment bodies with LF endings and one terminal newline reproduce their respective review digests.
For C917 v177, the current body under the same convention reproduces the [R1787](Yin_R_G1787_v1.md#finding) digest after excluding 157 bytes starting at zero-based offset 7924 in memory.
That interval lies beyond the cited weights section, and I verified the divisor identity directly.
I used [C904 v238](../../claims/Yin_C_G0904_v238.md#statement) and [C926 v23](../../claims/Yin_C_G0926_v23.md#statement) only to check the introductory comparisons.

I accepted the local Den09 v1 inspection for Haar probability, the natural logarithm and the root formula, and the JT26 v1 inspection for the Section 2 monic resultant convention.
The normalized height issue in Den09 is outside this use of total measure.
For the strict record application I checked the threshold in the retained inspection of Smyth's published theorem on page 169.
I found no unresolved source issue affecting these uses.
I relied on the established inputs only at the interfaces checked below.
I did not repeat the underlying literature proofs or conduct a recursive review of their full supporting chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v186 Context](../../claims/Yin_C_G0933_v186.md#origin) | I checked the earlier weight and the two frequency comparisons as context. |
| [Finding](#finding) | [C933 v186 Statement](../../claims/Yin_C_G0933_v186.md#statement) | I checked the shrinking hypotheses, (1) through (4), both moment lists, every weight budget and both exponent quantifiers. |
| [Finding](#finding) | [C933 v186 Common density](../../claims/Yin_C_G0933_v186.md#density) | I checked (5) through (8), the unrestricted weight sum, the empty family, negative measures and the common cutoff. |
| [Finding](#finding) | [C933 v186 Pairings and rotations](../../claims/Yin_C_G0933_v186.md#separation) | I checked (9), both quadratic estimates, simultaneous rotations and the powered comparison. |
| [Finding](#finding) | [C933 v186 Signed corrections](../../claims/Yin_C_G0933_v186.md#corrections) | I checked (10) through (12), both signs, the zero mode, high frequencies, vanishing costs and cyclotomic inversion. |
| [Finding](#finding) | [C933 v186 Angular counts](../../claims/Yin_C_G0933_v186.md#counts) | I checked (13), endpoint and jump conventions, the parity deduction and the change of base. |
| [Finding](#finding) | [C933 v181 Determinant normalization](../../claims/Yin_C_G0933_v181.md#statement) | I matched the shift count, even degree, power degrees and asymptotic parameter in (7). |
| [Finding](#finding) | [C933 v181 Linear length](../../claims/Yin_C_G0933_v181.md#linear) | I checked the passage from the next log ratio to the lower bound for the determinant. |
| [Finding](#finding) | [C345 v989 Width convention](../../claims/Yin_C_G0345_v989.md#statement) | I identified the determinant of the first \(d\) shifts. |
| [Finding](#finding) | [C345 v989 Discriminant bound](../../claims/Yin_C_G0345_v989.md#width) | I substituted the degree for the width in (9) and checked the exponent after centering. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict decrease, reciprocity threshold and norm descent at every exponent. |
| [Finding](#finding) | [C933 v178 Powered orbits](../../claims/Yin_C_G0933_v178.md#inputs) | I checked irreducibility, degree, measure scaling and coprimality for distinct exponents. |
| [Finding](#finding) | [C917 v5 Boundary logarithms](../../claims/Yin_C_G0917_v5.md#coefficient) | I checked conjugation of the folded root and the square integrable limit at circle roots. |
| [Finding](#finding) | [C933 v177 Single factor](../../claims/Yin_C_G0933_v177.md#complement) | I applied the radial inequality with the full absolute logarithmic displacement. |
| [Finding](#finding) | [C933 v176 Minimizing list](../../claims/Yin_C_G0933_v176.md#statement) | I checked paired and singleton occurrences, conjugation constraints and the choice of penalty. |
| [Finding](#finding) | [C933 v176 Energy series](../../claims/Yin_C_G0933_v176.md#minimum) | I checked existence, the kernel bound and the normalization of the power series. |
| [Finding](#finding) | [C933 v180 Density bounds](../../claims/Yin_C_G0933_v180.md#statement) | I checked (1) at twice the degree and the chosen penalty. |
| [Finding](#finding) | [C933 v180 Displacement bound](../../claims/Yin_C_G0933_v180.md#weights) | I checked the coefficient five and the zero displacement case. |
| [Finding](#finding) | [C933 v180 Gram comparison](../../claims/Yin_C_G0933_v180.md#finite) | I checked the shift count and displacement term in the upper bound. |
| [Finding](#finding) | [C933 v183 Displacement infimum](../../claims/Yin_C_G0933_v183.md#statement) | I matched the admissible lists and the parameter of the infimum in (3). |
| [Finding](#finding) | [C933 v183 Twice the degree](../../claims/Yin_C_G0933_v183.md#length) | I checked the factor 51199 and the additive error in the upper bound for the infimum. |
| [Finding](#finding) | [C933 v183 Kernel coefficients](../../claims/Yin_C_G0933_v183.md#approximation) | I checked the inverse frequency weighted sum for the actual minimizing list. |
| [Finding](#finding) | [C933 v177 Poisson evaluation](../../claims/Yin_C_G0933_v177.md#evaluation) | I checked the half displacement cost for complex polynomials including boundary zeros. |
| [Finding](#finding) | [C933 v177 Individual product](../../claims/Yin_C_G0933_v177.md#product) | I applied (8) to each shifted numerator and to geometric sums of arbitrary span. |
| [Finding](#finding) | [C933 v180 Denominator mean](../../claims/Yin_C_G0933_v180.md#transfer) | I checked the estimate before averaging and the single subtraction of the denominator. |
| [Finding](#finding) | [C933 v183 Smoothing](../../claims/Yin_C_G0933_v183.md#smoothing) | I checked (14) for centered and projected logarithms, the even kernel and its degree. |
| [Finding](#finding) | [C917 v177 Cyclotomic logarithms](../../claims/Yin_C_G0917_v177.md#weights) | I checked the finite divisor expansion on the circle. |
| [Finding](#finding) | [C934 v15 Projected lists](../../claims/Yin_C_G0934_v15.md#statement) | I checked the real reciprocal equal degree hypotheses and radial projection. |
| [Finding](#finding) | [C934 v15 Count convention](../../claims/Yin_C_G0934_v15.md#angular-cost) | I checked endpoint multiplicities, simultaneous jumps and the parity term in (1). |
| [Finding](#finding) | [C934 v15 Analytic logarithm](../../claims/Yin_C_G0934_v15.md#phase) | I checked the sign, zero constant term, odd extension and square integrability in (5). |
| [Finding](#finding) | [Den09 U001 Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the v1 total logarithmic integral, Laurent shifts, leading coefficient and boundary zeros. |
| [Finding](#finding) | [JT26 U001 Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the v1 product formula with monic first polynomial and multiplicities. |
| [Finding](#finding) | [Smy71 U001 Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the strict record input. |
| [Finding](#finding) | [C933 v183 Earlier separation](../../claims/Yin_C_G0933_v183.md#separation) | I checked the weight with normalized coefficients as context for the extension. |
| [Finding](#finding) | [C904 v238 Missing multiples](../../claims/Yin_C_G0904_v238.md#statement) | I checked the introductory comparison with the angular sum outside multiples. |
| [Finding](#finding) | [C926 v23 Frequency deletions](../../claims/Yin_C_G0926_v23.md#statement) | I checked the introductory comparison with deleting a finite exceptional set. |
