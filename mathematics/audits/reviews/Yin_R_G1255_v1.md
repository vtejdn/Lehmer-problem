---
author: Yin
---

# Review of the harmonic cyclotomic norm bound and its prime-ideal contributions

At 2026-12-10T18:31 UTC the reviewer independently checked all three mathematical sections of registered G0147 physical version 6, compared them with the supplied candidate, and consulted Dubickas's original published discussion.
The reviewer did not develop the harmonic estimate or the residue-order application and received the completed text without the author's derivation.

<a id="finding"></a>
## The determinant weight, exact local terms and uniform limit on the original degree scale

The norm inequality, the full prime-ideal formula and the limiting necessary condition hold in the stated ranges.
At all powers \(a\), nontorsion makes every cyclotomic value nonzero and integrality makes its absolute original-field norm a positive integer.
If \(E=\mathbb Q(\alpha^a)\), each embedding of \(E\) is counted \([F:E]\) times in the product over \(F\).
In particular no full-degree hypothesis is needed to discard any nonnegative logarithmic norm.

The Vandermonde product on \(1,z,\ldots,z^{K-1}\) contains \(1-z^j\) with multiplicity \(K-j\), up to a sign and a monomial of modulus one on the circle.
Its power-matrix rows have squared norm \(K\) there, giving the bound \(K^{K/2}\) by Hadamard.
The degree of the product without this monomial is \(\sum_{j<K}j(K-j)=K(K^2-1)/6\).
Applying the maximum principle to the polynomial and its reversal gives the factor \(\max(1,|z|)^D\) at every complex \(z\), including points inside the circle.
The sum of positive logarithmic moduli of \(\sigma(\alpha^a)\) is exactly \(a\mu\), with each embedding counted once in \(F\).
Cyclotomic factorization gives each index \(m<K\) the full weight \(\sum_{m\mid j,\ 1\le j<K}(K-j)\).
For \(m\le M\le K/2\), \(\lfloor K/(2m)\rfloor\ge K/(4m)\) since the quantity being rounded is at least one.
Each selected multiple has weight at least \(K/2\), including the boundary \(2m=K\).
Dividing the resulting \(K^2/(8m)\) lower weight into the determinant estimate gives \(4d\log K/K\) and \((4/3)(K-1/K)a\mu\), bounded by the two terms displayed in (1).
With \(\ell=\log(1/h)\) and \(K=\lceil\sqrt{\ell/h}\rceil\), both \(\log K/K\) and \(hK\) are \(O(\sqrt{h\ell})\) as \(h\to0\), uniformly in the allowed \(M\).
The complete norm at the first index equals \(R_{a,1}\), so the earlier complete-norm comparison retains the original multiplicity convention.

I checked printed page 283 in Section 3 of Dubickas, which presents the Hadamard estimate in the discussion of Bugeaud's bound, followed by the aggregate inequality with weights \(1-k/K\) obtained by multiplying over conjugates. [Dubickas, publisher's PDF, p. 283](https://www.impan.pl/shop/en/publication/transaction/download/product/83398#page=5)
The review independently verifies the cyclotomic regrouping, the treatment of shrinking powered fields and the prime-ideal and scaling consequences in the current proof.

At every finite prime ideal \(\mathfrak p\mid p\), the residue of the given unit belongs to the residue field's multiplicative group, and \(s=r/\gcd(r,a)\) is the exact order of its \(a\)-th power, prime to \(p\).
For \(m=bp^j\) with \(p\nmid b\), reduction of \(\Phi_m\) has exactly the primitive \(b\)-th roots as zeros, also when \(b=1\) or \(p=2\).
For \(j>0\) its multiplicity exponent on \(\Phi_b\) is \(p^j-p^{j-1}\), by reducing the stated polynomial quotient identity.
Thus the only local indices of positive valuation are \(s,sp,sp^2,\ldots\).
Among the divisors of \(sp^j\) exactly the initial segment of this list occurs, giving base valuation \(v(\alpha^{as}-1)\) followed by the successive valuation differences in (2).
Factoring each principal ideal makes its log norm the sum of its integral valuations times \(\log N\mathfrak p\), with the residue degree already in \(N\mathfrak p\).
This direct ideal valuation computation does not require an unramified prime, maximal-order generation by \(\alpha\), or a local lifting-the-exponent estimate.
The base valuation is at least one whenever \(s\le M\), and all the difference terms are nonnegative.
Only finitely many primes can contribute, since each divides one of the finitely many nonzero principal ideals \((\alpha^{ak}-1)\), \(1\le k\le M\).
For \(a=1\) the norm agrees with the absolute resultant by the root-product formula for the monic minimum.

Bounded degree and bounded total measure bound every minimum coefficient through its elementary symmetric expression, so a sequence of positive total measures tending to zero must have degrees tending to infinity.
For fixed \(A>2L\), \(T_d=\sqrt{d\log(2d)}\) and \(K=\lceil AT_d\rceil\), one has \(K/T_d\to A\) and \(\log K/\log(2d)\to1/2\).
The first term of (1) divided by \(T_d\) therefore tends to \(2/A\).
The second is \(O_A(b_d\mu)\) uniformly over the entire range \(1\le a\le b_d\), so the limsup is at most \(2/A\) for every fixed sufficiently large \(A\).
Nonnegativity and then \(A\to\infty\) yield (3).
Rearranging (1) gives the claimed individual lower estimate, informative when its bracket is positive.
If the proposed arithmetic lower bound held, choosing \(a=1\) and \(A>\max(2L,2/c)\) would make the resulting limiting lower bound for \(\mu\) strictly positive.
The text correctly leaves existence of that arithmetic lower bound open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Harmonic cyclotomic sums](../../claims/Yin_C_G0147_v6.md#harmonic) | Original embeddings, determinant degree, multiplicities, truncation constants, small-height rounding and historical attribution at the inspected page. |
| [Finding](#finding) | [All finite places](../../claims/Yin_C_G0147_v6.md#places) | Residue order under powering, reduction of every cyclotomic factor, valuation differences, ideal norms and simultaneous lower contributions. |
| [Finding](#finding) | [Original degree scale](../../claims/Yin_C_G0147_v6.md#scale) | Uniform power range, positive-measure sequence, rounded cutoff, limiting constants and conditional converse. |
| [Finding](#finding) | [Earlier complete cyclic bound](../../claims/Yin_C_G0147_v5.md#statement) | Scope of the comparison, original-field normalization and the first cyclotomic index. |
