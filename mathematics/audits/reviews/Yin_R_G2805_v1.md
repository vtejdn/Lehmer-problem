---
author: Yin
---

# Surviving resultants for several positive-measure factors

<a id="finding"></a>
## Independent review of C933 v224

At 2026-12-30T01:22 UTC I found the full mathematical argument of [C933 v224](../../claims/Yin_C_G0933_v224.md#statement) supported, including (1)–(8) and the stated sufficient conditions.
I checked the 13,957-byte candidate at SHA-256 `758BB2EA7B97CC80282FDAE0FB3F01D09CDE9656DC9DF062E054D3CA3F330C01`.
Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair.
I formed and reported my initial findings from the candidate before reading the cited arguments, their assessments, earlier findings or source records.
I received no development discussion or author defense.
I checked the mathematical comparison in the opening section and excluded the strategy, authorization history and Task completion from the review.

### The two orders in the resultant

Every monic irreducible factor of \(T\) has integral coefficients and constant term of modulus one.
For a fixed \(P_i\) each embedding of the power field extends in \(r_{i,p}\) ways, so the full list of powers has polynomial \(P_{i,p}^{r_{i,p}}\).
Its total logarithmic measure is \(p\mu_i\), giving the height ratio \(p\) even after a drop in degree.
This excludes \(P_i=P_{i,p}\).
Frobenius on the elementary symmetric functions gives \(P_{i,p}^{r_{i,p}}\equiv P_i\bmod p\), including at \(p=2\).
Evaluating the difference divided by \(p\) at the \(d_i\) original roots gives a nonzero integer product and proves \(\log|\operatorname{Res}(P_i,P_{i,p})|\ge d_i\log p/r_{i,p}\).

For the left quotient by \(G_p\), the order at \(P_i\) is at least \((ka_i-b_{i,p})_+\).
For the right quotient the order at \(P_{i,p}\) is at least \((a_i-c_{i,p})_+\), since the maximum in every such fiber is at least \(a_i\).
These bounds remain valid when one of the indicated factors disappears.
At a fixed prime all ordered pairs have distinct first entries, so a shared second entry contributes its full order in each of the different resultant factors.
The remaining factors have absolute resultant at least one by coprimality and integrality.
Multiplying both order bounds and the logarithmic lower bound, then summing, gives (7) with \(D\rho_i=a_i^2d_i\).
Every normalized summand lies between zero and one before weighting by \((\log p)/\theta\), giving \(0\le\rho_*\le\rho\).
For the single positive-measure factor of v223 the degree is preserved and all the relevant \(b,c\) vanish, recovering its contribution.

### The determinant comparison

Since the derivative of \(X^p\) is nonzero at every root of \(T\), divisibility of \(f(X^p)\) by \(T\) is equivalent to divisibility of \(f\) by the maximum multiplicity image.
Galois invariance and integrality of the roots give an integral monic image.
The substitution matrix on powers below its degree has full column rank by this equivalence and has an integral maximal minor of absolute value at least one.
On the corresponding rows, restoring the missing columns up to index \(p(N-1)\) increases the Gram form.
The full form dominates the identity, so minimizing over the selected coordinates shows the complementary Schur form also dominates the identity.
This proves the rectangular bound regardless of the factors losing degree.

At each step the least common multiple has degree at most \(D(k+S)=N\).
In v223 (5), projection off the common rows leaves the product of two residual Gram determinants as an upper bound for the joint residual determinant.
The adapted monic bases leave the common block unchanged and reduce the other square determinant to multiplication by one quotient modulo the other.
The determinant agrees up to sign with the residual resultant, also for repeated roots by triangularization and for a unit quotient by the empty determinant convention.
After squaring, multiplying over primes and cancelling, the determinants of the last modulus and all common divisors are at least one by the identity blocks in the remainder matrices.

For \(\ell=Dk/2\) and \(v=DS=k\ell\), Fourier expansion of the \(v\) shifts of \(T^k\) has a positive maximal summand by full rank.
Selecting one point per consecutive group gives probabilities \(1/k\) for each point and \(1/k^2\) for each pair in different groups.
The evaluation row bound \(\sqrt{D+\ell}\), the sum of angular spans at most \(2\pi\) and the factor \(1/v!\) give the error
\[
 vk\log(D+\ell)+v(k-1)\log(2\pi/\ell)-\log(v!)\le D(k^2+S)e_k.
\]
This needs no root separation and \(\ell\) is integral even for odd \(D\).
The shift and remainder determinants agree by triangular elimination, and each successive shift ratio is at least \(e^{2\lambda}\) by the logarithmic mean applied to \(T\) times a monic polynomial.
Thus the excesses at lengths \(D+\ell\) and \(p(N-1)+1\) are bounded above by \(\gamma_H(T)\).
After division by \(D\), their linear terms cost \(\lambda k^3\) and at most \(2\lambda(k+S)\Pi\), respectively, proving (1).

### Symmetry and the weighted integral

For a fixed choice of \(k,x\) and selected factors, multiplication of orders by any positive even \(h\) commutes with the fiber maxima, gcd and lcm.
It preserves the losses and multiplies \(L_k\) by \(h\) while \(e_k\) stays fixed.
Inversion symmetry makes \(T^h\) reciprocal with constant term one, including odd multiplicities at either fixed point before powering.
Shifting \(F\) by a monomial preserves the absolute root product, which is a positive integer by coprimality and monicity.
For \(F^h,T^h\) its logarithm is \(h^2DR\), the span is \(hn\) and the denominator degree is \(hD\).

In v180 take \(s=hH\), \(t=xhD\) and a single numerator of weight one.
Both thresholds hold and eliminating \(\sigma\) from (1)–(2) there gives coefficient \(b_x\ge0\), including the zero endpoint.
Division by \(h\) leaves the same density bound \(4(1+x)\) and error \(b_x e_k/h\).
Taking the supremum before the scalar limit proves (2) without any convergence assumption on the densities.
The nonzero rational function has only finite-order zeros and poles, so \(\log|Y|\) is absolutely integrable against every bounded density.
The same holds for \(\log w\) by finiteness of \(\delta\).
For finite \(E\), concavity bounds the mean of \(\log(w|Y|^2)\) above by \(\log(4(1+x)E)\), and the mean of \(-\log w\) costs at most \(4(1+x)\delta\).
This proves (3) after taking the supremum and includes span zero.
Infinite \(E\) gives the inequality directly.

### The loss at each selected factor

Fix \(i\) with full degree at all indicated primes.
Each positive \(b_{i,p}\) or \(c_{i,p}\) has a witness attaining the relevant maximum, even in a tie.
Since \(h(Q_q)=q h(Q)\), the equations \(Q_p=P_i\), \(Q=P_{i,p}\) and \(Q_q=P_{i,p}\) for primes \(q<p\) give height ratios \(1/p,p,p/q\), respectively.
These reduced fractions determine the case and all its indices.
Thus the witnesses for this \(i\) are distinct positive-measure factors other than \(P_i\), of degree at least \(d_i\) because each image has that degree.
No distinctness across different \(i\) is needed.
At most \(J-1\) primes lose anything.
Alternatively \(1-(1-u)_+(1-v)_+\le u+v\) for nonnegative \(u,v\) bounds the total unweighted loss by \(k\sum_Q u_Q/a_i\le kK_i\).
The largest prime weight gives (4).

The strict minimum in v35 (9) includes all unit competitors through degree \(d_i\).
For an \(l\)-th root of a root of \(P_i\), relative degree \(e<l\) would give a relative norm that is an algebraic unit of positive measure at most \(e\mu_i/l\) in the original field, contradicting minimality.
Thus \(P_i(X^l)\) is irreducible for every \(l\ge1\).
This forces each witness for \(b_{i,p}>0\) to have measure \(\mu_i\).
For \(c_{i,p}>0\) the case \(q=1\) costs \(p\mu_i\) per copy.
When \(\beta^q=\alpha^p\) with \(q<p\) prime, full degree at \(p\) puts \(\alpha\) in \(\mathbb Q(\beta)\).
The roots are nonzero, so Bézout's identity gives a \(q\)-th root of \(\alpha\) in that field even with negative exponents.
Its degree \(qd_i\) exhausts the degree of \(P_{i,p}(X^q)\), forcing equality with the witness polynomial.
Substitution preserves total measure and the cost is again \(p\mu_i\).
The distinct witnesses therefore give \(\mu_i\sum_p b_{i,p}\le\lambda\) and \(\mu_i\sum_p p c_{i,p}\le k\lambda\), allowing the factor \(k\) from \(T^k\).
Charging the full weight through any real \(y\ge1\) and using \(1/p\le1/y\) above it proves (5), including empty ranges.

### Uniformity and limiting constants

The prime count at modulus one and partial summation give \(\theta\sim p_S\sim k^2\log k\), \(\Pi\sim k^4\log k/4\) and total logarithmic weight \(O(k^2)\) through \(k^2\).
Thus (4) gives \(O(\min(J-1,kK_i)/k^2)\) and (5) with \(y=k^2\) gives \(O(1/\log k+M_i/k^3)\).
The constants are independent of \(i,T\), so the three stated hypotheses suffice even for growing lists by averaging with weights \(\rho_i/\rho\).

For (6) only the weighted survival limit is needed in addition to the stated scale, span and weight assumptions.
With \(c=(1+60M)^{-1}\), the scale forces \(k\to\infty\) and yields \(L_k/(\rho k\log k)\to4/3-c/6\).
Since \(B\sim k^4\log k/2\), \(x=5B\) is eventually admissible and \(b_x\to1/2\).
In units of \(\rho k\log k\) the span cost tends to zero and the weight cost in (3) is at most \(5Mc+o(1)\).
Doubling gives \(4/3-c/6-10Mc=7/6\), including \(M=0\).
The logarithm left over is \(O(\log k)\), hence negligible under \(\rho k\to\infty\).
These estimates alone establish neither a small quotient norm nor a uniform positive lower bound for \(\lambda\).

### Evidence and limits

All cited mathematical Claim inputs have selected proved decisions at the relevant scopes.
I matched the pre-assessment texts of v223, v197, v180, v178 and v35 to the digests in their respective independent findings.
I used the existing review of the displacement and Poisson estimates underlying v180 at the stated scope and checked the transfer to the present powers.
I checked the general norm argument of C345 v574 directly, independently of its examples.
I did not re-audit the unrelated conclusions of the earlier Claims or the full chain of their supporting results.

The retained source inspections support the one-variable measure convention, resultant normalization and prime estimate used here.
The recorded principal minor and Cauchy determinant references identify steps proved locally, including the attribution subsequently supplied for v180.
I found no unresolved source issue for these uses.
I used the recorded editions and inspections without rereading the original publications or reviewing their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0933_v224.md#origin) | Change from cyclotomic extra factors to arbitrary algebraic units and the retained common rows. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_G0933_v224.md#statement) | All hypotheses, normalizations, selections and quantifiers in (1)–(3). |
| [Finding](#finding) | [Loss estimates](../../claims/Yin_C_G0933_v224.md#loss) | Full-degree and record conditions, all cutoffs, three sufficient conditions and the separate assumptions in (6). |
| [Finding](#finding) | [Residual orders](../../claims/Yin_C_G0933_v224.md#residual) | Degree loss, both quotient multiplicities, shared images, (7), telescoping and sampling for (1). |
| [Finding](#finding) | [Densities](../../claims/Yin_C_G0933_v224.md#density) | Even powers, normalized resultant, admissibility, limit and the weighted inequality. |
| [Finding](#finding) | [Coincidences](../../claims/Yin_C_G0933_v224.md#incidence) | Maximal witnesses, distinct ratios in (8) for fixed \(i\) and both costs in (4). |
| [Finding](#finding) | [Record witnesses](../../claims/Yin_C_G0933_v224.md#records) | Irreducible substitutions, the two prime exponents and multiplicity charges for (5). |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0933_v224.md#growth) | Uniform weighted limit, coefficient in (6), remaining logarithm and scope of the conclusion. |
| [Finding](#finding) | [C933 v223 estimates](../../claims/Yin_C_G0933_v223.md#statement) | Single-factor hypotheses, determinant normalization, lengths and finite error. |
| [Finding](#finding) | [Common rows](../../claims/Yin_C_G0933_v223.md#gcd) | General monic inequality (5), quotient resultant and empty blocks. |
| [Finding](#finding) | [Images](../../claims/Yin_C_G0933_v223.md#images) | Maximum rule, integrality, rank and Schur comparison in (6)–(7) for arbitrary nonzero roots. |
| [Finding](#finding) | [Successive moduli](../../claims/Yin_C_G0933_v223.md#stack) | Cancellation, determinant lengths and error after replacing the arithmetic lower bound. |
| [Finding](#finding) | [Powers and weight](../../claims/Yin_C_G0933_v223.md#weight) | Scaling of span and resultant, density and concavity. |
| [Finding](#finding) | [C933 v197 assumptions](../../claims/Yin_C_G0933_v197.md#statement) | Positive-measure irreducible monic units with unrestricted power degrees. |
| [Finding](#finding) | [Power fields](../../claims/Yin_C_G0933_v197.md#powers) | Extension multiplicities and total measure for every positive exponent. |
| [Finding](#finding) | [Resultant floor](../../claims/Yin_C_G0933_v197.md#arithmetic) | Equation (3) with the full power multiplicity. |
| [Finding](#finding) | [Frobenius](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) at initial exponent one. |
| [Finding](#finding) | [C933 v180 density](../../claims/Yin_C_G0933_v180.md#statement) | Equations (1)–(2) for repeated and circle roots and one Laurent numerator. |
| [Finding](#finding) | [Displacements](../../claims/Yin_C_G0933_v180.md#weights) | Factor five in (1), including zero total displacement. |
| [Finding](#finding) | [Interior determinant](../../claims/Yin_C_G0933_v180.md#series) | Inequality (5) with the continuity argument for repeated points. |
| [Finding](#finding) | [Shift comparison](../../claims/Yin_C_G0933_v180.md#finite) | Normalization and the linear displacement cost in (1). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v180.md#transfer) | Equation (6) with rescaled degree, length, span and parameter. |
| [Finding](#finding) | [C933 v178 Gram identities](../../claims/Yin_C_G0933_v178.md#inputs) | Monic shift and remainder identity and nondecreasing excess. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v178.md#sample) | Equations (6)–(8), positive summand and factorial error without simplicity assumptions. |
| [Finding](#finding) | [Prime estimates](../../claims/Yin_C_G0933_v178.md#primes) | Partial summation and all three scales in (9). |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Competitors and strict minimum in (9). |
| [Finding](#finding) | [C345 v574 substitutions](../../claims/Yin_C_G0345_v574.md#lifts) | Relative norm argument for arbitrary positive exponents and preservation of measure. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | arXiv v1, Section 1, pp. 1–2, Haar probability, total root formula and logarithmic integrability. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | arXiv v1, Section 2, absolute monic resultant with multiplicities. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3 at modulus one, statement only. |
| [Finding](#finding) | [FG13](../literature/FG13/readme.md#minors) | arXiv v4, p. 2, (1.1) for the common rows, attribution only. |
| [Finding](#finding) | [Kra99](../literature/Kra99/readme.md#cauchy) | arXiv v3, p. 6, (2.7) for the geometric series determinant, attribution only. |
| [Finding](#finding) | [R2801](Yin_R_G2801_v1.md#finding) | Matching v223 body and prior scope of the common rows, images, sampling and weight. |
| [Finding](#finding) | [R2458](Yin_R_G2458_v1.md#finding) | Matching v197 body and prior coverage of the full-list congruence and degree loss. |
| [Finding](#finding) | [R2305](Yin_R_G2305_v1.md#finding) | Matching v180 body and independent coverage of the density, displacement and Poisson estimates. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | Matching v178 body and prior coverage of the Gram identities, sampling and prime count. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Matching v35 body and prior coverage of the strict minimum. |
| [Finding](#finding) | [R562 v711](Yin_R_G0562_v711.md#finding) | Prior coverage of the norm and record substitutions in C345 v574. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Prior coverage of the full-list congruence in C911 v1. |
