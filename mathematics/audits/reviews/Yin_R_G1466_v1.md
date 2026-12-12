---
author: Yin
---

# Review of divided traces at a prime of squarefree reduction

<a id="finding"></a>
## Support, variation and the degree-ten example

At 2026-12-11T14:12 UTC an independent reviewer for Yin checked the full argument of G0147 v192 and the cited interfaces below.
The reviewer received the fixed mathematical text and the scope of the review, had no role in developing the proof and received no development discussion.
The theorem holds for odd primes of squarefree reduction, including repeated residue orders and the case of empty difference support.

The Hensel factors give unramified blocks of ranks \(d_i\).
Their geometric residue roots remain distinct after applying Frobenius.
The Vandermonde test for ordinary traces and the coprime quadratic projectors for differences therefore separate every embedding, even when several have the same residue order.
For each pair the difference numerator is divisible by \(p^{s_i+e-1}\), including at negative indices.
Testing its recurrence at precision \(p^{b+e}\) gives \(q_h\ge(b+1-s_i)_+\) with or without level zero.
For ordinary traces the condition is \(q_h+u_hs_i\ge b\).
Taking the most restrictive condition at each order gives exactly the stated depths \(s_h\).

The degrees of the positive levels increase strictly, and omitting level zero in the ordinary problem costs at least \(\varphi(h)(p^b-1)>\varphi(h)p^{(b-s_h)_+}\).
These comparisons give the unique optimal supports after the reduction to full primitive orbits.
Every admissible period contains the prime-to-\(p\) part and at least the largest required \(p\)-power for each active order.
The displayed support realizes their least common multiple, with period one for the empty support.
Even lifts modulo the odd modulus and integer Ramanujan sums give positive equal weights at reciprocal nodes.

On the progression of step \(H\), each minimal-depth block contributes its nonzero conjugate coefficients \(c_i^a\) at distinct geometric nodes.
Vanishing of all \(d\) traces for \(0\le r<d\) would force every coefficient to vanish by Vandermonde inversion.
One may choose \(r\) separately for \(a=2\) and \(a=1\).
For \(L=m-2t>0\), the former choice gives a nontrivial translation multiplier off the subgroup of multiples of \(p^L\).
On that subgroup all first differences are constant modulo \(p^m\), so the autocorrelation is a subgroup character extended by zero and the Fourier algebra norm is \(p^{L/2}\).
For \(j=\max(0,\lceil(K-t)/2\rceil)\), the latter choice gives an affine phase with exact slope denominator \(p^{K-j}\), since \(2(t+j)\ge m\).
Removing the prime-to-\(p\) part of a lift period preserves the unit slope and can only decrease the Fourier norm.
A shift realizing the balanced numerator \((p^{K-j}-1)/2\) gives an integer increment of norm at most \(2V+1\).
Its sum has least signed base-\(p\) weight \((K-j)(p-1)/2\), yielding the asserted application of Sanders's coset bound.
This review uses Theorem 1.1 at the statement and normalization checked in San20 U001.

For \(h_{\mathcal A}\) prime to \(p\), precisely the indicated residue factors contribute to the norm valuation, each with multiplicity \(d_i\) and valuation \(s_i\).
Multiplying the archimedean bounds gives the asserted inequality.
The positive margin \(\delta\) yields \(d\delta\le h\mu\), and \(K_h>0\) permits cancellation of \(p^{K_h}-1\) in the support bound.
Together with the cited totient bounds this gives the claimed uniform estimate.

