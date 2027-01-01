---
author: Yin
---

# Simultaneous Frobenius values and torus integrals in C1036 v6

## Finding

I found no mathematical gap in (1) through (4) or in the stated consequences and limitations.
One unbounded set of common precisions works for all subsets at fixed data and tolerance.
The stated span bounds and the two cost bounds in (2) hold together for the same representatives.
The estimate with coefficient sum at most \(1+\epsilon\) after normalization allows unrestricted spans.
This finding covers the intermediate claim only and gives no Task verdict.

I completed this review at 2027-01-01T18:10 UTC as an isolated Codex reviewer for Sheng Yin, the human author of this record.
I had no role in developing or repairing the proof.
I checked the entire 12,656-byte working file `mathematics/claims/Yin_C_G1036_v6.md` with SHA-256 `7F57817081926A0E37D9FC5642A4CDBBE4A0254308E290ADC6DD2000EF0933A6`.
I received the fixed input, objective and review requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical passages with assessment histories withheld.
I then checked the relevant input decisions, review evidence, source inspections and the cited projection passage that follows the older assessment history.

### Simultaneous interpolation

I checked the construction behind (2) of C1036 v4 at the chosen places with \(v_q(q)=1\).
Transitivity gives \(d\) first roots and \(1\le m\le d\) second roots over each.
Interpolation in \(Y\) on each fiber and then in \(X\) proves invertibility of \(V_0\), also modulo each selected prime by squarefree reduction.
The row action fixes \((\det V_0)^2\), so its absolute value \(D\) is a positive integer prime to all selected primes.
Equivariance of an orbit tuple makes its interpolation coefficients rational by uniqueness, and a zero of a rational representative in this rectangle propagates to the whole orbit.

For each selected \(p\), the matrix \(V_0^{-1}\operatorname{diag}(\mathbf 1_{J_p})V_0\) is an integral \(p\)-adic projector.
Indeed the matrix for the differences \(y-x^p\) has rational entries integral at \(p\).
The \(d!\)-fold Frobenius fixes the residue roots, so the exponent \(p^{d!}-1\) sends each nonzero residue difference to one.
Repeated \(p\)-th powering increases any finite positive error order \(b\) by at least \(\min(1,(p-1)b)\), including at two.
Differences of positive order tend to zero under the same powers, giving the selector after subtraction from the identity.
Completeness keeps the limit over \(\mathbb Z_p\).
Lifting complementary residue bases through the projectors diagonalizes the selector there with \(|J_p|\) ones.
Since both evaluation changes preserve the order threshold and integer vectors cover all residues modulo \(p^t\), the index is \(p^{t|J_p|}\).

For \(n\mid t\) the box of side \(C_{p,t}=p^{t|J_p|/n}\) has \((C_{p,t}+1)^n\) points, more than this index.
Two distinct points in one coset yield a difference satisfying the required orders as lower bounds.
This difference has length at most \(n C_{p,t}\) and all its evaluations are nonzero.
The normalized complex moduli are bounded above at fixed \(P\), and their product is a positive integer \(h\) by Galois invariance and the imposed orders.
This bounds \(h\) above and each normalized modulus away from zero independently of \(t\).
At \(q\) the nonnegative surplus orders sum to \(v_q(h)\), with denominators at most \(n\) by the minimum valuation tie in the degree \(n\) orbit polynomial.
Thus there are finitely many surplus patterns.
Matching these patterns cancels the surplus separately at every pair and prime.
Matching coefficients modulo \(Dh\) also makes each quotient congruent to one to order at least \(v_q(D)\) for \(q\mid D\), since the denominator costs at most \(v_q(h)\) there.
Products retain this congruence, which covers the cofactor loss \(v_q(D)/2\) on subtracting the constant tuple.
At other primes the inverse is integral, so the rational coordinates of each product are integers.

