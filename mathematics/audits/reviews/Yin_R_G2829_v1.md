---
author: Yin
---

# Independent review of the Gaussian pencil from periodic traces

## Finding

At 2026-12-30T07:56 UTC I found no mathematical gap in the [statement of C992 v1](../../claims/Yin_C_G0992_v1.md#statement), its full argument, both examples or the final conditional implication.
I reviewed the working file with SHA-256 `B759B9F927DABB11980858EE8801843088F2B774AAFDEE1619843CE8961BD7DD`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in an isolated context and took no part in developing the proof.
I received the fixed input, the scope of the problem and the review instructions without development dialogue, a defense or a prior verdict on the candidate.
I formed my initial findings from the candidate and the mathematical passages of its inputs before checking selected decisions, prior findings and local source evidence.
This finding concerns an intermediate Claim only.
The existence of the required choices for shrinking records remains open.

### The integral pencil and the common divisor

Inversion preserves the multiset of roots and gives both \(t_{-n}=t_n\) and the product with factors \(1-\beta X\).
Its formal logarithmic derivative gives the asserted signs and integrality of all positive-index traces because \(P(0)=1\).
The recurrence on \(d\) successive traces is invertible modulo \(D\) in both directions since the two end coefficients are one.
A finite orbit therefore has a period starting at zero.
Opposite classes can share their lifts, including the single class at half an even period, and \(d<D/2\) fixes the nearest lift at zero.
Writing \(-Y=gH+\sum_{j=1}^T r_jX^j\) gives the final coefficient \(d-g=g\) even at \(T=1\).
Consequently \(W/P-Y/H\) has zero constant and coefficients \(r_n-t_n\) for \(n>0\).
The convolution with \(PH\) uses the difference \(p_j-p_{j-T}\) also when the supports overlap, proving integrality in (2) and the formal identity (3) at every order.
Under reversal the signs of \(P,H,W,Y\) are respectively \(+,-,-,+\), so \(L\) is symmetric in grade \(d+T\) with both end coefficients zero.
All three entries have constant one and leading coefficient \(-1\).

Irreducibility and positive measure exclude roots of unity, and separability gives (9) at every root of \(P\).
This makes \(L\) nonzero and \(J\) finite.
The equal constants and nonzero differences then give three distinct lines.
At a root of \(H\), the value of \(DL\) is \(-PY\) with \(P\ne0\).
The roots of \(H\) are simple, so the common divisor is precisely the constant-one normalization of \(\gcd(H,Y)\).
Clearing denominators in a rational factorization of \(X^T-1\) gives a rational scalar times a product of primitive integral factors.
Gauss's lemma forces the scalar to be a sign, so every factor has unit leading and constant coefficients.
Thus division preserves Gaussian integrality and the constants, leaves \(P\) in the first entry and costs zero measure.
The relation has three nonzero scalars and persists after division.
The relative degree over the field of all roots of unity is one, independently of the trace modulus.
Conjugation exchanges the last two entries and preserves their measures by reflection of the circle.
Both embeddings give the sum in (4), which is positive because the first entry costs \(\mu\) and constant one gives nonnegative cost for each other entry.
These are exactly the hypotheses for the positive alternative of C978 v8.

### The circle estimate and the spectrum

On the regular circle the reversal signs give purely imaginary ratios \(R=W/P\) and \(Y/H\).
For an interior or boundary root the summand \(z/(z-\beta)\) is the conjugate of \(1/(1-\bar\beta z)\).
For an exterior root it is \(1-1/(1-z/\beta)\), with \(1/\beta=\overline{b_\beta}\).
Thus \(\Im R=-d\Im K/2\), with repeated roots contributing separately.
The kernel has positive real part in the open disk and nonnegative real part on the regular boundary.
For real \(u=1-iY/(DH)\) the two real vectors \((u,\delta)\) and \((1,iR/(D\delta))\) give the first bound of (10) by Cauchy–Schwarz.
With \(q=g/(D\delta)>0\), the square of the remaining factor is \(1+q^2(\Im K)^2\le |1+qK|^2\).
A reduced numerator and denominator for \(1+qK\) have no open-disk zeros.
Centered Jensen on each gives the difference of means \(\log|1+qK(0)|=\log(1+q)\).
Boundary factors have integrable logarithms and zero radial weight.
The logarithm of the square root lies between zero and this pointwise majorant's logarithm, so its mean has the claimed bound.
The calculation uses reality and reciprocity of \(P\) and works for the rational example as well.

Cyclicity gives \(\det(I-XU)=H\), and multiplying the proposed inverse column by \(I-XU\) gives \(e_0\).
The added row in \(I-XV\) has positive sign.
Any determinant term using at least two columns of the rank-one perturbation vanishes because those columns are proportional.
The single-column terms give \(iXw^\top(I-XU)^{-1}e_0/(Dc_\delta)\) after factoring out \(I-XU\).
Multiplication by \(c_\delta H\) therefore adds \(i\sum_{j=1}^T r_j X^j/D\) to \(c_\delta H\), including \(r_T=d\) in the last position.
The identity includes \(T=1\) and uses a transpose without complex conjugation.
The product of \(1-\lambda X\) counts algebraic multiplicities even for a defective matrix.
Its factors cost \(\log^+|\lambda|\), including zero and unit eigenvalues, and the multiplier costs \(\log|c_\delta|\).

With character \(j\mapsto\xi^{-j}\), orthogonality and evenness give real weights, both inverse formulas and total mass \(d\).
Expanding each kernel at zero in (11) gives constant \(d/2\) and coefficient \(r_n\) at each order \(n>0\).
Evaluation at \(\xi\) gives \(-Y(\xi)=Ta_\xi\).
Away from \(H=0\) the imaginary part of \(S_{\delta,s}/H\) is \(\delta\), and at a zero weight the removable quotient still has that imaginary part.
Hence the fixed roots are simple throughout, and they are the only boundary zeros for \(s>0\).

Dividing the root equation by \(s\xi\) and using \((H/(X-\xi))(\xi)=-T/\xi\) gives the initial relative velocity \(ia_\xi/(D(1+i\delta))\).
Its real part is \(\delta a_\xi/(D(1+\delta^2))\), so negative weights move polynomial zeros inward.
On the compact parameter interval the leading coefficient has modulus at least one and all coefficients are bounded for the fixed input.
The roots stay bounded, and every convergent subsequence of ordered root lists over converging parameters gives the same limiting multiset by factorization.
After removing the fixed roots, a change of interior count would therefore force a boundary zero, even through collisions.
The constant and leading coefficients never vanish, so reciprocation at \(s=1\) gives exactly \(k\) exterior eigenvalues and the stated simple unit eigenvalues.

### The moment and coefficient restrictions

The disk atoms from \(P\) and those from the period are disjoint.
The exterior atoms are distinct, nonempty and have weights \(1/D\).
All combined moments equal \((t_n-r_n)/D\), including zero at \(n=0\).
The exterior logarithms in C147 v295 contribute \(\mu\) without the factor \(1/D\).
Writing \(N=\sum_{a_\xi<0}|a_\xi|/D\), the total variation with exterior weights is \(2d/D+2N\) since the signed Fourier mass is \(d\).
Thus \(2+2N>1+\mathcal B\gg\mu^{-1/18}\), which forces the first estimate in (6) on a tail.
Parseval with the factor \(1/T\) gives \(\sum_\xi |a_\xi/D|^2\le C^2\) for the bounded lifts.
Then \(N\le C\sqrt{k}\) gives the exponent \(1/9\).

For (7) the original row already satisfies the relation and normalization in C978 v5 with the constant comparison row and \(r=0\).
The measure sums tend to zero at both embeddings under the proposed hypothesis.
The first nonzero coefficient of \(L/A\) is \(b=(r_J-t_J)/D\ne0\) in order \(J>0\).
The three leading minors are \(-ib,ib,2ib\) in the indicated order, so \(Z=2ib^3\) has vanishing negative log at both embeddings.
The second application gives a bounded house, and its row estimate bounds the pair height at \(s=1/(MJ)\) by a constant times \(1+\log M\).
The comparison row contributes zero.
The permitted pair is \(B_+,A\) with order \(J\), so (2) there bounds the coefficient sum of its formal log ratio for each fixed \(M\) on a tail depending on \(M\).
In the quotient by \(X^{MJ+1}\) convolution gives a submultiplicative coefficient sum.
Exponentiation with the constant removed therefore costs at most \(\exp(C_M)-1\), proving (7) from (3) independently of the gap in (4).

By (7) every discrepancy through \(MJ\) is \(O_M(D)\), so the additional hypothesis \(\max_j |r_j|\le CD\) gives (12) even across periods.
If \(J\eta\ge c_0(\log D+h)\) on a subsequence, then \(0<h\eta\le2\mu\) forces \(J/h\to\infty\).
Bounded degree and bounded measure would bound the integer coefficients by expansion of the root product, so \(d,D\to\infty\).
Choose \(M\) once with \(Mc_0/4\ge10\).
Eventually \(MJ/(4h)\le u=\lfloor MJ/(2h)\rfloor\le MJ/(2h)\).
In MV25, Theorem K.3, the number of terms and starting exponent are both \(h\), the maximum of \(|(\beta_j e^{-\eta})^u|\) is one and the smallest nonempty coefficient prefix sum is one.
Repetitions after taking the stride are allowed.
The bound is \(2(16e)^{-h}\) for some \(h<v\le2h\), giving \(n=uv\) between \(MJ/4\) and \(MJ\).
For \(E=\exp(n\eta-h\log(16e))\), the selected sum has modulus at least \(2E\).
The remaining contribution divided by \(E\) is at most \(d\exp(-n\eta/2+h\log(16e))\le D^{-4}e^{-h}\) since \(n\eta\ge10(\log D+h)\).
Hence \(|t_n|\ge E\ge D^{10}\) eventually, contradicting (12) for that fixed \(M\).
This proves (8).
Nearest lifts force \(D/2\le|t_J|\le d e^{J\eta}\) even at a tie.
For \(D=5^d\), the ratio of \(\log(D/(2d))\) to \(\log D+h\) has positive limit inferior since \(h\le d\), independently of the period.

### Exact checks of the examples

Modulo two the quartic has no linear factor and its remainder at \(X^2+X+1\) is \(X+1\).
The values at one and two are \(-1,3\).
I obtained the traces \(4,1,3,7,7,16,27,43,79,133,228\), with the first four residues repeated at indices seven through ten.
The lifts \(4,1,3,-6,-6,3,1\) give the displayed \(W,Y\) and
\[
 L=-X^3(1-X^2)(1-X^3),\qquad
 A/G=P\sum_{j=0}^6X^j,\qquad L/G=-X^3(1+X)(1-X^3).
\]
Here \(G=1-X\), and \((A/G)(1)=-7\) while \((L/G)(1)=0\).
Thus the zero still present in \(L/G\) supplies no further common factor.
I also expanded the \(7\times 7\) determinant by permutations, obtaining the two coefficient polynomials \(1-X^7\) and \(X+3X^2-6X^3-6X^4+3X^5+X^6+4X^7\) multiplying \(c_\delta\) and \(i/13\).
The weight at one vanishes.
At the six ordered endpoints in the example the cubic has values \(-1,7/8,1/8,-1,-1,7\).
Reduction gives \(7a_\xi=9x^2+7x-8\), positive on the outer two intervals by monotonicity and negative on the middle one by convexity and the endpoint values.
The middle root represents exactly one inverse pair.

For the rational family \(2a<t=(25/729)^g\) excludes circle roots and gives the stated positive upper majorant for the modulus.
Its log mean is \(\log\lambda\) by factoring \(Z^2-(2+t+2a)Z+1\) on \(|Z|=1\) with \(Z=X^g\).
This tends to zero, and reciprocity makes the measure positive.
The repeated-root test has leading Laurent term \((g-1)X^g\) and each exceptional root determines \(a\) because \(Q\ne0\).
Two roots of the rational degree-\(d\) polynomial generate a field of degree at most \(d^2\).
A torsion quotient \(\omega\) of distinct roots therefore belongs to a finite set by the integral coefficient bounds for roots of unity of that degree or less.
For \(\omega^g=1\) and \(\omega\ne1\), equality of the two \(Q\) values forces \(x^2=\omega^{-1}\) on the circle.
For \(\omega^g\ne1\) the elimination polynomial is nonzero at any root of \(F\) since rotation by \(\omega^g\) cannot interchange two positive numbers of distinct moduli or fix either.
Thus only finitely many choices of \(l\) are lost at each \(g\).

Reduction modulo \(D\) in \(\mathbb Z[1/3]\) gives \(2gX^g/(1-X^g)\) for the trace series and weights two at all \(g\)-th roots of unity.
The constant of \(S_\delta\) exceeds the other coefficient in squared modulus by \(4\delta g/D\).
Hence its measure is \(\log|c_\delta|\), and \(\delta=\sqrt{g/D}\) makes both error terms tend to zero.
The roots of \(P_{\mathbb R}\) are excluded from the common divisor by (9), and \(DL(\xi)=2gP_{\mathbb R}(\xi)\ne0\) at the remaining roots of \(A\).
The common divisor is one.

With \(Z=X^g\), direct expansion gives
\[
\begin{aligned}
 A&=(1-Z)^3-tZ(1-Z)+aZ(X^{-1}+X)(1-Z),\\
 L&=-\frac{g}{3^b}Z(1+Z)
 +\frac{Z}{3^l}\big((g-1)X^{-1}+(g+1)X\big)
 +\frac{Z^2}{3^l}\big((g+1)X^{-1}+(g-1)X\big).
\end{aligned}
\]
The indicated powers in the expansion of \(L\) are distinct for \(g\ge3\), and at least one of \(g-1,g+1\) is prime to three.
The least positive integer clearing each of \(P_{\mathbb R},A,L,B_+,B_-\) is \(3^l\), using real and imaginary parts for the Gaussian coefficients.
The coefficient of \(L\) at \(g\) alone has reduced denominator \(3^b/\gcd(g,3^b)\).
The coefficient of \(B_\pm\) at \(g\) has real part \(-3-t\), so its trace from \(\mathbb Q(i)\) to \(\mathbb Q\) is \(2(-3-t)\) with exact denominator \(3^b\).
The discrepancy \((t_{g-1}-r_{g-1})/D=-(g-1)/3^l\) is nonintegral since \(0<g-1<3^l\).
Clearing \(P_{\mathbb R}\) gives a primitive polynomial by coprimality of \(D\) and \(3^l\), adding \(l\log3\) to its total measure.
I checked the polynomial arithmetic also with exact rational coefficients for \(g=3,5,9\) and \(l=6g+1\).
The finite checks concern the expansions, divisors and denominators.
The general choice avoiding torsion quotients follows from the preceding finiteness argument.

### Scope of the implication and evidence

C933 v35 minimizes over all nonzero integer polynomials through the degree bound.
A strict decrease excludes a removable zero and a factorization into lower degrees by nonnegativity and additivity.
Below \(\log 2\) the leading and constant coefficients are units, and below Smyth's strict threshold the irreducible monic minimizer is reciprocal.
For a degree drop under a positive power, the embeddings above each image of that power have a common modulus.
The relative norm would therefore have positive total measure at most the record value in strictly smaller degree, even allowing repeated images of the norm.
This verifies the hypotheses used for shrinking records in C345 v999.
In grade \(T\) the sign of \(H\) is negative, the opposite sign holds for \(Y\), \(D\ge g\), and the nontorsion root set of \(H\) is empty.
Consequently the divergence applies to \(m(H+Y/D)\).
The term \(-iY/D\) in \(S_\delta\) changes that boundary calculation.

The two small parameters force \(g/D\to0\) and \(c_\delta\to1\).
Substituting (5) into (4) gives exactly the displayed upper bound with \(3\mu\) and twice each remaining term.
The three permitted lifts in the last test have modulus at most \(3D/2\), so (6) forces \(k\) to grow.
Only \(k\) eigenvalues contribute, giving the upper bound by \(k\log^+\rho(V)\).
The proposed decay on a subsequence of every hypothetical shrinking record sequence would suffice for the contradiction.
The count alone leaves both decay estimates open.

I checked the relevant selections and the scope of [R2342](Yin_R_G2342_v1.md#finding), [R2671](Yin_R_G2671_v1.md#finding), [R2528](Yin_R_G2528_v1.md#finding), [R2666](Yin_R_G2666_v1.md#finding) and [R1890](Yin_R_G1890_v1.md#finding).
R2671 recorded a pending selection for C978 v7.
The [subsequent decision](../../claims/Yin_C_G0978_v7.md#decision-increase) selects [R2670](Yin_R_G2670_v1.md#finding) for the same extraction and simultaneous substitutions.
For all six inputs the mathematical text before the assessment sections, with LF endings and one final newline, matches the recorded pre-assessment SHA-256.
I relied on these results at their stated interfaces without reauditing the entire chains behind them.
I accepted the source statements at the scopes recorded below using the local inspection evidence.
For MV25 this covers the author manuscript's Theorem K.3 on printed page 350 and the treatment of repetitions on page 351.
I did not inspect the original source proofs anew or conduct a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0992_v1.md#origin) | I checked the congruence motivation and the effect of multiplication by the imaginary unit on the circle. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v1.md#statement) | I checked all hypotheses, the normalizations, the spectral assertions, (1)–(8) and the scope of both tests. |
| [Finding](#finding) | [Period and coefficients](../../claims/Yin_C_G0992_v1.md#period) | I checked the two-sided recurrence, all periods, endpoint and overlap coefficients, formal division and reversal. |
| [Finding](#finding) | [Surviving roots](../../claims/Yin_C_G0992_v1.md#division) | I checked (9), the normalized gcd, the reduced lines, the two embeddings and the application of the gap. |
| [Finding](#finding) | [Circle mean](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernels, the two inequalities of (10), Jensen at the boundary and the extension to repeated roots. |
| [Finding](#finding) | [Cyclic matrix](../../claims/Yin_C_G0992_v1.md#matrix) | I checked the inverse column, row sign, final trace and determinant cost with its scalar. |
| [Finding](#finding) | [Motion of zeros](../../claims/Yin_C_G0992_v1.md#crossings) | I checked (11), the radial derivatives, fixed simple zeros, collisions, multiplicities and reciprocation. |
| [Finding](#finding) | [Integral moments](../../claims/Yin_C_G0992_v1.md#mass) | I checked every moment, disjoint supports, exterior logarithms, total variation and both exponents in (6). |
| [Finding](#finding) | [First discrepancy](../../claims/Yin_C_G0992_v1.md#prefix) | I checked both rows, the minors, the uniform height estimate and the exponentiation giving (7). |
| [Finding](#finding) | [Large trace](../../claims/Yin_C_G0992_v1.md#growth) | I checked (12), the order of quantifiers, the stride, the tail estimate and the nearest lifts at the exponential modulus. |
| [Finding](#finding) | [Period seven](../../claims/Yin_C_G0992_v1.md#example) | I checked irreducibility, the traces, the polynomial products, common division and the signs of the seven weights. |
| [Finding](#finding) | [Rational example](../../claims/Yin_C_G0992_v1.md#rational) | I checked exceptional parameters, the three means, the localized congruence, surviving factors, denominators and failed integral moment. |
| [Finding](#finding) | [Implication for records](../../claims/Yin_C_G0992_v1.md#limits) | I checked the hypotheses for divergence, the sufficient spectral bounds and their unresolved scope. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure and unrestricted domain solely for the scope of the final implication. |
| [Finding](#finding) | [C345 v999 hypotheses](../../claims/Yin_C_G0345_v999.md#statement) | I checked the unit, all-power field and measure assumptions in (1). |
| [Finding](#finding) | [C345 v999 congruence](../../claims/Yin_C_G0345_v999.md#congruence) | I checked the grade, modulus and covering hypotheses of (4) and (6) for the unrotated expression. |
| [Finding](#finding) | [C345 v999 boundary argument](../../claims/Yin_C_G0345_v999.md#boundary) | I compared the reflection signs and Jensen calculation with the scaled kernel. |
| [Finding](#finding) | [C978 v8 gap](../../claims/Yin_C_G0978_v8.md#statement) | I checked normalization, relative degree one, joint maximum, the relation and exclusion of zero cost. |
| [Finding](#finding) | [C147 v139 sign argument](../../claims/Yin_C_G0147_v139.md#signs) | I compared the method of varying residues and checked the new signs and boundary set directly. |
| [Finding](#finding) | [C147 v295 moment bound](../../claims/Yin_C_G0147_v295.md#moments) | I checked the finite signed input and the unweighted exterior sum in (5). |
| [Finding](#finding) | [C978 v5 coefficients](../../claims/Yin_C_G0978_v5.md#statement) | I checked (1) and the fixed-interval and embedding quantifiers in (2). |
| [Finding](#finding) | [C978 v5 second application](../../claims/Yin_C_G0978_v5.md#triples) | I checked the order-zero case, constant comparison row, controlling integer, (5) and the admissible pair. |
| [Finding](#finding) | [C917 v20 radial maximum](../../claims/Yin_C_G0917_v20.md#determinant) | I checked the logarithm inside the integral, probability normalization and radius. |
| [Finding](#finding) | [C904 v190 stride](../../claims/Yin_C_G0904_v190.md#phases) | I checked the adaptation of the half-height selection to a bounded trace interval. |
| [Finding](#finding) | [C979 v6 perturbation](../../claims/Yin_C_G0979_v6.md#real) | I checked the transferred exceptional-set argument and recalculated the new outputs. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the all-degree reduction, the reciprocity threshold and the norm descent. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure, leading factor and circle zeros. |
| [Finding](#finding) | [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, (1.2) for the two polynomials and integrable boundary singularities. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked III.6.11 for primitive integer factors in both the gcd and the quartic argument. |
| [Finding](#finding) | [KS20 determinant identity](../literature/KS20/readme.md#rank-one) | I checked the attribution on page 4 of the second preprint version and the local column proof over rational functions. |
| [Finding](#finding) | [San20 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the conjugated character and the average on the finite cyclic group. |
| [Finding](#finding) | [MV25 power sums](../literature/MV25/Yin_U001.md#mv25-u001) | I checked K.3 with repeated bases, unit coefficients, equal window parameters and the exact lower bound. |
