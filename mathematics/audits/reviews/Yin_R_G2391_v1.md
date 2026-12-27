---
author: Yin
---

# Independent review of the endpoint multiplicity obstruction for a divided derivative

## Finding

I found no mathematical gap in the general criterion or the corollary of [C947 v1](../../claims/Yin_C_G0947_v1.md#statement).
For \(k\to\infty\) and \(k=o(n)\), the two endpoint bounds exclude every completion in the stated class when \(\limsup\lambda<1\).
The analytic hypotheses give this strict inequality for every fixed \(C>1/2\).

I completed this review at 2026-12-27T21:28 UTC as an isolated AI reviewer for Sheng Yin with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0947_v1.md` with SHA-256 `E07A4DAAD3D65F622AFB1292DA2C7162DAD259A8EEC3A4EC0BC44F6C982DB481`.
I formed my initial findings from the candidate and the cited mathematical passages in C345 v118 and C946 v2 before consulting their decisions and the Den09 source audit.
I received no development discussion or author defense and relied on no previous proof verdict.

### Interpolation and integrality

Fix \(0\le j<k\) and write \(r=k-j\).
Repeated interlacing puts the \(i\)-th ordered root of \(S^{(j)}\) between \(-2\) and \(y_i\) for \(1\le i\le r\), so all \(r\) selected roots lie in \(I\).
The monic product \(W\) of the corresponding linear factors divides \(S^{(j)}\) even if the selection ends inside a block of equal roots.
When \(S^{(j)}(-2)\ne0\), subtracting \(S^{(j)}(-2)W/W(-2)\) preserves at least the selected multiplicities and adds a distinct zero at \(-2\).
A zero of multiplicity \(d\) retains \(d-1\) copies on differentiation, and Rolle's theorem supplies a zero between each pair of distinct successive zeros.
Thus the \(r\)-th derivative of the difference vanishes at some \(\xi\in I\), giving
\[
 \frac{S^{(j)}(-2)}{j!}=\binom{k}{j}W(-2)Q(\xi).
\]
The case \(S^{(j)}(-2)=0\) satisfies (5) directly.

Since \(kh\le\log L\le kh+k\), the logarithm of the bound in (5) is at most
\[
 kh-2rh+O_A(k)+o(kh)=-(k-2j)h+o(kh)
\]
uniformly in \(j\), using \(h\to\infty\).
For every fixed \(0<\eta<1/2\) this forces all integer coefficients of \(S(-2+t)\) through degree \(\lfloor(1/2-\eta)k\rfloor\) to vanish eventually.
It follows that \(\liminf l/k\ge1/2\) on any subsequence admitting completions.

### The upper bound

The condition \(y_i>-2\) implies \(Q(-2)\ne0\), hence \(l\le k\).
Factoring out \(t^l\) leaves \(B\) with factors \(t+2+x\) for roots \(x>-2\) of \(S\).
With \(s=k-l\), the degree of \(B^{(s)}\) is \(m\), and all its roots are negative.
Dividing the differentiated expansion of \(t^lB(t)\) by \(k!a_s\) gives
\[
 U=(k+1)a_{s+1}/a_s,\qquad
 U^2-V=(k+1)(k+2)a_{s+2}/a_s.
\]
At index \(s+1\) of the degree \(m+s\) polynomial \(B\), the normalized Newton inequality in [C345 v118](../../claims/Yin_C_G0345_v118.md#ratios) gives
\[
 \frac{a_sa_{s+2}}{a_{s+1}^2}\le\frac{m-1}{m}\frac{s+1}{s+2}.
\]
I also obtained this factor from \(\sum_i r_i^{-2}\ge(\sum_i r_i^{-1})^2/m\) for the roots \(-r_i\) of \(B^{(s)}\), using \(b_j=(s+j)!a_{s+j}/j!\).
This covers \(s=0\) and repeated roots since \(m\ge2\) eventually.
Dropping \((m-1)/m\) leaves the numerator \((k+1)(s+2)-(k+2)(s+1)=l\) in (6).
Writing \(u=\lambda(1+1/k)\) gives \(l/k\le(1+2/k)u/(1+u)\).
The excess over \(\lambda/(1+\lambda)\) is at most \(3/k\) for all \(\lambda\ge0\), since the change in the fraction is \(\lambda/[k(1+u)(1+\lambda)]\).
The resulting upper bound stays below \(1/2\) by a fixed positive margin eventually when \(\limsup\lambda<1\).

### The analytic family

The recurrence gives \(F_j(z+z^{-1})=z^j+z^{-j}\), including the constant \(F_0=2\).
Since \(d_0=1\) and \(M\ge1\) eventually, \(F\) is monic of degree \(M\) and \(q(X)=\rho^M(X-T)F(X/\rho)+\epsilon\) is monic of degree \(m\).
Each factor \(1-z/\xi\) of \(D\) lies in the open right half-plane on the circle.
Their principal arguments have a continuous sum that vanishes at both endpoints by conjugate pairing and positivity of the real factors.
The second bound in (3) and \(M\sim n\) give \(\psi'=M+o(n)>0\) uniformly.
Thus the angular intervals have lengths \((1+o(1))\pi/M\) uniformly, and the alternating signs account for all \(M\) roots of \(F\) inside \((-2,2)\).

The inequality \(T-2\ge(\log n)^{-4}\), the bound \(-M\log\rho=O_C(k^2/n)=o(k)\) and the first bound in (3) give
\[
 2\rho^M(T-2)\min_{|z|=1}|D(z)|\ge\exp(-o(kh)).
\]
Here \(\log n=h+\log k=o(kh)\), while \(|\epsilon|\le e^{-kh}/2\).
The signs at all partition points therefore survive the perturbation.
The monic factorization makes \(F\) positive and increasing on \([2,\infty)\), so \(F(2/\rho)\ge2D(1)>0\) gives \(q(2)<0\).
The \(M\) sign changes and the root above two exhaust the degree, and \(F(b_m/\rho)\ge2D(1)\) gives the stated displacement bound.
All roots exceed \(-2\), and the last \(k\) angular intervals span at most \(2\pi\delta\) eventually.
Since \(2-2\rho\cos t\le2C\delta^2+t^2\), the choice \(A=2C+4\pi^2\) suffices.

On the portion of \(I\) below \(-2\rho\), the choice \(z=-e^v\) gives \(v^2\le2(1/\rho-1)=O_C(\delta^2)\).
The rest of \(I\) lies in the scaled interval for large \(n\).
The Laurent exponents have absolute value at most \(M\), and Fourier integration bounds every \(|d_i|\) by the circle maximum of \(|D|\).
Hence the logarithmic cost of the sum is at most \(O_C(k+\log n)+o(kh)=o(kh)\).
The bounded factor \(X-T\), the factor \(\rho^M\le1\) and the perturbation preserve (2).

### Both inverse moments

Put \(d=1-\rho^2\sim2C\delta^2\).
The half-angle integral for \(a>b>0\) has mean \((a^2-b^2)^{-1/2}\), whose negative \(a\)-derivative is \(a(a^2-b^2)^{-3/2}\).
Differentiation is valid with a positive lower bound for the denominator in a neighborhood of each fixed \(a>b\).
At \(a=2\) and \(b=2\rho\) the means are \(1/(2\sqrt d)\) and \(1/(4d^{3/2})\).

For each \(p=1,2\), the error of the length-weighted sum for the integral is at most the mesh times the total drop of \(f_p\), hence \(O_C(M^{-1}\delta^{-2p})\).
The integral has order \(\delta^{1-2p}\), so the relative error is \(O_C((M\delta)^{-1})=o(1)\) since \(M\delta\sim k\).
Positivity permits replacing every length by \(\pi/M\) with relative error \(o(1)\) even at the singular scale near zero.
The exterior root contributes at most \(4^{-p}\).
Consequently
\[
 U\sim\frac{M}{2\sqrt d},\qquad V\sim\frac{M}{4d^{3/2}},\qquad
 \frac{kV}{U^2}\sim\frac{k}{M\sqrt d}\longrightarrow\frac1{\sqrt{2C}}.
\]
This gives \(1/(1+\sqrt{2C})\) in (4), equal to \(\sqrt2-1\) for \(C=1\), including the stated sequence \(k=\lceil\sqrt n\log n\rceil\).
At \(C=1/2\) the two limiting bounds coincide.

### Sources and limits

I checked the trace interpretation against [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure), which records Section 1 of the 2009 preprint v1 and the one-variable Jensen formula.
The monic trace transform has a quadratic factor for each trace root with multiplicity.
For \(x\in[-2,2]\) both quadratic roots have modulus one, including the double roots at the endpoints.
A single \(b>2\) therefore contributes exactly \(\log((b+\sqrt{b^2-4})/2)\) to the total logarithmic measure.
This uses the recorded root formula with natural logarithms and Haar probability and is independent of the height convention questioned in that audit.
I reused the source audit without rechecking the original proof of Jensen's formula.
The Newton step has a complete local derivation, and [C946 v2](../../claims/Yin_C_G0946_v2.md#statement) supplies historical context only.
I found no unresolved source issue affecting these uses.

The exclusion concerns completions with all roots in \([-2,\infty)\).
A rounding procedure would still have to meet (1), (3) and the bound on \(\epsilon\) for this test to apply.
This review makes no Task determination and leaves the unrestricted Mahler measure question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C947 v1 statement](../../claims/Yin_C_G0947_v1.md#statement) | I checked the sequence hypotheses, completion class, general criterion, analytic corollary and both bounds in (4). |
| [Finding](#finding) | [Trace construction](../../claims/Yin_C_G0947_v1.md#origin) | I checked the quadratic factors and the total logarithmic measure with one exceptional trace root. |
| [Finding](#finding) | [Integer Taylor coefficients](../../claims/Yin_C_G0947_v1.md#lower) | I checked interlacing, interpolation with multiplicities, the factorials in (5) and uniform integer vanishing. |
| [Finding](#finding) | [Endpoint coefficients](../../claims/Yin_C_G0947_v1.md#upper) | I checked the three coefficients, the Newton factor, (6) and the uniform solution for the multiplicity. |
| [Finding](#finding) | [Angular intervals](../../claims/Yin_C_G0947_v1.md#phase) | I checked monicity, phase endpoints and spacing, sign stability, the exterior root and the count in the specified interval. |
| [Finding](#finding) | [Size and inverse moments](../../claims/Yin_C_G0947_v1.md#size) | I checked the supremum on both pieces, both means, the relative errors and the limiting constant. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0947_v1.md#limits) | I checked the example, the threshold case and the restrictions on application to rounding. |
| [Finding](#finding) | [C345 v118 Newton inequality](../../claims/Yin_C_G0345_v118.md#ratios) | I checked the normalized three-coefficient inequality at index \(s+1\) in degree \(m+s\) and its local derivation in C947. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable root formula, leading coefficient and treatment of unit-circle zeros in the trace calculation. |
| [Finding](#finding) | [C946 v2 context](../../claims/Yin_C_G0946_v2.md#statement) | I checked which earlier family the historical reference identifies and used no estimate from that construction. |
