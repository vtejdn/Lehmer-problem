---
author: Yin
---

# Independent review of coefficient concentration for a minimal initial equation

## Finding

I found no gap in the proof of (3) and (4) under the hypotheses of [Yin_C_G1004_v11](../../claims/Yin_C_G1004_v11.md#statement).
I reviewed the entire working candidate for Sheng Yin at 2026-12-30T23:36 UTC with SHA-256 `B677FBCA1EB5D91590E218F5D424C62DC0E900550A946DAAA22EF76AD2828211`.
I worked as a delegated agent in a fresh isolated context and took no part in developing the proof.
The assignment supplied project status, including earlier adoption notices, and questions to test.
I formed my findings from the mathematical body of v11 and the cited passage in v5 with assessment histories excluded.
I consulted no earlier review, assessment or author defense.

### Starting index and minimality

Write \(F=z^{-q}Y\), so \(F(0)\ne0\).
On \(z^{q+t}\) the operator \(\theta-q\) acts by \(t\), whence \(z^{-q}(\theta-q)^iY=\theta^i F\) for every \(i\), including zero.
Division by \(P\) occurs after differentiation and preserves integrality and order because \(P(0)=\pm1\).
Thus the bound in (1) applies to the required columns even when \(q\) grows arbitrarily fast.
For an order zero relation the excess order is exactly \(\operatorname{ord}_0 A_0\le\deg A_0\), which excludes (2).
The minimality hypothesis excludes even a family of lower order operators found only along an infinite subsequence, with new fixed degree and height bounds.

### Scale and iteration

Failure of (3) gives a fixed positive exponent excess \(\epsilon\) for some \(i<r\) on an infinite subsequence.
After fixing the set of nonzero coefficients, their integer norms lie between \(1\) and \(N^C\), allowing simultaneous extraction of the logarithmic limits.
The advantage of \(i\) over \(r\) at slope \(\sigma\) is at least \(\epsilon-(r-i)(\sigma-1/2)\).
Choosing \(0<\sigma-1/2<\min(1/2,\epsilon/(r-i))\) away from the finitely many crossings gives a unique maximizer \(j<r\).
Any positive \(\delta\) smaller than both \(\sigma\) and half the minimum gap from this maximum works eventually.

The residual in (2) retains its excess order under nonzero scalar normalization.
The diagonal action of \(D\) cannot lower its order, polynomial multiplication cannot lower it either, and a finite sum preserves the minimum lower bound.
In the product rule the coefficient receives \(N^{-\sigma}\theta\), since the entire centering term is already in \(D Y_i\).
Consequently (5) has indices from zero through at most \(k+r-j\), and every surviving term has either a small normalized coefficient or a derivative factor \(O_k(N^{-\sigma})\) for fixed degree bound.
In (6) each term still at index at least \(j\) after \(p\) substitutions has accumulated \(p\) small factors.
Terms below \(j\) retain at least one such factor by submultiplicativity and \(\|a\|=1\).
The degree and largest index increase by at most \(h\) and \(r-j\) per step, respectively.
This reasoning covers \(j=0\) with no lower terms and \(h=0\) with all positive coefficient derivatives zero.

### Truncation and determinants

Fix \(p\) as in the candidate before choosing any row cutoff \(m\).
After multiplication by \(N^{\sigma j}z^{-q}/P\), the lower groups on the left have factors \(-N^{\sigma(j-i)}U_i\).
For \(i\ge j\) the exponent on the right is at most
\[
 A+\sigma j+(1/2-\sigma)i-p\delta+o(1)
 \le A+j/2-p\delta+o(1).
\]
Only finitely many indices enter for each fixed \(m\), so the errors from (1) admit a common \(o(1)\) there.
The residual vanishes through row \(m\) eventually, and the shifts \(0\le u\le d-ph\) keep all coefficient degrees at most \(d\).

The unchanged lower groups form an identity block in the column transformation with zero entries below it.
Thus even large lower coefficients disappear from its determinant.
Multiplication by \(a^p\) injects the polynomials of degree at most \(d-ph\) into those of degree at most \(d\).
The \(t_0\) shifted vectors therefore admit a completion by \(ph\) coordinate vectors.
The maximum absolute determinant over these finitely many choices has a positive minimum on the compact coefficient sphere, including polynomials of smaller degree.
With \(b=(j+1)(d+1)\) fixed, expansion of each transformed minor and division by this uniform bound give exponent
\[
 b(A+r)-t_0p\delta
 \le b\bigl(A+r-p\delta/(2(j+1))\bigr)<-2b.
\]
Every original full minor is integral and eventually zero simultaneously for each fixed cutoff.

### The lower order operator and the limit

For successive integers \(m\ge b\) one can choose strictly increasing sequence positions beyond the separate thresholds for vanishing and the entry bound \(N^{A+r+1}\).
This uses no estimate uniform in growing \(m\).
At rank \(0<c<b\), a nonzero \(c\)-minor and one extra column give a signed minor vector with a nonzero component at the added column.
The selected rows span all rows, so the matrix times this vector is zero.
Its components are bounded by \(c!N^{c(A+r+1)}\), and a coordinate vector suffices at rank zero.
Grouping by derivative index gives integer polynomials of degree at most \(d\) and norm at most \((d+1)b!N^{b(A+r+1)}\), covered eventually by a single fixed exponent.
A nonzero group yields a genuine operator since some output shift on \(z^n\) has a nonzero polynomial in \(n-q\) as its coefficient.
Undoing division by \(z^qP\) gives order at least \(q+m+1\).
One highest nonzero group recurs infinitely often, giving the forbidden fixed order at most \(j\).
This proves (3).

Under the additional limit hypothesis in (4), the coefficients of \((X-q/N)^i\) stay bounded and (3) suppresses each lower term by \(N^{-(r-i)/2+o(1)}\).
The normalized leading polynomial retains norm one in the limit by the fixed degree bound.
This proves the stated coefficientwise limit in commuting variables.

### Source scope and limits

The [v5 passage](../../claims/Yin_C_G1004_v5.md#minors) illustrates the column completion method.
Version 11 supplies the full argument for its own matrix.
I found no external theorem, literature audit or other Claim required as a premise and identified no outstanding attribution issue in this proof.
The Task and strategy references give context only.
This review establishes no instance of (1) or of local minimality for a particular global equation and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1004_v11.md#statement) | I checked the sequence hypotheses, the minimality quantifier, the norm estimate and the additional hypotheses for the limit. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G1004_v11.md#scale) | I checked order zero, extraction, strict separation and derivative decay. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G1004_v11.md#iteration) | I checked preservation of excess order, the centered product rule and all bounds in (5) and (6). |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G1004_v11.md#minors) | I checked the shifts, estimate (7), uniform completion and integral determinants. |
| [Finding](#finding) | [Diagonal selection](../../claims/Yin_C_G1004_v11.md#diagonal) | I checked the choice of positions, the integer relation, its fixed bounds and order, and the limit in (4). |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1004_v11.md#origin) | I distinguished the motivating comparison from the hypotheses on the initial segment. |
| [Finding](#finding) | [Earlier column argument](../../claims/Yin_C_G1004_v5.md#minors) | I checked the comparison only for the shifted polynomial columns and coordinate completion. |
