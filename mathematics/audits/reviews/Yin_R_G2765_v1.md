---
author: Yin
---

# Independent review of separation and rank for a single quotient

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T21:56 UTC I found the full mathematical statement and argument of [C986 v40](../../claims/Yin_C_G0986_v40.md#statement) supported, including (1)–(7) and the consequences for shrinking strict records.
Sheng Yin is the human record author.
I was an isolated Codex reviewer with no role in developing the argument.
The supplied unassessed file had SHA-256 1485CDFFA505ABF93A59C75C608C91159646648013FA6880BC6BBDC2A91F70DB.
I verified that digest and reported my first findings from the candidate and mathematical passages of C986 v31 and v37 before consulting assessments, prior reviews or source inspections.

### Separation and the approximation hypotheses

After clearing Laurent powers, a zero of \(F\) at a root of \(P\) would force divisibility over the rationals and hence over the integers by primitivity.
Irreducibility and positive measure exclude torsion roots.
The product of rotations in v31 gives the common integral denominator of measure \(q\mu\).
At \(\beta=\alpha^q\) only the term over \(\alpha\) contributes to the pole, and the change of local variable contributes the same nonzero factor to every section.
For \(A(X)=\sum_{j\in I}a_jX^j\ne0\), the two leading coefficients are \(c\beta^{-h_i}\alpha^{-i}A(\alpha^{-1})\) for \(i=0,1\) with the same \(c\ne0\).
Since \(\deg A\le q-2<d\), neither vanishes, even at \(q=d\).
Their ratio has exponent \(1+q(h_1-h_0)\), coprime to \(q\) for all integer shifts.
Thus v31 (4) applies with order one, \(B=q\mu\le1\) and \(0<\lambda\le\mu\), so its decreasing function \(L\) gives \(e^{2H}\ge c_*L\).

Measurable angular branches give the fiber minimum, and the sum of the \(q\) losses bounds \(-\log W\) with integral at most \(q\delta\).
The triangular changes have determinant one even for complex subtractions.
For \(x\ge0\), \(\max(1,x)\le W^{-1/2}(1+\sqrt W x)\).
Factoring the denominator and \(\sqrt R\) out of the transformed maximum therefore gives
\[
  2\Phi(Va)\ge\log(c_*L/R)-2q\mu-q\delta
             \ge\log(c_*/c_0)-2\ge2.
\]
Circle poles have integrable logarithmic singularities.
Fiber orthogonality has factor \(1/q\) on the sum of squared values, and each section occurs at most twice, giving (1) even for extended integrals.
Under the second premise \(\Phi(V_j-U_j)\le\sqrt{m/k}\,J_{V-U}(\sqrt k/R)\) by \(\log(1+cx)\le c\log(1+x)\) for \(c\ge1\) and \(x\ge0\).
Under the first premise Cauchy–Schwarz gives the stated control by the weighted norm.
Consequently all columns have finite \(\Phi\), and the sum of the column logarithms with fixed enlarged arguments dominates the integrand of \(J_U(t)\) for \(0<t\le1\).
This justifies taking \(t\) small independently of any second moment assumption on \(U\).

### Packing in the two real spaces

The uniform word has covariance \((k/m)\mathrm{Id}\), including the endpoints \(k=1\) and \(k=m\).
The probability of error above \(1/4\) in \(\Phi\) is at most \(1/4\) by the squared norm estimate or by applying concavity of the square root and logarithm pointwise and then Markov's inequality.
All expectation interchanges here use nonnegative integrands.
Distinct good words have nonzero integral difference, so (4) and the triangle inequality give distance at least \(1/2>2/5\).
Since \(D\ge4\), this forces positive rank.
The projected squared length has mean \(kr/m\), leaving at least \(D/2\) good words within radius \(2\sqrt{kr/m}\).

On the real projection space the uniform ball covariance is bounded by \((\rho^2/r)\mathrm{Id}\), giving \(\mathbb E\Phi(Ub)\le J_U(1/A_*)\) at the stated \(\rho\).
The subset with strict error below \(1/4\) occupies at least three quarters of this ball.
Its translates are disjoint because each projected word has its original image.
The volume ratio thus bounds \(3D/8\) by \((1+2\sqrt k A_*/R)^r\).
In the Hilbert case the open balls of radius \(R/4\) are disjoint in the real range.
Scaling each coordinate by the reciprocal of \(2\sqrt{kr/m}\,\sigma_i+R/4\) puts the centers and displacements separately in the unit ball, hence their sums in the ball of radius two.
This yields the product in (3b), and the mean of the singular values is at most \(\sqrt{m/r}\,A_U\).
Orthogonality of the singular components gives the asserted squared tail error under truncation.

### Frequency and grid estimates

The residue split of the interval has precisely the extra term for \(j<b\), removed by a common power \(p\) in both coordinates.
For \(n<q\) all remaining columns vanish, so (2) excludes the premise of (5), including \(n=0\).
The infinite geometric identity holds off finitely many poles, and multiplication of \(Y\) by \(z^{-t}\) preserves the numerator hypotheses and the shifted error.

For nonnegative coefficients of positive sum, the square root of the analytic sum lies in the sector of angle \(\pi/4\) on either side of the positive real axis.
Its real part has circle mean \(\sqrt{\sum c_\ell}\) at every interior radius, and radial limits exist away from the finite pole set.
Fatou's lemma gives the stated bound there.
Splitting complex coefficients into four nonnegative lists costs an absolute factor by Cauchy–Schwarz, since the total mass of the lists is at most \(\sqrt2\) times the original absolute sum.
For finite \(p\) the second sum differs from the first by phases on its coefficients and a common factor \(y^p\) of modulus one.
This proves (6) uniformly, including repeated frequencies.
The word covariance bounds the expected coefficient norm by \(\sqrt k A\), leaving at least \(D/2\) separated images with coefficients in the stated ball.
By (6) their coefficient vectors are separated by an absolute multiple of \(R\), sufficient for packing in real dimension \(2s\) without any independence of the functions.

On a rotated grid the normalized Fourier matrix differs from the ordinary one by unit phases.
Parseval gives the complementary energy with factor \(1/n\), and Cauchy–Schwarz on the retained values gives the asserted bound on \(A\).
The factor two for combining errors proves (7) as a sufficient condition.
For \(H=x_B+T\) the identity \(Y-H=y_B/P\) is exact.
The comparison with v37 uses the grid chosen for its witness and retention of every point above its squared threshold.
The resulting upper bound \(n^{1-\eta/2}\) dominates \(qL^2\) for \(n\ge d\), since \(\log d\gg\mu^{-1/3}\) and \(q\le1/\mu\).
This comparison gives no lower bound on the actual discarded energy.
A bound on only a proper fraction of the coordinates leaves the total squared coefficient norm uncontrolled, and the class counts allow exceptions.

### Records, sources and limits

Removing a zero root or selecting a positive-measure factor of a proper factorization would contradict the strict decrease in the minimum.
For any degree drop under powering, extensions over the powered field give equal moduli, so the relative norm has positive total measure at most \(\mu\) in lower degree, again impossible.
Thus every positive power preserves degree and separates all conjugates.
Voutier's Corollary 2 gives \(\mu=d h(\alpha)>2/\log^3(3d)\) eventually, since degree one cannot give shrinking positive measures.
Hence \(1/\mu<d\) eventually, uniformly covering all permitted \(q\).

At the stated loss, \(\mu+\delta=o(\mu L^2)\), \(q\delta\le1\) and \(m\sim q\).
Thus \(k\to\infty\), \(k/m\sim c_B\mu L^2\to0\) and \(\log(m/k)\sim(5/6)\log(1/\mu)\).
Taking \(c_B\le c_0^2 e^{-2}/(256 B)\) suffices for the error premise because \(m\ge q/2\).
For \(\delta\le\mu\) this gives \(k\asymp_B L^2\).
Taking logarithms of the three volume bounds and using \(\binom mk\ge(m/k)^k\) gives each asserted growth requirement, including the fixed-power and fixed-dimension consequences.

I found no unresolved direct mathematical or source input.
I checked the selected decisions and applicable independent findings for v31, v37 and C933 v35, matching the pre-assessment mathematical texts to their recorded digests.
I used the recorded source inspections for normalization, Gauss's lemma and Voutier's corollary at statement scope.
I did not re-audit the original publications, all transitive proofs, assignment history or Task completion.
The estimates supply neither a construction nor existence of shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0986_v40.md#origin) | Exceptional representatives, the leading coefficient method and length independence. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0986_v40.md#statement) | All hypotheses, measurable sections, both approximation premises, (1)–(3b), real rank and truncation. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0986_v40.md#separation) | Every nonzero integral combination, pole ratio, height parameters, complex changes and the absolute constant in (4). |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G0986_v40.md#packing) | Word moments, separated fractions, projections, ball and ellipsoid comparisons under both premises. |
| [Finding](#finding) | [Frequencies](../../claims/Yin_C_G0986_v40.md#frequencies) | Finite and infinite lengths, shifts, (5)–(6), boundary estimates and coefficient packing. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0986_v40.md#grid) | Arbitrary rotated grids, retained mass, (7), projected lift and the limits of the earlier estimate. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0986_v40.md#scales) | All admissible powers on shrinking records, the loss and energy ranges, floors and all three consequences. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0986_v31.md#heights) | Equation (4) for order one, coprime exponent, independent complex determinant-one changes and denominator cost at most one. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0986_v31.md#sections) | Integral common denominator, measure, finite Fourier identity and simple pole coefficients. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0986_v31.md#records) | Degree preservation and distinct powers of the conjugates. |
| [Finding](#finding) | [Projected classes](../../claims/Yin_C_G0986_v37.md#statement) | Definitions of the projection, witnesses, counted exceptions and coordinate restrictions. |
| [Finding](#finding) | [Grid selection](../../claims/Yin_C_G0986_v37.md#centers) | Averaging the grid and bounding the discarded squared mass for the selected witness. |
| [Finding](#finding) | [Record descent](../../claims/Yin_C_G0933_v35.md#records) | Strict minimum (9), irreducibility, nonzero constant coefficient and relative norm descent. |
| [Finding](#finding) | [Mahler measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Probability arclength, total logarithmic measure and absolute height. |
| [Finding](#finding) | [Gauss's lemma](../literature/Hun74/readme.md#primitive-products) | Primitive products over the integers after clearing Laurent powers. |
| [Finding](#finding) | [Degree bound](../literature/Vou96/Yin_U001.md#height) | Author manuscript, Corollary 2 for a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | Prior independent coverage of the height estimate, integral sections and degree application. |
| [Finding](#finding) | [R2760](Yin_R_G2760_v1.md#finding) | Prior independent coverage of the class counts and grid selection. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Prior independent coverage of the record definition and power descent. |