The normalized complex entries lie in a bounded annulus, allowing a finite grid fine enough for the fixed inverse matrix and the number of active primes.
With \(r>0\) primes having nonempty \(J_p\) and \(H_0=1+\sum_{a,b}|(V_0^{-1})_{ab}|\), relative error at most \(\eta/(4rH_0)\) per quotient gives product error at most \(e^{\eta/(4H_0)}-1\le\eta/(2H_0)\) for \(0<\eta<1\).
Applying the inverse gives coefficient error below \(\eta\).
Taking more starting precisions than joint records forces a match across all these primes before choosing any subset.
Starting on a grid with arbitrarily large spacing divisible by \(n\) forces the same positive difference \(s\) for every product, with \(C_s(T)=\prod_{p\in T}p^{s|J_p|/n}\).
There is no prescribed upper bound on this choice of \(s\).

### Rounding and the common shape

For any subset we may use the representative of its intersection with the primes having nonempty \(J_p\).
This preserves all valuations and disjoint products.
The empty product gives one, and when all graphs are empty every positive multiple of \(n\) works.
A zero weight imposes no approximation to \(A\).

The unit hypothesis makes negative powers integral at the roots.
The entries of \(M=V_0^t V_{\mathcal S}\) are Galois invariant algebraic integers by row permutation.
The ordinary transpose \(V_0^t\) is invertible and the original block has determinant \((\det V_0)^2\ne0\).
Thus the real kernel is exactly the real evaluation kernel and has a real basis of integral vectors by rational elimination.
Writing \(A-1\) in this basis is legitimate even for irrational real coefficients.
Adding \(\sum_j\operatorname{round}(C_s(T)t_j)B_j\) to \(G_T\) for \(A-1=\sum_j t_jB_j\) keeps the coefficients integral and changes no orbit value.
Consequently nonvanishing, all exact orders including order zero outside the prescribed cases, and disjoint multiplication on the orbit survive.
For any target tolerance \(\delta>0\), take \(\eta<\min(1,\delta/2)\) above.
For positive weights the normalized coefficient error in \(\ell^1\) is at most \(\eta+2^{-s/n}\sum_j\|B_j\|_1/2\), since each active subset contains a prime contributing at least \(\log 2\) before scaling.
This covers the zero-dimensional kernel as well.
After fixing \(P,\mathcal O,\mathcal P,\mathcal S,A,\delta\), one threshold works for all such subsets and leaves arbitrarily large admissible \(s\).
The original representatives still have their stated approximation to one.

### Joint cost and spans

For the \(U\) by \(V\) rectangle, \(MM^t\) is positive definite because the real rows are independent.
The rational orthogonal projector onto their span has rank \(n\), so the squared norms of its \(K\) columns sum to \(n\).
At least one column has squared norm at most \(n/K\) and differs from its original monomial by a kernel vector.
Shifting by the inverse monomial gives a rational Laurent polynomial \(H\) equal to one on the orbit.
By invariance of the coefficient norms under shifts and Cauchy–Schwarz, \(\|H\|_2\le a=\sqrt{n/K}\) and \(\|H\|_1\le\sqrt K a=\sqrt n\).
This is the residual projection of C570 with the orbit kernel in place of its space of multiples.

For \(A=H^k\), convolution gives \(\|A\|_1\le n^{k/2}\).
Adjoining the original rectangle to its support gives first span at most \(ki+\max(k(U-1-i),d-1)\le k(U-1)+d-1\).
The second is at most \(kj+\max(k(V-1-j),m-1)\le k(V-1)+m-1\).
These bounds survive rounding because every basis polynomial is supported in the same union.

Clearing Laurent powers preserves modulus on the torus.
For a nonzero polynomial \(G\) with leading \(Y\)-coefficient \(g(X)\), the integral of the negative part of \(\log|G|\) along almost every fiber is at most \(\log\max(1,\|G\|_1)-\log|g(X)|\).
The exceptional zeros of \(g\) have measure zero and the bound is integrable by the one-variable formula.
Tonelli's theorem for the negative part justifies the logarithmic integrals even at torus zeros.

