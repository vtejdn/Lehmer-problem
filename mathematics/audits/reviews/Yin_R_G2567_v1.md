---
author: Yin
---

# Independent review of the joint valuation at adjacent dyadic levels

<a id="finding"></a>
## The joint valuation rules out descent for every corrected set

At 2026-12-29T03:20 UTC I found the full [statement and proof of C964 v8](../../claims/Yin_C_G0964_v8.md#statement) valid at SHA-256 `799BA9B81FDAF5CDDA9AE493E4084C96594B500DF0D778460AD491ABD2F51150`.
I was a separate reviewing agent for Yin and took no part in developing the proof.
I formed and reported my initial findings from the unassessed text and the relevant mathematical arguments of v1, v2, v3 and v7 before consulting assessments, earlier reviews or source inspections.
I received no development discussion, author defense or prior verdict.

Take \(r\ge6\), even \(k\ge4\), a nonempty set of integers \(J\subseteq[1,B_0]\) and integers \(3\le a<r,\ U\ge3\).
Under (1), negation symmetry modulo \(2^a\) and (2), I obtain
\[
 v_2\left(R_{a-1}^2\prod_{b=a}^{r-1}R_b-1\right)=2+v_2(s)<U.
\]
In particular, for \(n=\lfloor r/22\rfloor\ge32\) it lies in \([30n+2,31n+1]\) for every corrected set of v7, uniformly in \(k\).

### The selected factor and the logarithm

The bound \(B_0<q\) gives \(4s\le2q(q+1)<q^{k-1}-2\), so the parent is a monic polynomial of degree \(D\) with simple reduction \(X^D+1\).
For even \(k\) the trace kernel contains both omitted elements, and the remaining \(q^{k-1}-2\) images omit zero and one.
Squaring permutes them and translation by one before taking the image induces inversion.
The complementary factor is invertible modulo \(Q_0\), which determines the two degree-bounded corrections uniquely at each precision.
The simple roots in the complete ring of v2 have unit differences and give all roots of this lift.
These arguments are independent of gaps in \(J\).

Rationality gives a monic rational complement by division, hence two integral factors.
For \(1\le b<r\) and \(\zeta^{2^b}=-1\), one has \(\zeta^q=1\) and \(F(\zeta)=(-1)^{\#J}(1+\zeta^{-1})\).
The product is two by evaluation at \(-1\), and the even degree \(2^b\) removes the sign from reversing the resultant.
The product for \(Q\) is a positive divisor by conjugate pairing and is odd since \(Q_0(1)\ne0\).
Thus each \(R_b\) would be one.

The unit denominators in \(V_b\) and the permutation by squaring give \(R_b=V_{b+1}/V_b\) and the coefficients \(1,1,-2\) in (4).
Each quotient defining \(V_b\) is one modulo \(2^{b+1}\) by successive squaring.
The root equation gives the precision \(r+2\) of v3 because the error in \(u_t^{q^k}\) has precision \(rk+1\) and the even nonconstant coefficients gain a digit at \(u_t^q\).
Raising the approximation to \(m=2^b\) yields precision \(r+2+b\ge U\), even for \(b=a-1\).
The logarithm is additive on \(1+2\mathcal O\), and the \(m\)-th powers of the ratios \(u_t/t\) lie in \(1+4\mathcal O\), where exponentiation inverts it.
The truncation follows from \(v_l\ge l/2\), and differentiation gives \(L'(1)=2s\sum_{l=1}^{2U}2^l\equiv-4s\).
The weight sum vanishes at the required precision since \(\log(-1)=0\).

With \(x=mL(t^P)\) the input has valuation at least \(b+1\).
Terms of degree \(i\ge3\) in either series have valuation at least \(ib+1\).
In the quadratic logarithmic term the cross term from \((x+x^2/2)^2/2\) has valuation at least \(3b+2\), and the fourth power has valuation at least \(4b+1\).
Thus \(3b+1\ge3a-2\ge U\) suffices for the composite series.
Its quadratic coefficient is \(-(c+c^2)/2=-h/2\), with the negative sign also on the linear term.

### Replacing the roots and removing the point one

In the reversed trace identity only indices zero and one survive below degree \(q^2-1\) modulo two.
The lift with the prescribed low coefficients in v3 therefore exists, and logarithmic differentiation at degree \(e2^{p-1}<q^2-1\) for \(e>0\) gives \(M\mathbf1_{M\mid e}-(q+1)\).
Squaring recovers the selected power sum modulo \(2^p\), so for \(p\le r\) the discrepancy \(-q\) vanishes.
Inversion handles negative exponents and the difference \(q^{k-1}-q\) handles zero.

Before any reindexing on \(\mu_M\), each \(f_l(t^P)\) supplies one factor \(1-t\).
The coefficients \(mw_l\) and \(m^2w_lw_{l'}/2\) leave respective precisions \(U-b-v_l\) and \(U-2b+1-v_l-v_{l'}\) for the moment comparison.
Both are at most \(r\) since \(U\le r+a,\ b\ge a-1,\ v_l,v_{l'}\ge1\).
For positive precisions the scaled exponents are bounded by \(qB_0 2^{U-2b-1}\) and \(qB_0 2^{U-3b}\), using \(l\le2^{v_l}\) and \(l+l'\le2^{v_l+v_{l'}}\).
The last inequality in (1) makes both strictly less than \(q^2/2\) even at \(b=a-1\).
For nonpositive precisions the coefficients already vanish modulo \(2^U\).
Now \(t=z^m\) permutes the smaller set and gives \(t^P=z\).

At \(b=r\) the quadratic term has valuation at least \(2r+1>U\).
The constant term of \(zL(z)/(1-z)\) vanishes modulo \(2^U\), its value at one is \(-L'(1)\), and only exponent zero can survive the group sum.
Removing one and multiplying by \(-q\) gives \(4qs\) modulo \(2^U\).

### Exact cancellation

At both lower levels negation symmetry modulo \(m\) makes \(f_l/(1-z^m)\) a Laurent polynomial supported between \(-lB_0\) and \(lB_0-m\) whenever nonzero.
Thus both summands in (7) have absolute exponents at most \(4UB_0<M\).
Their values at one are \(L'(1)\) and \(-L'(1)^2/2\), so subtracting them gives \(4s+8s^2\) modulo \(2^U\).
The division by two preserves this precision because the two quantities being squared are even.

The first condition of (2) excludes every linear constant term.
For the second, the coefficient of \(z^d\) in \(z^m/(1-z^m)^2\) is \(d/m\) at positive multiples of \(m\) and zero otherwise.
Every contributing negative frequency of \(L^2\) is a signed sum of two frequencies, including repetitions.
The second condition of (2) makes the contributing positive \(d\) identical at the two levels, so \(E_{2^{a-1}}=2E_{2^a}\) exactly.
Thus \((2^a)^2 E_{2^a}=2(2^{a-1})^2 E_{2^{a-1}}\), cancelling the quadratic sums in (4).
The remaining logarithm is \(4s(q-1-2s)\) modulo \(2^U\).
Since \(q-1-2s\) is odd and \(0<4s<2^U\), the logarithm has valuation \(2+v_2(s)\).
The joint product is one modulo four, where the linear logarithmic term strictly dominates every higher term.

### The choices in v7

The disjoint neighborhoods and the bijections between the two lists preserve the count \(8n\,2^{12n}\), valuation \(2n\) and pair sums divisible by \(2^{15n}\) through every allowed move.
The upper bound on the entries gives \(s<(16n/(24n+1))2^{31n}\).
At \(a=15n,\ U=31n+2\), the two precision bounds follow from \(31n+2\le45n-2\) and \(31n+2\le r+15n\).
The size bounds use \(4U<2^{3n-1}\) and \(20n+4<22n\), and \(2n+\lfloor\log_2(2U)\rfloor<15n-1\) excludes a single divisible frequency.

For the two-frequency condition, put \(L_0=12n+1\).
The error \(4U\Delta\) is strictly below \(2^{a-1}/L_0\) because \(16UL_0<2^n\) holds at \(n=32\) and the left side grows by a factor less than two thereafter.
In units of \(2^{a-1}/L_0\) the two grids have integer steps \(L_0\) and \(2\).
Two points closer than one unit coincide, and their common value is a multiple of \(2^a\) in the original scale since \(L_0\) is odd.
This works for either sign and for all allowed moves.
Moreover \(s=2^{27n}\sum_i P_i\) is divisible by \(2^{30n}\) by v7 (5), which gives the lower endpoint in the finding.
The strict upper bound on \(s\) gives the upper endpoint.

For the comparison with the individual tests I checked the v7 correction argument and its reviewed scope.
Above \(15n\) only the multiplier \(12n+1\) changes a retained digit, and the changes at a given level depend only on the group and the number of moves.
The prescribed counts solve the descending system for every choice of matched pairs.
Below \(15n\) opposite residues give the same contribution for every pair, and the weighted sum identity settles level \(15n\).
The extended moment discrepancy cancels on the Laurent polynomials vanishing at one, permitting the extra levels through \(r+2n-1\).
At one the bound \(2^{21n}q<q^2-1\) permits the constant term comparison, the binomial loss in v7 (8) is covered by the logarithmic weights and the even count fixes the positive sign modulo four.
Thus all corrected choices retain the congruences of v7, whereas the obstruction already applies before choosing the correction counts.
The joint valuation only forces failure of at least one exact equality in the product.

### Sources and limits

I matched the mathematical texts before assessment of v1, v2, v3 and v7 to the hashes in R2560, R2561, R2562 and R2566 and checked their coverage at the interfaces used here.
I found the source evidence adequate.
The [Stacks Project, Section 59.32, item (f)](../../literature/pdf/The26b/03QD--20261117.html) gives the coprime lifting statement, and the local corrections prove uniqueness.
I reused the recorded inspections of Conrad's monic factor theorem and simple-root specialization without reopening the original proofs.
The simple-root correction is also proved locally.
I did not audit the development history, the earlier measure estimates, the finite computations in v2 or the exclusion of consecutive products in v3.
This finding concerns the specified trace factors and supplies no completion review for Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0964_v8.md#origin) | Exact descent versus the simultaneous individual tests, including the additional levels. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0964_v8.md#statement) | All stated parameters, (1)–(3), both signs with repetitions, rationality implication and corrected choices. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_G0964_v8.md#grouping) | Unit products, telescoping, lift precision, series and every term retained in (4)–(6). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0964_v8.md#comparison) | Both moment ranges, reindexing, omitted point and (7)–(8) including the top level. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0964_v8.md#cancellation) | Laurent support, both constant terms, exact relation of the two sums, (9) and the final valuation. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0964_v8.md#application) | Every allowed move, both grids, all bounds from \(n=32\), valuation interval and corrected congruences. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0964_v1.md#statement) | Trace kernel, selected set, degree and parameters for the parent. |
| [Finding](#finding) | [Trace lift](../../claims/Yin_C_G0964_v1.md#lift) | Symmetries, polynomial identity, coprime lifting and reversal for the same reduction. |
| [Finding](#finding) | [Integrality](../../claims/Yin_C_G0964_v1.md#integers) | Division and the two monic factors under rational descent. |
| [Finding](#finding) | [Test at one](../../claims/Yin_C_G0964_v2.md#statement) | Conditions and normalization in (1)–(2) as used in v7. |
| [Finding](#finding) | [Root ring](../../claims/Yin_C_G0964_v2.md#roots) | Simple lifts, products, root equation and logarithmic valuation. |
| [Finding](#finding) | [Constant term](../../claims/Yin_C_G0964_v2.md#moments) | Weight bounds and character sum for the v7 comparison at one. |
| [Finding](#finding) | [Necessary resultants](../../claims/Yin_C_G0964_v3.md#statement) | Positive odd divisor argument at all stated levels for the new parent. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0964_v3.md#moments) | Lifted low coefficients, all signs and zero in (2), and the discrepancy used in v7. |
| [Finding](#finding) | [Root approximation](../../claims/Yin_C_G0964_v3.md#linear) | Equation (3) for arbitrary \(J\) and the linear test adapted in v7. |
| [Finding](#finding) | [Individual tests](../../claims/Yin_C_G0964_v7.md#statement) | The same corrected set for every even \(k\ge4\), both congruences and extra levels. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0964_v7.md#digits) | Corrected digit conditions and precision through \(b=r+2n-1\). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0964_v7.md#pairs) | Centers, offsets, cardinality, entry bounds, fixed sums and valuations. |
| [Finding](#finding) | [Moves](../../claims/Yin_C_G0964_v7.md#moves) | Freedom of matching and choice within the prescribed correction counts. |
| [Finding](#finding) | [Lower digits](../../claims/Yin_C_G0964_v7.md#lower) | Opposite residues, weighted identity, remaining level and divisibility of \(s\). |
| [Finding](#finding) | [Value at one](../../claims/Yin_C_G0964_v7.md#one) | Support, logarithmic loss and choice of sign in the comparison. |
| [Finding](#finding) | [Coprime lifts](../../claims/Yin_C_G0345_v216.md#lifts) | Lifting attribution and degree-bounded corrections at two. |
| [Finding](#finding) | [Monic factors](../literature/Con26d/Yin_U001.md#con26d-u001) | Recorded Theorem 2.1, pp. 2–3, for both monic rational factors. |
| [Finding](#finding) | [Simple roots](../literature/Con26e/Yin_U001.md#con26e-u001) | Recorded Theorem 9.1, p. 18, compared with the local unit-derivative correction. |
| [Finding](#finding) | [Review of v1](Yin_R_G2560_v1.md#finding) | Input identity and coverage of the trace selection and integrality. |
| [Finding](#finding) | [Review of v2](Yin_R_G2561_v1.md#finding) | Input identity and coverage of the complete ring and constant term comparison. |
| [Finding](#finding) | [Review of v3](Yin_R_G2562_v1.md#finding) | Input identity and coverage of the necessary resultants, root estimate and moment range. |
| [Finding](#finding) | [Review of v7](Yin_R_G2566_v1.md#finding) | Input identity and coverage of the corrected sets, individual resultants and test at one. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Scope of the unrestricted gap question compared with this special exclusion. |
