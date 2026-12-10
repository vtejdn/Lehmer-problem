---
author: Yin
---

# Review of the multiscale conductor packing argument

On 2026-12-10T20:29 UTC I checked the three sections of the completed G0147 version 32 candidate, its exact numerical certificate, and the stated input interfaces.
I developed the version 31 prime-power jump estimate used as an input.
Before receiving the completed candidate I had been told the proposed two-prime row and column restriction, the two-prime constant and the intended passage to finitely many cutoffs.
I did not develop the version 32 box, shell, or finite-cutoff arguments, or its many-prime certificate.
I separately derived their estimates from the completed text.

<a id="finding"></a>
## Box probabilities, shell errors and the positive measure interval

Writing \(q=1/p\), the proposed law on the side length has masses \(r(1-q)^2q^{r-1}\), which sum to one.
Conditionally sampling a position uniformly gives position \(i\) mass \((1-q)^2\sum_{r\ge i+1}q^{r-1}=(1-q)q^i\).
In a deterministic box of positive side lengths, each line parallel to a longest side contains at most one selected position, so the selected fraction is at most the reciprocal of that side length.
If \(U\) is the maximum side length, the identity \(1/U=\sum_{k\ge U}1/(k(k+1))\) permits exchange of expectation and sum by nonnegativity.
The tail probability of one side is \((k+1-kq)q^k\), giving (1) by independence.
For two sides the diagonal contains the smaller side length of points in every realized rectangle, proving equality, and its geometric probability for the primes two and three is \(2/5\).

I independently evaluated the certificate using rational arithmetic with each prime factor computed by its finite sum of masses \(\sum_{i=1}^k i(p-1)^2/p^{i+1}\).
Summing for \(2\le k\le8\) with weights \(1/(k(k+1))\), and adding exactly \(1/9\), gave a number strictly between \(0.329598626\) and \(0.329598627\).
Every omitted larger prime can only lower each of these terms, and the true tail from \(k=9\) is at most \(1/9\).
The \(k=1\) term is half the square of the finite Euler product \(\prod(1-1/p)\).
Taking all primes through an increasing cutoff makes this term arbitrarily small, since the inverse product dominates the partial harmonic sum.
There is therefore strict space below \(0.33\) for a fixed finite set, irrespective of its size.

On the shell \((X/R,X]\) each removed point costs at most \(R/X\), and the reciprocal weight of the multiples of a fixed \(p^{J+1}\) is \(p^{-(J+1)}\log R+o(1)\).
All parameters are fixed here before \(X\) increases.
After these deletions each line in the truncated valuation box has at most one retained point for each fixed prime-to-\(S\) cofactor, since a nonzero difference of eligible exponents is at most \(J\).
The product probability at a point is exactly \(\delta_S/h\), where \(h\) is its prime-power part, and extending by zero preserves the line restriction.
The cofactor range \(X/(RD)<b\le X\) follows from \(h\le D\), including truncated boundary boxes.
Finite inclusion-exclusion gives weight \(\delta_S\log(RD)+o(1)\) for this entire cofactor range.
Choosing \(J\) first and then \(R\) absorbs the prime-power tails and the overshoot \(A_S\log D/\log R\) separately.

For the transition to counting measure, an individual point \(n\le X/R\) contributes \(R/X-1/X\) to the displayed integral of \(B(y)/y^2\), and a point \(X/R<n\le X\) contributes \(1/n-1/X\).
The first range contributes at most one, proving the averaging inequality including either boundary.
If a point \(y\) realizes a small fraction, moving to the next mesh point below it cannot increase its numerator, and divides its denominator by at most \(1+\epsilon\).
This proves the stated existence of a cutoff on the fixed finite mesh.

The original seeds are reciprocal nontorsion units of small positive total measure with no degree drop under powers.
For the chosen primorial-type multiple, \(\log D_i\le u_i/2\), and \(0\le t-a_i\mu_i<D_i\mu_i\le e^{-u_i/2}\).
All \(p\in S\) contribute \((1+v_p(a_i))\log p\ge u_i/(2|S|)\), and the resulting full power polynomial remains the minimum of the original degree.
Hence the critical scale does not change.
The finitely many input jumps collectively exclude total totient weight \(O_{S,J}(d_i)\), whose natural count is \(O_{S,J}(\sqrt{d_i})=o(X_i)\).
The bounded powered measure permits removal also of \(o(X_i)\) conductors with \(V_n>h_i\).
On the retained set, a small negative part forces the positive part below \(2h_i\), using \(H^+-H^-=V_n\ge0\).
Two low endpoints would therefore violate the jump inequality once \(i\) is large because its fixed coefficient sum multiplies \(o(u_i)\).
The shell and finite-mesh bounds apply to this particular low set with a strict margin below \(33/100\).
The shell total tends to one after normalization, and for counting the rounding error is negligible at every fixed mesh point.
A subsequence makes the mesh point constant.
The upper estimate on a third of the orders for each mesh point, or on a third of the single shell weight, contradicts the resulting lower estimate on \(67/100\) once \(h_i>C\).
The required interval test remains an open sufficient condition.
I found no mathematical gap in the candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Geometric coordinate boxes](../../claims/Yin_C_G0147_v32.md#boxes) | Product representation, projection bound, exact two-prime case and separately calculated many-prime rational certificate. |
| [Finding](#finding) | [Bounded shell](../../claims/Yin_C_G0147_v32.md#shell) | Valuation truncation, cofactor range, shell error, averaging identity and mesh direction. |
| [Finding](#finding) | [Positive measure interval](../../claims/Yin_C_G0147_v32.md#interval) | Simultaneous prime valuations, degree and conductor scale, signed exception control, subsequence and strict sufficiency margins. |
| [Finding](#finding) | [Degree-preserving descent](../../claims/Yin_C_G0911_v1.md#digits) | Conditional reciprocal seed supply and persistence of degree under the selected powers. |
| [Finding](#finding) | [Prime-power jumps](../../claims/Yin_C_G0147_v31.md#jumps) | Previously developed interface, checked here for its application to every fixed prime and jump length on one single powered input. |
| [Finding](#finding) | [Totient count and signed estimate](../../claims/Yin_C_G0147_v23.md#density) | Conversion of total exceptional totient weight to a natural count, and bounded-measure control of the absolute signed mean on the critical scale. |
| [Finding](#finding) | [Single fixed cutoff](../../claims/Yin_C_G0147_v31.md#interval) | Previously developed comparison concerning the quantifier over a single fixed cutoff and its natural counting proportion. |