Fix \(0<\delta\le\min\{\epsilon,[a(e^{\epsilon/k}-1)]^k\}\) before choosing \(s\).
For \(Z=F_T/C_s(T)\) at each positive weight, (1) gives \(\|Z\|_1\le n^{k/2}+\epsilon\) and \(|Z-H^k|\le\delta\) pointwise on the torus.
Since \((|H|+\delta^{1/k})^k\ge |H|^k+\delta\), we have \(|Z|^{1/k}\le |H|+\delta^{1/k}\).
Orthogonality of monomials for Haar probability and the triangle inequality give \(\||Z|^{1/k}\|_{L^2}\le a+\delta^{1/k}\).
Applying log concavity to \(|Z|^{2/k}\) gives
\[
 m(F_T)-W_s(T)
 =\frac{k}{2}\int\log |Z|^{2/k}\,d\nu
 \le k\log(a+\delta^{1/k})
 \le \frac{k}{2}\log(n/K)+\epsilon .
\]
For \(k=1\) the same quadratic estimate gives the coefficient bound \(a+\epsilon\).
This calculation needs no continuity of logarithms under uniform approximation.

Along shrinking strict records the measure is eventually below \(\log 2\).
A zero root could be removed and a proper factorization would yield a lower-degree positive competitor by additivity.
The absolute constant coefficient is then a positive integer at most \(e^\mu<2\), giving the required unit.
At \(U=2d,V=2m\) we have \(K=4n\) and \((D_1+D_2)\mu/d\le(4k+2)\mu\).
For any \(k\to\infty\) with \(k\mu\to0\), this tends to zero and the saving is at least \(k\log 2-\epsilon\) simultaneously for every positive weight.
Taking \(\epsilon\to0\) gives (3).
The basis, tolerance and precision may depend on the observed data at every stage.
This conditional implication requires no existence assertion about shrinking records.

### Fixed polynomial and unrestricted spans

When there are roots on the circle, fix \(h>4/\delta^2\) first.
Two powers in the same sufficiently small cell of the product of circles give a positive difference \(l\) with every required \(x^l\) close to one.
Continuity of the finite average and finiteness of the Lagrange norms give the claimed circle correction below \(\delta/4\).
The \(h\) distinct exponents give \(\|B\|_1=1\) and \(\|B\|_2=h^{-1/2}<\delta/2\).
Each off-circle correction has length \(|1-B(x)|\|L_x\|_1|x|^{-a_x}\), so after fixing \(B\) the specified signs make their sum smaller than \(\delta/4\).
Conjugate choices give real coefficients and the Lagrange values give exact interpolation, since every root is nonzero.
The total correction has quadratic norm bounded by its length, proving (4).
Without circle roots one starts at zero and obtains length below \(\delta\).
A circle root forces length at least one by evaluation.

For any requested saving \(L>0\), choose \(2\delta\le\min(\epsilon,e^{-L})\) and then apply (1).
At all positive weights the same family has normalized length at most \(1+2\delta\) and normalized quadratic norm at most \(2\delta\), hence saving at least \(L\) by log concavity.
The support can depend on \(L\).
As a check, take \(P=X-1\), the sole pair \((1,1)\), prime set \(\{2\}\) and \(s=2b\) for positive integers \(b\).
The polynomial \(2^b\sum_{j=0}^{2^b-1} X^j\) has value \(2^{2b}\), normalized length one and measure \(b\log 2\) by its circle zeros.
Both the saving and the measure grow, and its span grows with \(b\).
The unnormalized coefficient height remains uncontrolled as the precision grows.
The joint integral in C1028 v20 uses the logarithm of the maximum of the two moduli for a pair of one-variable polynomials.
The simple pole case there requires a prescribed leading quotient coefficient at order \(-1\).
Estimates (1) through (4) supply no such pair or joint estimate.

### Sources and evidence

I found adequate local source evidence for the inputs used here.
I accept the Haar probability and natural logarithms of Den09, arXiv v1, Section 1, pages 1–2.
Removing zeros at zero permits the centered formula in Hay59, TIFR electronic edition, Part I, (1.2), pages 3–4, at radius one.
Its interior corrections cancel precisely the negative root logarithms, retaining the leading coefficient and multiplicities with integrable boundary zeros.
The root sum is derived in the Den09 unit using this centered formula and the boundary argument, avoiding the defective general display in Hay59.
I accept the fixed field and conjugate orbit statements in Mil22, 2022 book, Theorem 3.10 and Remark 3.14, pages 44–46, for the splitting field in characteristic zero.
I checked applicability using the cited local inspections without independently reviewing the original source proofs.

