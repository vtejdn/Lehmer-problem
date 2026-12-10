---
author: Yin
---

# Review of the degree of a cyclotomic completion

At 2026-12-10T14:15 UTC the reviewer examined the complete three-section text submitted for G0923 physical version 1.
The reviewer took no part in developing these coefficient-completion or exterior-power proofs and received the candidate and its scope for independent examination.

<a id="finding"></a>
## Completion at finite depth and the quantifiers of the two gap criteria

The degree bounds, the fixed-polynomial order of growth, and the two stated equivalences hold.
In the criterion for unrestricted measure the upper error is explicit in the original degree and the depth; its constants do not depend on the coefficients or on the number of distinct products of roots.

### The integral completion

The logarithmic derivative of \(P^*(z)=\prod(1-\alpha_i z)\) gives \(-z(P^*)'/P^*=\sum_{m\ge1}s_m(P)z^m\).
At constant coefficient one, vanishing of the next \(k\) coefficients is equivalent to vanishing of the first \(k\) power sums, by coefficient induction in Newton's identities.
Thus any completion cancels each of the first \(k\) power sums of \(P\).
The modulus of a power sum of its cyclotomic part is at most that part's degree, counting multiplicity, which gives the lower bound.

For the series \(1/P^*\), after all earlier factors have been chosen the coefficient of \(z^n\) in \((1-z^n)^{b_n}\) is \(-b_n\).
This determines one integer \(b_n\) for each \(n\le k\), including for negative exponents in the integer series ring.
The logarithmic derivative gives \(\sum_{j\mid n}j b_j=-s_n(P)\), hence the sign and factor \(1/n\) in the Möbius formula.
A positive exponent costs exactly \(n\) per copy through \(X^n-1\).
For an inverse factor the ratio \((1-z^{n\ell})/(1-z^n)\) is a monic reciprocal geometric polynomial containing only cyclotomic factors.
Its degree \(n(\ell-1)\le k\) and the omitted numerator term has exponent \(n\ell>k\).
Consequently multiplication of all these genuine completions attains the prescribed vanishing with the asserted upper bound on degree.
For \(P=X^2-3X+1\) and \(k=1\), the reversal of \((X+1)^3\) cancels its first coefficient at degree three, exactly the lower bound in that example.
When the upper bound vanishes, \(C=1\) works.
For a positive bound \(L\), an individual cyclotomic factor \(\Phi_n\) can occur only for \(n\le2L^2\), since \(\varphi(p^e)^2/p^e=p^{e-2}(p-1)^2\) is at least one except for \(p^e=2\).
Orders and multiplicities can therefore both be searched over finite ranges.

### Dependence on the house

For fixed \(P\), the term at \(j=n\) in the divisor sum is \(O_P(R^n)\); the proper divisors together contribute at most \(O_P(nR^{n/2})=O_P(R^n)\).
This gives \(|b_n|\ll_P R^n/n\).
The part \(n>k/2\) in \(k\sum|b_n|\) is \(O_P(R^k)\) by the geometric sum, and \(O_P(k^2R^{k/2})\) for the lower part is absorbable for this fixed \(R>1\).
For the reverse bound group the maximal-modulus roots by distinct phase.
The vector of the last \(t\) phase sums is a fixed invertible Vandermonde matrix applied to a vector with coordinate moduli equal to the positive multiplicities.
Its maximum norm therefore has a positive lower bound independent of \(k\).
Multiplication by \(R^{k-j}\) for bounded \(j\) costs only a fixed factor; the errors from all roots of smaller modulus are \(o_P(R^k)\) uniformly in these positions.
This use of several consecutive sums covers exact cancellation at individual exponents.

In the one-exterior-pair statement the integral polynomial has constant term of modulus one by its complete root list.
The minimal factor of \(\tau\) therefore also has unit constant term, forcing its inclusion of the unique root of modulus less than one.
It follows that \(\tau\) is Salem or is a quadratic unit with \(\tau+\tau^{-1}\ge3\).
The remaining circle terms in a vanishing power sum must cancel \(\tau^k+\tau^{-k}\), giving the necessary bound in terms of the full degree regardless of cyclotomic multiplicities.
Conversely an arbitrary Salem minimum may be held fixed while its completion depth tends to infinity; every completed polynomial still has precisely the one simple exterior pair.
The fixed-polynomial growth result then gives \(\log(2+\deg P+D_P(k))/k\to\log\tau\).
An absolute constant in the zero-segment bound thus gives a uniform lower bound for \(\log\tau\) after this limit, without any uniformity in the constants of the fixed-polynomial growth estimate.

### Exterior powers and the unrestricted Lehmer gap

The elementary symmetric functions of the labelled roots of \(Q_j\) are symmetric integral polynomials in those of \(P\), so \(Q_j\) is integral even when several products coincide.
Its constant term has modulus one since every original root occurs in \(\binom{d-1}{j-1}\) labelled products.
The coefficient of degree \(d-j\) of \(P_{[k]}\) is \((-1)^j s_k(Q_j)\) with the same multiplicities.
Jensen gives \(m(P_{[k]})=k m(P)\), since taking positive powers multiplies each positive logarithmic contribution by \(k\).
The quadratic mean bounds the geometric mean, and Parseval and the completion lower bound give exactly the lower inequality in (4), including the two end coefficients.

Every labelled product has modulus bounded by \(e^{m(P)}\), by omitting moduli below one and retaining at most all moduli above one.
Hence \(|s_j(Q_l)|\le\binom dl e^{j m(P)}\).
The sum of the divisor estimates up to \(k\) is at most \(e^{k m(P)}\sum_{uv\le k}(uv)^{-1}\le e^{k m(P)}(1+\log k)^2\), before multiplication by \(k\binom dl\).
Taking the sum of the coordinate bounds dominates the Euclidean norm; the two unit end coordinates and \(\sum_{l=1}^{d-1}\binom dl=2^d-2\) fit the displayed \(2^{d+1}\) for every \(k\ge1\) and \(d\ge2\).
In particular the normalized additive error is bounded by
\[
     \frac{(d+1)\log2+\log k+2\log(1+\log k)}{k}.
\]
It tends to zero whenever \(k/d\to\infty\), independently of the coefficients and of \(m(P)\).

An absolute positive gap implies the absolute exponential lower bound at every depth by the lower half of (4).
Conversely, fixing one eligible irreducible unit polynomial and letting \(k\to\infty\) in (4) recovers its actual logarithmic measure, so a common exponential bound gives the same positive lower bound for each one.
If the gap fails, one may take irreducible noncyclotomic units of measures tending to zero, then choose depths with \(k_i/d_i\to\infty\) so the explicit additive error tends to zero.
Conversely the lower half of (4) alone forces small measure for such a sequence.
For the reduction from general nonzero integer polynomials, removing zero roots preserves measure, and either endpoint coefficient of absolute value at least two already contributes at least \(\log 2\) by Jensen and reversal.
In the remaining unit-endpoint case additivity over monic irreducible factors and Kronecker's theorem distinguish a positive-measure factor from cyclotomic factors.
The criterion remains conditional on a common lower bound for the completion costs and does not establish the Lehmer gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite integer completion](../../claims/Yin_C_G0923_v1.md#completion) | Newton equivalence, Euler signs and integrality, genuine direct and inverse-factor completions, and finite degree minimization. |
| [Finding](#finding) | [Fixed house and the one-exterior-root criterion](../../claims/Yin_C_G0923_v1.md#house) | Uniformity in depth for a fixed polynomial, maximal-phase cancellation, quadratic units, and both directions of the Salem-gap equivalence. |
| [Finding](#finding) | [Unrestricted exterior-power criterion](../../claims/Yin_C_G0923_v1.md#exterior) | Label multiplicities, exact Jensen and Parseval relation, explicit all-depth dimension bound, uniform additive error, and the irreducible-unit and sequence quantifiers. |
