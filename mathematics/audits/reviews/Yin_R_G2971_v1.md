---
author: Yin
---

# Independent review of the boundary logarithm estimate in C1004 v4

## Finding

At 2026-12-30T22:55 UTC I found no mathematical gap in either conclusion of (4) under the joint hypotheses (1)–(3) and the stated order of vanishing.
I reviewed the entire working copy of [C1004 v4](../../claims/Yin_C_G1004_v4.md#statement) with SHA-256 `E98E05BD7F3CF5868577636B060331210AE6E02438BE77F44F2A1A72E592DEDF`.
I worked as a separate Codex reviewer for Sheng Yin in a fresh context and took no part in developing the proof.
The assignment supplied the scope, coordination facts and prior adoption metadata.
I formed my initial findings from v4 and the cited mathematical sections of the four fixed Claims before opening assessment records, earlier findings or source inspection reports.
I then checked the input decisions, the relevant portions of the four findings and the cited local source evidence.
No other version of C1004 enters this argument.

### The two smoothing estimates

For the coefficients of \(\mathcal D F_k\), the quadratic pieces have second differences of magnitude \(2/k\), with bounded exceptions at the three junctions.
The sum of absolute second differences is therefore bounded independently of \(k\).
The resulting pointwise bound \(O(\min(k^2,|t|^{-2}))\) integrates to \(O(k)\) on splitting at \(1/k\).
For \(n\) angular derivatives of \(D_k\overline{D_k}/k\), the term with \(l\) derivatives on the first factor has norm at most \(\binom nl k^l k^{n-l}\) by orthogonality and Cauchy–Schwarz.
Summing gives \((2k)^n\) even at \(n=0\).
The geometric sum gives the remaining estimate in (5).

The radial logarithm series converges in square mean by dominated convergence of the square summable coefficients, and its limit agrees with \(\kappa\) almost everywhere.
The Poisson center \(x/\max(1,|x|)^2\) gives the coefficients of the centered factor on both sides of the circle, with a point mass on the boundary.
Convolution with this probability preserves the upper bound for the translation error.
At displacement \(t\le1/4\) the two short arcs cost \(O(t\log(2/t))\) by integrability of the absolute logarithm, and the derivative on the complement costs \(O(t\int_{2t}^{\pi}du/u)\).
For \(k\ge4\) the contributions to (6) from the ranges cut at \(1/k\) and \(1/4\) are respectively \(O(\log(2k)/k)\), \(O(k^{-1}\int_{1/k}^{1/4}\log(2/t)\,dt/t)\) and \(O(1/k)\).
The bound \(2\|\kappa\|_1\) covers \(k=2,3\) after enlarging the constant.

### Agreement and the sign of the interior term

Put \(r=1-1/N\) and \(q=\lceil N/A\rceil\).
Both \(U\) and its inverse are holomorphic in the open disk, and the sum of the absolute exponents is at most \(A\sqrt N\log N\).
On the circle of radius \(r\), each factor \(1-z^b\) has modulus between \(1/N\) and \(2\).
Together with the maximum bound for \(P\) this gives the claimed \(O_A(\sqrt N\log^2 N)\) bound for \(\log^+|H-1|\).
Applying the maximum principle to \((H-1)/z^q\) gains \(q(g+\log r)\) in the logarithmic estimate at radius \(e^{-g}\).
For large \(N\) this radius is below \(r\), and choosing \(C_A\) large gives \(|H-1|<1\) throughout the smaller disk.
This includes identical agreement and gives \(g_x\le g\) for each interior root.

Eventually \(K<q\), so the coefficients of the formal logarithm vanish through \(K\).
For \(|x|<1\), the identity \(|1-z/x|=|1-\bar x z|/|x|\) on the circle gives the boundary coefficient \(-\bar x^j/(2j)\) at \(j>0\).
Subtracting half the analytic coefficient gives
\[
  \frac{x^{-j}-\bar x^j}{2j}
  =e^{-ijt_x}\frac{\sinh(jg_x)}{j}.
\]
Exterior and boundary factors give zero difference, including the signed factors of \(U\).
Jensen's formula for \(P(0)=1\) gives the mean \(\sum g_x=m(P)\), since all factors of \(U\) have mean logarithm zero.
In the series after (8), the sign \((-1)^a\) cancels the sign from differentiating a Fourier mode \(2a\) times.
The term with \(a=0\) supplies the constant coefficient \(g_x\), and the negative frequencies follow by conjugation.
The absolute sum of the norms is bounded by \(\sinh(2kg_x)/(2k)=O(g_x)\) uniformly for \(2\le k\le K\), since \(Kg=O_A(1/\log N)\).
Summing with multiplicities and using (3) and positivity of the probability kernel proves both bounds in (9).

### Multiplicity and cancellation

Gauss's lemma separates the integer content, powers of \(z\) and primitive irreducible factors of \(W\).
All have nonnegative measure.
If either the leading coefficient or the absolute constant term of a primitive factor with positive leading coefficient exceeds one, the root formula and reversal give measure at least \(\log 2\).
A remaining nontorsion factor is a separable monic unit of degree \(b\le B\).
All its roots are nontorsion by irreducibility, so Kronecker gives \(v>0\) and the fraction in C933 v246 is exactly one.
For \(v\le1/3\), its nonzero integral discriminant gives
\[
  c_* v^{-1/3}\le c_*v^{-1/3}\log(1/v)
  \le E+4\le\log b+4\ll\log N.
\]
The remaining range already has a constant lower bound.
Additivity and (2) now give \(O_A(\log^4 N)\) copies of each such factor.
Distinct irreducibles have disjoint root sets, so \(n_*\ll_A B\log^4 N\ll_A J\), including the empty case.

In (11) a zero at the origin has identically zero boundary logarithm, scalars enter only the mean and common torsion factors cancel with their actual orders.
For \(K\ge2L\), the Fejér weights at \(1,\ldots,L\) are at least \(1/2\).
Thus (9) and the multiplier \(-1/(2j)\) give \(|\widehat\sigma(j)|\le 4j\|F_K*\log|G|\|_1+n_*\) there.
Outside the permitted poles, rational cyclotomic irreducibility gives entire positive classes with constant multiplicity.
For a class of order \(n\nmid L\), reduction of units modulo \(n\) onto units modulo \(d=n/\gcd(n,L)\) is surjective by prime power lifting.
Multiplication by \(L/\gcd(n,L)\) permutes the latter units, so the mean of \(\Re z^L\) is \(\mu_{\rm M}(d)/\varphi(d)\) by inclusion and exclusion, where \(\mu_{\rm M}\) is the Möbius function.
It is \(-1\) for \(d=2\) and at most \(1/2\) for \(d>2\).
The permitted poles contribute zero to \(s-\Re\widehat\sigma(L)\), which consequently dominates \(Z/2\).

Let \(h_j\) be the Fourier coefficient after subtracting the outside restriction from \(\sigma\).
For \(\zeta^L=1\) its signed mass is \(L^{-1}\sum_{j=1}^L\zeta^j h_j\) by orthogonality.
Frequency \(L\) represents the zero residue class on this finite group, including when \(L=1\).
Each subtraction costs at most \(Z\), so adding the absolute masses and \(Z\) gives (12) even for arbitrary pole multiplicities.

### The missing mean and the height gap

For large \(N\) the floors give \(2\le J\), \(2J\le K\), \(B/J=O((\log N)^{-4})\) and \(J/K=O((\log N)^{-2})\).
The multiplier of \(2F_{2J}-F_J\) equals one through \(|j|=J\).
Using (11) gives the signed identity
\[
 F_J*(\sigma+\tau)-(s+n_*)
 =-2(\mathcal D F_J)*(2F_{2J}-F_J)*\log|G|.
\]
Both sides have mean zero, and the other frequencies follow from \(2|j|\widehat\kappa(j)=-1\).
The right side has norm \(O_{A,L}(J)\) by (5) and (9) at both cutoffs.
Removing \(F_J*\tau-n_*\) costs at most \(2n_*\) by positivity.

At most \(B+L\) arcs are needed, of total probability at most \(D(B+L)/(\pi J)=o(1)\) for fixed \(D\).
On their complement each translated kernel has integral \(O(1/D)\) by integration of \(1/(Jt^2)\) from \(D/J\) to \(\pi\).
Hence \(|s|/2\le O_{A,L}(J)+C\|\sigma\|/D\) for large \(N\).
Choose \(D\) first so the coefficient of \(|s|\) after (12) is at most \(1/4\), then take \(N\) large for this choice.
This proves \(|s|+\|\sigma\|\ll_{A,L}J\).
Equation (6) at \(K\) now costs \(O_{A,L}(J\log^2(2K)/K)=O_{A,L}(1)\) in (11).
The constant cancels in this difference, and (9) and (3) give the asserted bound for \(\|\log|H|\|_1\).

In C904 v309 take the ordered pair \((F,G)=(U_+,PU_-)\) over \(\mathbb Q\) in one variable.
The quotient in that result is \(1/H\).
Both polynomials have integral coefficients and constant term one, so each finite coefficient maximum equals one.
At the single archimedean place the integral equals \(m(U_+)+\int\log^+|H|\,d\nu\) by factoring out \(|U_+|\) almost everywhere.
This is bounded by the first conclusion of (4).
Since \(P(0)=1\), the content is a unit and zero is absent.
When \(m(P)>0\) the product \(P_0\) is nonempty and primitive, retains every nontorsion multiplicity and has the full measure including the leading coefficient contribution.
Every omitted irreducible factor is cyclotomic up to sign.
All zeros of \(U_+\) are torsion, so the reduced denominator retains \(P_0\) even after common division.
Taking \(a=b=1\) and the identity embedding in C904 v309 gives a gap depending only on the height bound, hence only on \(A,L\).
For bounded \(N\) the circle maximum bounds each integer coefficient of \(P\), and (1) leaves finitely many exponent lists.
The resulting finite set of pairs has bounded logarithmic norms and a positive minimum among its positive measures whenever that subset is nonempty.

### Evidence and limits

I checked the second difference and reflected factor calculations directly and compared them with the cited sections and their recorded reviews.
I used [the discriminant estimate](../../claims/Yin_C_G0933_v246.md#decision-arbitrary-cyclotomic) and [the rational divisor gap](../../claims/Yin_C_G0904_v309.md#decision-rational-divisors) at their reviewed scopes.
I checked the cited local source records for the exact conventions and applications, including the corrected real logarithm in Hay59 and the multiplicity qualification in Smy08.
I did not re-audit the original literature proofs or the full upstream chains of the fixed Claims.
The conclusion requires a single choice of data satisfying all the hypotheses, including the distinct root bound for the integral numerator.
This intermediate review makes no assertion that such comparisons exist for arbitrary polynomials and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v4 context](../../claims/Yin_C_G1004_v4.md#origin) | I checked how the stated test treats unrestricted pole orders. |
| [Finding](#finding) | [C1004 v4 statement](../../claims/Yin_C_G1004_v4.md#statement) | I checked all hypotheses, the common data and both uniform conclusions in (4). |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_G1004_v4.md#kernels) | I checked (5), the Fourier convention, the translation integral and uniformity in (6). |
| [Finding](#finding) | [Agreement](../../claims/Yin_C_G1004_v4.md#low) | I checked the disk estimate, the relative sign and mean in (8) and the derivative sum through (9). |
| [Finding](#finding) | [Nontorsion roots](../../claims/Yin_C_G1004_v4.md#multiplicities) | I checked the factor cases, the discriminant substitution and the passage to the count with repetitions. |
| [Finding](#finding) | [Torsion masses](../../claims/Yin_C_G1004_v4.md#signed) | I checked (11), the class means and recovery of the signed masses from frequencies one through L in (12). |
| [Finding](#finding) | [Localization](../../claims/Yin_C_G1004_v4.md#localization) | I checked the signed multiplier in (13), the arc estimate, absorption and the final cutoff. |
| [Finding](#finding) | [Height transfer](../../claims/Yin_C_G1004_v4.md#transfer) | I checked all places, the reduced denominator, uniformity in degree and the finite exceptional range. |
| [Finding](#finding) | [C917 v25](../../claims/Yin_C_G0917_v25.md#interpolation) | I checked the second difference argument for the scaled piecewise quadratic symbol. |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the logarithm series, reflection and boundary atoms used in (6) and (11). |
| [Finding](#finding) | [C933 v246](../../claims/Yin_C_G0933_v246.md#statement) | I checked (1) for a single squarefree monic unit factor with nontorsion fraction one. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#statement) | I checked the height normalization and (1) through (3) for one rational denominator and its primitive divisor. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure and leading coefficient in the formula for total measure in one variable. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula in Part I, Section 1.2 for nonzero center value and integrable boundary zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11 for integer content and primitive products in the two factorizations. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the irreducible case of Kronecker on page 322 and the factors of measure zero with repetitions. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Theorem 5.10 over the rationals for complete primitive classes in the numerator. |
| [Finding](#finding) | [R1544](Yin_R_G1544_v1.md#finding) | I compared the recorded kernel estimate for the interpolation section of C917 v25. |
| [Finding](#finding) | [R2941](Yin_R_G2941_v1.md#finding) | I compared the recorded check of the Poisson factors in C904 v334. |
| [Finding](#finding) | [R2923](Yin_R_G2923_v1.md#finding) | I verified coverage of the uniform discriminant estimate (1) of C933 v246. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I verified coverage of the height conventions and the divisor gap (3) of C904 v309. |