The first 15,602 bytes of C1036 v4 match the SHA-256 in R3395 and R3397, and the first 27,255 bytes of C933 v35 match the SHA-256 in R1890.
I compared those findings at the interpolation and strict minimum steps and R781 at the projection step.
The numerical bound on the number of records in C1036 v4 and the one-point estimate of C1028 v20 are unnecessary here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Purpose of the change of representatives](../../claims/Yin_C_G1036_v6.md#origin) | I checked the comparison with the two earlier constructions. |
| [Finding](#finding) | [Simultaneous estimates](../../claims/Yin_C_G1036_v6.md#statement) | I checked all hypotheses, normalizations, subset quantifiers and conclusions in (1) through (3) and the fixed-input assertion. |
| [Finding](#finding) | [Integral kernel](../../claims/Yin_C_G1036_v6.md#approximation) | I checked the rational kernel, the uniform rounding error and unchanged orbit values for every subset. |
| [Finding](#finding) | [Monomial projection](../../claims/Yin_C_G1036_v6.md#projection) | I checked rank, trace, rationality, interpolation and both norms of the shifted column. |
| [Finding](#finding) | [Powers and spans](../../claims/Yin_C_G1036_v6.md#powers) | I checked the simultaneous cost, the logarithmic integral, both spans and the limit in (3). |
| [Finding](#finding) | [Fixed polynomial](../../claims/Yin_C_G1036_v6.md#long) | I checked both root regimes in (4), interpolation and arbitrarily large savings with unrestricted spans. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G1036_v6.md#limits) | I checked what the finite weight, absolute height and comparison with a prescribed pole allow. |
| [Finding](#finding) | [C1036 v4](../../claims/Yin_C_G1036_v4.md#statement) | I checked the normalization, original rectangle, exact orders, common precision and product law in (2). |
| [Finding](#finding) | [Evaluation matrix](../../claims/Yin_C_G1036_v4.md#matrix) | I checked the two interpolation steps, descent and integral coordinates at every prime. |
| [Finding](#finding) | [Local index](../../claims/Yin_C_G1036_v4.md#single) | I checked the projector, the congruence index and the uniform bounds for the normalized values. |
| [Finding](#finding) | [Surplus valuations](../../claims/Yin_C_G1036_v4.md#finite) | I checked finite matching, cancellation and the congruence at primes dividing the determinant. |
| [Finding](#finding) | [One common difference](../../claims/Yin_C_G1036_v4.md#infinite) | I checked joint matching, spacing and coefficient approximation for all products. |
| [Finding](#finding) | [Original torus estimate](../../claims/Yin_C_G1036_v4.md#comparison) | I checked the uniform approximation for the original representatives as context. |
| [Finding](#finding) | [C570 v1](../../claims/Yin_C_G0570_v1.md#monomial-projection-uniform-margin) | I compared the residual projection and trace calculation in (6) and (7) with the orbit construction. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum in (9) and the unit and irreducibility deductions used for (3). |
| [Finding](#finding) | [C1028 v20](../../claims/Yin_C_G1028_v20.md#statement) | I checked the joint integral and local coefficient condition only for the comparison of scope. |
| [Finding](#finding) | [Den09 conventions](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, the natural logarithm and the treatment of zeros. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, multiplicities and Laurent shifts. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses at the center, the correction signs and the boundary argument. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, the rational fixed field and the action on the roots. |
| [Finding](#finding) | [R3395](Yin_R_G3395_v1.md#finding) | I compared the fixed input and the evidence for simultaneous interpolation. |
| [Finding](#finding) | [R3397](Yin_R_G3397_v1.md#finding) | I compared the fixed input, the common difference and the scope of the quantitative count. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the fixed input and the strict minimum argument. |
| [Finding](#finding) | [R781](Yin_R_G0781_v1.md#fresh-whole-finding) | I compared the residual trace calculation in the one-variable setting. |
