---
author: Yin
---

# Consecutive lags, root depths and multiples of the preceding record

## Finding

At 2026-12-30T19:07 UTC I found no mathematical gap in (1)–(19) or in the stated limitations of [C1001 v11](../../claims/Yin_C_G1001_v11.md#statement).
I checked the entire 565-line working file with SHA-256 `1446FC3DDFE4EBE5CCE56F1800B59F68B9A201C03F55EFB10C97EF7BB0232B64`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
The assignment supplied the fixed input, questions, Task context and adoption information for earlier results.
I received no prior finding on v11, proposer discussion or defense.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld, then checked the applicable decisions, R2939 and the source evidence.
This finding covers the intermediate Claim alone.

### Records and lifts

The ceiling \(\log 2\) bounds each coefficient in degree \(k\) by twice the corresponding binomial coefficient, so each positive minimum is attained.
Monotonicity and the given shrinking sequence imply \(\mathfrak m_{d-1}\to0\).
The least degree attaining that value is eventually positive and is itself a strict drop.
At either drop a leading coefficient of modulus at least two costs too much, a zero root is removable and reducibility gives a smaller-degree factor with positive measure at most the minimum.
The roots of each monic irreducible minimizer are nonzero and nontorsion.
The strict Smy71 threshold therefore gives reciprocity eventually, with constant term one and no fixed point of inversion.
Pairing the roots yields the two monic trace polynomials, with \(g_-<g\).
The \(g\) distinct pair traces exhaust the conjugates of \(t\), since \(\alpha\) is quadratic over the trace field and inversion moves it.
Thus \(R\) has the claimed power basis, and \(K_-(t)\) is primitive in it.

I checked the selected proved decisions at the eight cited Claim versions.
With LF line endings and one final newline, the 638-line mathematical body of v10 has the SHA-256 recorded in R2939.
I use its independent coverage of v10 for the full family, generation event and conditional translation.
The family is fixed at the initial dyadic modulus before choosing \(r\) and drawing the list under the original resampling law.
The ordered weights are positive since identical words have positive conditional probability, and the extra terms in \(A\) are positive semidefinite.
At \(H=d\) the factor \(d/N\) is \(1/d\) and \(H/N=1/d\), as required for \(\tau_d\).
Intersecting the event of nonzero lists with small average cost and the event of auxiliary failure probability at most \(0.07\) leaves probability at least \(1/2-o(1)-2/7=3/14-o(1)\).
For each retained list the eligible lifts carry auxiliary probability above \(0.56\), exceeding the uniform proper subgroup bound \(1/2+o(1)\).
This gives additive generation, and the top nonzero digit gives \(1\le\deg h\le r<g\).
All three bounds of v10 (5) permit the translate by \(w(c_hK_-/h)\) after excluding the offending parity class, yielding (1) with \(c=c_h\).
This use leaves existence of a list meeting those bounds open.

### The block in (1)–(3) and (11)–(12)

Conjugating \(w_i(f)\) back cancels \(\delta_i\) against the difference of the two powers.
The sum over conjugate traces is real for every \(l\ge1\), extending the displayed range of v9 (7) by the same polynomial identity.
The generating function \(X/(1-TX+X^2)\) equals \(1/(X+X^{-1}-T)\).
Partial fractions of \(K_-/S\) have no polynomial part, and substitution gives \(X^{g-g_-}P_-/P\).
The coefficient at \(g+j\) is therefore \(a_{g_-+j}\), through \(a_{L-1}\) inclusive.
In row \(j\) the positive and negative readings multiply \(b(\beta_i)\) and \(b(\beta_i^{-1})\) by \(\beta_i^{j+1}\) and \(\beta_i^{-j-1}\), respectively.
The shifts are \(g+j\) and \(-g-j\), and the same \(h(t_i)\) multiplies both terms inside the real part.
This proves the vector identity, including its sign, and gives \(M_b(v_0)=c_h^2\|\mathbf a\|_2^2/q^2\) even before a pair exists.

Since \(P(0)=1\), the formal quotient is integral and subtracting the truncation gives the stated remainder of degree below \(d\).
At \(L+j\) the coefficient of \(P_-\) vanishes and only block indices \(k\ge j\) contribute to \(PA_L\), with factor \(p_{d+j-k}\).
The minus sign in (12) gives diagonal \(-1\).
In \(\mathbb Z[X]/(P)\) the inverse unit power \(X^{-L}\) sends the primitive representative \(P_-\) to \(B\) unimodularly.
Thus \(B\) and then \(\mathbf a\) are primitive.
The coefficient of \(T^{g_-}\) after reduction in (1) gives integral \(c\), and the additive order divides \(|c|\).
This proves the content assertion of (2).
The triangle inequality gives \(|c|\|\mathbf a\|_2\le2\sqrt{512/\pi}\,q\sqrt{\tau_d}\).
Since \(T_i<N^2\), \(q<16L_N/D\), \(D\ge1\) and \(\tau_d\le1/2\), this is uniformly \(O(d^2)\) and gives (3) for every such pair.

### Uniform comparison and counts in (13)–(17)

For \(k=\lfloor\sqrt d\rfloor\) the normalized derivative rows in C345 v73 cost at most \(O(k^2\log d)\) in the logarithm.
The remaining terms cost \(O(d\log d+d\mu)\) and the discriminant factor is at least one.
Dividing by \(k\) bounds \(\log\|P\|_{\mathbb T}\) by \(O(\sqrt d\log d)\).
Each row of (12) costs at most \(\sqrt d\|P\|_{\mathbb T}\|\mathbf a\|_2\), giving (13) after summation under (3).

For (15) the same-side distance inequality survives inversion of both exterior roots, and direct substitution gives equality in the reflected distance comparison across the circle.
The radial inequality uses \(|y_j\overline{y_k}|\le1\), so the logarithm series converges absolutely at \(\rho=1-1/d\).
The ordered off-diagonal terms contribute the upper bound \(-\binom{d_-}{2}\log\rho-\log|\operatorname{disc}P_-|+2(d_--1)\mu_-\).
The diagonal costs at most \(d_-\log d\), and separability gives a nonzero integral discriminant.
These bounds use only \(d_-<d\) and eventually \(\mu_-<1\).
In (14) one has \(e^{-s}\le\rho\) eventually, so the second squared factor in Cauchy–Schwarz is at most \(-\log(1-e^{-s})=O(\log d)\).
This controls the reflected potential uniformly in the angle.

The remaining interior ratios are minimized at coincident arguments.
For \(t'<s/2\) the two hyperbolic sine arguments differ by \(t'\) and are at least \(s/4\), giving logarithmic loss \(O(t'/s)\).
For \(s/2\le t'\le\mu_-<1\) the numerator is at least \(e^{-1}\xi\) by (14) and the denominator is at most two.
There are at most \(2\mu_-/s\) such terms since the total interior depth is \(\mu_-\).
The resulting \(O(\mu_-\log d/s)\) loss fits (16) with an absolute constant.

With \(C>1+C_1+C_2\), maximum modulus and \(L\ge d\) give the strict boundary comparison for \(P_-\) and the perturbation \(-X^LB\).
Their sum is \(PA_L\), so the open disk count is (17) with multiplicities and both factors are nonzero on the boundary.
A depth of \(P\) at least \(2s_0\) outside the open union would violate that boundary conclusion.
Every component meeting such a depth has length at most \(2d\xi\), hence endpoints in \([s_0,1]\) since \(2d\xi<s_0\) and \(\mu+2d\xi<1\) eventually.
The endpoints satisfy (14) even for two intervals touching at one excluded point.
Subtracting the count at the larger depth from the count at the smaller counts exactly the component.
The nonnegative count for \(A_L\) permits an injection within it even if the component crosses \(2s_0\), since only the current roots at or above that cutoff need matches.
Repeated moduli count separately.
The total depth error is at most \(d(2d\xi)\), so subtracting the matched depths from \(\mu_-\) gives (4) with the shallow-depth sum entering with a plus sign.

### Strict drops in (5)

Under (5), assuming (3) forces at least one match and exhausts the single earlier root.
This contradicts (4), which leaves strictly positive depth since \(2d^{-3}=o(1/(d\log^4(3d)))\).
Thus (3) fails and (2) excludes every pair on the indicated lists.
For a current Salem polynomial the unique interior depth is \(\mu>2/\log^3(3d)>2s_0\) eventually.
This yields the adjacent Salem conclusion under the decrement in (5).
For the complete sequence tending to zero, failure of that decrement eventually would bound the tail after a late record \(D_0\) by the integral \(5/(3\log^3(3D_0))\), since all intervening nonrecord drops vanish.
The strict lower bound at \(D_0\) has numerator two, giving the contradiction.
This extraction gives no control over either root count on the selected subsequence.

### Simultaneous orders, indices and norms in (6)–(8) and (18)

Put \(K=K_-(t)\).
Primitivity in the free abelian group \(R\) forces \(\kappa_j\mid c\) whenever \(cK\in\kappa_j F_j(t)R\), and cancellation proves the exact order \(c_j=c_{h_j}/\kappa_j\).
The multiplication determinant gives \(|M|=N_j\) for \(M=R/F_j(t)R\).
The ideal \(U=I_j/F_j(t)R\) has order \(N_j/G_j\) and exponent \(c_j\), since killing its generator kills every ring multiple.
For each prime \(p\), primitivity keeps \(\bar F_j\ne0\) even after a degree drop, so \(\dim M/pM=\deg\gcd(\bar S,\bar F_j)\le n_j\).
Equal kernel and cokernel sizes for multiplication by \(p\) give \(|U/pU|=|U[p]|\le|M[p]|=|M/pM|\).
Each of the first \(v_p(c_j)\) successive quotients under multiplication by \(p\) is an image of \(U/pU\), and the remaining group has order prime to \(p\).
This gives both divisibilities in (6), including order one.

The quotient in (18) is finite since \(F(t)\ne0\).
The projection from polynomials of degree below \(n+m\) is onto modulo every prime since \(1,T,\ldots,T^{n-1}\) already span by the same reduction.
Its finite cokernel therefore vanishes, and its kernel contains the integral Sylvester image.
Passing to the \(m\) shifted copies of \(F\) followed by the first \(n\) monomials costs \(|\operatorname{lc}F|^m\) in the absolute determinant.
The remaining block is multiplication by \(G\) modulo \(F\) over \(\mathbb C\), with \(G(\alpha')\) on the diagonal once for each copy of each root by the local power bases.
This proves (18) with the full nonmonic resultant.
The map from the previous intersection to its sum with \(I_i\) modulo \(I_i\) has kernel the next intersection.
That sum contains the ideal generated by \(F_i(t)\) and \(\prod_{j<i}F_j(t)\).
Pairwise coprimality permits (18) at every step, and multiplicativity counts each pair once in absolute value.
The last intersection contains \(KR\), giving \(\prod_jG_j\le N_-\mathcal P\) and hence (7) by (6).

For a pair on list \(i\), dividing its difference by the nonzero integer \(c/c_{h_i}\) gives the lift of \(f_i=c_iK/F_i(t)\) with weighted norm at most \(2\lambda q\sqrt g\).
The paired derivatives give \(\prod_k|\delta_k S'(t_k)|=|\operatorname{disc}P|^{1/2}=\Delta^g\).
Taking geometric means of the weighted squares gives \((c_i^g N_-/N_i)^{1/g}\le2\lambda q\Delta/L_N\).
Substitution into (7) cancels \(N_i\) and retains \(c_i^{-g}\) in (8).
Each list may use its own pair and multiplier.

The lifted coefficient lists have squared norm at most \(8r\).
Each quadratic fiber over a root \(u\) contributes \(F_k(u)^2\) by the product-one identity, including double roots over \(\pm2\).
The leading factor is also squared because the comparison degree doubles.
The shifted columns therefore give \(\log\mathcal P=O(r\log(2r))\) for a fixed number of lists by Hadamard's inequality.
Primitivity in (2) gives \(c_j=O(d^2)\), so the total order cost is \(O(r\log d)=o(g\log d)\).
Finally \(D\ge\sqrt\Delta\), \(q<16L_N/D\) and \(\Delta\le d e^{2\mu}\) give the coefficient \(1/2+o(1)\) of \(g\log d\).
Two remaining terms at least \((1/4+\eta)g\log d\) each violate this bound for fixed \(\eta>0\).
The logarithmic estimate uses pairwise coprimality and a fixed count of inputs.

### Reversals and the limits of (9), (10) and (19)

At either root of the reciprocal pair, division by \(X^L\) gives the powers \(\alpha^{-d}\) and \(\alpha^d\) multiplying the same nonzero \(K_-(t)\).
For \(B=X^eB_0\) with \(B_0(0)\ne0\), reversal of \(B_0\) up to sign would give \(\alpha^{2d+\deg B_0+2e}=\pm1\), impossible by nontorsion.
Below \(\log\theta_0\) the leading coefficient would have modulus one and every irreducible factor of \(B_0\) would have multiplicative measure below \(\theta_0\).
Smy71 gives reciprocity for each monic factor except \(X-1\), which contributes a sign.
The empty product also reverses up to sign.
This proves the lower bound for \(B\).

At the padded odd degree \(d-1\), \(B^\#(-\epsilon)=-\epsilon B(-\epsilon)\), giving exact integral division.
Reversal of both numerator and divisor multiplies each by \(\epsilon\), yielding symmetry at \(d-2\).
The same check for \(1+\epsilon X^{3d-1}\) gives a reciprocal quotient at \(3d-2=2(3g-1)\).
Shifting by \(1-3g\) and grouping opposite powers proves integrality in the trace variable.
In (19) the reversed term contributes \(\alpha^{2d-1}K_-(t)\), producing the exponent \(3d-1\) after factoring out \(\alpha^{-d}\).
Nontorsion keeps both the numerator and denominator nonzero.
Since \(g-1+1-3g=-d\), the trace lift after reduction modulo \(S\) agrees with \(Q_\epsilon\) at \(\alpha\).
Both degrees are at most \(d-2\), so minimality proves the identity and the evaluation proves nonvanishing.

The series tail gives \(B(0)=a_L\) and (12) gives \([X^{d-1}]B=-a_{L-1}\).
Division by the constant \(\epsilon\) of the divisor gives the common endpoint \(\epsilon a_L-a_{L-1}\).
Adding the two undivided numerators gives \(2B\), so the common content divides two.
Below \(\log 2\) the primitive leading coefficient must have modulus one, using the outermost nonzero coefficient after removing any initial monomial when the endpoints vanish.
Multiplying \(c_hK\in h(t)R\) by \(J_\epsilon(t)\) preserves the ideal, and generation on the same list represents \(J_\epsilon(t)c_hK/h(t)\) integrally.
The length remains uncontrolled.
The direct lift of \(K_-\) retains \(\mu_-\), and the endpoint test leaves \(0<m(Q_\epsilon/D_\epsilon)<\mu_-\) unproved.
The event probability alone supplies no large norms for a coprime triple, and exclusion of such triples leaves the single-list question open outside (5).

### Source evidence

I found the cited source evidence adequate for these uses.
I accept Den09, arXiv v1, §1, pages 1–2, for the total natural logarithm with leading coefficient and multiplicities, including circle zeros.
Its questioned height wording plays no role.
I accept Sha23, Corollary 7.44 on page 83, with the multiplicity convention of Theorem 7.43 on page 81 and the recorded proof through page 84.
The argument principle remains an accepted input there.
I use Vou96, author edition arXiv v1, Corollary 2 on page 4, at statement scope for \(d\,h(\alpha)=\mu\) with \(d\ge2\) and \(\alpha\) nonzero and nontorsion.
The determinant proof and numerical verification lie outside that inspection.
I accept Smy71, published page 169, at the retained inspection of pages 169–175, whose coefficient lemma qualification leaves the strict theorem applicable.
JT26, arXiv v1, §2, sets the absolute resultant convention.
BV19b, arXiv v2, §2, Claim 2, supplies a comparison for the Sylvester estimate, which v11 proves locally for its own columns.
The questioned growth statements in that source are unused.
I checked the local source records and the applications here without separately auditing the original publications or repeating the full chain behind v10.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1001_v11.md#origin) | I checked the scope of the representation problem for the full family. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1001_v11.md#statement) | I checked the shrinking records, the order of choices, (1)–(10) and the precise conditional conclusions. |
| [Finding](#finding) | [Consecutive readings](../../claims/Yin_C_G1001_v11.md#lags) | I checked (11)–(12), both shifts, the integral basis changes, the cost and the content in (2). |
| [Finding](#finding) | [Interior circles](../../claims/Yin_C_G1001_v11.md#potential) | I checked (13)–(16) with uniform constants for every eligible radius, angle and preceding degree. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G1001_v11.md#matching) | I checked (17), the endpoints, cutoff, multiplicities and cumulative error in (4). |
| [Finding](#finding) | [Decrement](../../claims/Yin_C_G1001_v11.md#drop) | I checked (5), the conditional Salem case and the complete sequence of drops. |
| [Finding](#finding) | [Additive orders](../../claims/Yin_C_G1001_v11.md#order) | I checked content removal, the exponent and both divisibilities in (6). |
| [Finding](#finding) | [Intersections](../../claims/Yin_C_G1001_v11.md#intersection) | I checked (18), the nonmonic determinant and the index recursion in (7). |
| [Finding](#finding) | [Norm bounds](../../claims/Yin_C_G1001_v11.md#product) | I checked both parts of (8), the lifted resultants and the exclusion for three lists. |
| [Finding](#finding) | [Reversals](../../claims/Yin_C_G1001_v11.md#reversal) | I checked (19), the lower bound for the remainder and every identity in (9)–(10). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1001_v11.md#limits) | I checked the primitive endpoint test, trace divisibility, representation length and strict comparison. |
| [Finding](#finding) | [C933 v35 strict minima](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the reduction in (9) for all integer competitors. |
| [Finding](#finding) | [C1001 v9 preceding degree](../../claims/Yin_C_G1001_v9.md#records) | I checked the least degree attaining the previous minimum and the monic trace direction. |
| [Finding](#finding) | [C1001 v9 trace interpolation](../../claims/Yin_C_G1001_v9.md#lags) | I checked the cancellation and the extension of (7) to every positive lag. |
| [Finding](#finding) | [C1001 v6 integral order](../../claims/Yin_C_G1001_v6.md#order) | I checked the order, integral representatives and lift. |
| [Finding](#finding) | [C1001 v2 reciprocal pairs](../../claims/Yin_C_G1001_v2.md#coordinates) | I checked the embedding and trace conventions. |
| [Finding](#finding) | [C1001 v2 dual and discriminant](../../claims/Yin_C_G1001_v2.md#discriminant) | I checked the dual pairing, product of derivative moduli and Vandermonde bound. |
| [Finding](#finding) | [C1001 v10 return law](../../claims/Yin_C_G1001_v10.md#statement) | I checked the parameters, full family, thresholds and simultaneous scope of (1)–(7). |
| [Finding](#finding) | [C1001 v10 initial modulus](../../claims/Yin_C_G1001_v10.md#group) | I checked the dyadic range and the weighted bound for the full group. |
| [Finding](#finding) | [C1001 v10 generation](../../claims/Yin_C_G1001_v10.md#inputs) | I checked the probability intersection and additive generation on each selected list. |
| [Finding](#finding) | [C1001 v10 translation](../../claims/Yin_C_G1001_v10.md#difference) | I checked the additive order, the three sufficient inequalities and both powers in the reading identity. |
| [Finding](#finding) | [C1001 v10 length](../../claims/Yin_C_G1001_v10.md#limits) | I checked the limits of generation and the measure of the direct lift. |
| [Finding](#finding) | [C1001 v10 selected evidence](../../claims/Yin_C_G1001_v10.md#decision-whole-order) | I checked the decision selecting R2939 for this fixed input. |
| [Finding](#finding) | [C345 v73 finite estimate](../../claims/Yin_C_G0345_v73.md#statement) | I checked the finite inequality for separable monic integer polynomials. |
| [Finding](#finding) | [C345 v73 confluence](../../claims/Yin_C_G0345_v73.md#determinant) | I checked the factorial normalization and the cost at the chosen multiplicity. |
| [Finding](#finding) | [C901 v320 reflected energy](../../claims/Yin_C_G0901_v320.md#center) | I checked the ordered pair argument with the current degree in the radius. |
| [Finding](#finding) | [C904 v226 complete drops](../../claims/Yin_C_G0904_v226.md#records) | I checked the tail comparison in (6) and its transfer to the eventual global minima. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable formula with unit-circle roots, leading coefficient and monomial invariance. |
| [Finding](#finding) | [Sha23 inspection](../literature/Sha23/Yin_U001.md#sha23-u001) | I checked the recorded inspection of pages 81 and 83–84 and its limits. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the holomorphic functions, strict boundary comparison and open disk counts with multiplicity. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the strict total-measure bound and both uses of Corollary 2. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient power and root multiplicity convention. |
| [Finding](#finding) | [BV19b](../literature/BV19b/Yin_U002.md#bv19b-collision-partitions) | I checked the Sylvester comparison in Claim 2 at its stated scope. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the published proof inspection and the coefficient lemma qualification. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict threshold, algebraic integer hypotheses and treatment of the root one. |
| [Finding](#finding) | [R2939](Yin_R_G2939_v1.md#finding) | I matched the reviewed v10 prefix and checked the coverage of the full family, generation and translation. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited assignment context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted objective and normalization to delimit this intermediate finding. |
| [Finding](#finding) | [Generation question](../../strategies/Yin_S_G0001.md#generation) | I checked the cited distinction between generation and bounded length as context only. |
