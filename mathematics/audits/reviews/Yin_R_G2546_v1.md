---
author: Yin
---

# Independent review of the Laurent coefficient bound and its application to a Newton edge

<a id="finding"></a>
## Scope and conclusion

On 2026-12-29T01:32 UTC an isolated agent for Sheng Yin who took no part in developing the proof checked the complete statement and argument of [C963 v8](../../claims/Yin_C_G0963_v8.md#origin), SHA-256 `F9A9CADE67B6C869F89CB66DF820EB0289F2369032AB83BD3F23D23193CE071F`.
The reviewer formed and reported the initial mathematical findings from that text before consulting the comparison in v4 and the source evidence for the sieve.
No development discussion, prior verdict or author defense entered the review.
The proof establishes the stated rank, minor and multiplicity bounds.

### The rank test

For every real phase and every set of distinct nonzero complex exponential rates, the test uses only rows of strictly positive order.
If all cotangent residues vanish, rows \(1,\ldots,p\) reduce to a Vandermonde matrix after scaling rows and columns, including the empty case \(p=0\).
Otherwise triangular inversion gives a weighted total residue at least \(2^{-m}A\).
The maximizing index \(i\) has \(a_i\ne0\) because the proper multiples of \(n_i\) contribute at most \(m2^{-\nu}A<2^{-m}A\) after weighting by \(n_i^\nu\).
The half-open interval for \(k\) contains exactly \(H_0\) integers, and avoiding the chosen primes makes the pole sum there exactly \(b_i\).

On the expanding squares the contour integrals for order \(j\ge1\) are \(O(K^{-j})\), and the other residues are absolutely summable even when zero itself is a pole.
The derivative of order \(d\) at row \(\nu-1+l\) uses the rising factorial starting at \(\nu+l\), exactly as in \((-\partial_r)^d r^{-\nu-l}\).
The interpolation polynomial has degree at most \((|\mathcal R|-1)(p+1)+p<D\).
Its prescribed derivatives leave only the term of modulus \(d_0!|b_i|\,|r_*|^{-\nu}\) in the finite set.
Normalization of \(P\) removes all dependence of the estimates on the sizes of the rates.

The separation estimate uses the difference of the two unshifted rational poles, so an individual pole arbitrarily close to zero does not harm the bound on the reciprocal gap.
For the Taylor factor the coefficient sum is at most \((p+1)H^{2p}B^{8p}\), which together with \(B^{6D}\) suffices for \(B^{20D}\).
The derivative factors cost at most \((p+1)B^{3p}B^{D+p}\le B^{6D}\).
Integral comparison on both tails gives a ratio to the lower bound in (1) at most \(2^m4mHB^{26D}8^{-\nu}<1\).
Rescaling by the common divisor multiplies each positive row by a nonzero scalar, and the least surviving frequency verifies injectivity for either sign.

### The interval length

The dyadic binomial estimate bounds the reciprocal sum in each group by \(2\).
Telescoping the product of the upper truncations against the true indicators proves (3), since every other factor can be bounded above by its nonnegative upper truncation.
Unique factorization distinguishes the oddness choices and the unique group exceeding its truncation in each error term.
The support bound follows from \(\sum_{j\ge0}(9+2j)2^{-j}=22\).
The relative density loss is at most \(e^4(2^9/9!)/(1-4/110)<1/2\).
With \(b\le7\log_2 M\) the retained density is at least \(M^{-43}\), and \(2M^{2816}+m(M^{2936}+1)<M^{2957}\) already for \(M\ge2\).
This proves the interval assertion for every translate and every set of at most \(m\) primes.

### The edge and the determinant

After orientation the nonparallel rates are nonzero and distinct because their absolute values are distinct.
Dividing out each oriented monomial gives a regular column with the claimed leading values.
For \(r>0\), the row scaling converts these values to exponential coefficients and converts parallel entries to divided derivatives.
If the parallel functions are regular at the point, all \(s\) columns are independent by the rank test.
Otherwise the residue functional on the parallel functions has rank one.
After isolating one polar column, the other \(s-1\) columns remain independent in the first \(L\) rows by restriction of the injective coefficient map.
The factor \((T-\chi)^{L+2}\) leaves a nonzero last entry for the polar column and vanishing earlier entries.
It is invertible modulo \(Q\) because \(T-\chi\) divides an excluded denominator.
After cancellation a numerator divisible by the normalized \(Q\) vanishes at \((0,\chi)\), since \(Q\) has nonzero constant coefficient in \(U\) and thus no factor \(U\).
For \(r=0\) the first \(s\) rows already give the Vandermonde test.

In the least coefficient of the cleared determinant the columnwise division by the exponentials uses local units at \(y=0\).
Removing constants leaves the derivative rows unchanged, and the distinct nonzero leading exponents give a leading determinant proportional to \(\prod_i e_i\prod_{i<j}(e_j-e_i)\).
The local parameter has nonzero derivative at zero, and each parallel clearing factor contributes order at most \(s+1\).
This gives (4), which bounds the factor multiplicity by multiplication of least coefficients at the chosen edge root.
With no parallel vectors the least coefficient is a monomial.
A generic direction therefore proves nonvanishing independently of the edge hypothesis.
Each cleared column has at most \(s\) possible monomial powers across all rows, so a separating one-parameter substitution gives at most \(s^s\) terms and preserves a nonmonomial factor.
At a nonzero root of that factor the logarithmic derivative Vandermonde test bounds its multiplicity by \(s^s-1\).

### Inputs and limits

The [progression argument](../../claims/Yin_C_G0963_v4.md#progression) uses the monomials \(X^{u_i}Y\), least terms and the same weighted differentiation, which explains the comparison.
No degree estimate from v4 is needed here.
The [For23 source record](../literature/For23/readme.md#sieve) identifies separate truncation by prime groups in Kevin Ford's Spring 2023 notes, PDF page 16.
This attribution matches the use in v8, where the proof supplies all numerical estimates locally.
The reviewer used the recorded source inspection without reopening the notes or auditing Ford's theorems.
The strategy and Task links in the introduction give provenance only.
This review covers neither the development history nor Task completion and provides no bound polynomial in \(s\) alone for unrestricted parallel frequencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0963_v8.md#origin) | Edge motivation and dependence on reduced parallel frequencies. |
| [Finding](#finding) | [Laurent coefficients](../../claims/Yin_C_G0963_v8.md#jets) | Full statement and proof, including arbitrary rates, discarded orders, common divisor and signed functions. |
| [Finding](#finding) | [Interval length](../../claims/Yin_C_G0963_v8.md#sieve) | All translates, prescribed prime sets and explicit constants. |
| [Finding](#finding) | [Edges](../../claims/Yin_C_G0963_v8.md#edges) | All minor and multiplicity conclusions, including poles, no parallel vectors and the unconditional term bound. |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G0963_v4.md#progression) | Comparison of monomials, least terms and differentiation only. |
| [Finding](#finding) | [For23](../literature/For23/readme.md#sieve) | Attribution of separate truncations to the Brun–Hooley method only. |
