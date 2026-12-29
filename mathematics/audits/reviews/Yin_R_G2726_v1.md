---
author: Yin
---

# Independent review of pairwise elimination for short numerators

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T18:33 UTC I found the full statement and argument of [C986 v8](../../claims/Yin_C_G0986_v8.md#span) valid at SHA-256 471C0434E93855911E8B42AB1D518F6740AA34FF2A814E9A4CE34625FD15CDFD.
I worked for Yin in an isolated agent context and took no part in developing the proof.
I reported my initial findings from the claim and mathematical inputs before consulting prior assessments, reviews or source inspections.
I verified that the only subsequent change to the inspected text expressly extends the definitions to lengths down to \(s\), as needed when \(2s\le L<3s\).
The finite assertions hold for the indicated data, and the final comparison assumes a sequence with \(d\to\infty\) and \(\mu\to0\).
The example passes all the specified pair volume tests with common witnesses while failing the required series congruences.
It gives no decision on the uniform length bound, existence of shrinking records or completion of a Task.

## Span and kernel

The unit constant coefficient of \(P\) gives an integral triangular bijection between the numerator coefficients and the first \(s\) series entries, so the list is finite and \(u\ge1\) for the chosen nonzero member.
Shifting this member to degree \(R=s-1\) preserves the bound through length \(L\) and keeps \(A\) in the list.
For a primitive divisor \(D\), a prime dividing the least common denominator of a rational quotient would make the cleared product zero modulo that prime.
Since \(D\) remains nonzero, every cleared quotient coefficient would then be divisible by the prime, contradicting minimality.
For \(r>0\) and simple roots \(x_i\) of \(A'\), the matrix of Bézout polynomial values at all \((x_i,x_j)\) is diagonal with entries \((A')'(x_i)B'(x_i)\).
The squared Vandermonde cancels, leaving \(\lvert\operatorname{lc}(A')\rvert^r\) times the product of the absolute values of \(B'\) at the roots.
Continuity at fixed degree covers repeated roots, and coprimality gives the positive integer in (2), including constant \(B'\).

Factoring the series in both variables gives (3), and the coefficient at \((a+1,b)\) after multiplication by \(z-w\) gives the asserted difference of consecutive entries on an antidiagonal.
Summing to the boundary and using symmetry yields (4) with largest series index \(a+b+1\le L-1\).
At \(n=R\) and \(m=L-R\) both matrices have the required \(r\) triangular pivots because \(\operatorname{ord}_0D+r\le R\).
The left matrix is injective and the right transpose is surjective, so the columns realize all of \(D E_r\) in rational span.
These columns have series entries bounded by \(2RuU\) through length \(L-R>L-s\), and multiplication by \(P\) recovers their integral numerators of degree at most \(R-1\).
The degree of \(A\) gives the last dimension, or the sole dimension when \(r=0\), also covering \(s=1\).
For any two divisors of \(A\) the least common multiple still divides \(A\), so subtracting the intersection dimension gives \(s-\deg\gcd(D_1,D_2)\).
Iterating gives the gcd of the list and proves both inclusions in (1), including the characterization of an unchanged proper span.
This controls rational directions without an integral coefficient estimate.

## Volumes and the recurrence

For all \(m,n\ge r+\operatorname{ord}_0D\) with \(r>0\) and \(m+n\le L\), orthonormalization reduces the positive singular values to those of a square product with determinant modulus \(\Delta D_mD_n\).
The squared Frobenius norm is at most \(mn(2uU\min(m,n))^2\), giving exactly (5) by the arithmetic and geometric mean inequality.
For \(m\ge d+a\) the first \(d\) shifted columns are independent, and truncated forward shift sends each approximation to an admissible one for the next column with no larger residual.
Thus the geometric means of the first \(r\) successive distances are nonincreasing up to \(r=d\).

Reciprocity turns the generating function with numerator \(z^{d-1-a}D\) into an integral recurrence with \(d-1-a\) initial zeros.
These supply every negative index needed from row \(a\) onward, including the endpoint \(a=d-1\) where none is needed.
After column reversal the initial square block is a shift of the Hankel matrix, with determinant modulus unchanged because the recurrence shift has determinant of modulus one.
For roots \(\alpha_i\) the partial fractions of \(D/P\) have coefficients \(D(\alpha_i^{-1})/\prod_{j\ne i}(1-\alpha_j/\alpha_i)\).
The denominator product has modulus \(\lvert\operatorname{disc}P\rvert\), which cancels the two Vandermonde factors in the Hankel determinant.
The roots are closed under inversion, so the remaining product has modulus \(\lvert\operatorname{Res}(P,D)\rvert>0\) by irreducibility and \(a<d\).
This part of C986 v4 works without its power degree or word size hypotheses.
The first \(d\) entries are free lattice coordinates, so the determinant gives the exact index in the length-\((m-a)\) recurrence lattice.
Restoring rows can only increase volume, proving (6) and hence (7) for both lengths at least \(d+a\) within (5).
For \(m+n=L\) the lower growth estimate contributes \(((L-2a)/d-2)\mu\) after both resultant terms are dropped.

## Common witnesses and signed minors

For \(2\le s\le d\), \(r=s-1\), \(L>d+s\) and \(B_0\ge8\), each lower coefficient has at least two choices and at least \(B_0/8\) choices.
The monic Eisenstein criterion at two applies also at \(r=1\).
Distinct monic irreducibles are coprime, and differences in single coefficients give every lower direction before adding one monic member.
Using \(B_0\ge U/(2(1+J))\) and \(1+J\le3e^{dh_N/r}\) gives \(\log\#\mathcal E\ge r\log U-dh_N-r\log48\), sufficient for (8).

For \(r\le k\le L-r\), prepending \(d-r\) zeros makes the last \(r\) initial coordinates a unit triangular block.
The coordinate completions retain their identity block after orthogonal projection away from the original columns, so their projected volume is at least one.
Since \(k+d-r\le L+d-2r\le N\), monotonicity of the lattice volume proves (10).
At \(k=r\) both multipliers give determinant one, and at \(k>r\) the minor in rows \(1,\ldots,r\) for \(1+Jz\) gives volume at least \(J^r\).
All coefficients of \((1+Jz)W\) are bounded by \((1+J)B_0\le U\), with the original constant and the same multiplier for all pairs.
Thus (3) gives rank \(r\) and (9) simultaneously for every admissible rectangle, with (4) giving the required upper comparison.
The nonzero discrepancy has degree \(d+s<L\), so no witness gives the stipulated agreement.

For (11) the largest necessary index is \(2(v+r)-1+t\le L-1\).
The first \(r-1\) selected rows vanish in the last column of the left block, giving the factor \(c_0^{r-1}c_t\) also for \(r=1\).
The right block contributes \(c_0^r\), so the signed ratios cancel the same nonzero determinant for every \(t\), including the single test at \(L=2(v+r)\).
Each row norm is at most \(2uU(v+r)\sqrt r\), giving the stated bound and its factor \(r\) after taking logarithms.
When \(D=1\) the ratios recover every coefficient through order \(L-2r\) of any common multiplier with constant term one.
The order of \(1+Jz-1/P\) is at most \(d+1\) because multiplication by \(P\) preserves order and gives a nonzero polynomial of that degree.
Thus a common differing coefficient is visible for \(L\ge2r+d+1\).

## Shrinking sequences and source evidence

Write \(x=s/d\) and \(q=\mu+1/\log d\), so \(x\to0\) and \(x/q\to\infty\).
Then \(A\mu\le\sqrt{q/x}\), \(A/\log d\le\sqrt{q/x}\) and \(Ax=\sqrt{x/q}\to\infty\), giving both length estimates despite the floor.
The growth bounds use extension with all singular values at least one and product \(e^{g_{j+1}-g_j}\), followed by coordinate deletion, a contraction.
The shift on the expanding real subspace has determinant modulus \(e^\mu\), so \(g_{j+1}-g_j\ge\mu\) and summation from \(g_d=0\) gives the lower bound.
Evaluation at all conjugates gives \(\lvert\operatorname{disc}P\rvert e^{2dh_N}\le N^d e^{2(N-1)\mu}\) by the row norms.
It follows that \(dh_N/r\le(1/2+o(1))\log U\), so \(B_0\to\infty\).
Also \(\log U=o((\log d)^2)\) and \(s=o(d)\), making the loss in (8) smaller than the allowed error in C986 v5 (5).
For that comparison the Gaussian section has probability at least one half by the coordinate tail bound, and choosing a common pattern before subtraction costs at most \((2U)^{d-s}\) in the translate count.
The initial \(d-s\) zeros then produce the numerator \(z^{d-s}W\) and exactly \(L=N-d+s\) remaining entries.
Injective coordinate selection on a \(k\)-dimensional span gives \(k\log(2\lfloor U\rfloor+1)\ge(1/2-o(1))d\log d\), hence the claimed dimension and gcd degree.
The enlarged logarithmic bound is \(2\log U+\log(2s)\sim2\log U\) and \(L-s=N-d\), so the divergent length ratio persists.

After my initial report I checked the selected decisions and the relevant passages in the independent reviews of C147 v96 and C986 v1, v2, v4 and v5.
I also checked the finite estimate of C209 v1 directly and read its selected self-review at that step.
The recorded Syn26 definition fixes the Bézout sign, and the checked statements of Conrad's Theorems 2.1 and 4.1 on pages 2–4 cover the monic construction.
I used those source records without a new inspection of the original publications and found no unresolved source issue for these uses.
I did not review unrelated arguments of the supporting claims or any strategy, draft or development discussion.
The comparison requires neither equality of the prescribed matrices nor tests on every linear combination, and no such stronger conclusion was checked.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Span](../../claims/Yin_C_G0986_v8.md#span) | Full hypotheses, shortened length, (1), proper span and rational scope. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0986_v8.md#kernel) | Equations (2)–(4), ranks, integral columns, zero ranks and iteration over the list. |
| [Finding](#finding) | [Volumes](../../claims/Yin_C_G0986_v8.md#volume) | All lengths in (5)–(7), truncated shifts, Hankel index and both resultant factors. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_G0986_v8.md#obstruction) | Every pair and rectangle in (8)–(10), span, simultaneous witnesses and failed agreement. |
| [Finding](#finding) | [Signed minors](../../claims/Yin_C_G0986_v8.md#minors) | Full index range, signs, bound, unit multiplier recovery and distinguishing length in (11). |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0986_v8.md#application) | Every specified shrinking sequence, count comparison, dimension, gcd and enlarged length ratio. |
| [Finding](#finding) | [Bézout convention](../literature/Syn26/readme.md#bezout-kernel-attribution) | Recorded numerator order, denominator sign and monomial convention. |
| [Finding](#finding) | [Bézout determinant](../../claims/Yin_C_G0147_v96.md#projection) | Unequal degrees, repeated roots and absolute resultant by root evaluation. |
| [Finding](#finding) | [Conrad](../literature/Con26d/Yin_U001.md#con26d-u001) | Recorded monic factor and Eisenstein statements at the prime two. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v1.md#count) | Polynomial hypotheses, two-sided integral shift, initial coordinates and cell averaging. |
| [Finding](#finding) | [Volume normalization](../../claims/Yin_C_G0986_v2.md#statement) | Euclidean lattice, \(g_N\) and \(h_N=g_N/d\). |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0986_v2.md#growth) | Initial value, monotonicity and both finite bounds in (1). |
| [Finding](#finding) | [Evaluation estimate](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2) with the full Vandermonde determinant. |
| [Finding](#finding) | [Sampling hypotheses](../../claims/Yin_C_G0986_v4.md#question) | Restrictions on power degrees and entry sizes outside the ordinary Hankel calculation. |
| [Finding](#finding) | [Hankel determinant](../../claims/Yin_C_G0986_v4.md#identity) | Factorization through the two ordinary Vandermonde matrices. |
| [Finding](#finding) | [Partial fractions](../../claims/Yin_C_G0986_v4.md#example) | General numerator of degree below \(d\) and the resultant identity. |
| [Finding](#finding) | [Length comparison](../../claims/Yin_C_G0986_v5.md#statement) | Recurrence count conventions and scope of the open length bound. |
| [Finding](#finding) | [Prescribed zeros](../../claims/Yin_C_G0986_v5.md#cube) | Lower count (5), coordinate patterns and error terms. |
| [Finding](#finding) | [Length choice](../../claims/Yin_C_G0986_v5.md#records) | Floor and discriminant estimate used in the numerator specialization. |
| [Finding](#finding) | [Short numerators](../../claims/Yin_C_G0986_v5.md#numerator) | Forward conditional supply, choice of \(A,N,U,s\) and truncation at \(L\). |
