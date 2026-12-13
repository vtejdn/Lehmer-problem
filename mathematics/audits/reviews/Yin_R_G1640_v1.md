---
author: Yin
---

# Independent review of simultaneous exclusion modulo primes in C917 v92

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (1)–(5) at their stated scopes.**
I found no mathematical gap in the [fixed candidate](../../claims/Yin_C_G0917_v92.md#statement), lines 1–182, SHA-256 `83F257540E33ED47C2260E1368E1CED899ED12DDE6E7683C23A9CD06F58B1150`.
The exceptional set works simultaneously for the entire class of corrections at each input.
The basis conclusion is conditional on the specified integral conjugates and their reduced ranks.

At 2026-12-13T04:29 UTC I made this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion.
I checked the argument and the premises it uses and formed my findings before consulting prior project reviews.
This finding makes no adoption decision.

### From a short column dependence to a rational approximation

Fix any sequence in the statement, including its nonnegative integer degree bounds \(h\).
Since \(U/N\to0\), we have \(\sqrt{NU}\le k<\sqrt{NU}+1\), \(k\to\infty\), \(k/N\to0\) and \(U/k\le\sqrt{U/N}\to0\).
In particular \(2h<k\), \(2k<N\) eventually, and both \(V/k\) and \(h\log k/k\) tend to zero.
All thresholds here can depend on the input sequence.

The rational, real and complex ranks of \(\mathcal H_k\) agree by the minor criterion.
If \(s\le2h\) infinitely often, take those inputs with \(s<k\).
The dependence in [v85](../../claims/Yin_C_G0917_v85.md#rank) uses the first \(s+1\) columns and **all** \(k\) rows.
With \(l\) the last active index, \(Q(0)=a_l\ne0\) and
\[
 [z^{l+1+i}]QG=\sum_{j=0}^l a_jg_{i+1+j}=0\qquad(0\le i<k).
\]
The largest index is \(l+k\le2k-1\).
Truncation through \(l\) gives \(P(0)=Q(0)\), and division by the unit \(Q\) gives \(H=P/Q\) with \(n=\operatorname{ord}_0(G-H)\ge k+l+1\).
Nonrationality makes \(n\) finite.
After cancellation the distinct nonzero finite zeros and poles together number \(d=r_H\le2l\le4h\), also for \(l=0\) when \(H=1\).
This needs neither extension of the recurrence nor a positive value of \(k+1-d_*\) in v85.
The size control is on \(V=(\deg X+\deg Y)/b\), whereas counting the distinct points gives only \(d_*\le bV\).

Now \(n\to\infty,\ V/n\to0,\ M\to0\).
For \(n\ge k>e\) we have \(d\log n/n\le4h\log k/k\to0\), even if \(n/k\) is unbounded.
This contradicts [v79 (3)](../../claims/Yin_C_G0917_v79.md#statement) for varying complex rational models.
Thus \(s>2h\) eventually, including \(s>0\) when \(h=0\).

### Why the discrepancy bound applies

I checked the argument for v79 (3) through its height and integral determinant inputs.
For \(t>0\) the true derivative \(L/t=A/B\) has a coprime presentation with \(B(0)=1\) and one factor per surviving simple pole.
The interior depths cost at most \(M\), even with common factors in the original polynomials.
In [v79 (4)](../../claims/Yin_C_G0917_v79.md#actual) each root contributes \(z/(z-\rho)\) before scaling and sign.
The two kernel formulas separate the roots by side of the circle, with conjugation on the boundary for interior roots.
The four unsigned sums have total value \(V/(2t)\) at zero and the absolute constant adds at most \(V/(2t)\).
For these five groups \(Z_i\) the squared modulus estimate is
\[
 1+|L/t|^2\le\prod_i(1+5|Z_i|^2)\le\prod_i|1+\sqrt5 Z_i|^2 .
\]
The first inequality uses Cauchy–Schwarz and the second uses nonnegative real parts.
Each \(1+\sqrt5 Z_i\) has no open-disk zero or pole, so subtracting the polynomial Jensen formulas gives mean log modulus \(\log(1+\sqrt5 Z_i(0))\le\sqrt5 Z_i(0)\).
Adding the denominator cost gives \(h_2(A,B)\le\epsilon(t)=M+\sqrt5 V/t\).
Boundary poles have integrable logarithms.

On a subsequence with \(d\log n/n\) bounded, \(n>2d\) eventually.
The unscaled model derivative agrees with the integral \(L\) modulo \(z^n\) and has exactly \(d\) simple poles and numerator degree at most \(d\).
The rational equations on numerator and denominator have a one-dimensional kernel since the cross determinant has degree at most \(2d<n\) and the reduced denominator attains \(d\).
In [v79's normalization](../../claims/Yin_C_G0917_v79.md#resultant) the residue divided by the pole is an integer and is constant on conjugates.
Thus for the product \(B_0\) of the primitive irreducible factors, summing the integer multiples of \((\partial f)B_0/f\) gives an integral numerator \(U_0\) coprime to \(B_0\).
Put \(c=|B_0(0)|\).
If \(c=1\), every factor has unit constant and the product description of \(H\) gives integral coefficients even for negative orders.

For \(d>0\) the unscaled padded determinant has modulus \(S\ge c^n\).
Indeed the common scalar \(1/B_0\) for the integral pair \((L,1)\) forces \(c^n\) to divide every full column minor in [v77](../../claims/Yin_C_G0917_v77.md#scalar).
The last \(d\) rows in each half vanish on the first \(n-2d\) columns and give the padded determinant in modulus on the remaining columns after transposition and reversal.
The supplementary minors come from full multiplication on degrees below \(n-2d\), injective modulo every prime since a primitive entry survives.
At each prime some such minor is a unit.

Scaling the numerator by \(1/t\) costs \(t^{-d}\) on the determinant.
The sum of squares of the supplementary minors gives the squared volume of that multiplication.
For each monic input \(f\), the geometric mean bound gives an output norm at least \(e^{m(f)+h_t}\ge e^{h_t}\), where \(h_t=h_2(U_0/t,B_0)\).
This bounds each successive column distance from below.
The [upper volume bound](../../claims/Yin_C_G0917_v77.md#corner) applies to \((A,B)\) at **every** positive length.
Indeed the [scalar factor at power one](../../claims/Yin_C_G0345_v366.md#factor) takes the exterior roots in reciprocal conjugate pairs of the strictly positive boundary polynomial, or its positive square root for constant data.
Dividing by that zero-free factor gives a contraction by orthogonality and truncation, and its triangular section contributes a volume factor of \(e^{n h_2(A,B)}\).
The model volume is the actual volume times \(c^n\) since \(B(0)=1\).
Consequently
\[
 (n-2d)h_t+\log S-d\log t\le n\epsilon(t)+n\log c,\qquad
 \log c\le h_t\le\frac{n\epsilon(t)+d\log t}{n-2d}.
\]
For \(d=0\) use \(H=1,\ c=S=1,\ h_t=0\) directly.

When \(c=1\), the first mismatch coefficient is a nonzero integer.
The Euler derivative multiplies it by \(n\), giving leading modulus at least \(n/t\) in \(AB_0-BU_0/t\).
Removing \(z^n\) and applying Jensen and the two-column determinant bound gives \(\log(n/t)\le\epsilon(t)+h_t\).
At \(t=W=\max(1,V)\) this gives [v79 (2)](../../claims/Yin_C_G0917_v79.md#comparison) in the needed range, with numerator \(\log(n/W)-2(M+\sqrt5)\) and denominator \(\log(n^2/W)\le2\log n\).
Since \(W/n\to0\), this excludes \(c=1\) eventually on the bounded subsequence.
For \(c\ge2\) take \(t=\sqrt{nW}\le n\).
Then \(\epsilon(t)\to0\) and \(d\log n/n\ge(1-2d/n)\log2-\epsilon(t)\).
This verifies the required liminf without any height or integrality assumption on the rational approximant.

### Coefficient size and a common exceptional set

For a factor \(1-\gamma z\), the logarithmic derivative contributes \(-\gamma^j\) in degree \(j\ge1\).
The constant-one normalization gives \(M=\sum\log^+|\gamma|\) over both lists with multiplicities, so each \(|\gamma|\le e^M\).
Thus \(b[z^j]L=\sum_Y\gamma^j-\sum_X\gamma^j\) gives \(|[z^j]L|\le V e^{jM}\).
The series \(G^{-1}\) and \(L\) are integral by recursion.
Over characteristic zero, \([z^j]\log G=[z^j]L/j\) and \(\log G\) has zero constant.
Only finitely many products contribute at each degree of the exponential.
Taking absolute values there gives the coefficientwise majorant
\[
 \exp\left(V\sum_{j\ge1}\frac{(e^M z)^j}{j}\right)=(1-e^M z)^{-V}
\]
with nonnegative coefficients, valid for nonintegral \(V\) as well.

If \(V=0\) the normalized root is one, contrary to hypothesis.
Set \(y=V/(2k)>0\) and \(x=e^{-M}/(1+y)\).
Then \(0<x<e^{-M}\le1\), and the majorant converges at \(x\).
For \(0\le j<2k\) one has \(x^{-j}\le x^{-2k}\) and
\[
 \log\big(x^{-2k}(1-e^M x)^{-V}\big)
 =2kM+2k\log(1+y)+V\log((1+y)/y)
 =2k\big(M+\Phi(y)\big).
\]
This covers the last entry \(g_{2k-1}\).
A nonsingular square submatrix of order \(s\) has column norms at most \(\sqrt{s}\) times this exponential.
Orthogonalizing preserves absolute determinant and cannot increase successive column lengths, so \(s\le k\) gives precisely the \(\tfrac12\log k\) term inside the parentheses in (3).

Fix that determinant \(D_s\) once.
At any prime of reduced Hankel rank at most \(h\), the chosen submatrix modulo \(p\) factors through dimension \(h\).
Lift the two factors and write the submatrix as their product plus \(p\) times an integral matrix.
More than \(h\) columns from the product force a zero determinant, so \(p^{s-h}\mid D_s\), including \(h=0\).
Multiplying the divisibilities over distinct primes and applying (3) gives
\[
 \sum_{p\in\mathcal E_N}\log p
 \le\frac{\log|D_s|}{s-h}
 \le\frac{s}{s-h}\left(2k(M+\Phi(y))+\tfrac12\log k\right)=o(k).
\]
Indeed \(s>2h\) gives \(s/(s-h)\le2\), and \(M\to0,\ y\to0,\ y\log y\to0\).
This is (4), stronger than the required \(o(N)\).
This proves (1) without a union over functions.
The set may depend on the input and degree budget.

### Reduction and the order cutoff

Reduction commutes with the Euler derivative and inversion of the integral unit.
For any remaining prime and any permitted \(H_p\), failure of (2) makes \(\partial(\overline G/H_p)\) vanish modulo \(z^{2k}\), since the ratio is a unit.
The coefficients of \(\overline G/H_p\) in degrees \(1,\ldots,2k-1\) vanish individually because their indices are nonzero modulo \(p\).
The constant is one, so \(\overline G\equiv H_p\bmod z^{2k}\).
This uses \(2k<N<p\) and makes no inference about coefficients at positive multiples of \(p\).

In the reduced presentation one can scale both constants to one, with each degree at most \(h\).
The coefficient of \(Q_p\overline G=P_p\bmod z^{2k}\) at \(m=i+l+1\) for \(0\le i<k,\ h\le l<k\) has \(h<m\le2k-1\).
Thus the numerator contributes zero, and each other column index \(l-j\), \(1\le j\le h\), is nonnegative and strictly smaller than \(l\).
Induction bounds the reduced rank by \(h\).
For \(h=0\) every column vanishes.
Both conclusions contradict the choice of prime, even at order exactly \(2k\) or for the zero discrepancy.
No reduction of \(X,Y\), division by \(b\) modulo \(p\), or simultaneous lift of the functions is required.

### The local basis estimate

Each corrected logarithmic derivative has constant zero.
Lifting numerator and denominator with constants one gives the proposed integral example since their inverses have integral Taylor series.
Every allowed \(T_p\) is a multiplication section, extending its first column by zeros if desired.
By (2) its reduction first has a nonzero subdiagonal at \(1\le q_p<2k<N\).
The rank of the reduction is exactly \(N-q_p\).
For \(j\ge1\) with \(R=N-jq_p>r\), the reduced \(j\)-th power has its first nonzero subdiagonal at \(jq_p\) with coefficient the \(j\)-th power of that unit.
Rows \(jq_p,\ldots,N-1\) and columns \(0,\ldots,R-1\) give a triangular unit minor.
Earlier nonzero entries divisible by \(p\) present no problem.

Write \(A_p=W_p^{-1}T_pW_p\), integral entrywise with reduced rank at most \(r\).
The column argument over \(\mathbb Z_p\) bounds every entry of \(\bigwedge^R A_p\) in absolute value by \(p^{-(R-r)}\).
Taking its \(j\)-th power and conjugating in exterior degree \(R\) gives
\[
 1=\|\textstyle\bigwedge^R(T_p^j)\|_p
 \le e^{K_p(W_p)}p^{-j(R-r)} .
\]
Here the maximum entry norm is submultiplicative by the ultrametric inequality and \(|p|_p=p^{-1}\).
The factor \(j\) comes from powering the exterior matrix.
Positive values of \(j(N-r-jq_p)\) all satisfy \(R>r\).
Degree zero gives \(K_p\ge0\), covering a zero maximum, including \(r=N\).
This verifies [v91 (5)](../../claims/Yin_C_G0917_v91.md#local) for the actual matrices.
The maximum decreases weakly with \(q\), hence \(F_{q_p}(N-r)\ge F_{2k}(N-r)\).

For \(a=N-r\ge0\),
\[
 j(a-2kj)=\frac{a^2}{8k}-2k\left(j-\frac{a}{4k}\right)^2 .
\]
Rounding to a nearest nonnegative integer loses at most \(k/2\).
For a common bound \(r=o(N)\) this is a relative loss \(O(k^2/N^2)=o(1)\).
The prime interval has log weight \(N+o(N)\) by subtracting the estimates for \(\psi(2N;1,1)\) and \(\psi(N;1,1)\).
Higher powers cost \(O(\sqrt N\log^2(2N))\) by counting bases up to \(\sqrt{2N}\), exponents and weights.
Removing the exceptional primes costs \(o(k)\) by (4), leaving \(N+o(N)\).
Multiplication gives (5) with leading factor \(1/8\) uniformly in all allowed choices of \(H_p,T_p,W_p\) for this budget.
Division by \(N^2\) gives a divergent lower bound since \(N/k\to\infty\).
A common rational \(W\) satisfying the same conditions is a special case, and the remaining finite-place costs are nonnegative and vanish off the finitely many denominator primes of \(W,W^{-1}\).

### Prior evidence, source completeness and limits

After my checks I compared [R1609](Yin_R_G1609_v1.md#finding), [R1607](Yin_R_G1607_v1.md#finding) and [the scalar factor review](Yin_R_G0562_v371.md#sylvester-row-integral-review) on the discrepancy and volume arguments and [R1624](Yin_R_G1624_v1.md#finding) on the finite recurrence.
The v85 comparison to a square Hankel dependence does not replace the \(k\) equations above.
Neither the rational rank equality discussed there nor the applications to powered minima or Euler products in v79 supply premises.
I checked the cited parts of [v91](../../claims/Yin_C_G0917_v91.md#distortion) directly at SHA-256 `B35275557AC8223FD26498ACD1FCD26AABDBEFB091E82A8BD0A7F648164974CB`, which had no selected assessment when inspected.
Its [characteristic-zero correction](../../claims/Yin_C_G0917_v91.md#corrections) uses one integral presentation and a sum of degrees.
Only the comparison in the introduction refers to that result.
The local argument uses no bound on a lifted coefficient, global integrality of a conjugate, or common leading coefficient across primes.

**Source completeness.**
I found no unresolved source use at the inspected scope.
I used the recorded [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) for total natural logarithmic measure with probability arclength and accept [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) with multiplicities and zero depth for boundary zeros.
The scalar construction agrees with [DR10, §1, p. 2](../literature/DR10/Yin_U001.md#dr10-u001).
For Hadamard's inequality I used the [v83 citation](../../claims/Yin_C_G0917_v83.md#matrix-sums) and [R1622's source check](Yin_R_G1622_v1.md#finding) of Nay18, arXiv:1704.05421v2, §1, Theorem 1.1, pp. 1–2.
It applies to the positive definite Gram matrix of the selected columns in the square submatrix, with square root giving the column bound proved directly above.
For the prime sum I accept [Ked07, Spring 2007, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) at its recorded statement scope with modulus and residue one, \(\varphi(1)=1\) and fixed positive error exponent.
I used the recorded source inspections without re-auditing the external proofs.

This review covers the whole v92 argument, including its application, and only the specified uses of the other versions.
It supplies no existence assertion for the input sequences, conclusion for unrestricted correction degrees, real-place bound for unrelated local matrices or rationality criterion from graph volume alone.
It gives no completion finding for [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted gap](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v92 statement](../../claims/Yin_C_G0917_v92.md#statement) | Entire input sequence, scales, quantifier order, normalized rational functions and assertions (1)–(2). |
| [Finding](#finding) | [v92 rank](../../claims/Yin_C_G0917_v92.md#rank) | Equality of rational, real and complex ranks, recurrence, finite discrepancy, distinct divisor count and strict rank threshold. |
| [Finding](#finding) | [v92 height](../../claims/Yin_C_G0917_v92.md#height) | Coefficient majorant, radius, determinant (3), divisibility, simultaneous exceptional set and (4). |
| [Finding](#finding) | [v92 reduction](../../claims/Yin_C_G0917_v92.md#reduction) | Formal unit quotient, characteristic cutoff, every column index, zero degree and infinite order. |
| [Finding](#finding) | [v92 basis](../../claims/Yin_C_G0917_v92.md#basis) | Arbitrary integral sections, lifts, local rank, exterior norms, rounding, weighted sum (5), common rational basis and limits. |
| [Finding](#finding) | [v85 conventions](../../claims/Yin_C_G0917_v85.md#statement) | Formal root, unreduced degrees and distinct support only. |
| [Finding](#finding) | [v85 rank](../../claims/Yin_C_G0917_v85.md#rank) | Finite dependence through the last active column and distinction from the degree bound. |
| [Finding](#finding) | [v85 singular sums](../../claims/Yin_C_G0917_v85.md#singular-sums) | Definition and zero endpoint of \(\Phi\) only. |
| [Finding](#finding) | [v79 statement](../../claims/Yin_C_G0917_v79.md#statement) | Normalizations, zeros and poles together, and (3) for arbitrary varying complex rational functions. |
| [Finding](#finding) | [v79 height](../../claims/Yin_C_G0917_v79.md#actual) | General five-group bound (4) and surviving poles. |
| [Finding](#finding) | [v79 model](../../claims/Yin_C_G0917_v79.md#resultant) | Descent, primitive denominator, unit implication and determinant lower bound needed for (3). |
| [Finding](#finding) | [v79 discrepancy](../../claims/Yin_C_G0917_v79.md#comparison) | Volume scaling, integer discrepancy, (2) at strict contact and both alternatives for (3). |
| [Finding](#finding) | [v77 volumes](../../claims/Yin_C_G0917_v77.md#statement) | Taylor sections, graph volume and padded determinant. |
| [Finding](#finding) | [v77 integral data](../../claims/Yin_C_G0917_v77.md#integers) | (3) for the unscaled derivative agreement. |
| [Finding](#finding) | [v77 corner](../../claims/Yin_C_G0917_v77.md#corner) | Corner indices, supplementary volume and all-length upper bound. |
| [Finding](#finding) | [v77 scalar](../../claims/Yin_C_G0917_v77.md#scalar) | Primitive divisibility and rational descent for strict agreement. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive scalar factor at power one only. |
| [Finding](#finding) | [v83 matrix bounds](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Nay18 attribution on the positive definite Gram matrix. |
| [Finding](#finding) | [v91 exterior norms](../../claims/Yin_C_G0917_v91.md#distortion) | Finite norms, finite support, integer maximum and the rank factorization. |
| [Finding](#finding) | [v91 minors](../../claims/Yin_C_G0917_v91.md#minors) | Divisibility over the integers and local integers, exterior products and triangular minors. |
| [Finding](#finding) | [v91 local](../../claims/Yin_C_G0917_v91.md#local) | Full local inequality (5) with first nonzero coefficient after reduction. |
| [Finding](#finding) | [v91 corrections](../../claims/Yin_C_G0917_v91.md#corrections) | Comparison of model assumptions only. |
| [Finding](#finding) | [v91 prime interval](../../claims/Yin_C_G0917_v91.md#scales) | Log weight of the prime interval and rounding only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithm and one-variable normalization. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen for normalized factors and boundary singularities. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar Fejér–Riesz attribution. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for the von Mangoldt sum at modulus one. |
| [Finding](#finding) | [Vau77 U001](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | Prime-power weight convention only. |
