---
author: Yin
---

# Independent review of full precision for a linear number of remainders

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-20T19:13 UTC I found Theorems 1–3 of [C147 v242](../../claims/Yin_C_G0147_v242.md#statement) supported, including the uniform prescription in (3)–(4), both choices of limit in (5) and (7)–(8), and the conditional ratio assertion.
I found no mathematical gap or unresolved source issue affecting these conclusions.
The comparison with large primes fixes \(F\) first, and the vanishing ratio on shrinking records assumes \(B=o(j)\).
This review of a key step makes no Claim assessment or Task completion decision.

I reviewed for Sheng Yin in a separate isolated Codex context and took no part in developing or repairing the proof.
I checked the entire working file through line 474, before any assessment append, with SHA-256 `F11A4B7CC991F650BF8410DA5A06C86D05E0B2F0D4548AB23DE789B2A392B698`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I first read the candidate and the necessary mathematical arguments and formed my findings before consulting prior review conclusions.
I then compared the relevant decisions, findings, relationships, bindings and source passages with the uses below.

### Prices and the first value

Monicity and reciprocity give \(F(0)=1\) and \(\alpha^{-1}\in O\).
Positive measure gives an exterior root and inversion gives an interior one.
Irreducibility therefore excludes a common zero of \(F\) with either an expanding integer polynomial or its reversal.
For each reversed root \(w\) the sign of \(|x-w|^2-|1-\bar w x|^2\) is the sign of \(|x|^2-1\).
Conjugate pairing gives the comparison of the two moduli with no constant loss, also for a reducible \(Q\) with repeated roots.
The strict gain at an exterior root and the nonzero integral resultant give \(A>0\).

For every pair in (1), \(D_G\ge1\) and \(\log\ell(G)\ge m(G)=a m(F)+m(H)\ge a m(F)\).
Comparison of a sum with the maximum gives \(B\le C\le2B\), and \(G=F\) is available at every prime.
Increasing \(a\) to the exact multiplicity can only decrease the two charges of an approximant to \(C\).
Its new cofactor has nonzero resultant, so the same approximant gives the upper estimate for \(C_p\) outside a finite set depending on the tolerance.
Together with \(C_p\ge C\) this proves (2) without a minimizer.

For (9), \(O\) has the integral power basis of length \(d\).
In the real evaluation coordinates of v227 with \(h=d\) and leading coefficient one, the widths have product \(c_F^d\), counting each complex pair twice.
Approximating the negative of a representative divided by \(p^e\) and adding back the lattice correction scaled by \(p^e\) gives \(|y_x|\ll_F M_x^k\) since \(p^e\exp(-kA/d)\le1\).
The Lagrange sum matches each embedding and respects conjugation.
Its quotient by \(Q^k\) is uniformly bounded on the circle since \(|Q_x(x)|=M_x\) and the two boundary moduli coincide.

Reduction modulo \(Q\) works over the reals because \(Q^*\) is coprime to \(Q\), without a simplicity assumption.
Successive cancellation in (10) gives \(n(k+1)\) independent polynomials for \(j<n\), exactly the dimension through degree \(kn+n-1\).
The extra shifts reach \(kn+b'\), including when \(n=1\).
The quotient by \(F\) in (9) has degree at most \(kn-1\), so \(b'=b_0-d=n\) suffices.
Rounding a real representation changes the normalized boundary value by at most half the sum of \(O_{F,Q}(k)\) copies of \(|F|\) and preserves the evaluations exactly.
The denominator has no zero on the closed disk, giving the asserted disk bound.

### Balancing and rounding with two fixed end coefficients

The ceiling defining \(k\) gives \(0\le kA-du<4A\) and \(k\asymp e\) at fixed inputs.
The choice of \(s\) leaves the sum of the target logarithms in \((-4m(F),0]\), since \(\sum_x\log|x|=0\).
The difference of the targets at \(x\) and \(1/x\) is \((kn-s-2c_0)\log|x|=0\).
The nontrivial involution and the quadratic equation over the trace field give exactly two extensions of each trace embedding.
The trace generator is integral, so \(O_+\) is a full order contained in \(O\).
After centering, the targets descend to the unit hyperplane with doubled complex coordinates.
The units positive at the real places form a subgroup of finite index, so their logarithms have bounded covering radius in that hyperplane, including in rank zero.
Restoring the bounded mean yields (12) with constants depending only on \(F\).
Since \(k\) and \(s\) are multiples of four, \(c_0\) is even and \(\alpha^{c_0}\) is a unit positive at all real places even when \(c_0<0\).
Inversion fixes \(\varepsilon_+\), giving \(\iota\eta=\alpha^{-2c_0}\eta\).

For \(T=Lq^k\) the prime count at modulus one gives \(\pi(2T)-\pi(T)\sim T/\log T\) by using error exponent two.
Here \(q\ge2\) and \(L\ge k^5\), so this works for all large \(e\) uniformly in the allowed \(r\).
The value at zero lies in \([1,2]\) after normalization because \(k\) is even.
At every other disk node (12) cancels \(L|Q(x)|^k\), and the normalized values are positive at real nodes.
Bounded conjugate logarithms exist even for negative values at nonreal nodes by taking opposite arguments.
Truncation and the fixed Lagrange correction together cost at most the exponential tail times \(1+\sum_i\|L_i^{\rm disk}\|_\infty\), where the basis uses zero and the disk nodes.
This gives a common positive lower bound and a common degree bound for \(D\) before the choice of \(b_1\).

At the exterior nodes (12) contributes at most a constant times \(|x|^{-s}\) in the first normalized term.
The other term is bounded by the fixed exterior evaluation bound for \(D\).
Thus the factors \(|x|^{d-b}\) make \(E\) uniformly small on the disk for one choice of \(b_1\).
At each exterior node the factor \(x^{d-b}\) cancels \(x^{b-d}\) and the Lagrange term subtracts the old value before adding \(\eta_x\).
The exterior interpolation contributes only degrees below \(N\) and has zero constant term.
The last summand supplies the leading monomial and costs at most \(\max_{\mathbb T}|F|\) after division by \(Q^k\).
These facts give the stated nodal values and both sides of (13).

The lift defining \(Z_0\) is integral since division by \(\alpha\) stays in \(O\), and the added polynomial has degree at most \(d<N\).
The difference from \(V\) vanishes at zero and the \(d\) distinct roots and has degree at most \(N-1\).
After division by \(XF\) its degree is at most \(kn+b-d-2\).
Here \(b-d-2\ge n-1\) and \(b=O(k)\), so (10) uses \(O(k^2)\) terms.
Each rounding error after multiplication by \(XF\) and division by \(Q^k\) costs at most \(|F|/2\) on the circle, proving (14) with both end coefficients fixed.

### The successive corrections and the two depth bounds

For \(t=ai+j\) with \(0\le j<a\), the \(j\) extra factors cost at most \(\ell(F)^{a-1}\), and \(ai h_G\le t h_G\).
The degree bound in (15) uses \(D_G\ge1\).
Evaluation at the distinct roots identifies the determinant of multiplication by \(H(\alpha)\) with \(\prod_x H(x)=\operatorname{Res}(F,H)\), prime to \(p\) by hypothesis.
Hence the map is invertible modulo \(p^e\) even at admissible primes dividing the discriminant of \(F\).
The same holds for \(\alpha H(\alpha)^i\).
The power basis converts the resulting class into the prescribed coefficient vector.
In fact, the change in \(C_t\) is the remainder of \(XH^iT_t\) modulo \(F\), and the changes in every earlier block vanish over the integers.
There is no loss of precision from carrying out the next division.
The factor \(X\) preserves the constant and \(b_1\ge b_0+2\) gives degree at most \(N-1\) for each correction.

The disk supremum of \((Z-V)/Q^k\) divided by \(L\) is \(O(k^{-3})\) since \(r=O(k)\) and \(h_G>0\), including \(r=0\).
The lower bound in (13) therefore excludes zeros throughout the closed disk.
Any proper monic rational factorization would have integral factors with absolute constants greater than one, contradicting primality.
All lists use the same initial data, with \(N-2c_0=b+s=l>0\), so reversal gives the asserted relation and the absolute norm of \(\eta\) is \(p^{ed}\).
The total logarithm is \(\log P_0=k m(Q)+r h_G+5\log k+O(1)\).
Together with \(b=dD_G r+O(1)\) this gives exactly (3) and (4).
The first remainder belongs to \(p^e\mathbb Z[X]\) by the power basis, so a zero list gives \(t(Z)\ge r+1\).

For every member of \(\mathcal V_{p,e}\), equality of principal ideals in the order makes the quotient by \(p^e\) a unit.
The individual bound in v229 applies since \(Z\) is primitive irreducible, has nonzero constant and is coprime to its reversal.
Thus \(J(Z)\le B\) without a degree cutoff.
For \(t=t(Z)\) the monic divisor \(F^t\) has degree \(dt\le N\) over the residue ring.
Reversal with quotient degree parameter \(N-dt\) preserves divisibility even if the reduced quotient has zero constant term.
The remainder map on polynomials of degree below \(2N\) surjects onto \(dt\) coefficients modulo \(p^e\).
All \(2N\) shifted columns lie in its kernel, so \(p^{edt}\) divides their nonzero determinant.
The coprime row bound uses degree sum \(2N\) and equal moduli on the circle, giving \(dtu\le2N m(Z)\le w(Z)^2/(2d)\).
This yields (16) and the upper constants \(2\) and \(32\) at the respective thresholds.

At fixed \(F,p\), v229 at \(\lambda=1\) supplies expanding \(Q\) with ordinary resultant ratio approaching \(B\).
Replacing that numerator by \(A_F(Q)\) can only decrease the reciprocal ratio.
Taking \(r=0\) in (4) makes scores arbitrarily close to \(B\) available for every sufficiently large \(e\) at each fixed \(p\).
For \(0<\kappa<1/(BC_p)\), the strict margin \(2/B-1/B-\kappa C_p>0\) allows both approximants to be fixed before taking \(e\) large.
Then \(r=\lfloor\kappa u\rfloor\) lies in a fixed linear range at this prime, and the zero list gives \(t/u\ge(r+1)/u>\kappa\) for every sufficiently large \(e\).
Taking the endpoint after the lower limit proves (5), with the upper bound also holding for the upper limit.
In the prime limit \(C_p\to C\le 2B\) turns \(1/(BC_p)\) into a lower bound of at least \(1/(2B^2)\).
In particular, for fixed \(F\) all sufficiently large primes have eventual lower and upper bounds by absolute multiples of \(u/B^2\), with the onset in \(e\) allowed to depend on \(p\).

### The simultaneous competitor estimate

The ordinary resultant inequality in v226 alone would not imply (17).
I checked the integral before the distance comparison.
For a root \(x\) of \(P\) with \(|x|\le1\), the reflected logarithms in (18), including one copy of \(m(Q)\), sum to \(\sum_\gamma(\log|\gamma|+\log|1-x/\gamma|)=\log|Q(x)|\).
For \(|x|>1\) the terms become \(\log|x|+\log|\gamma|+\log|1-1/(x\bar\gamma)|\), summing to \(\log|Q^*(x)|\) by conjugation.
Boundary roots are allowed by the integrable radial limit against each bounded kernel.
At zero the first formula gives \(m(Q)\), and a constant polynomial contributes only \(n\log|\operatorname{lc}P|\).
These are the maxima, even when \(P\) shares a root with one of the two rows.

The hypotheses on \(F\) in Theorem 3 match v226.
The optimizing weight has \(0<a_0\le1\) since weight one is feasible and \(m(F)\ge1\).
Its upper test is needed only for \(F\nmid P\).
The signed radial derivative estimate combined with \(c'_0+(a_0-1)/2=1\) gives the integer tests on the exterior circle and the lower numerator \(T(F)-1+t_0\) before division by \(a_0+c'_0\).
The allowed \(t_0\) avoid finitely many root moduli.
On a fixed band about each such circle the Poisson kernels are uniformly continuous, so weak convergence with eventual containment gives uniform convergence of the densities.
Smoothing each reflected logarithm changes it by a function of mean zero bounded below by \(-t_0/(2d)\).
The increase against a weight in \([0,1]\) is therefore at most \(t_0/(2d)\) per root.
The error from the density approximation is at most \(\epsilon(m(P)+2v\log2)\) since \(\log|P|\le m(P)+v\log2\) and its mean is \(m(P)\).

This recovers both coefficients following (18), including \(d\,m(Q)/n\) in the second.
The first limiting coefficient is at most \(5/3\), and the second tends to \(1+3/(3+a_0)<2\).
The limiting ordinary ratio has lower bound tending to \(T(F)/(3+a_0)\ge B/4\) by v229.
For any prescribed slack in (17) one can thus choose a single permitted \(t_0>1\) near one and then one sufficiently late \(Q\) for both assertions.
The strict coefficient margins are uniform over all competitors for that fixed \(F\).

With \(0<\kappa<4/(BC_p)\), the margin \(8/B-4/B-\kappa C_p>0\) now gives \(J(Z)>B/8\) eventually.
Both \(Z/Q^k\) and \(Z^*/Q^k\) satisfy the same circle bound and are holomorphic in a neighborhood of the closed disk.
Inversion outside introduces exactly \(|x|^{N-kn}=|x|^b\) after comparison with \(M_Q(x)^k\).
The leading coefficient contributes the missing \(b\log|\operatorname{lc}P|\), giving the full \(b\,m(P)\) in the bound for \(\mathcal A_P(Z)\).
The coefficients of \(m(P)\) and \(v\) are at most \(2kn+b\) and \(2kn/d+\log(C_1L)\), respectively.
They are eventually bounded by \(2w(Z)\) and \(2w(Z)/d\) since \(m(Z)\ge k m(Q)+\log L\) and the fixed \(m(Q)>0\) allows \(k m(Q)\) to absorb \(\log C_1\).
This proves (6) on a common tail including \(P=\pm1\).
Letting \(\kappa\) increase to \(4/(BC_p)\) gives the lower bound for both limits in \(e\), and \(C\le2B\) gives the prime lower limit of at least \(2/B^2\) in (7).

### The dyadic comparison

At the first crossing the preceding minimum \(P\) has degree \(d\) and \(m(P)=m(F)/2<1\).
The strict record condition rules out a drop of degree under powering by the relative norm argument in C933 v35.
The full powered conjugate lists therefore give the minimal polynomials.
The first squaring preserves the coefficients modulo two and each subsequent squaring gains one digit in the adjacent congruence, giving \(F\equiv P\bmod 2^j\).
The distinct measures exclude equality of these monic irreducibles, so evaluation and the degree-\(d\) norm give \(\log|\operatorname{Res}(P,F)|\ge jd\log2\).

If \(P\mid H\), then \(\operatorname{Res}(F,H)\) is even.
Every admissible cofactor for \(C_2\) therefore contributes a nonzero integer resultant with \(P\).
The upper bound at the roots of \(P\) is \(d\log\ell(G)+(\deg G)m(P)\le ad(h_G+D_G)\), proving \(C_2\ge j\log2\).
For a competitor test at two, evaluation of \(Z=F^t U+2^e V\) in the preceding power order gives the factor \(2^{\min(jt,e)}\).
The norm is nonzero because \(P\) has an interior root.
Since \(F\nmid P\), (6) and \(J\ge B/8\) give
\[
 d\min(jt,e)\log2\le \log|\operatorname{Res}(P,Z)|
 \le\mathcal A_P(Z)\le4w(Z)\le32de\log2/B.
\]
For \(B>32\) the last term is strictly less than \(de\log2\), forcing \(jt<e\) and \(t/u\le32/(jB\log2)\).
On shrinking records v229 (8) gives \(B^2\ge(j+1)\log2/(6+\log2)\) because the squared maximum dominates the product for every pair.
Thus the threshold holds eventually and the ratio in Theorem 3 is at most \(16B/(j\log2)\), tending to zero under the additional hypothesis.
No estimate here supplies that hypothesis or a contradiction to the large-prime bounds.

### Source support and limits

I matched the mathematical texts preceding the decisions in C147 v225, v226, v227, v229, v236, v239, v241 and C933 v35 to the corresponding review digests using LF line endings and a single terminal newline.
I used the earlier findings only for the unchanged inputs specified below.
In particular, v236 supplies the disk comparison and interpolation, with no reliance on its prime-element distribution argument.
The variable shift, integral corrections, unrestricted prime and simultaneous maxima were checked here.

I checked the retained Orloski–Sardari v2 statement directly for the one-circle construction in v226 and the two-circle construction in v229.
Both compact sets are symmetric and have transfinite diameter greater than one by the outer circle.
In v229 the outer mass offsets the test deficit \(a\lambda/d+\epsilon\) per degree before normalization, and the radial limit precedes removal of the Poisson smoothing.
In both constructions the tests cover every nonzero integer polynomial.
Definition 1.1 and Theorem 1.2 supply distinct complete orbits with eventual containment in each fixed neighborhood in addition to weak convergence.
Bounded roots and distinctness force the degrees to tend to infinity by coefficient finiteness.
Bands avoiding the zeros of \(F\) permit the logarithmic averages by continuous cutoffs.
Neither exact containment on a circle nor a uniform degree threshold is required.

I also checked the cited unit lattice, prime count and monic factor passages directly and used the recorded inspections for the other conventions and analytic inputs.
I did not re-audit the external theorems or undertake formal verification.
The results concern the specified reciprocal \(F\) and auxiliary polynomials.
Neither alternative for positive total logarithmic Mahler measure on all nonzero integer polynomials follows from them.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive gap or arbitrarily small positive total logarithms and the separate review obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the individual question on multiples and powers. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials other than zero with the full leading coefficient and multiplicities, without a completion review. |
| [Finding](#finding) | [Opening and provenance](../../claims/Yin_C_G0147_v242.md#origin) | The opening asymptotic claims and the mathematical precedents for the correction and prime constant. |
| [Finding](#finding) | [Prices and notation](../../claims/Yin_C_G0147_v242.md#statement) | The setting, costs and infima (1)–(2), disk comparison, positivity, order and integral expansion. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v242.md#construction) | All quantifiers, simultaneous choices, error terms, reversal, and zero-list consequence of (3)–(4). |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v242.md#depth) | Admissible tests, individual score, empty supremum, both limits in \(e\) and prime limits in (5). |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0147_v242.md#competitors) | Additional hypotheses, all integral competitors in (6), both limits in (7)–(8), threshold and conditional ratio. |
| [Finding](#finding) | [Integral representatives](../../claims/Yin_C_G0147_v242.md#proof) | Widths, all embeddings, exact evaluation, degree bounds and rounding in (9)–(10) for arbitrary expanding \(Q\). |
| [Finding](#finding) | [Initial polynomial](../../claims/Yin_C_G0147_v242.md#balance) | Centered unit targets, signs, prime, disk and exterior data, degree and both fixed coefficients through (11)–(14). |
| [Finding](#finding) | [Successive corrections](../../claims/Yin_C_G0147_v242.md#successive) | Invertibility, exact earlier blocks, (15), cumulative errors, expansion, irreducibility, norm and costs. |
| [Finding](#finding) | [Zero lists](../../claims/Yin_C_G0147_v242.md#bounds) | Index, reversal, constants in (16), approximants and strict margins for (5). |
| [Finding](#finding) | [All competitors](../../claims/Yin_C_G0147_v242.md#all-tests) | The identity (18), choice in (17), uniform coefficient estimates and transfer to the same \(Z\) in (6)–(7). |
| [Finding](#finding) | [Dyadic step](../../claims/Yin_C_G0147_v242.md#tower) | Preceding minimum, both resultant tests, the saturated case, conditional ratio and remaining scope. |
| [Finding](#finding) | [Single multiple](../../claims/Yin_C_G0147_v229.md#statement) | The price at \(\lambda=1\), the two-row comparison and the expanding degree tail in (1)–(2). |
| [Finding](#finding) | [Comparison of prices](../../claims/Yin_C_G0147_v229.md#proof) | The finite bound and its transfer to \(B\le T(F)\) for the normalization of (17). |
| [Finding](#finding) | [Cost duality](../../claims/Yin_C_G0147_v229.md#dual) | Attainment and the unrestricted cofactor tests used in the two-circle construction. |
| [Finding](#finding) | [Individual bound](../../claims/Yin_C_G0147_v229.md#upper) | The nonreciprocal irreducible bound for every member of \(\mathcal V_{p,e}\). |
| [Finding](#finding) | [Expanding limit](../../claims/Yin_C_G0147_v229.md#source) | Two radii, compensation for the logarithmic tests, eventual containment and successive limits at fixed \(F\). |
| [Finding](#finding) | [Product obstruction](../../claims/Yin_C_G0147_v229.md#records) | Strict records, first dyadic crossing and the bound on each product in (8) implying divergence of \(B\). |
| [Finding](#finding) | [Annular class](../../claims/Yin_C_G0147_v226.md#statement) | Exact degree and measure conditions and the extent of the ordinary resultant comparison. |
| [Finding](#finding) | [Reflected roots](../../claims/Yin_C_G0147_v226.md#proof) | The Poisson identity before the distance inequality, including boundary roots and both reversed lists. |
| [Finding](#finding) | [Weight and radius](../../claims/Yin_C_G0147_v226.md#realization) | The maximizing weight, its positive mass, both tests, radial estimate and lower integral (8). |
| [Finding](#finding) | [Annular sequence](../../claims/Yin_C_G0147_v226.md#source) | One permitted radius, strict band, complete orbits and the two limits in (9). |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_G0147_v226.md#competitors) | Uniform kernel convergence, smoothing, the integral error before the ordinary resultant bound and its two constants. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0147_v226.md#records) | The first index with powered measure at least one, prior to any short-multiple hypothesis. |
| [Finding](#finding) | [Two-row price](../../claims/Yin_C_G0147_v225.md#cost) | Integral triples with unrestricted common cofactors and degree normalization. |
| [Finding](#finding) | [Tower inequality](../../claims/Yin_C_G0147_v225.md#tower) | The prime-two product obstruction used in v229 (8). |
| [Finding](#finding) | [Weight maximum](../../claims/Yin_C_G0147_v225.md#weights) | Attainment with the second test excluding precisely multiples of \(F\). |
| [Finding](#finding) | [Congruence and norm](../../claims/Yin_C_G0147_v225.md#proof) | Equation (9) at adjacent levels and the degree-preserving lists in the tower estimate. |
| [Finding](#finding) | [Boundary limit](../../claims/Yin_C_G0147_v225.md#energy) | The integrable radial limit of the logarithm in (14) used in Poisson averaging. |
| [Finding](#finding) | [Evaluation lattice](../../claims/Yin_C_G0147_v227.md#lattice) | Equations (7)–(8) with the monic \(F\), \(h=d\), complex pairs and arbitrary translates. |
| [Finding](#finding) | [Disk comparison](../../claims/Yin_C_G0147_v236.md#proof) | Squared-distance identity for the reversed roots, checked with arbitrary multiplicities. |
| [Finding](#finding) | [Exponential interpolation](../../claims/Yin_C_G0147_v236.md#interpolation) | Fixed logarithmic interpolation and exterior correction with the added node zero checked here. |
| [Finding](#finding) | [Trace field](../../claims/Yin_C_G0147_v239.md#balance) | Fixed field, order, parity and sign subgroup with the new centered targets checked here. |
| [Finding](#finding) | [Prime constant](../../claims/Yin_C_G0147_v239.md#interpolation) | Prime interval and the zero-node prescription only, without the Salem conditions. |
| [Finding](#finding) | [Kernel spanning](../../claims/Yin_C_G0147_v239.md#rounding) | Real spanning by shifts of products and retention of both end coefficients. |
| [Finding](#finding) | [Earlier dyadic question](../../claims/Yin_C_G0147_v241.md#transfer) | The earlier sublinear prescription with two levels as motivation only. |
| [Finding](#finding) | [Sylvester lattice](../../claims/Yin_C_G0147_v241.md#proof) | Monic division, reversal and the column index argument specialized here to one divisor at arbitrary \(p\). |
| [Finding](#finding) | [Integral row bound](../../claims/Yin_C_G0345_v366.md#statement) | Inequality (1) for the two coprime degree-\(N\) rows only. |
| [Finding](#finding) | [Boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | The zero-free multiplier for the positive boundary sum. |
| [Finding](#finding) | [Truncated columns](../../claims/Yin_C_G0345_v366.md#sylvester) | Column count, triangular normalization and logarithmic limit giving the exact degree sum. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Strict minimization, relative norm descent and eventual reciprocity for a shrinking sequence. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) with prime two and exponent \(2^{j-1}\), using the full powered lists. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded one-variable logarithmic integral and root product including the scalar and multiplicities. |
| [Finding](#finding) | [Boundary zeros](../literature/Hay59/Yin_U001.md#hay59-u001) | Recorded centered Jensen formula (1.2) with monomials removed and integrable boundary logarithms. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Root product with the leading coefficient and absolute value under interchange. |
| [Finding](#finding) | [Disk kernels](../literature/ABR01/readme.md#selected-poisson-attribution) | Recorded positive probability kernel and harmonic reproduction for continuous data, including the disk bounds for holomorphic quotients. |
| [Finding](#finding) | [Order units](../literature/Con26/Yin_U002.md#con26-u002) | Full-order logarithmic lattice with the corrected complex-place convention and recorded foundational limits. |
| [Finding](#finding) | [Order hypothesis](../../literature/pdf/Con26.pdf#page=1) | Theorem 1.1 for orders, reading the complex-pair count by Section 3. |
| [Finding](#finding) | [Logarithmic map](../../literature/pdf/Con26.pdf#page=6) | Direct check of the doubled logarithms of absolute values at complex places and the zero-sum hyperplane. |
| [Finding](#finding) | [Full rank](../../literature/pdf/Con26.pdf#page=7) | Direct check of the full lattice conclusion for the unit group. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Recorded statement with no effective onset needed for the prime interval. |
| [Finding](#finding) | [Kedlaya's Theorem 4](../../literature/pdf/Ked07.pdf#page=3) | Direct statement check at modulus one with error exponent two. |
| [Finding](#finding) | [Book edition](../literature/Mil22/readme.md#editions) | Milne's 2022 edition and the correspondence between printed and PDF pages for monic factors. |
| [Finding](#finding) | [Milne's Proposition 1.14](../../literature/pdf/Mil22.pdf#page=18) | Direct check of integrality for monic rational factors of a monic integer polynomial on printed page 8. |
| [Finding](#finding) | [Realization theorem](../literature/OS23/readme.md#realization) | The v2 orbit statement and its neighborhood conclusion in both degree limits. |
| [Finding](#finding) | [Transfinite diameter](../../literature/pdf/OS23--arxiv-v2.pdf#page=1) | Direct check of monotonicity from the definition and the circle example. |
| [Finding](#finding) | [Complete orbits](../../literature/pdf/OS23--arxiv-v2.pdf#page=2) | Definition 1.1 for distinct uniform measures with all conjugates eventually in each fixed neighborhood. |
| [Finding](#finding) | [Integer tests](../../literature/pdf/OS23--arxiv-v2.pdf#page=3) | Condition (3) and Theorem 1.2 for both compact sets at statement and applicability depth only. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent coverage of v229 (2), its finite comparison and expanding realization, and (8) on records. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent coverage of the v226 integral estimates and annular sequence, with the change to maxima verified here. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent coverage of the v225 tower congruences, determinant and attained weight. |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | Independent coverage of the v227 covolume and translate estimate. |
| [Finding](#finding) | [R2055](Yin_R_G2055_v1.md#finding) | Independent coverage of the v236 disk and interpolation steps only. |
| [Finding](#finding) | [R2057](Yin_R_G2057_v1.md#finding) | Independent coverage of the earlier trace balance, prime choice and fixed-constant kernel in v239. |
| [Finding](#finding) | [R2060](Yin_R_G2060_v1.md#finding) | Independent coverage of the dyadic column argument in v241 at its original precision. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent coverage of the analytic inequality (1) of C345 v366. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the strict-record and field-degree argument in C933 v35. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent coverage of the iterated congruence in C911 v1 (3). |