For the degree-ten polynomial the pairwise quadratic resultants and the product of the within-pair discriminants give \((\operatorname{disc}S)^2S(2)S(-2)\).
The endpoint values make this a square, so at every odd good prime Frobenius fixes the Vandermonde and cannot be a ten-cycle.
At a bad prime separability excludes irreducibility.
I independently multiplied the displayed factors and reduced by repeated multiplication by \(X\) and monic polynomial division.
Modulo three, \(X^{41}\) has remainder \(-1\) at \(f_2\), \(f_2(-1)=2\), and \(3^4=-1,\ 3^8=1\bmod82\).
Thus every root of \(f_2\) has order \(82\) and degree eight.
Modulo nine, \(X^{164}-1\) has coefficient vector \((3,6,6,3,3,0,6,6,6,6)\) in ascending powers at \(P\).
Dividing by three and reducing gives \(X\) and \(1-X^4+X^7\) in the two residue fields.
Their nonvanishing proves both depths equal one.
Finally \(\varphi(4)+\varphi(82)=42\) and \(\operatorname{lcm}(4,82)=164\), giving both claimed counts and periods.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole proof](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole proof](#finding) | [Statement](../../claims/Yin_C_G0147_v192.md#cost) | Both minima, exact optimal supports, periods, arbitrary circle measures and reciprocal weights. |
| [Whole proof](#finding) | [Local conditions](../../claims/Yin_C_G0147_v192.md#blocks) | Squarefree factor lifting, distinct nodes, pair projection, denominators and simultaneous cyclotomic costs. |
| [Whole proof](#finding) | [Variation estimates](../../claims/Yin_C_G0147_v192.md#variation) | Separate residue choices for curvature and slope, subgroup character, affine lift and uniform coset inequality. |
| [Whole proof](#finding) | [Norm inequality](../../claims/Yin_C_G0147_v192.md#measure) | Every order subset, weighted valuation, archimedean product and quantitative support hypothesis. |
| [Whole proof](#finding) | [Lehmer example](../../claims/Yin_C_G0147_v192.md#lehmer) | Parity obstruction at all odd primes, orders, exact computations modulo three and nine, depths, counts and periods. |
| [Whole proof](#finding) | [Periodic atomic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | Bilateral rational lift, full orbits, annihilating polynomials, even lift and positivity. |
| [Whole proof](#finding) | [Cyclotomic valuations](../../claims/Yin_C_G0147_v190.md#local) | Valuations of the zero and positive layers at a local root. |
| [Whole proof](#finding) | [Fourier algebra estimate](../../claims/Yin_C_G0147_v190.md#variation) | Exponential norm bound on a progression for arbitrary correcting measures. |
| [Whole proof](#finding) | [Paired roots](../../claims/Yin_C_G0147_v191.md#paired) | Precision after division, Frobenius, pair valuations and comaximal quadratic projection. |
| [Whole proof](#finding) | [Positive levels](../../claims/Yin_C_G0147_v191.md#layers) | Necessary and sufficient local pair congruences in the two level-zero cases. |
| [Whole proof](#finding) | [Curvature](../../claims/Yin_C_G0147_v191.md#variation) | Autocorrelation off and on its subgroup and normalization of the phase spectrum. |
| [Whole proof](#finding) | [Affine increments](../../claims/Yin_C_G0147_v191.md#increments) | Exact slope, restriction to a cyclic prime-power group, integer increment and balanced digits. |
| [Whole proof](#finding) | [Totient deduction](../../claims/Yin_C_G0147_v191.md#measure) | The deduction of the upper estimate for the order from a totient upper bound. |
| [Whole proof](#finding) | [Totient ratio](../../claims/Yin_C_G0901_v511.md#average) | Elementary lower bound for the totient divided by its argument. |
| [Whole proof](#finding) | [Totient square](../../claims/Yin_C_G0345_v421.md#norm) | Prime-power proof that the order is at most twice the square of its totient. |
| [Whole proof](#finding) | [Degree-ten polynomial](../../claims/Yin_C_G0901_v377.md#statement) | Identification of the polynomial in the example. |
| [Whole proof](#finding) | [Sanders's finite-group theorem](../literature/San20/Yin_U001.md#san20-u001) | Statement-level input, normalized Fourier norm and signed coset multiplicities. |
