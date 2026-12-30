---
author: Yin
---

# Independent review of the norm direction bound and the tests on pairs of lifts

## Finding

At 2026-12-30T17:24 UTC I found no mathematical gap in (1)–(11) or in the stated limits of [C1001 v7](../../claims/Yin_C_G1001_v7.md#statement).
I reviewed the entire 361-line working file with SHA-256 `824CD46C0908162B74CB8DF00DE811BCF736CCAFDB2A3FC88AF257A6DBE10648`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The delegation supplied the fixed candidate, review questions, Task context and adoption information about earlier inputs.
I received no earlier verdict on v7, proposer dialogue or author defense.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories and selectors withheld.
I then checked the applicable input decisions, earlier findings and source evidence.
This finding covers the intermediate Claim alone.

For each family fixed before sampling, the probability of any successful pair test before common division is exponentially small under the product reference law and tends to zero under the actual law.
The surviving set has actual mass at least \(1/2-o(1)\) and more than \(4^d\) elements eventually.
The choice of this set can depend on the family.

### The two laws of the block difference

The unconditioned digits of \(W\) have law \(\nu=(1,2,1)/4\) independently, and the return depends only on \(W\).
Centering the binary sums gives radius at most \(N\max(1,|\beta|)^{N-1}/2\) at each root \(\beta\).
Two sums in the same half-open cells of width one at real places and side \(1/\sqrt2\) at complex places have difference of absolute norm less than one, hence coincide by integrality.
The cell count with complex places counted twice is at most \((4N)^d e^{(N-1)\mu}\).
The affine change to signs preserves the count, so collision probability by Cauchy–Schwarz gives \(\mathcal R\le d\log(4N)+(N-1)\mu=o(N)\).

Conditioning costs exactly \(\mathcal R\) in relative entropy against \(\nu^{\otimes N}\).
Write \(c_j\) for the mean conditional cost of block \(X_j\) of length \(d\) given its predecessors, so \(\sum_j c_j=\mathcal R\).
At fixed \(k\), revealing \(X_k\) first in the adjacent pair given \(X_{<k-1}\) bounds the mean cost of \(X_{k-1}\) given the shared data by \(c_{k-1}+c_k\).
Each draw satisfies the full return equation, including the contribution of its free suffix.
Given the shared data, the two copies of \(X_{k-1}\) are independent with the same conditional law, doubling that cost against two fresh product blocks.
Averaging over the \(d-1\) choices counts each \(c_j\) at most four times including this doubling.
Reversal and subtraction send the reference pair to \(\rho^{\otimes d}\), since \(\nu\) convolved with its reflection gives \((1,4,6,4,1)/16\).
Contraction and the entropy bound for a binary event give
\[
 \sigma(E)\log(1/\rho^{\otimes d}(E))
 \le \mathsf D(\sigma\Vert\rho^{\otimes d})+\log 2
 \le 4\mathcal R/(d-1)+\log 2=o(d)
\]
for each nonempty event, as in (11).
At \(k=d-1\) the suffix is empty and the difference on the sole free block must vanish by the degree of \(P\).
The averaged estimate allows this atom.

### Integral coordinates and rational lines

Inversion fixes \(t\) and moves \(\alpha\), so the quadratic \(X^2-tX+1\) gives extension degree two.
The \(g\) distinct traces give the monic minimal polynomial \(S\).
Since \(\alpha\) is a unit, the quadratic relation and independence of \(1,\alpha\) over \(F_0\) give the two integral summands in v7.
Multiplication by \(\alpha^{1-g}\) and passage between their power bases and the original basis are unimodular.

Pairing \(w\) with \(\delta t^j\), where \(\delta=\alpha-\alpha^{-1}\), extracts the coefficient of degree \(g-1\) in \(T^j f_w\bmod S\) by interpolation.
Reversing the columns makes the coefficient pairing triangular with diagonal one, giving unique dual coordinates.
Using \(P'(\beta_i)=\beta_i^{g-1}\delta_i S'(t_i)\) and both extensions of each trace gives the reading in row \(j\) as the field trace to \(\mathbb Q\) of \(\alpha^{j+g}f_w(t)b(\alpha)/P'(\alpha)\).
The inverse root changes the sign of \(\delta_i\), producing the difference of the two powers in the reading.
The corresponding power pairing modulo \(P\) extracts the coefficient of degree \(d-1\) and is again unimodular.
Multiplying the recovered numerator by \(\alpha^{1-d}\) gives (3) after subtracting the readings of the two lifts.
Division by \(q\) scales the two coordinates by \(q^{-1}\) and their norm by \(q^{-2}\), preserving every tested direction.

For \(b\ne0\), its degree below \(d\) gives \(n_b\ne0\), and the norm of the unit power is one.
In the small output count of v6, C345 v1020 (4) applies at spacing one to each squarefree layer of fixed positive degree \(k\) and fixed positive leading coefficient.
With \(Z=d^{1/4}/\log d\) its logarithmic cost is \(O(Z^2\sqrt{k\log d})\).
Binary multiplicity layers have degree at most \(d/2^j\) and multiplicative measure at most \(Z\) by nonnegativity on integer factors.
Summation costs \(O(d/(\log d)^{3/2})\), and the degrees, leading coefficients, sign and content cost \(O((\log d)^2)\).
This includes constants, repeated factors, monomials and measure zero.

The lift has distinct leading degrees \(g-1+j\) on \(T^j\), so it is injective and has degree at most \(d-2\) on the stated domain.
Removing initial monomials preserves the test, so the count applies before removal.
Pulling back an output line in either presentation and dividing by \(v\) in \(F_0\) specifies at most one line for \(n_b\).
Bézout's identity for its primitive coefficient vector forces integral multiples for points in \(\mathbb Z[t]\).
Each line thus yields at most five residues, proving (5) uniformly even for a multiplier that vanishes or becomes a zero divisor modulo five.

### Rank and the auxiliary second moment

Reduction modulo five sends the five digits bijectively to the field, and the unimodular change preserves rank.
Completing the square by \(u=a+Tc/2,\ v=c/2\) is invertible over \(R\).
For \(L\) on \(R\), associativity makes the radical \(I_L\) of \(L(xy)\) an ideal.
Its inverse image is \((D_L)\) with \(D_L\mid\bar S\), so the induced pairing on \(\mathbb F_5[T]/(D_L)\) is nondegenerate of dimension \(h=\deg D_L\).
Writing \(J=T^2-4\), the second block has radical modulo \(I_L\) given by \(D_L\mid Jx\), equivalently \(D_L/\gcd(D_L,J)\mid x\).
The kernel has dimension \(\deg\gcd(D_L,J)\), even for repeated factors at \(2\) or \(-2\).
The two ranks add to \(2h-\deg\gcd(D_L,J)\), since two is invertible in \(\mathbb F_5\).
This also gives rank zero at \(L=0\) with \(D_L=1\).
Each \(L\) factors through this quotient because \(I_L\subseteq\ker L\), giving at most \(5^h\) choices per divisor.
For fixed degree cutoff \(a\), the logarithm of the divisor count is at most \(O_a(\log(2g))+g\log2/(a+1)\).
Taking \(g\) and then \(a\) to infinity gives the uniform subexponential factor.

The auxiliary density \(5\omega\) is positive, has constant Fourier coefficient one and two other coefficients \(49/200\), giving absolute sum \(M=149/100\).
Choose standard coordinate vectors in the original digit space whose images form a basis modulo the radical of the full quadratic form.
Their span maps isomorphically to the quotient and the restriction is nonsingular.
Fixing the complementary digits preserves a product law on these \(r_L\) digits and changes only the affine part of the phase.
For the squared modulus of the normalized sum, differencing at \(y\) leaves the linear term \(2x^{\mathsf T}Ay\) in \(x\).
Orthogonality forces \(y=0\) and gives \(5^{-r_L}\), including the one-point sum at rank zero.
Each density character shifts only the linear part, proving (7) by the triangle inequality.

Orthogonality over all functionals gives \(5^g\sum_z p(z)^2\) for the sum of squared Fourier magnitudes.
Since \(M/\sqrt5<1\), a divisor of degree \(h\) costs at most
\[
 5^h(M/\sqrt5)^{4h-4}=(M/\sqrt5)^{-4}(M^4/5)^h,
 \qquad M^4/5=492884401/500000000<1.
\]
This proves (8) without a reducedness assumption.
Cauchy–Schwarz on the residues in (5) now yields the factor \(|\mathcal D|^{1/2}5^{-g/2}\exp(o(d))\) in (9).

### Likelihood ratio and the strict margin

Under \(\rho\) the bounded log likelihood ratio has mean \(K\).
Its centered log moment generating function is \(O(s^2)\) near zero, so the upper tail above \(d(K+\varepsilon)\) costs \(e^{-c_\varepsilon d}\) for fixed \(\varepsilon>0\).
On the complement the density ratio is at most \(e^{d(K+\varepsilon)}\).
Using \(g=d/2\) in (9) gives precisely (10), with exponent \(-d\gamma/2+d\varepsilon+o(d)\) before the direction factor.

The absolute digit masses \(3/8,4/8,1/8\) give the powers \(3,4,1\) in \(e^{8K}\).
For \(\zeta=e^{2\pi\mathrm i/5}\), the two inverse-pair sums solve \(x^2+x-1=0\), with \(\zeta+\zeta^{-1}>0\).
The integer bounds \(2236^2=4999696<5000000<5004169=2237^2\) give \(u_1>115141/100000\) and \(u_2>241387/400000\).
I checked the weaker rational product and the last comparison exactly.
\[
 \left(\frac{149}{100}\right)^3
 \left(\frac{1151}{1000}\right)^4\frac{603}{1000}
 =\frac{3500881509272416824447}{10^{21}}>\frac72,
 \qquad
 \frac{(25/16)(7/2)}{(15/8)^3(5/4)^4(5/16)}
 =\frac{458752}{421875}.
\]
The cross product \(23\cdot458752-25\cdot421875=4421>0\) gives \(e^{4(\gamma-\log2)}>25/23\).
Thus \(4(\gamma-\log2)>\log(25/23)>2/25\).
A fixed deficit \(\delta>0\) in the rate along a further subsequence makes (10) exponentially small with \(\varepsilon=\delta/4\).
Equation (11) then forces actual probability tending to zero, proving the necessary bound (1).
An empty direction set cannot satisfy the positive probability hypothesis.

### Pairs and the surviving inputs

Distinct lifts give distinct \(f_w(t)\), so each difference acts invertibly on \(F_0\).
Taking the relative norm gives \(R_f(t)=f(t)^2 n_b\).
Reversing the pair negates both coordinates and preserves the norm, giving at most \(\binom{2^g}{2}<2^d\) directions with no newness condition on the difference.
At \(b=0\) all outputs vanish and fail the nonzero test.
With \(\varepsilon=1/200\) the second term of (10) for the norm event is at most \(\exp(-d/200+o(d))\).

For \(z=\alpha^{1-g}b(\alpha)\) and its image \(z'\) under \(\alpha\mapsto\alpha^{-1}\), the numerators \(\alpha z'-\alpha^{-1}z\) and \(z-z'\) over \(\delta\) give the two displayed lists in the monic basis \(V_j\).
For \(1\le j<g\), the pairs of indices \(g-j,g+j\) are disjoint within the first list, and \(g-1+j,g-1-j\) are disjoint within the second.
Undoing the lift and multiplication by \(f(t)\) leaves at most a line for each unweighted coordinate.
Its projection is zero or a line with at most nine points in the digit difference box, by projection onto any nonzero component in the line case.
Thus either list has at most \(2^d\exp(o(d))\) possible projected vectors on success for that coordinate.

Under the reference law the first \(g-1\) entries of each list separately are independent with masses \(\binom{8}{i}/256\) at \(i-4\).
The sum of the squared masses for one entry is \(\binom{16}{8}/256^2=12870/65536<1/4\).
The squared Cauchy–Schwarz bound for each event is at most \(4^g\exp(o(d))(12870/65536)^{g-1}\), exponentially small with an absolute rate.
A union bound over the two lists and the norm gives the first assertion of (4), and (11) gives the second.
This permits input-dependent pairs and presentations and needs no independence between the lists.

At \(H=d\) the common modulus and more than \(2^g\) distinct lifts in v5 are selected before resampling.
Combining (13) there with the final bound in the descent gives \(q^2\mathbb E(\|U_d(w)B/q\|_2^2\mid k)\le2\langle w,Q_dw\rangle\le(128/\pi)q^2\tau_d\) for each lift.
Averaging over \(k\) and a prescribed \(2^g\) members on the same input and applying Markov at twice the bound gives \(\sigma(\mathcal B_0)\ge1/2\).
Consequently a positive lower bound conditional on \(\mathcal B_0\) gives at least half that bound unconditionally.
Removing the pair event leaves mass at least \(1/2-o(1)\), uniformly over these subfamilies.
Equation (11) gives the surviving set reference mass at least \(\exp(-o(d))\).
For fixed \(\varepsilon>0\), the total reference mass of atoms heavier than \(e^{-d(h(\rho)-\varepsilon)}\) is exponentially small by the same centered exponential estimate applied to \(h(\rho)+\log\rho\).
Dividing the remaining mass by the cutoff and then decreasing \(\varepsilon\) proves the cardinality bound, since \(h(\rho)-\log4=\log(32/27)/8>0\).

### Limits and source evidence

The earlier rate \(h(\rho)-\tfrac12\log5\) lies below \(\log2\) by \(2^{13}<3^3 5^4\).
The stronger obstruction in v7 leaves open exceptional inputs, a family selected after the input, and tests after common polynomial division.
For strict records, \(e^\kappa\mu\le M(g)\) and \(\mu<M(d-1)\) give the strict test through degree \(g\) and the weak upper cutoff above \(g\) through degree \(d-1\), both requiring positive measure.
Both cutoffs are at most \(e\mu\) and hence eventually below \(B_d\).
Neither record selection nor the proposed upper bound in v5 (21) is a premise of (4).
The argument supplies no such upper bound and gives no verdict on the unrestricted Task.

I matched the preassessment bodies of C1001 v1, v2, v4, v5 and v6, C345 v1020, C933 v35 and C904 v321 to the digests in their selected reviews using LF and one final newline.
The v4 match uses the R2887 addendum, which leaves the trace calculation unchanged.
I checked the cited results at their actual interfaces and used existing review evidence for the earlier proofs beyond those checks.
I found the local source evidence adequate.
I accept Den09, arXiv v1, §1, pages 1–2 for total natural logarithmic measure including the leading coefficient, multiplicities and circle roots.
For the strict record context alone, Smy71, printed page 169, applies to the monic irreducible minimizer with a root other than zero or one and multiplicative measure eventually below the real root greater than one of \(X^3-X-1\).
I used the retained inspections without reauditing the external proofs.
C143 records the differencing argument in Soundararajan's Winter 2007 notes on page 15, and L462 gives the odd characteristic magnitude.
These are attribution and comparison only, since v7 proves the affine sum in every required dimension.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1001 v7 motivation](../../claims/Yin_C_G1001_v7.md#origin) | I checked the comparison with the earlier rate for pairs. |
| [Finding](#finding) | [C1001 v7 statement](../../claims/Yin_C_G1001_v7.md#statement) | I checked the hypotheses, experiment, direction quantifiers, two presentations and all assertions in (1)–(4). |
| [Finding](#finding) | [C1001 v7 rational lines](../../claims/Yin_C_G1001_v7.md#lines) | I checked the primitive pullback before reduction and the uniform residue count (5). |
| [Finding](#finding) | [C1001 v7 rank](../../claims/Yin_C_G1001_v7.md#rank) | I checked the radical, the quotient with multiplicities, (6) and the uniform divisor estimate. |
| [Finding](#finding) | [C1001 v7 second moment](../../claims/Yin_C_G1001_v7.md#sums) | I checked the coordinate restriction, affine sums, Fourier normalization and (7)–(9). |
| [Finding](#finding) | [C1001 v7 change of law](../../claims/Yin_C_G1001_v7.md#margin) | I verified (10), the exact strict margin, (11) and the subsequence argument. |
| [Finding](#finding) | [C1001 v7 pair norms](../../claims/Yin_C_G1001_v7.md#pairs) | I checked the recovered readings, scalar invariance and exponent for unordered pairs. |
| [Finding](#finding) | [C1001 v7 digit pairs](../../claims/Yin_C_G1001_v7.md#digits) | I checked both index lists, the projected counts and the collision probability under the reference law. |
| [Finding](#finding) | [C1001 v7 actual support](../../claims/Yin_C_G1001_v7.md#support) | I checked averaging on one input, conditioning, removal of exceptional inputs and the uniform entropy lower bound. |
| [Finding](#finding) | [C1001 v7 limits](../../claims/Yin_C_G1001_v7.md#limits) | I checked the two degree ranges, quantifier order and restriction to tests before common division. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the root formula in section 1 of arXiv v1 and invariance under monomial removal. |
| [Finding](#finding) | [C1001 v1 return](../../claims/Yin_C_G1001_v1.md#statement) | I matched (1) at word length equal to the square of the degree. |
| [Finding](#finding) | [C1001 v1 endpoints](../../claims/Yin_C_G1001_v1.md#endpoints) | I checked the collision lower bound and its logarithmic cost. |
| [Finding](#finding) | [C281 v1 support](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the half-open cells and the contribution of both complex embeddings. |
| [Finding](#finding) | [C1001 v5 experiment](../../claims/Yin_C_G1001_v5.md#statement) | I checked the length equal to the degree, the common lifts, the modulus and the conditional bound (3). |
| [Finding](#finding) | [C1001 v5 conditional moment](../../claims/Yin_C_G1001_v5.md#suffix) | I checked the return substitution and the factor two from conditional variance in (13). |
| [Finding](#finding) | [C1001 v5 trace bound](../../claims/Yin_C_G1001_v5.md#cost) | I checked the trace allowance in (15) for the term corresponding to length equal to the degree. |
| [Finding](#finding) | [C1001 v5 choice of lifts](../../claims/Yin_C_G1001_v5.md#selection) | I checked the two positive forms and the growth margin in (17) for the common family. |
| [Finding](#finding) | [C1001 v5 common modulus](../../claims/Yin_C_G1001_v5.md#descent) | I checked preservation of the ratio, distinctness in the selected group and the bound for each form. |
| [Finding](#finding) | [C1001 v5 integral readings](../../claims/Yin_C_G1001_v5.md#integral) | I checked the trace expression with the power of the unit in the numerator. |
| [Finding](#finding) | [C1001 v5 joint costs](../../claims/Yin_C_G1001_v5.md#entropy) | I checked binary comparison (18) and the reversed conditional costs in (19). |
| [Finding](#finding) | [C1001 v5 reversed difference](../../claims/Yin_C_G1001_v5.md#inputs) | I checked the product reference law and the factor four in (20). |
| [Finding](#finding) | [C1001 v5 proposed bound](../../claims/Yin_C_G1001_v5.md#limits) | I checked the scope of the open sufficient estimate (21). |
| [Finding](#finding) | [C1001 v6 conventions](../../claims/Yin_C_G1001_v6.md#statement) | I matched (1)–(3), the common event and the primitive small output test. |
| [Finding](#finding) | [C1001 v6 recovery](../../claims/Yin_C_G1001_v6.md#order) | I checked the two integral bases, inverse trace map, relative norm and lift. |
| [Finding](#finding) | [C1001 v6 small directions](../../claims/Yin_C_G1001_v6.md#count) | I checked (7) with repetitions, constants and unrestricted exterior roots. |
| [Finding](#finding) | [C1001 v6 rational pullback](../../claims/Yin_C_G1001_v6.md#directions) | I checked division over the trace field before taking residues in (10). |
| [Finding](#finding) | [C1001 v6 coefficient lists](../../claims/Yin_C_G1001_v6.md#divisors) | I checked the recurrence and the signs and end indices in (11). |
| [Finding](#finding) | [C1001 v6 mass and size](../../claims/Yin_C_G1001_v6.md#law) | I checked (12)–(13) for any event of uniformly positive actual mass. |
| [Finding](#finding) | [C1001 v6 earlier bound](../../claims/Yin_C_G1001_v6.md#pairs) | I checked the exponent in (14) and its comparison with the unordered pair count. |
| [Finding](#finding) | [C1001 v6 degree comparison](../../claims/Yin_C_G1001_v6.md#limits) | I checked the positive measure tests at the earlier minima. |
| [Finding](#finding) | [C1001 v2 traces](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked the degree and distinctness of the trace embeddings. |
| [Finding](#finding) | [C1001 v2 dual coordinates](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked interpolation and uniqueness of the integral polynomial in (6). |
| [Finding](#finding) | [C1001 v4 power pairing](../../claims/Yin_C_G1001_v4.md#trace) | I checked the two extensions in (8) and the reversed triangular matrix. |
| [Finding](#finding) | [C345 v1020 counting input](../../claims/Yin_C_G0345_v1020.md#statement) | I checked (2)–(4) with coefficient modulus one in each squarefree layer. |
| [Finding](#finding) | [C143 v1 attribution](../../claims/Yin_C_G0143_v1.md#projection-jump-source-and-contribution-boundary) | I checked the recorded locator for the quadratic sum argument in Sou07. |
| [Finding](#finding) | [L462 v8 comparison](../../ledger/Yin_L_G0462_v8.md#odd-prime-count) | I checked the odd characteristic magnitude in the calculation following (5). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the strict drop in (9) over all integer competitors. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold and the excluded roots for the record context. |
| [Finding](#finding) | [C904 v321 selection](../../claims/Yin_C_G0904_v321.md#statement) | I checked the cap and the earlier minimum through half the degree in (1). |
| [Finding](#finding) | [C904 v321 existence](../../claims/Yin_C_G0904_v321.md#comparison) | I checked summability along the descent in degree for the contextual selection. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted objective solely to delimit this intermediate review. |
| [Finding](#finding) | [R2876](Yin_R_G2876_v1.md#finding) | I checked the reviewed endpoint estimate for C1001 v1. |
| [Finding](#finding) | [R2877](Yin_R_G2877_v1.md#finding) | I matched the reviewed trace and dual coordinates in C1001 v2. |
| [Finding](#finding) | [R2887](Yin_R_G2887_v1.md#finding) | I matched the reviewed power pairing in C1001 v4. |
| [Finding](#finding) | [R2887 addendum](Yin_R_G2887_v1.md#addendum-on-the-lift-condition) | I checked the digest and scope of the change to the final application. |
| [Finding](#finding) | [R2896](Yin_R_G2896_v1.md#finding) | I checked coverage of the common family, conditional moments and resampling costs in C1001 v5. |
| [Finding](#finding) | [R2905](Yin_R_G2905_v1.md#finding) | I checked coverage of recovery, the small output count and the probability interfaces in C1001 v6. |
| [Finding](#finding) | [R2509](Yin_R_G2509_v1.md#finding) | I checked the support for the squarefree count in C345 v1020. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of strict records in C933 v35. |
| [Finding](#finding) | [R2890](Yin_R_G2890_v1.md#finding) | I checked coverage of the earlier degree selection in C904 v321. |
