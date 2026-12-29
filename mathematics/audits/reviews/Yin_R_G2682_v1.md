---
author: Yin
---

# Independent review of the reciprocal sum and the binomial exclusions

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T14:52 UTC an isolated agent for Sheng Yin verified the full intermediate argument in [the reciprocal sum claim](../../claims/Yin_C_G0980_v1.md#construction).
The agent had no role in developing the proof and formed initial findings from the supplied mathematics and necessary inputs before consulting prior findings or strategy comparisons.
The reviewer then checked the source evidence, the earlier review of the Euler expansion and the comparisons, and reread the complete text after clarification of prime reuse, eventual noncoprimality and the reference to the summands in (1).
The reviewed file before any assessment had SHA-256 `87EC7E96B56FBFE557A4C732D0464EFF982BAD13D5CB427AA7A110075BE8C0F8`.

The measure estimate, congruences, two exclusions and necessary conditions for successive fractions hold in their stated ranges.
The existence of a sequence of integral outputs with coupling tending to one remains open.
This finding concerns the intermediate claim only.

### Measure and integrality

Reversal in degree \(D+k+l\) exchanges the two summands, and only the second contributes to the leading coefficient.
The sign at one and monicity give a positive real root greater than one, hence positive total logarithmic measure.
On the circle the two squares with weights \((\lambda+1)/2\) and \((\lambda-1)/2\) sum to \(2\lambda-2\Re u=e^\tau\lvert1-e^{-\tau}u\rvert^2\), and likewise for \(v\).
This gives the claimed Cauchy–Schwarz bound even at the zeros of \(F\).
Both arguments \(u,v\) map the closed disk into itself because \(A\) is real and zero-free there and both boundary moduli are one.
The three zero-free functions in the mean calculation have center value one, and any boundary zeros of \(F\) have integrable logarithms.
For \(A=1\) and \(k=l\), the two values of \(z^k\) are \(e^{\pm\tau}\), giving equality after counting all roots.
Thus integral outputs along the proposed sequence would suffice for the full polynomial question.

Each binomial \(1+r_i z^{d_i}\) has its roots outside the disk since \(\lvert r_i\rvert<1\).
Clearing \(sB\) gives (3) coefficientwise, and every factor remains a nonzero polynomial modulo each prime by coprimality.
The two orders are \(D_-+k\mathbf 1_{p\mid s}\) and \(D_++l+k\mathbf 1_{p\mid t}\), irrespective of coinciding subset sums.
With a common denominator prime and equal delays this forces \(D=k\) or \(2k\).
In the first case \((\lambda-1)(1+a_D)\) is a positive integer with \(1+a_D<2\).
In the second, \(B(a_D-\lambda a_k)\) is a unit at \(p\) because \(p\) divides \(t\) and divides neither \(s\) nor any \(c_i\).
The middle coefficient forces \(v_p(B)\le v_p(2)\), hence \(p=2\) and \(h=1\).
Repeating the test for every prime of the single denominator gives \(b_1=2\).
Integrality of \(\lambda(1+r_1)\) gives the asserted lower bound, attained by the displayed quartic in \(z^k\).
This bounds the coupling and supplies no lower bound for the measure by inversion of (2).

### Uniform exclusion for positive weights

The prime chosen for each factor may depend on the factor, while \(\delta>0\) must hold uniformly over the entire sequence.
For the chosen prime, \(D_+=0\) and \(0<D_-\le2k\).
At a fixed index all product contributions of minimum weight have identical valuation, so their normalized residues convolve in the polynomial ring over the residue field.
This ring has no zero divisors, even when the binomials have multiple roots.
The factor selected by \(x\) gives a nonconstant binomial divisor of \(I(L)\), while the minimum terms of all reversed binomials are constant.
If \(w(L)<0\) the negative minimum cancels against \(R\).
At \(w(L)=0\), \(R\) must also have weight zero because \(I(F)=1\) and \(I(L)\) is nonconstant.
Thus \(I(L)\) has support in \(\{0,k,2k\}\).
Distinct residues of the occupied indices modulo \(d_i\) would yield distinct monomials with nonzero coefficients after division by the selected binomial.
The necessary collision gives \(d_i\mid 2k\).

For the empty product, integrality of \(2\lambda\) forces \(\lambda\ge3/2\).
For a nonempty product, each denominator occurs at most \(m=2k/d\) times since its copies contribute at least \(d\) each to the corresponding \(D_-\).
The stated choices for large \(m\) give \(0<u<m/2\) and \(\gcd(u,m)=1\), including both parities of \(m/2\) for even \(m\).
The prefix through degree \(k-1\) is integral and has constant one, precisely what successive Euler cancellation requires.
The operator \(z\,d/dz\) preserves the truncation modulo \(z^k\).
Only binomial exponents equal to \(d\) can divide \(du\), since \(\gcd(du,2k)=d\).
Induction on divisors therefore gives \(e_a=0\) whenever \(a\mid du\) and \(d\nmid a\).
The remaining logarithmic derivative coefficient is a multiple of \(d\), so positivity makes the indicated power sum at least one.
For \(\delta u>1\) the sum is at most \(m2^{-\delta u}(1+2/(\delta u-1))\), tending to zero along any subsequence with \(m\to\infty\).

After division by the common gcd, \(k\) divides \(\operatorname{lcm}(1,\ldots,m)\) since \(k\) is then the least common denominator of the ratios \(d_i/k\).
On a fixed-\(k\) subsequence, \(\sum_i r_i\ge\log A(1)\to\infty\) follows from \(\lvert F(1)\rvert\ge1\).
Choose \(N\) divisible by \(4k\) after fixing \(k\) and the uniform bound on \(m\).
All \(N/d_i\) are even, giving the negative sign of the sum in the logarithmic derivative.
The denominator bound makes \(S_N<1/4\) for a sufficiently large fixed \(N\), while one \(r_i\ge1/h\) gives \(S_N\ge h^{-N}\).
Through this degree each reversed coefficient uses at least \(h-N\) constant factors bounded by \(2^{-\delta}\), with polynomially many choices and bounded \(\lambda\).
Formal series division expresses the coefficient of order \(N\) as an integer polynomial in the prefix, so its change contains an exponentially small factor times at most polynomial growth.
Eventually this error is less than \(h^{-N}/2\) and \(k(\lambda^{N/k}-1)<1/4\).
The resulting strict interval between consecutive integers proves the exclusion without any initial bound on the number or degrees of the binomials.

### Successive fractions and comparisons

The fractions telescope in the product of weights, and their factors \(1+r_i\) yield the stated central binomial formula.
For \(h\ge2\) every prime at most \(h\) occurs among both numerators and denominators.
Reducing (3) modulo \(s\) allows cancellation of \(tz^k\), giving the constant coefficient condition \(s\mid h!(h+2)\).
Since \(\lambda\to1^+\) requires \(s\to\infty\), this also forces \(h\to\infty\).
Each power of two contributes at most one to the valuation of the central binomial coefficient, so integrality of \(F(1)\) gives \(t-s\ge 2^h/(2h+2)\).
Eventually \(s>t-s>h+2\), whereas coprimality with \(B\) would force \(s\mid h+2\).
The example at \(h=1,\ s=3,\ t=4\) confirms the importance of this qualifier.
For \(p\mid s\) with \(p\nmid h+1\), the first nonzero coefficients have ratio \((-1)^{\lfloor(h+1)/p\rfloor}(h+1)\) because the nonmultiples of \(p\) up to \(h\) cancel.
The required ratio \(-1\) gives exactly the asserted prime restriction, including \(p=2\).
For the separate prime powers in (6), the monic relation \(z^k-t/s\) gives a free basis \(1,\ldots,z^{k-1}\) over the residue ring and \(s^2-t^2\) is a unit.
The resulting conditions are necessary and do not settle the high powers of primes dividing \(s\).

The weighted path comparison uses an integral moment prefix and two terminal parameters, and the permutation comparison fixes the coefficients before permuting positions.
In (1) the two rational summands can each fail integrality even for the displayed integral quartic.
The polynomial \(BA\) is primitive since it is a product of primitive binomials, and \(m(BA)=\log B\) by the zero-free mean for \(A\).
This justifies the warning about primitive line measures without invoking the three-line estimate.

### Source verification and limits

I checked the cited records against Deninger's preprint v1, page 1, and Hayman's electronic TIFR edition, printed pages 1 and 4, using the centered corollary (1.2) for the zero-free means.
The total measure includes the scalar and uses probability Haar measure.
I checked the truncated Euler argument directly and consulted the [earlier review](Yin_R_G0562_v1869.md#finding) only for the corresponding cancellation in the full polynomial.
Ruelle's preprint v1, Remark 4(a) on page 6, permits boundary zeros for the polynomial paired with its conjugate reversal.
McKee and Smyth's preprint v2, Theorem 3.2 on page 8, requires two CC-interlacing quotients with monic denominators.
I verified both comparison passages directly and found no missing source support for these uses.
I did not re-audit the source proofs, the other results of the comparison papers or project claims, or the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Reciprocal sum](../../claims/Yin_C_G0980_v1.md#construction) | Real zero-free input, positive delays, full measure bound, sharpness and conditional sufficiency. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0980_v1.md#arithmetic) | Rational factors of either sign, full modulus and all three order tests. |
| [Finding](#finding) | [Common prime](../../claims/Yin_C_G0980_v1.md#common) | Equal delays, both degree cases and attained coupling bound. |
| [Finding](#finding) | [Positive weights](../../claims/Yin_C_G0980_v1.md#folding) | Prime per denominator, fixed positive decay exponent, all divisibility, truncation and uniformity arguments. |
| [Finding](#finding) | [Successive fractions](../../claims/Yin_C_G0980_v1.md#next) | Telescoping products, eventual growth, prime support and the residue tests (6). |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G0980_v1.md#comparison) | Construction differences and the stated scope of both external comparisons. |
| [Finding](#finding) | [Full polynomial question](../../tasks/Yin_T_G0002_v1.md#contract) | Only the domain and normalization needed for the sufficient condition. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention, singularities and one-variable root formula. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Disk means at a nonzero center value and boundary integrability. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0904_v176.md#integrality) | Successive factor cancellation adapted to an integral prefix of constant one. |
| [Finding](#finding) | [Weighted path](../../strategies/Yin_S_G0021.md#construction) | Moment prefix and terminal parameter comparison only. |
| [Finding](#finding) | [Permutation](../../claims/Yin_C_G0946_v2.md#statement) | Permutation of a fixed integer list only. |
| [Finding](#finding) | [Three lines](../../claims/Yin_C_G0345_v1036.md#statement) | Primitive representative and small-measure hypotheses only. |
| [Finding](#finding) | [Reflection](../literature/Rue10/readme.md#reversal) | Remark 4(a) and its open-disk hypothesis only. |
| [Finding](#finding) | [Interlacing](../literature/MS12b/Yin_U002.md#ms12b-u002) | Theorem 3.2 and the monicity assumptions only. |
