---
author: Yin
---

# Nearest integers for the nonnegative lift in C1025 v8

## Finding

At 2027-01-01T11:15 UTC I found **no mathematical gap** in the [whole working candidate C1025 v8](../../claims/Yin_C_G1025_v8.md#statement), conditional on the still unassessed root data and real construction of C1025 v6.
I verified the entire 20,837-byte working file at SHA-256 `EE068C80BC5EE912C36D431C8FBE77973F3D9F79BD7757D87C70196D6F93CECC`.
Sheng Yin is the human record author.
I worked as a separately delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, scope, review questions and startup facts, including notice of separate reviews of v6 and v7.
I formed my initial findings from v8 and the relevant mathematical bodies of its dependencies with assessment histories withheld and without prior review findings, development dialogue or author defenses.
I then compared the relevant decisions, findings and local source evidence with the actual uses below.
The mathematical body of v7 remained unchanged when its proved decision selected R3282 and R3284 during this review.
I verified the match to their reviewed SHA-256 `F54E7090E7AE997DE6E2566B94E0C95A4BACE1D5D00A78582F8C0CEF0C550E93`.
I checked the cited parts of v6 at SHA-256 `806121B3A7F774FB191C96441CEB23F1C8B0AFE7234C34D137384D919C2E1348` and found no selected assessment there.
This review makes no separate assessment of v6.
This is an intermediate proof review with no Task verdict.

### The real lift and the arithmetic reduction

Expanding the trace polynomial gives the stated reciprocal polynomial with constant term one.
Modulo two the quintic has no linear factor and its remainder at the only irreducible quadratic is \(x\).
Gauss's lemma thus gives irreducibility over the rationals.
I recomputed all five pairs of endpoint values in v6 by integer substitution in \(10^{15}f(m/1000)\).
Their signs in order are \((-,+),(+,-),(-,+),(+,-),(-,+)\), so the disjoint intervals exhaust the roots.
The negative conjugates of \(x_5^2-4\) exclude a square in the totally real quintic field, giving degree ten for the exterior root \(\alpha\).
The four interior trace roots give four inverse pairs on the circle, and \(1.1<\alpha<2\) gives \(0<\mu=\log\alpha<1\).
A factor of degree \(0<j<p\) of \(X^p-\alpha\) over \(\mathbb Q(\alpha)\) would give \(w^p=\alpha^j\) by multiplying its roots.
Bézout's identity would then put a \(p\)-th root of \(\alpha\) in that field.
Its monic integral minimal polynomial has degree at most ten and coefficient sum at most \(3^{10}\), since all conjugate moduli are at most two.
Each of the finitely many possible roots can give \(\alpha>1\) at most once among its positive powers, excluding only finitely many primes.
The power substitution preserves probability arclength and total logarithmic measure.

In (1) the radial denominator is at least one by Cauchy–Schwarz, and \(K_\gamma(\gamma)=1\).
On the circle every kernel lies in \([0,1]\), whence \(0\le V\le1\).
Conjugation and inversion permute factors, and \(db(M-1)\le(1/10+o(1))d^5<s\).
Thus \(X^sV\) is real in its coefficients and polynomial of degree at most \(\ell\).
Vanishing of the difference from \(X^s\) at all distinct roots gives the quotient of degree at most \(\ell-d=2u\).
Rotation through \(2\pi/p\) permutes each group, and \(u=pn\) with \(n=5d^4-5\).
Dividing \(X^s(V-1)\) by \(P\) gives exactly \(-X^u H(t)(1-v(t))\).
The Laurent exponents in \(t\) are therefore in \([-n,n]\), and reciprocity makes \(g_{-j}=g_j\).

The maximum in (2) gives radius \(0.55\) simultaneously for every coefficient and embedding on a tail, independently of field degree.
For a nearest integer at distance below \(0.44\), each conjugate difference has modulus below \(0.99\).
Otherwise the midpoint of the two bounding integers is within \(0.06\) of the real target.
The product of the differences is the square of the displacement from that midpoint minus \(1/4\), of modulus at most \(0.61^2+1/4<1\).
In each case an algebraic integer has absolute norm below one and hence vanishes.
This forces integral coefficients, including zeros off the indicated residue class, and gives \(J_*=-X^uD(t)\) with the asserted uniform error.
All embeddings now give the same data.

Almost everywhere \(Y_*/P=X^u(H-D)\), and the poles of \(H\) produce only integrable logarithms.
The bound \(\max(1,|D|)\le2\max(1,|H|)\max(1,|H-D|)\) gives (4) with the subtraction of \(\mu\).
In C904 v343 take denominator \(P\), degree \(d\), numerator degree bound \(\ell\) and \(N=2\ell+d\).
The roots are distinct algebraic units and \(\prod_\gamma Y_*(\gamma)=(\prod_\gamma\gamma)^s=1\).
The triangular factor has diagonal one, and the complementary resultant leaves \(N-d-\ell=\ell\) full columns in the lower Gram bound.
With the factor \(1/2\) in the log determinant this gives
\[
 T(Y_*,P)\le Q_N(Y_*,P)/\ell
 \le (2+d/\ell)\bigl(T(Y_*,P)+\tfrac12\log 2\bigr).
\]
For \(J_*=0\) the height is the fixed integral of \(\log^+|P_0|\).
For the real lift the single complex embedding estimate applies because \(P,Y_{\mathbb R}\) have no common zero and \(P(0)=1\).
The contraction at scale one gives \(q_N/\ell\le(2+d/\ell)h_2\), and \(|Y_{\mathbb R}|\le1\) already bounds \(h_2\) by the same fixed integral plus \(\tfrac12\log 2\).
This also checks the bounded comparison in v8 without needing a rate for the real lift.

### Residues and phases

Differentiating \(f(2\cos x)\) at \(\theta_i\) gives \(-2\sin\theta_i f'(x_i)\), with the opposite sign at \(-\theta_i\).
For (5) let \(L_i,U_i\) be the displayed integer numerators bounding \(10^{30}A_i^{-2}\) and write the proposed endpoints as \(a_i/1000,c_i/1000\).
I checked \(L_ic_i^2>10^{36}>U_ia_i^2\) by integer multiplication for all four pairs.
In fact both differences exceed \(2\cdot10^{33}\) in every case.
Thus \(A_4\) is uniquely smallest, \(A<0.664\) and \(A-2A_4>0.552\).
Subtracting the cotangents removes every pole on the circle and leaves a fixed smooth periodic function.

For any proposed torsion relation, transitivity on the roots of the irreducible \(P_0\) allows a chosen neutral root to go to \(\alpha\).
Its omitted inverse is the only preimage of \(\alpha^{-1}\), so every other selected factor retains modulus one and the torsion value has modulus one.
This forces each selected exponent separately to vanish.
Each fixed nonconstant character therefore has bounded partial sums by geometric summation.
Product Fejér approximation gives qualitative equidistribution for continuous tests of the four angles.

### Peak estimates and uniform Fourier coefficients

Here \(S\sim (\sqrt{10}/10)d^{5/2}/\sqrt{\log d}\), so both \(S\) and \(n/S\) tend to infinity.
Over one neutral direction the nearest lifted angle has distance \(|x|/p\) and every other distance is at least \(\pi/p\), including at a tie.
The geometric sum bound gives \((p/M)^{2b}\) for those other kernels and \((Cp/M)^{2b}\) away from the fixed direction arcs.
For a nonunit root, \(|\log r|=\mu/p\), and the extreme terms give \(A_M(r)A_M(r^{-1})\ge e^{(M-1)\mu/p}/M^2\).
Both error bounds still decay faster than every power of \(d^{-1}\) after summing over \(d\) factors.
Since the loss from a product of the remaining factors is at most the sum of their kernels, the error on a chosen arc retains the factor \(1-K\), even at its zero.

The mean square of \(a-c\) for independent uniform indices is twice \((M^2-1)/12\).
Thus \(1-K\le\min(1,S^2x^2/12)\), and \(1-\cos z\ge z^2/4\) for \(|z|\le1\) gives \(K\le e^{-S^2x^2/32}\) on \(|x|\le p/M\) for \(M\ge2\).
With \(w=Sx\), the quadratic term of the squared modulus is \(-(1-M^{-2})w^2/(12b)\) and the remainder is \(O(w^4/b^2)\).
Raising to \(b\) gives \(e^{-w^2/12}\) in the limit.
The absolute difference divided by \(|w|\) is bounded by \(O(|w|)\) near zero and by an integrable Gaussian tail up to \(\sqrt b\).
For \(1\le M|x|/p\le2\pi\) the uniform limiting sinc modulus has a strict gap below one.
Farther out the modulus is at most \(1/2\).
The resulting exponential decay absorbs the \(O(\log d)\) integral of \(1/|x|\) on the outer region, where the model Gaussian starts at \(e^{-b/12}\).
These estimates prove both integral assertions of (6), including \(\int K=O(1/S)+o(1)\).

On a pole arc the integral of \((1-K)/|x|\) is \(O(1+\log S)\) by splitting at \(1/S\).
The residual product error is consequently \(o(1)\) there.
The bounded part times \(K\) tends to zero in integral norm and (6) treats the pole part, with exponentially small Gaussian corrections away from their respective arcs.
This gives (7) in \(L^1\) after combining the singular terms.
Splitting its Fourier integral into symmetric principal values is legitimate since these singularities cancel locally.

For \(j>0\) the constant cosine coefficient of \(\sin(jx)\cot(x/2)\) is one, giving \(-i/2\) for the half cotangent in probability arclength.
Replacing the Gaussian weighted half cotangent by the weighted \(1/x\) costs \(O(\int_0^\pi x e^{-S^2x^2/12}\,dx)=O(S^{-2})\).
The latter principal value coefficient, up to the omitted tail, is \(-i/\pi\) times the sine integral in (8).
Shifting multiplies by \(e^{-ij\theta}\), so opposite residues combine to \(-h_{\theta_i}\sin(j\theta_i)\) times \(E(j/S)\).
All integral norm errors bound every coefficient simultaneously, and the extension past \(\pi S\) costs at most a constant times \(\int_{\pi S}^\infty e^{-w^2/12}\,dw/w\), independently of \(j\).
Only the fixed smooth remainder contributes the separate \(O(1/j)\) bound.
Oddness gives zero principal value means for both pole kernels, keeping \(g_0\) bounded.

The Gaussian and its first moment justify differentiation under the integrals.
Integration by parts gives \(C'=-6tC\) and the half Gaussian integral gives \(C(0)=\sqrt{3\pi}\).
Hence \(E'=-2\sqrt{3/\pi}\,e^{-3t^2}\) and its integral on the positive half line is \(-1\).
In particular \(E(0)=1\) and \(E\) decreases strictly to zero.
For \(|j|>C_0 S\) with \(AE(C_0)<1/4\), the bound on \(|d_j|\) is at most \(3/4+o(1)\) uniformly.
Integrality gives (9), and the estimate for all remaining indices gives a uniform coefficient bound.

### The modulated limit and its singularity

On every fixed rescaled interval \([a,b]\) with \(0<a<b\), subtracting phase sums at the two endpoints and dividing by \(S\) gives \(b-a\) times Haar mean.
Uniform continuity extends this to continuous tests in position and angles.
Under Haar measure the phase function \(-\sum_i h_{\theta_i}\sin\Theta_i\) has the law of \(Z\) by translation, and conditioning on three angles shows that each single level has measure zero.
Away from a fixed band about \(|Z|E(t)=1/2\), (2) and (8) force the unique integer zero or the sign of the oscillation because \(|Z|\le A<1\).
Multiplication by \(F_j\) then yields the positive weight in \(\Phi\).
The band has vanishing limiting mass as its width shrinks by product integration and bounded convergence.
A rescaled interval of length \(\eta\) at zero costs \(O(\eta+S^{-1})\) for any fixed test.
For negative indices evenness of \(g_j\) forces the same rounding away from the band, and oddness of \(F_j\) reverses the weight.
This proves (10) for every allowed choice including ties, with no symmetry assumption on the integers.
The profile is bounded and continuous on the positive half line by the same null level argument, and vanishes once \(AE(t)<1/2\).

The two inverse branches for \(W_i\) each have absolute Jacobian \(1/\sqrt{w(r_i-w)}\), giving the factor \(1/\pi\) per angle.
For \(0<v<r_*\) the substitution in (11) gives \(v^3v^{-2}=v\) and the entire simplex.
Compact subintervals leave only the integrable product of inverse square roots of the \(y_i\) after any fixed number of derivatives.
At \(r_*\) only the vertex \(y_4=1\) can be singular because the minimum is strict.
Writing \(\delta=r_*-v\) and \(w=1-y_4\), the three remaining coordinates give \(w^{2-3/2}=w^{1/2}\) times a positive finite triangle integral up to bounded positive factors.
For \(v>r_*/2\) the ratio \(w^{1/2}/\sqrt{\delta+vw}\) stays bounded.
Differentiating the fourth denominator contributes the extra factor \(y_4/(2(\delta+vw))\), and all other derivative terms are nonnegative.
On \(\delta\le w\le1/2\) this gives a lower bound \(c/w\) for some \(c>0\) after triangle integration.
Thus \(D_0\) stays bounded and \(D_0'\) tends to positive infinity.

Since \(a(0)=A-1/2>r_*\) and \(a'=E'/(2E^2)<0\), the crossings of \(r_*\) and zero occur in that order at positive finite \(t_0,t_1\).
Between them symmetry doubles the positive tail integral, giving \(\Phi'=2(A-a)D_0(a)a'\).
In its derivative the coefficient of \(D_0'(a)\) tends to \(2(A-r_*)a'(t_0)^2>0\), and the two terms containing \(D_0(a)\) stay bounded.
Hence \(\Phi''(t)\to+\infty\) from the right at \(t_0\), inside the support.

### The arithmetic obstruction and its scope

The profile is strictly positive on \((t_0,t_1)\) by (11), so testing there shows that \(D\) is eventually nonzero.
Apply v7 with polynomial \(D\) over \(\mathbb Q\), support constant \(C_0\) and its identity embedding.
The sum of absolute coefficients is \(O(S)\), and \(F_j\) is the sum of the eight phases \(e^{\pm\mathrm i j\theta_i}\) with respective weights \(\mp h_{\theta_i}/(2\mathrm i)\).
Equation (10) supplies the required limit for every continuous compactly supported test, and the density can jump only at zero.

I checked the bounded height implication used here.
For the pair \((D,1)\) the finite maxima are one, and C904 v284 gives a sparse quotient with exponents bounded by \(2C_0SN(H)\) at any fixed height bound \(H\).
Multiplying the eight rotated denominators preserves a bounded term count and exponents of order \(S\).
The common maximum of the grouped moments in v7 is positive by the Vandermonde determinant, and normalization leaves a nonzero limiting vector on a subsequence.
Interpolation at the actual nodes controls the translated tests uniformly even as nodes merge.
The \(O(S)\) variation bound permits passage to the weak equation away from the finitely many limiting numerator positions.
The earliest nonzero translate has only earlier arguments in its forcing term.
On intervals shorter than all positive delays, the primitive identity in v7 first gives continuous endpoint extensions and then gains one derivative at each step.
The finite subdivision therefore forces finite one-sided derivative limits of every order.

A bounded-height subsequence would preserve (10).
Whether \(t_0\) lies inside a piece or at its endpoint, there is a right neighborhood on which the second derivative must stay bounded, contrary to the computed divergence.
This proves \(T(D,1)\to\infty\), and (4) and the determinant comparison give both assertions of (3).
The conclusion concerns the specified approximation of this real lift along substitutions of fixed positive measure.
It leaves arbitrary integral representatives and the original question about small positive total logarithmic Mahler measure open.

### Source evidence

I found adequate evidence for the stated uses in the cited local inspections.
McM02 supplies the exact polynomial, Den09 the natural logarithm and probability normalization, and Hay59 the centered Jensen formula including circle zeros.
This gives the total measure with \(\log|c|\) for leading coefficient \(c\).
I used Sha23's full-circle definition at the top of page 97, the qualitative product approximation in Tao10 and the nonnegative product theorem in Tao11 for the bands.
The incorrect integration limits below Sha23 (8.1), the disputed Lipschitz rate in Tao10 and the repeated integration order in the preliminary Tao11 Theorem 1.7.21 play no role.
I checked the local arguments and the applicability of the recorded source passages without independently auditing the original publications or the full upstream chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Purpose of v8](../../claims/Yin_C_G1025_v8.md#origin) | I distinguished the nonnegative lift from the earlier partial fraction construction. |
| [Finding](#finding) | [C1025 v8 statement](../../claims/Yin_C_G1025_v8.md#statement) | I checked (1)–(3), the coefficient and embedding quantifiers, both comparisons and the fixed positive measure. |
| [Finding](#finding) | [Arithmetic reduction](../../claims/Yin_C_G1025_v8.md#reduction) | I checked both norm arguments, the residue class, symmetry of the real coefficients, (4) and the resultant. |
| [Finding](#finding) | [Neutral residues](../../claims/Yin_C_G1025_v8.md#residues) | I checked the trace identity, root intervals, strict rational bounds in (5), cotangent signs and four phase independence. |
| [Finding](#finding) | [Single peak](../../claims/Yin_C_G1025_v8.md#kernels) | I checked the angular and radial estimates, the product error, the central scale and both tails in (6). |
| [Finding](#finding) | [Uniform coefficients](../../claims/Yin_C_G1025_v8.md#coefficients) | I checked (7)–(9), the principal values, the Gaussian constants and uniformity for every index. |
| [Finding](#finding) | [Rounding limit](../../claims/Yin_C_G1025_v8.md#profile) | I checked (10) on both half lines with all ties, the vanishing enlargement and the exceptional interval at zero. |
| [Finding](#finding) | [Interior threshold](../../claims/Yin_C_G1025_v8.md#threshold) | I checked (11), the two Jacobians, differentiation, the singular vertex and the positive divergence from the right. |
| [Finding](#finding) | [Divergence](../../claims/Yin_C_G1025_v8.md#conclusion) | I checked the nonzero limit, every hypothesis of v7, the subsequence contradiction and the scope of (3). |
| [Finding](#finding) | [C1025 v6 setting](../../claims/Yin_C_G1025_v6.md#statement) | I checked the lengths, the real comparison in (2) and the distinction from the cell in (4)–(5). |
| [Finding](#finding) | [C1025 v6 kernels](../../claims/Yin_C_G1025_v6.md#peaks) | I checked the radial normalization, interpolation, reality, symmetry, exponent bound and the identification of the real lift. |
| [Finding](#finding) | [C1025 v6 substitutions](../../claims/Yin_C_G1025_v6.md#roots) | I checked the five isolations, irreducibility, root moduli and measure after prime substitution. |
| [Finding](#finding) | [C1025 v6 costs](../../claims/Yin_C_G1025_v6.md#costs) | I checked the single embedding upper estimate for the real lift and the integral comparison. |
| [Finding](#finding) | [C1025 v7 criterion](../../claims/Yin_C_G1025_v7.md#statement) | I checked (1)–(2) for the actual integer Laurent polynomials and eight phases, including persistence on subsequences. |
| [Finding](#finding) | [C1025 v7 denominators](../../claims/Yin_C_G1025_v7.md#sparse) | I checked the bounded height input for the pair with one and the fixed number of rotations. |
| [Finding](#finding) | [C1025 v7 weak equation](../../claims/Yin_C_G1025_v7.md#translations) | I checked moment normalization, coalescing nodes and passage to the test identity. |
| [Finding](#finding) | [C1025 v7 regularity](../../claims/Yin_C_G1025_v7.md#local) | I checked the primitive identity, the polynomial ambiguity and the one-sided derivative limits. |
| [Finding](#finding) | [C1025 v7 partition](../../claims/Yin_C_G1025_v7.md#intervals) | I checked the direction of the shifts and why a finite partition excludes the interior singularity. |
| [Finding](#finding) | [C904 v343 comparison](../../claims/Yin_C_G0904_v343.md#statement) | I checked both bounds in (3) at the actual length and with unit resultant. |
| [Finding](#finding) | [C904 v343 volumes](../../claims/Yin_C_G0904_v343.md#graph) | I checked the triangular factor and the adjoint in the Gram identity. |
| [Finding](#finding) | [C904 v343 upper bound](../../claims/Yin_C_G0904_v343.md#upper) | I checked the contraction at the given coefficients and the normalization by the matrix size. |
| [Finding](#finding) | [C904 v343 lower bound](../../claims/Yin_C_G0904_v343.md#complement) | I checked the complementary resultant and the surviving full columns for numerator degree at most the allowed bound. |
| [Finding](#finding) | [C904 v338 normalization](../../claims/Yin_C_G0904_v338.md#compression) | I checked the analytic contraction with scale one at a continuous positive boundary norm. |
| [Finding](#finding) | [C345 v674 independence](../../claims/Yin_C_G0345_v674.md#discrepancy) | I checked only the splitting field argument for one member of each neutral pair. |
| [Finding](#finding) | [C904 v284 sparse pair](../../claims/Yin_C_G0904_v284.md#statement) | I checked the univariate Laurent case of (1)–(3) used through v7. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the triangular effect of analytic division on the retained rows. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the rank contradiction and term count at a fixed height bound. |
| [Finding](#finding) | [C904 v284 support](../../claims/Yin_C_G0904_v284.md#lifting) | I checked the component argument giving the bound by sums of support differences in one variable. |
| [Finding](#finding) | [McM02 U002](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | I matched the coefficients to Table 6, row one, on printed page 180. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions of Section 1. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the applicability of Part I, Section 1.2, (1.2) with zeros on the circle. |
| [Finding](#finding) | [Hun74 primitive factors](../literature/Hun74/readme.md#primitive-products) | I checked the monic integral factor consequence of Lemma III.6.11 used in v6. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant product convention used in the determinant comparison. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | I checked qualitative approximation on a fixed product torus in the proof of Proposition 9. |
| [Finding](#finding) | [Sha23 Fourier convention](../literature/Sha23/readme.md#fourier-scope) | I checked the sign and normalized full-circle integration in the definition on page 97. |
| [Finding](#finding) | [Tao11 U001 product integration](../literature/Tao11/Yin_U001.md#fubini) | I checked the use of Theorem 1.7.15 for measurable nonnegative bands on a finite product. |
| [Finding](#finding) | [Tao11 U001 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | I checked the integrable majorants for shrinking bands and Gaussian limits under Theorem 1.4.49. |
| [Finding](#finding) | [EP17 comparison](../literature/EP17/readme.md#edition) | I distinguished the ordered differences in (3) on page 4 from the local interpolation argument in v7. |
| [Finding](#finding) | [R1835 source passage](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the recorded distinction between the definition and the erroneous limits in Sha23. |
| [Finding](#finding) | [R562 v811](Yin_R_G0562_v811.md#finding) | I checked the prior coverage of the omitted inverse in the independence argument. |
| [Finding](#finding) | [R2961](Yin_R_G2961_v1.md#finding) | I checked the prior coverage of C904 v343 (1)–(3), including the single embedding estimate. |
| [Finding](#finding) | [R2946](Yin_R_G2946_v1.md#finding) | I checked the prior coverage of the analytic contraction at scale one. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the prior coverage of the sparse quotient and exponent control used through v7. |
| [Finding](#finding) | [C1025 v7 decision](../../claims/Yin_C_G1025_v7.md#decision-regularity-of-coefficient-limits) | I confirmed the selection of the regularity conclusion for the unchanged proof. |
| [Finding](#finding) | [R3282](Yin_R_G3282_v1.md#finding) | I checked the reviewed v7 hash, endpoint regularity and the need for the actual coefficient limit. |
| [Finding](#finding) | [R3284](Yin_R_G3284_v1.md#finding) | I checked the reviewed v7 hash and the exclusion of every bounded-height subsequence. |
