---
author: Yin
---

# Independent review of small Mahler measure in an integral family with two generators

## Finding

At 2026-12-26T03:38 UTC I found no mathematical gap in [C345 v953](../../claims/Yin_C_G0345_v953.md#statement).
I recommend acceptance of both theorems and both applications at their stated scopes.
Theorem 1 has one threshold for the union of the two tests at fixed \(\lambda,H\), with no bound on source degree, multiplicities or the integer change of generators.
Theorem 2 requires the bound \(r_0\) on the number of factors.
The record application gives necessary conditions on a hypothetical sequence.
Neither an unrestricted positive gap nor a sequence of positive measures tending to zero follows.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context and had no part in proof development or repair.
I checked the entire 429-line, 23,599-byte working candidate with SHA-256 `A6E8682925AA2A35F3AEBA89D2E7A42CFEE76A633AC5F71D9E4AE62B63B84154`, before any assessment append.
I received the fixed input, scope, startup facts and human requirements without development dialogue, defenses or prior verdicts on the candidate.
I formed my first findings from the candidate and the mathematical passages of the cited inputs before consulting their selected decisions, source inspection accounts and prior review findings.
This is an isolated intermediate mathematical review, with no Claim adoption, Task verdict or proof-assistant verification.

### Contact and the common multiplier

The circle formula uses total natural logarithms and counts every root.
Removing powers of \(z\) leaves the circle modulus unchanged, and a nonzero constant term gives \(m(P)\ge\log|P(0)|\).
In (3) both individual measures therefore lie in \([0,1]\).
The agreement modulo \(z^N\) passes to \(X/Y\) since \(Y(0)=1\).
In C917 v94 (1) the root order and the power are both one, \(A=B=1\), the approximant height and degree vanish, \(V=d_X+d_Y\le2D\), and \(j=4D\) is independent of \(N\).
Thus \(4(j-1)/N\le16/\lambda\) and \((V+W)/N\le2/\lambda\), giving exactly the displayed upper bound, say \(K_\lambda\).

The reflections in v87 have the same positive normalization, including for constants.
With one entry of weight one on either side, the mean log Euclidean norm dominates \(h(X,Y)\ge0\).
Dividing v87 (2) by \(j\), dropping only the nonnegative energy and using \(1-V/(2j)\ge3/4\) gives
\[
 \tfrac34 h(X,Y)+\frac{\log|\operatorname{Res}(X,Y)|}{8D}
 \le \log\rho_j(O)+m(Y).
\]
Doubling gives (3) with \(C_\lambda=2(K_\lambda+1)\).
This keeps the denominator loss and permits a negative log resultant.

For (4) coprimality makes the boundary maximum strictly positive.
Reflection of an interior root \(\alpha\) increases the squared modulus of its linear factor by \((1-|\alpha|^2)(1-|z|^2)\), also for \(\alpha=0\).
Circle factors have the Poisson extension of their integrable log modulus by the radial limit of the log series in \(L^2\).
Consequently \(|O|\) majorizes both moduli inside the disk.
For the integral series \(B/A\) the first \(N+1\) coefficients of \(O(0)A/O\) start with one and give the corresponding truncation of \(O(0)B/O\) upon multiplication.
Parseval bounds the combined squared sum by \(2e^{2H_0}\) at every \(N\), including zero.
The point torus in C934 v12 therefore gives \(H_N\le H_0+\tfrac12\log2\).
The reduced numerator and normalized denominator are \(B,A\) since \(A(0)=1\) and they are coprime.
Equation (2) there supplies the same multiplier for both.
Removing a signed Laurent unit preserves both lengths and leaves a monic integral product with torsion roots and constant term of modulus one.
Its measure vanishes, and the length bound controls support because the coefficients are integers.

### The bounded family in Theorem 2

Galois invariance and integrality give \(P,Q\in\mathbb Z[z]\), with \(P(0)=1\) and \(Q(0)=r\).
At any zero of \(f_i\) only the summand omitting \(i\) survives, even for multiple zeros.
Reversing \(f_i\) gives a monic polynomial over algebraic integers, so the reciprocal roots are algebraic integers.
The resultant of two factors is a signed product of their cross differences with multiplicity.
The product over ordered distinct pairs is invariant, integral and nonzero.
Hence the logarithm of its absolute value is nonnegative.
When \(m(P)\le1\), nonnegativity of each \(m(f_i)\) gives the pairwise measure hypothesis in (3), and summation with the same \(D\) gives \(\sum_{i\ne j}h(f_i,f_j)\le r(r-1)C_\lambda\).

Off finitely many zeros, subtract \(\log|f_1|\) from the pointwise log maximum and bound the result by the sum of the positive log ratios.
The integrals of these positive log ratios are \(h(f_1,f_i)-m(f_1)\), giving exactly the term \(-(r-2)m(f_1)\) after adding back \(m(f_1)\).
All pair heights are nonnegative.
Writing \(M=\max_i|f_i|\), the bounds \(|P|\le M^r\) and \(|Q|\le rM^{r-1}\) give the height bound with error \(r\log r\).
Choose a single integer length bound \(L\) in (4) using the maximum of these height bounds over \(2\le r\le r_0\).
For \(A=P^{r-1}\) and \(B=Q^r\) the fixed-support gap gives
\(m(P)\ge\min(1,\eta_L/(r_0-1))\) whenever \(m(P)>0\), including the omitted range \(m(P)>1\).
This uses no restriction to a pencil.

### Translation and degree loss in Theorem 1

In a counterexample sequence take the monic squarefree part \(T\) over the integers.
Since every \(P_y\) has constant term one, removing repeated copies preserves strict positivity and gives \(0<\mu\le m(F)\).
Translation \(U\mapsto U-kV\) with \(y\mapsto y-k\) preserves the factors, \(b,D\) and the form (2) in both directions.
For the second test, the nonzero entries of the first column are bounded by \(e^H\) using the constant terms.
A fixed unimodular operation for each of finitely many possible columns has bounded maximum row sum and yields \((gU+jV,lV)\) with \(g\ge1\) and \(|l|\ge1\).
Rounding \(-j/g\) gives a coefficient of \(V\) of modulus at most \(1/2\) in \(U-kV-(gU+jV)/g\).
The resulting height bound is uniform even for unbounded second columns.

For the first test, the distinct roots of the monic \(T\) give \(R\ge1\) by the discriminant.
The two extreme fibers are coprime and agree through degree \(b-1\).
Their degree-\(D\) reversals are monic, and \(U^\vee,V^\vee\) have no common zero even at zero.
At each root \(\xi\) of \(X^\vee\) one has \(Y^\vee(\xi)=(a-c)V^\vee(\xi)\).
Multiplying with multiplicity gives \(|\operatorname{Res}(X^\vee,Y^\vee)|=R^D|\operatorname{Res}(X^\vee,V^\vee)|\).
Interchanging entries then retains \(|\operatorname{lc}V^\vee|^D\) for both \(X^\vee\) and \(U^\vee\), including constant \(V^\vee\).
This proves the lower bound one from the nonzero integral resultant.
If both \(X,Y\) lost degree, their difference would force \(\deg V<D\) and then \(U=X+aV\) would also have degree below \(D\).
Padding by zeros in the shorter reversal multiplies the absolute resultant by
\(|\operatorname{lc}X|^{D-d_Y}|\operatorname{lc}Y|^{D-d_X}\), also when one fiber is constant.
The logarithm of this padding factor is at most \(D(m(X)+m(Y))\le D\mu\).
Thus (3) costs at most \(\mu/4\) beyond \(C_\lambda\).
Conjugation gives \(2|\Im a|\le R\), so rounding \(\Re a\) gives \(|a-k|\le R\).
The difference of the fibers bounds \(R|V|\) by twice their maximum modulus, proving the factor three.
The larger of the two resulting height bounds works on a sequence alternating between the tests.

### Concentration and logarithmic energy

Apply (4) after translation with a fixed integer \(L\ge1\).
For \(W_y=A-yB\), the constant has modulus one and there are at most \(2L\) terms.
In BS13 Theorem 2.1 the frequencies are purely imaginary, so the exponential factor is one.
On a positive-length sublevel set with \(l\ge2\) terms the relative length is at most \(K t^{1/(l-1)}\le K t^{1/(2L-1)}\).
The one-term case has empty sublevel set for \(t<1\).
Integrating the distribution of \(\log(M_y/|W_y|)\) gives the loss \(K/\eta\) in (5).
Choose \(j\) with \(B_j\ne0\).
The coefficient bound gives \(M_y\ge |A_j-yB_j|\ge |y|-L\) since \(B_j\) is a nonzero integer.
This bounds every translated source root by \(L+\exp(1+K/\eta)\).
For bounded \(r\) the completed squarefree product is a nonzero integer polynomial with at most \((2L)^r\) terms and measure \(\mu>0\).
A bounded subsequence would contradict the univariate gap, so \(r\to\infty\).

Off the poles the two log identities for \(\Phi\) and the moment of \(\nu\) follow by subtracting \(\log|V|\).
Here \(q=m(V)\ge0\) by integrality.
Since \(|B|\le L\) and \(M_y\ge1\), the sublevel bound applies with \(Lt/M_y\) for \(Lt<1\), and the trivial bound suffices otherwise.
Integrating the resulting disk mass bound up to \(t\) with \(du/u\) proves (6).
In particular the negative part of the kernel is uniformly integrable near every center.
The positive part is bounded by \(\log2+\log^+|x|+\log^+|y|\).
These bounds give absolute integrability for \(\nu\otimes\nu\) and continuity of \(\Phi\) by domination for each truncation on compact sets and uniform removal of the truncation.

For (7) the radius-\(1/r\) mean about a center replaces the distance by its maximum with \(1/r\).
The mixed energy therefore differs from \(\mu/r-q\) by a quantity in \([0,KL^\eta r^{-\eta}/\eta]\).
The diagonal weights sum to \(1/r\) and each diagonal energy equals \(-\log r\).
A second averaging for distinct centers gives at least the log center distance, even for overlapping circles.
The ordered sum is \(\log|\operatorname{disc}T|\).
The circle means bounded below by \(-\log r\) and the compact support of \(\sigma\) control both signs in its self-energy.

For a normalized disk restriction \(\nu_R\) of positive mass, the variation of \(\nu_R-\sigma\) is dominated by \(\nu_R+\sigma\).
Thus the compact mass-zero inequality for the reciprocal-distance logarithm applies and gives \(E(\nu_R-\sigma)\le0\) with the candidate's sign.
Absolute integrability of the mixed and self kernels and normalization by masses tending to one justify the limit at each fixed input.
The determinant is nonzero since \(U/V\) has a pole at zero.
Factoring the two denominators almost everywhere now gives
\[
 q\le q+\int\Phi\,d\nu=2q+E(\nu)
 \le 2q+2E(\nu,\sigma)-E(\sigma).
\]
The term \(-2q\) from the mixed energy cancels exactly, giving (8) with constants independent of the source degree.

Multiplication by \(C(z)C(w)\) preserves the measure and leaves at most \(2L^2\) terms.
For each fixed input, \(n\) larger than the span of the first exponents prevents distinct monomials from colliding under \(w=z^n\).
The shortest nonzero relation has sup norm \(n\) since all relations are multiples of \((-n,1)\).
Lawton's limit applies even with circle zeros, and positivity of the multiplicative measure permits taking logarithms.
The closed univariate gap set contains the limit separately for each input.
Only then does (8) force eventual exact vanishing.
No uniform specialization rate is needed.

### Equality in (8)

At zero determinant measure, \(q=0\) and the continuous nonnegative \(\Phi\) vanishes on the support of \(\nu\).
Estimate (5) bounds this support.
Any circle pole would give open arcs of positive measure above arbitrarily high levels, since coprimality rules out cancellation.
The leading coefficient of \(V\) has modulus one and all roots of \(V\) lie in the closed disk.
The first nonzero integer coefficient forces the product of the nonzero root moduli to be at least one.
Any such root would therefore lie on the circle, which has no poles, so \(V=\epsilon z^b\).
Continuity and full support of Haar probability give the entire image as support.

If \(\deg U\le b\), the coefficient \(u_b-\epsilon y\) either vanishes or is leading and has modulus at most one.
Substituting the image value at \(z\) gives \(|U(z)-u_b z^b|\le1\), so Parseval leaves only the constant one after subtraction.
For \(n=\deg U>b\), zero measure and constant term one force the common leading coefficient \(s=\pm1\) and all roots of every image fiber onto the circle.
The conjugate reversal multiplied by \(s\) has the same roots with multiplicity and leading coefficient.
Subtracting the identities for two distinct image values forces \(n-b=b\).
The middle coefficient is real for \(s=1\) and purely imaginary for \(s=-1\), so the stated choices of \(\gamma\) give real \(L\) with \(\gamma s=\bar\gamma\).

The extreme frequencies make the image a nondegenerate interval.
For each \(t\) in it, \(|L-t|=|P_y|\) on the circle for the corresponding image value \(y\).
In the other order of integration the quadratic has root sum \(4(L(z)-c)/l\in[-2,2]\) and product one, including double roots at the endpoints.
The log average is \(\log(l/4)\).
The bounded positive part and finite iterated integral give integrability of the negative part by Tonelli, hence \(l=4\).
At the \(2b\) specified points the signed residuals are nonpositive, and every frequency \(|j|<b\) has zero alternating sum there.
Each residual vanishes, and multiplication by \(z^{b-1}\) gives degree at most \(2b-2\), including \(b=1\).
The zero polynomial forces \(c=0\) by the constant coefficient and removes all intermediate frequencies.
Undoing translation changes only the integer coefficient at degree \(b\).
This proves (2) in both cases.

### Trace and rotation applications

The trace pair is coprime by evaluation at nonzero common roots and \(U(0)=1\).
Its extreme exponents give \(D=2n\), \(b=n-\deg B\), so \(\deg B\le(1-\rho)n\) gives the first test with \(\lambda=\rho/2\).
The second test needs only a fixed height bound for an eligible pair of combinations.
The upper exponent of \(V\) is \(n+\deg B\), so its monomial form forces \(B=\epsilon\) and \(b=n\).
Monicity of \(U\) then forces \(s=1\).
The trace identity and injectivity of substitution into \(z+z^{-1}\) give \(A=C_n+k\).
The displayed \(G\) has integer coefficients, constant one and degree \(2\deg S\), since each extreme coefficient contains \(\epsilon^{2\deg S}=1\).
The identity \(F(z)=G(z^n)\) preserves total measure by Haar invariance and lowers the competing degree for \(n\ge2\).

For strict records the coefficient bounds at measure at most \(\log2\) give attainment at each degree bound.
Under failure of the unrestricted gap the positive minima decrease to zero, so there are infinitely many strict decreases.
Strict decrease excludes zero roots and proper factorizations, and eventually both extreme coefficients are units.
Smyth's strict threshold gives reciprocity for the monic irreducible minimizer, hence constant one and even degree by inverse pairing without fixed points.
For a root \(\alpha\), write \(K=\mathbb Q(\alpha)\) and \(J=\mathbb Q(\alpha^n)\).
All extensions of each embedding of \(J\) give the same modulus on \(\alpha\).
Thus the unit \(\beta=\mathrm N_{K/J}\alpha\) satisfies \(m(P)=[J:\mathbb Q(\beta)]m(\beta)\), with \(m(\beta)\) taken on its minimal polynomial.
A proper subfield would give a lower-degree positive competitor, excluding degree loss even for the fourth power.

Pairing opposite indices gives a phase sum in \(\{0,\pm2\}\) for even differences and \(\pm\sqrt2\) for odd differences.
Equal indices contribute integers at even degrees.
The half sum and scaled difference therefore give integral even \(U\) and odd \(V\).
A common root of \(X,Y\) would give distinct conjugates with ratio \(-1\) or \(\pm i\), impossible by fourth-power preservation.
Hence \(V\ne0\), the pair is coprime, \(D=2d\) and \(\deg V<2d\).
With the two source values \(\pm\sqrt2\) the product is \(XY\) and has measure \(4m(P)\).
In (2) the case \(s=0\) cannot give degree \(2d\), and otherwise \(b=d\) contradicts odd \(V\) and even \(d\).
A positive subsequential lower bound on \(b/d\) would give a fixed first test with half that bound.
A bounded subsequence of the infima would give a fixed second test by choosing combinations with height at most the corresponding infimum plus one.
Both contradict Theorem 1, proving (9) without assuming attainment.

In the last identity both rotated quotients contain \(P(iz)/P(-iz)\), while the remaining factors are \(P(z)/P(-z)\) and its inverse.
Taking log moduli and the triangle inequality gives the stated norm bound.
A bounded subsequence for the latter norm would trigger C147 v198 since the two constant terms are one and the measure sum is \(2m(P)\to0\).
The polynomials are coprime by degree preservation under squaring and have nontorsion roots by irreducibility and positive measure.
This excludes a finite signed binomial quotient.
Finally \(2h(X,Y)=m(X)+m(Y)+\|\log|X/Y|\|_1\) and the fixed invertible matrix changes height by a bounded amount in either direction.

### Input evidence and limits

I found the indicated source evidence sufficient at these interfaces.
I used the local inspections of Den09 v1, §1 and Theorem 14, Hay59 (1.2) with the real log modulus, JT26 v1 §2 for the resultant convention, BS13 Theorem 2.1, DS17 v2 Theorem 2 in one variable and Smy71 p. 169 through the record lemma.
For a single monomial the gap follows directly from its integer coefficient.
The energy sign agrees with FMT24 Remark 3 after Corollary 5 as recorded in C855 v7 and R1530.
I accepted the established statements at these scopes without a new audit of the original external proofs.

I compared the selected decisions and the applicable reasoning, relationships and bindings in the findings below.
For each available earlier candidate digest I compared the current text before the assessment sections in UTF-8 with LF and one final newline.
C934 v12, C345 v952, C933 v35 and C147 v198 reproduce the respective digests.
C917 v94 and v87, C147 v199 and C855 v7 do not reproduce the digests in R1647, R1628, R1473 and R1530.
This comparison does not locate the differences or establish byte identity for those earlier findings.
I checked the analytic denominator and energy sign directly as above and compared the current finite estimates with their detailed arguments at the uses in (3).

In v94 the Euler derivative of the logarithm vanishes to order at least \(N\).
One disk factor clears each distinct interior pole, and the regular level keeps the Green domain away from those points.
The real logarithm is single-valued there even around holes.
The Green estimate retains \(N^2\) after squaring, giving \(2N^2\int_0^1 r^{N-1}\log(1/r)\,dr=2\).
The four radial groups separated by sign have combined center value \(\sum |a_i|/(2N)\) before the constant group, which costs at most as much.
For the approximant one the reflected depth cost is at most \(m(X)+m(Y)\).
Reversing the two row blocks gives the same truncated minimum, so the boundary mean bound applies to \(j\) without the restriction \(j\le N\).

In v87 the normalized analytic multiplication row is contractive and its compressed Gram determinant is \(|A(0)|^{2N}J_N^2\).
Successive Schur complements are at most one.
The commutator is formed on the full nonnegative modes, where the omitted negative indices give \(+\sum_{k\ge1} k\beta_k\overline{\alpha_k}\) in the trace.
Exponential entry decay of the commutator controls both tails along the path and the inverses converge uniformly for large compressions.
Taking the real part gives twice the two-sided Fourier pairing before division by two in the log volume.
Monotonicity then supplies the lower estimate at every finite length.
The damped distance comparison loses at most the damping parameter per cross pair, and the Poisson evaluation cancels the \(V_P\bar q\) term in (11).
The joint log norm converges uniformly by coprimality, the Fourier energy is lower semicontinuous, and reverse column distances give the product of the nondecreasing minima.
These checks support the two finite inequalities used here without extending any old review to changed material.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Introduction](../../claims/Yin_C_G0345_v953.md#small-mahler-measure-in-an-integral-family-with-two-generators) | The complete product, pole order and the three forms under the hypotheses of Theorem 1. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v953.md#statement) | Measure normalization, (1)–(2), both theorems, full multiplicities and exact uniformities. |
| [Finding](#finding) | [Contact](../../claims/Yin_C_G0345_v953.md#contact) | Complex inputs, reflection, both finite inequalities and the resultant term in (3). |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_G0345_v953.md#short) | Poisson majorization, all truncations, normalization, (4) and the one-variable gap. |
| [Finding](#finding) | [Disjoint factors](../../claims/Yin_C_G0345_v953.md#disjoint) | Galois products, coprimality, pair heights, both homogeneous powers and the gap in Theorem 2. |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0345_v953.md#translate) | Positive squarefree reduction, both tests, integral row operation, reversal, constants and degree drops. |
| [Finding](#finding) | [Image measure](../../claims/Yin_C_G0345_v953.md#measure) | All complex levels, (5)–(6), source degree divergence, poles, integrability and continuity. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0345_v953.md#energy) | Overlapping circles, discriminant, mass-zero limit, denominator cancellation in (7)–(8) and the order of the two limits. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0345_v953.md#equality) | Support, exclusion of poles, both degree cases, reversal, both signs, interval average, alternation and undoing translation. |
| [Finding](#finding) | [Rational trace maps](../../claims/Yin_C_G0345_v953.md#trace) | Both hypotheses, trace identity, sign, measure and degree of the competitor. |
| [Finding](#finding) | [Four rotations](../../claims/Yin_C_G0345_v953.md#rotations) | All record hypotheses, integral pair, coprimality, both limits in (9), quotient identity and independent height comparison. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total natural log measure, zeros and the multivariable integral. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) with circle zeros after removal of powers at zero. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2, fixed term count in one variable for the common multiplier, bounded source degree and specializations. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant with actual leading powers, multiplicities and reciprocal-root differences. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, measurable sublevel sets, pure imaginary exponents and an absolute constant. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14, fixed polynomial with zeros and the sup norm of an integer relation. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection of the published theorem through C933 v35. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative bound on the monic irreducible record, excluding zero and one. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The constant endpoint issue does not enter the reciprocity conclusion. |
| [Finding](#finding) | [C917 v94](../../claims/Yin_C_G0917_v94.md#statement) | Complex estimate (1) with root order and power one, independent lengths and constant approximant. |
| [Finding](#finding) | [Discrepancy domain](../../claims/Yin_C_G0917_v94.md#discrepancy) | Pole removal, regular level and Green function used for (1). |
| [Finding](#finding) | [Log derivative](../../claims/Yin_C_G0917_v94.md#real-weights) | Real exponents, distinct interior depths and the normalized derivative. |
| [Finding](#finding) | [Green estimate](../../claims/Yin_C_G0917_v94.md#green) | Boundary mass, squared moment and five groups in (4)–(7). |
| [Finding](#finding) | [Reflection cost](../../claims/Yin_C_G0917_v94.md#transfer) | Original depths and reflected mean in (8)–(9) for approximant one. |
| [Finding](#finding) | [Row minimum](../../claims/Yin_C_G0917_v94.md#row) | Complex reversal and submean estimate giving (1) at the chosen length. |
| [Finding](#finding) | [C917 v87](../../claims/Yin_C_G0917_v87.md#statement) | Positive reflection and preservation of circle modulus. |
| [Finding](#finding) | [Weighted entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Two singleton lists, constants allowed and cross coprimality. |
| [Finding](#finding) | [Finite estimate](../../claims/Yin_C_G0917_v87.md#energy) | Inequality (2), both Fourier signs, ordinary resultant and the denominator loss. |
| [Finding](#finding) | [Smooth logs](../../claims/Yin_C_G0917_v87.md#smooth) | Normalized multiplication row, compression and monotone determinants. |
| [Finding](#finding) | [Commutator](../../claims/Yin_C_G0917_v87.md#commutator) | Order of factors, trace sign, decay and determinant limit for the finite inequality. |
| [Finding](#finding) | [Arithmetic term](../../claims/Yin_C_G0917_v87.md#arithmetic) | Damped cross distances, leading powers, energy and limit at fixed length. |
| [Finding](#finding) | [Column distances](../../claims/Yin_C_G0917_v87.md#minima) | Product formula and monotonicity through the middle inequality of (2). |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | Common analytic denominator and coefficient norm control, including a zero at the origin. |
| [Finding](#finding) | [C934 v12](../../claims/Yin_C_G0934_v12.md#statement) | Point torus, every finite minimum, normalized reduced denominator and simultaneous product (2). |
| [Finding](#finding) | [C345 v952 trace](../../claims/Yin_C_G0345_v952.md#statement) | Trace recurrence and measure under powering only. |
| [Finding](#finding) | [C345 v952 energy](../../claims/Yin_C_G0345_v952.md#energy) | Circle averaging and ordered discriminant sum, with the mixed potential shifted here by the denominator measure. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | Nonnegative reciprocal-log energy of compact real signed measures of mass zero and finite energy. |
| [Finding](#finding) | [C855 v7](../../claims/Yin_C_G0855_v7.md#sources) | FMT24 Remark 3 following Corollary 5 for the sign of the kernel. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Bounded-degree minima, strict records, reciprocity, unit norm and preservation of every power degree. |
| [Finding](#finding) | [C147 v198](../../claims/Yin_C_G0147_v198.md#gap) | Comparison (1) for the uncorrected opposite rotations with small measure sum and bounded log ratio norm. |
| [Finding](#finding) | [C917 v94 decision](../../claims/Yin_C_G0917_v94.md#decision-original-germ) | Finite upper estimate (1) for complex inputs and independent lengths. |
| [Finding](#finding) | [C917 v87 decision](../../claims/Yin_C_G0917_v87.md#decision-weighted-length) | Finite lower estimate (2) with the full resultant and additive terms. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Interior majorization and coefficient bound in the common denominator argument. |
| [Finding](#finding) | [C934 v12 decision](../../claims/Yin_C_G0934_v12.md#decision-specialized-denominators) | Simultaneous completion (2) in the absence of coefficient variables. |
| [Finding](#finding) | [C345 v952 decision](../../claims/Yin_C_G0345_v952.md#decision-monic-trace-rigidity) | Trace notation and circle estimates, with the unbounded-support extension checked here. |
| [Finding](#finding) | [C345 v172 decision](../../claims/Yin_C_G0345_v172.md#decision-disk-and-endpoint-reviewed) | Dirichlet sign for finite-energy differences of compact probabilities. |
| [Finding](#finding) | [C855 v7 decision](../../claims/Yin_C_G0855_v7.md#decision-detached-segment) | Reciprocal-distance sign and absolute integrability in the FMT24 source check. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Strict record descent and degree preservation by positive powers. |
| [Finding](#finding) | [C147 v198 decision](../../claims/Yin_C_G0147_v198.md#decision-small-comparisons) | Finite signed binomial conclusion at each fixed comparison bound. |
| [Finding](#finding) | [R1647](Yin_R_G1647_v1.md#finding) | Finite upper estimate (1) for complex inputs and independent lengths. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | Finite lower estimate (2) with the full resultant and additive terms. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Interior majorization and coefficient bound in the common denominator argument. |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | Simultaneous completion (2) in the absence of coefficient variables. |
| [Finding](#finding) | [R2109](Yin_R_G2109_v1.md#finding) | Trace notation and circle estimates, with the unbounded-support extension checked here. |
| [Finding](#finding) | [R0562 v172](Yin_R_G0562_v172.md#finding) | Dirichlet sign for finite-energy differences of compact probabilities. |
| [Finding](#finding) | [R1530](Yin_R_G1530_v1.md#finding) | Reciprocal-distance sign and absolute integrability in the FMT24 source check. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict record descent and degree preservation by positive powers. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Finite signed binomial conclusion at each fixed comparison bound. |
