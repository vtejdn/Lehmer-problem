---
author: Yin
---

# Common cyclotomic factors in Gram determinants and weighted quotient estimates

<a id="finding"></a>
## Independent review of C933 v223

At 2026-12-30T01:00 UTC I found the full statement and argument of [C933 v223](../../claims/Yin_C_G0933_v223.md#statement) supported, including (1)–(9).
I checked the 16,357-byte candidate at SHA-256 `A2AE617EED9B17BD2BF2672BC5EA60F60C9159A2EBF57274F78919D29E2EE4A3`.
Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair.
I formed and reported my first findings from the candidate before consulting prior findings, decisions, sources or research context.
I then checked the relevant mathematical passages, their selected decisions and review evidence, and the sources at the scopes below.
No proposer discussion or defense entered the review.

### Polynomials, degrees and lengths

On a shrinking sequence of strict records, the measure eventually lies below both \(\log 2\) and Smyth's strict threshold \(\log\theta_0\).
A zero root or a proper factor of positive measure would contradict the strict degree drop, and the extreme coefficients have modulus one by the root formula.
Smyth's theorem applies to a nonzero algebraic integer distinct from one and gives positive reciprocity.
For \(L=\mathbb Q(\alpha^j)\) and \(\eta=\mathrm N_{\mathbb Q(\alpha)/L}\alpha\), every extension of a given embedding \(\iota\) of \(L\) sends \(\alpha\) to a number of the same modulus.
Thus \(\log^+|\iota(\eta)|=\sum_{\sigma\mid\iota}\log^+|\sigma(\alpha)|\).
The minimal polynomial of \(\eta\) has positive total measure \(\mu/[L:\mathbb Q(\eta)]\), excluding a proper subfield by the same strict drop.
The thresholds work for all \(j\ge1\) at once.

For every input in the finite assertions, full degree makes the powered conjugates distinct and their monic polynomial irreducible of measure \(j\mu\).
These positive measures distinguish the irreducibles and exclude torsion roots.
The cyclotomic product contributes zero measure and has constant term of modulus one, so \(\lambda=a\mu\) and \(D\ge ad\) with no parity requirement on \(D\).
For a monic modulus \(Q\), writing the remainder matrix as \([I\ C_0]\) factors the shift columns into the vertical stack of \(-C_0,I\) times a unit triangular matrix.
The two Gram determinants agree by block elimination.
The successive determinant ratio minimizes the squared coefficient norm of \(QW\) over monic \(W\) of the required degree.
The logarithmic mean bounds this ratio below by \(\exp(2m(Q))\), giving the required monotonicity from the empty shift determinant.

### Shared rows and powered roots

For (5) monicity makes the changes to the bases adapted to \(G\) have determinant one.
The common top block is exactly \(Z\), since all the other basis vectors vanish modulo \(G\).
Its Gram matrix is invertible when it has rows.
Projecting both remaining blocks off \(Z\) gives the two individual determinants divided by \(D_s(G)\).
In the joint stack, projecting the second residual block further off the first can only decrease its Gram form in positive semidefinite order.
This gives \(\mathcal D(W)D_s(G)\le D_s(A)D_s(Q)\).

For attribution I checked [Friedland and Gaubert, arXiv:1007.3478v4, p. 2, (1.1)](https://arxiv.org/pdf/1007.3478#page=2) against the [same edition in HTML](https://arxiv.org/html/1007.3478v4).
This is multiplicative submodularity of principal minors for the Hermitian positive semidefinite matrix \(WW^*\), with the two sets of rows overlapping in \(Z\).
The projection argument proves this instance directly.
I used the source only to identify the inequality and made no priority claim.

All rows factor through the least common multiple of degree \(g+\deg A_1+\deg Q_1\).
In adapted input coordinates the square factor passes the first \(g\) coefficients unchanged and sends the quotient by \(G\) to its two remainders.
The monic basis ending in shifts of \(A_1\) reduces the latter determinant to multiplication by \(A_1\) modulo \(Q_1\).
Partial products of successive linear factors triangularize multiplication by \(X\) even at repeated roots.
The determinant therefore has absolute value \(\lvert\operatorname{Res}(A_1,Q_1)\rvert\), which is squared in the Gram determinant.
This also checks divisibility of either modulus by the other, coprime moduli, unit moduli and \(s=\deg U\), with all empty determinants equal to one.

At each nonzero root the derivative of \(X^p\) is nonzero.
The vanishing conditions in one fiber thus impose the largest multiplicity there, giving (6) for every positive integer \(p\) and multiplicity three in the example.
The maxima are invariant under Galois conjugation, and the powered roots are integral, so the resulting monic polynomial is integral.
No nontorsion root merges with the cyclotomic part.
A nontrivial relation among the first \(r\) substituted columns would give a nonzero multiple of \(T_p\) of degree below \(r\).
Hence some integral minor of order \(r\) has absolute value at least one.
Reduction selects precisely the \(N\) columns ending at index \(t_p-1\).
Restoring the other columns on the selected rows adds a positive semidefinite form.
Since \(J\ge I_D\), minimizing its quadratic form over those rows' coordinates bounds the complementary Schur form below by the identity.
This proves (7) also when \(r=D\) or when several cyclotomic factors coalesce.

### Accumulated determinants and sampling

At stage \(j\) the least common multiple has degree at most \((k+j)D\), so (5) applies at \(N\).
Only torsion factors enter the gcd, leaving the two coprime integral quotients with the indicated powers \(ak,a\) of \(P,P_{p_j}\).
Frobenius on the elementary symmetric functions at initial exponent one gives \(P_p\equiv P\bmod p\), including \(p=2\).
Consequently the base resultant is \(p^d\) times a nonzero integer.
Each other resultant factor has absolute value at least one.
Squaring and multiplying gives \(2a^2dk\theta\) in the logarithm.
The intermediate least common multiples telescope, leaving the final determinant and every common determinant on the left of (8).
Their identity columns permit discarding them even when a gcd is one.

I checked the extension of v178 (6)–(8) from its irreducible input to \(T\).
The Fourier transform of the \(v=N-kD=k\ell\) shifts gives the squared minors with factor \(N^{-v}\).
Full shift rank ensures a positive maximizing summand even when some sampled values vanish.
One point per consecutive group selects a point with probability \(1/k\) and a cross-group pair with probability \(1/k^2\).
The shorter evaluation rows have norm at most \(\sqrt{D+\ell}\) on the orthonormal shift basis.
The omitted within-group squared distances cost at most \(v(k-1)\log(2\pi/\ell)\) in logarithms by the sum of angular spans.
Together with \(N^{-v}\binom Nv\le1/v!\), these give exactly the displayed error before the factorial bound.
Substitution of \(v=k\ell\) cancels the logarithms of \(\ell\) and leaves \(D(k^2+S)e_k\).
All lengths are integers for even \(k\ge2\), and \(D+\ell,t_p\le H\).
After division by \(D\), the short determinant contributes \(2\lambda k^2\ell/D=\lambda k^3\) in addition to the excess.
Each remaining measure cost is at most \(2\lambda p(k+S)\), proving (1).

### Even powers and the weight

Shifting the Laurent numerator preserves the absolute product since \(\lvert T(0)\rvert=1\).
Coprimality makes the shifted integral resultant nonzero and \(R\ge0\), including at span zero.
Even \(h\) makes \(T^h\) real monic reciprocal with constant term one, including odd multiplicities at either fixed point of inversion.
For fixed \(k\), replacing \((D,a)\) by \((hD,ha)\) preserves \(K,B,e_k\) and multiplies \(\rho,\lambda,L_k,H\) by \(h\).
This gives (9) with an error independent of \(h\).

The density theorem of v180 allows repeated roots and unit circle roots.
Its degree, span, determinant length and parameter are \(hD,hn,hH,xhD\), respectively.
The absolute product for \(F^h\) has logarithm \(h^2DR\), so its normalized contribution is \(hR\).
The two restrictions on \(x\) give both required parameter bounds and the exact nonnegative coefficient \(b\), including equality.
Division by \(h\) therefore gives the lower bound for \(\int\phi_h\log|Y|\,d\nu\) with loss \(be_k/h\).

For finite \(E\) the integrand \(w|Y|^2\) is positive almost everywhere and its logarithm is integrable against each density by the finite loss and integrability of the two polynomial logarithms.
Concavity under the probability density and its bound \(4(1+x)\) charge at most \(\log(4(1+x)E)\) for the weighted logarithm and \(4(1+x)\delta\) for the loss.
Taking \(h\to\infty\) through even integers at fixed data removes the scalar error before any other limit.
This proves (2) without a limit of densities or a higher moment assumption.
Infinite \(E\) satisfies the lower bound directly.

### Constants, comparisons and limits

At modulus one the prime count with error exponent greater than one gives \(p_S\sim S\log S\).
Partial summation gives \(\theta\sim p_S\) and \(\Pi\sim p_S^2/(2\log p_S)\), hence \(B\sim k^4\log k/2\).
Since \(K\mu\to0\) and \(K\mu k^3\to c>0\), one has \(k\to\infty\).
Dividing by \(\rho\tau\) gives the three contributions \(4/3,0,-c/6\) in (3).
The error \(O(k)\) is relatively negligible for bounded \(K\) uniformly in \(a\ge1\), giving the stated consequence at \(c=2\).

At \(n=O(D)\), \(x=5B\) is eventually admissible and \(b\to1/2\).
The span loss divided by \(\rho\tau\) tends to zero, while \(2(1+5B)\delta/(\rho\tau)\le5Mc+o(1)\).
The remaining coefficient for half the logarithm is at least \(2/3-c(1+60M)/12-o(1)=7/12-o(1)\) at the specified \(c\), including \(M=0\).
Doubling proves (4) for varying \(K\), retaining the logarithm whose relative size is \(O(K/(ak))\).
For bounded \(K\), \(k\sim(c/(K\mu))^{1/3}\) and \(\log k\sim\log(1/\mu)/3\), giving the stated positive lower scale.
A bound \(\delta=O(\mu)\) suffices since \(a\ge1\).

The v178 determinant estimate and v180 (10) concern the single irreducible input at controlled spans on the shrinking sequence.
C986 v31 allows arbitrary spans under its pole and power restrictions.
C986 v39 permits other nontorsion factors and sparse corrections under its own measure, loss and support bounds.
Both C986 statements serve only for comparison.
The density bound grows with \(x\), so the argument does not give a comparable unweighted mean of \(\log^+|Y|\).
No smaller compatible construction or Task completion follows.

### Evidence and its limits

The relevant decisions for v35, v178, v180, C911 v1 and both C986 comparisons select proved results.
The pre-assessment bodies through one final newline agree with the digests in R1890, R2303, R2305, R2751 and R2764 for their respective inputs.
I checked the Frobenius step directly as well as its coverage in R1126.
I used the independent coverage of v180 (1), (2) and (6) in R2305 for the density theorem.
Its conditional treatment of the later arithmetic consequences is consistent with the separate v178 review in R2303.
The subsequent Kra99 source note resolves the attribution of the geometric determinant mentioned in R2305.

I reused the recorded inspections of Den09, JT26, Smy71 and Ked07 at the indicated passages without reopening those original papers.
The height qualification in Den09 is irrelevant to total logarithmic measure.
I found no unresolved mathematical premise or outstanding source identification at the checked scope.
I did not re-audit the complete proofs of the earlier Claims, the external theorems or the development history.
This finding concerns the intermediate Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Earlier estimates](../../claims/Yin_C_G0933_v223.md#origin) | Scope of the single-factor comparison and the new common-root and degree-loss issues. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G0933_v223.md#statement) | All hypotheses, normalizations, lengths, Laurent data and quantifiers in (1) and (2). |
| [Finding](#finding) | [Asymptotic assertions](../../claims/Yin_C_G0933_v223.md#growth) | The fixed positive limit, variable multiplicities and degree ratios, and the loss and span restrictions in (3) and (4). |
| [Finding](#finding) | [Common rows](../../claims/Yin_C_G0933_v223.md#gcd) | Both basis changes, projections, quotient determinant and all empty blocks in (5). |
| [Finding](#finding) | [Root images](../../claims/Yin_C_G0933_v223.md#images) | Maximum multiplicities, integrality, full minor and complementary determinant in (6) and (7). |
| [Finding](#finding) | [Successive moduli](../../claims/Yin_C_G0933_v223.md#stack) | Coprime quotients, resultant powers, telescoping in (8), sampling and the full error in (1). |
| [Finding](#finding) | [Weighted transfer](../../claims/Yin_C_G0933_v223.md#weight) | Even powers in (9), nonnegative coefficient, common density bound and scalar limit for (2). |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0933_v223.md#constants) | Prime scales, both coefficient calculations and the residual logarithm. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v223.md#scope) | Reduced denominator, weighted moment, comparison ranges and the remaining construction. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Strictness in (9), reciprocal tail and norm descent at every exponent. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at initial exponent one for every prime. |
| [Finding](#finding) | [Irreducible case](../../claims/Yin_C_G0933_v178.md#statement) | Single-factor hypotheses and first bound in (A) at the controlled length. |
| [Finding](#finding) | [Power and Gram formulas](../../claims/Yin_C_G0933_v178.md#inputs) | Distinct conjugates, total measure, shift identity and monotonicity for monic moduli. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v178.md#sample) | Extension of (6)–(8) and the explicit factorial error to repeated roots and arbitrary degree. |
| [Finding](#finding) | [Prime scales](../../claims/Yin_C_G0933_v178.md#primes) | All three asymptotics in (9) with the specified prime count. |
| [Finding](#finding) | [Density theorem](../../claims/Yin_C_G0933_v180.md#statement) | Repeated and circle roots, the same density in (1)–(2) and the single Laurent input. |
| [Finding](#finding) | [Density penalty](../../claims/Yin_C_G0933_v180.md#weights) | Factor five from the stationarity and weighted square estimates. |
| [Finding](#finding) | [Interior determinant](../../claims/Yin_C_G0933_v180.md#series) | Geometric determinant bound and continuity at repetitions. |
| [Finding](#finding) | [Shift comparison](../../claims/Yin_C_G0933_v180.md#finite) | Normalization and upper and lower bounds for the finite excess. |
| [Finding](#finding) | [Logarithmic transfer](../../claims/Yin_C_G0933_v180.md#transfer) | Equations (2) and (6) with rescaled span, degree, parameter and length. |
| [Finding](#finding) | [Single denominator](../../claims/Yin_C_G0933_v180.md#records) | Comparison with (10) at controlled span on shrinking records. |
| [Finding](#finding) | [Weighted comparison](../../claims/Yin_C_G0986_v31.md#statement) | Unrestricted degrees and the power, pole and record qualifications only. |
| [Finding](#finding) | [Multiple factors](../../claims/Yin_C_G0986_v39.md#statement) | General denominator, loss and sparse correction ranges in (1) only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, pages 1–2 of arXiv v1, Haar probability, total root formula and logarithmic integrability. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 of arXiv v1, monic absolute resultant with multiplicities. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169, strict multiplicative threshold and positive reciprocity. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded proof scope and inapplicable constant endpoint. |
| [Finding](#finding) | [Kedlaya prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, page 3 at modulus one, statement scope. |
| [Finding](#finding) | [Cauchy determinant](../literature/Kra99/readme.md#cauchy) | Attribution of the geometric determinant in v180 via arXiv v3, page 6, (2.7). |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction and its coverage. |
| [Finding](#finding) | [Congruence decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of the full power congruence. |
| [Finding](#finding) | [Gram decision](../../claims/Yin_C_G0933_v178.md#decision-finite-prime-determinants) | Status and selection of the arithmetic and sampling arguments. |
| [Finding](#finding) | [Density decision](../../claims/Yin_C_G0933_v180.md#decision-common-quotient-density) | Status, independent coverage of the transfer and arithmetic inputs. |
| [Finding](#finding) | [Weighted decision](../../claims/Yin_C_G0986_v31.md#decision-sections) | Selected comparison statement and review. |
| [Finding](#finding) | [Multiple-factor decision](../../claims/Yin_C_G0986_v39.md#decision-loss) | Selected comparison statement and review. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Record descent and strictness at the matching revision. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Coverage of the digit argument including valuation zero. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | Matching revision and independent coverage of the power, sampling and prime estimates. |
| [Finding](#finding) | [R2305](Yin_R_G2305_v1.md#finding) | Matching revision, independent density and transfer checks, and limits of the conditional arithmetic review. |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | Revision and statement coverage of the weighted comparison. |
| [Finding](#finding) | [R2764](Yin_R_G2764_v1.md#finding) | Revision and statement coverage including the loss restriction. |
| [Finding](#finding) | [Finite test](../../strategies/Yin_S_G0034.md#volumes) | Motivating heading only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity of the cited decision only. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) | Original unrestricted domain and total measure only. |
