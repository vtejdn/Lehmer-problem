---
author: Yin
---

# Independent review of the degree bound and minima for trace multipliers

<a id="finding"></a>
## Finding on C966 v4

At 2026-12-29T06:18 UTC I found the full argument of [C966 v4](../../claims/Yin_C_G0966_v4.md#statement) valid for the clarified candidate with SHA-256 `AB0FB06D257E4B1D71137E085F312F89B10627E511BD3E58644D79DE4083EBA3`.
The human record author is Sheng Yin.
I worked as an isolated Codex reviewer outside proof development.
I formed and reported my first findings from the unassessed candidate and the necessary mathematical texts before consulting dependency decisions, prior findings or source assessments.
I received no prior verdict, development discussion or author defense.

The initial text with SHA-256 `0AEE18C6AFB2AF955ABEF2B2D20D81AAD2502EBB3E95B6D4FA5C879DE3BE06ED` left a possible ambiguity about strict inequality between the minima.
I reported that the proof establishes attainment in both searches and supplies no example of different minima.
I verified that the only change states explicitly that equality in general remains undecided by this argument.
The unrestricted minimum is at most the restricted one by inclusion.

### The two rows and the absolute constant

For \(g\ge1\) and every nonzero integral \(U\), including constants, C966 v1 gives \(0\ne B\in\mathbb Z[X]\) with \(0\le\deg B<N\).
Thus \(a^2-F=4z^{2N-\deg B}B^\sharp\) has finite order \(b\ge N+1\), also for constant \(B\).
The quotient \(T\) before any cancellation has \(T(0)=\pm b\operatorname{lc}B\ne0\), so its stated \(\delta\) is the nonnegative interior root sum.

Both unreduced constant terms equal \((\operatorname{lc}U)^2\ne0\), hence their integral gcd \(D_0\) is nonzero at zero.
Division by \(D_0\) preserves the order of the difference and gives equal nonzero constant terms.
A constant ratio would then be one, contradicting the nonzero difference.
The determinant in C147 v316 is \(G_1(0)(G_1-G_2)\).
The height drops by exactly \(m(D_0)\ge0\), including any common integer content.
The identity for heights holds almost everywhere and logarithms are integrable even at circle zeros.
Each integral entry has nonnegative measure bounded by the reduced height \(h\).
Applying the full height bound of C966 v1 before subtracting \(m(D_0)\) proves (2) with the original \(T\).

Use the identity matrix and the two coordinate rows with \(\Delta=\{(x,y):x-y\in2\mathbb Z\}\), which contains \((1,1)\).
Cancellation subtracts the same order from both entries, and all square contributions vanish modulo two.
The power degree hypothesis and \(0<\mu\le1\) give two distinct simple nontorsion orbits with monic irreducibles \(P_2,P_4\), of measures \(2\mu,4\mu\).
The selected set therefore has degree sum \(4g\) even if some of these roots also occur in \(aM\).
With \(L=h\), the estimate \(\log(2+2h)\le 2e^{4h}\) gives \(Z\le3e^{8h}\).
Thus (2) of C147 v316 yields \(N<b\le4g\exp(C'e^{8h})\), whence
\[
 \log(1+N/g)\le\log 5+C'e^{8h}
 \le(\log 5+C')e^{8h}.
\]
Substitution of (2) of C966 v4 gives the exponent \(16(\mathcal C(U)-\delta(T))\) with an absolute prefactor.
No separation or count of roots off the circle enters this step.

### Attainment and removal of common divisors

For every real ceiling \(E\) the bound gives \(n/g\le\exp(Ce^{16E})-2\) whenever \(\mathcal C(U)\le E\).
Nonnegativity of \(\rho(B)\) gives \(m(U^\sharp)\le E\).
The coefficient of degree \(2n-j\) in the lift has modulus at most \(\binom{2n}{j}e^E\) by the root formula with leading coefficient included.
For each fixed degree, substitution of \(z+z^{-1}\) takes a nonzero difference to a Laurent polynomial with nonzero highest term.
This proves injectivity and finiteness at fixed \(P\).
The choice \(U=1\) belongs to both classes, so both minima occur in their nonempty finite sets at its cost.

Dividing the negative Laurent tail by a common divisor \(J\) of degree \(j\) leaves no power of \(X\) above \(X^{-1-j}\).
The polynomial part is therefore \(A/J\), and the new remainder \(B/J^2\) is integral by C966 v1 for \(U/J\).
Multiplicativity of the lift and additivity of \(\rho\) and \(m\) on products give the saving \(2\rho(J)+m(J^\sharp)\ge0\).
For monic \(U\), the sign of \(J\) can be chosen to make both factors monic.
The monic quotient lift divides \(U^\sharp\) and hence is again a product of cyclotomic polynomials by irreducibility over \(\mathbb Q\), including repeated factors and the empty product.
Positive \(j\) would lower the cost or preserve it at smaller degree, contradicting minimality in either class.
For a common integer divisor \(d>1\) the saving is \(\log d>0\), and monicity already excludes this case in the restricted class.
This proves coprimality in \(\mathbb Z[X]\) for every minimizer of least degree.

### Evidence and limits

The source evidence is adequate for these uses.
I checked the selected decisions and independent findings for C966 v1 and C147 v316, including their bindings.
Their mathematical texts before the appended assessments match the hashes recorded in the two findings.
The reference to C966 v1 in the opening of C147 v316 motivates the estimate and creates no dependence on v4.
I checked the [strategy anchor](../../strategies/Yin_S_G0053.md#remainder) and Task locators for provenance only.
I used the recorded source inspections without reopening the original publications or repeating the full upstream proof audits.
This review covers the intermediate result and leaves development history, a uniform upper bound for the minimum and Task completion outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0966_v4.md#origin) | Comparison with the earlier lower bound, uniformity sought and provenance locators. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0966_v4.md#statement) | All admissible inputs, (1), finiteness, both minima, their comparison limit and least-degree coprimality. |
| [Finding](#finding) | [Reduced rows](../../claims/Yin_C_G0966_v4.md#orders) | Full reduction, nonconstant ratio, (2), subgroup selection, degree sum and absolute constants. |
| [Finding](#finding) | [Minima](../../claims/Yin_C_G0966_v4.md#minimum) | Every cost ceiling, both searches, polynomial and integer divisors, restricted quotients and scope of attainment. |
| [Finding](#finding) | [Trace inputs](../../claims/Yin_C_G0966_v1.md#statement) | Input hypotheses, power orbits, root cost and the earlier bound for unrestricted degrees. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0966_v1.md#wronskian) | Original quotient, constant term, interior root sum and height estimate (3). |
| [Finding](#finding) | [Odd orders](../../claims/Yin_C_G0966_v1.md#selection) | Signed differences at all nonzero points, including simultaneous zeros. |
| [Finding](#finding) | [Trace identity](../../claims/Yin_C_G0966_v1.md#trace) | Integral polynomial part and remainder, nonvanishing, degrees, leading coefficient and order after lifting. |
| [Finding](#finding) | [Full height](../../claims/Yin_C_G0966_v1.md#limits) | Uniform upper bound retaining the negative Wronskian term. |
| [Finding](#finding) | [Ramification](../../claims/Yin_C_G0147_v316.md#statement) | Equation (2) with two coordinate rows, parity subgroup, identity matrix and common measure ceiling. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability arclength, integrability and Jensen formula with boundary roots. |
| [Finding](#finding) | [Content](../literature/Hun74/readme.md#primitive-products) | Gauss's lemma for primitive factors and integral gcd reduction over the integers. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Milne, Theorem 5.10, irreducibility over the rationals for every positive index. |
| [Finding](#finding) | [R2592](Yin_R_G2592_v1.md#finding) | Independent coverage of the trace construction, parity and full height at the indicated inputs. |
| [Finding](#finding) | [R2594](Yin_R_G2594_v1.md#finding) | Independent coverage of the degree bound with the subgroup condition and absolute constants. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the individual continuation only. |
| [Finding](#finding) | [Problem](../../tasks/Yin_T_G0002_v1.md#contract) | Identification of the underlying problem and total measure convention only. |
