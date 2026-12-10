---
author: Yin
---

# Review of the normalized cyclotomic logarithm closures

The reviewer independently checked all four sections of \(G0912\) against the cited interfaces, examining physical version 4 at 2026-12-10T12:01 UTC and physical version 5 at 2026-12-10T12:04 UTC.
The reviewer collaborated earlier on the separate energy calculation in \(G0911\), physical version 8, and identified the missing hypothesis in physical version 4 during this review.
The reviewer checked the revised hypothesis and the additional unit estimate after physical version 5 was fixed.

<a id="old-finding"></a>
## The missing seed hypothesis in physical version 4

Equations (1)–(5) and the unnormalized separation estimates of physical version 4 hold in their stated ranges, as verified below.
The final arithmetic implication in its quadratic-cost section omits integrality of the original seed.
Fix \(p\), take \(a=p^j\), and set \(P_j=X-2^{1/a}\).
This is a monic real polynomial of positive measure and \(F=(P_j)_{[a]}=X-2,\ G=(P_j)_{[pa]}=X-2^p\) even have integer coefficients.
Here \(\mu=\log2\), \(H\le\log(1+2^p)\) and \(\mathcal E_0(f)\le\|f\|_2^2<\infty\) are bounded independently of \(j\).
This contradicts both the asserted lower bound on \(H\) and the resulting quadratic growth of \(\mathcal E_0(f)\) in the printed real-seed scope.
The congruence behind the cited lower bound applies to a monic integer seed.

<a id="finding"></a>
## Fourier closure, constrained variance, joint correction and separation

The closures hold in the real even mean-zero space for genuine products divided by positive integer powers.
The tower variance in (3), the positive-part estimates (4) and (5), and the two unnormalized separation constants have the stated normalizations.
Physical version 5 restores the integer-seed hypothesis in the arithmetic corollary and obtains the exponential variance lower bound for units at bounded powered measure.
The following verification covers the common arguments of both physical versions and the revised endpoint of physical version 5.

### Depth-restricted approximation

The factorization of \(X^n-1\) and its Möbius inverse involve only divisors of \(n\), so they preserve the condition \(v_p(n)\le e\) on both sides.
The complex coefficient of \(L_n\) at \(m\ne0\) is \(-n/(2|m|)\) when \(n\mid m\) and zero otherwise.
At allowed depth, divisibility by \(n\) cannot change from \(p^jr\) to \(p^{j+1}r\) once \(j\ge e,\ p\nmid r\).
Thus the span satisfies (1) and its closure does also, since individual Fourier coefficients are continuous on \(L^2\).

For \(d=p^h r\) the cosine coefficient at \(dm\) of the negative truncated Möbius sum is \(m^{-1}\sum_{a\mid m,\ a\le R,\ p\nmid a}\mu_{\rm M}(a)\).
As \(R\to\infty\), Möbius cancellation leaves precisely the powers of \(p\), including \(m=1\).
The squares of the majorants \(\tau(m)/m\) are summable because the Euler factors \(\sum_{j\ge0}(j+1)^2\ell^{-2j}\) are \(1+O(\ell^{-2})\).
This proves convergence in \(L^2\) to \(B_d\).
All terms have the permitted depth \(h\).
For \(h<e\) subtracting \(B_{pd}/p\) gives the isolated low cosine.
In each tail starting at \(h=e\) there is one allowed coefficient direction, supplied by \(B_d\).
These low singletons and tails are mutually orthogonal, proving density in the asserted space, including when \(e=0\).
Every individual cosine is obtained at a sufficiently large allowed depth, and cosine polynomials without a constant term are dense in the unrestricted space.

For the passage from a real span to genuine products, rational approximation in any fixed finite list reduces the problem to \(k_0^{-1}\log|P/Q|\).
Taking \(D\) as the least common multiple of the denominator orders and \(M\) as their maximum multiplicity ensures that \((X^{D\ell}-1)^M\) is divisible by \(Q\), and \(\ell\ne p\) ensures that all its factors still have allowed depth.
For distinct \(\ell_i,\ell_j\), the normalized covariance relative to \(\pi^2/12\) is \(1/(\ell_i\ell_j)\), with diagonal one.
This follows by summing the Fourier products at nonzero common multiples of \(D\ell_i,D\ell_j\).
Thus the square norm of \(s^{-1}\sum_iL_{D\ell_i}\) is at most \((\pi^2/12)(s^{-1}+s^{-2})\) when every \(\ell_i\ge s\).
Clearing \(Q^s\) and dividing by \(s k_0\) gives the claimed limit with positive multiplicities only.

### Orthogonal projection and the arithmetic application

On the tower \(p^jr\), \(j\ge e\), the admissible complex coefficients are \(p^{-j}c_r\) with a single real constant \(c_r\).
Weighted least squares subtracts the mean of \(p^j\widehat f(p^jr)\) with weights \(p^{-2j}\).
This mean exists by Cauchy–Schwarz and Parseval, and the low frequencies can be canceled exactly in the closure.
Accounting for both signs of every frequency gives the factor two in (3).
Centered logs of real nonzero polynomials lie in the even \(L^2\) space, since the only circle singularities are finite logarithmic ones.
For an exterior root \(z_i\) the constant \(\log|z_i|\) is removed by centering, and its positive-frequency contribution is \(-(1/z_i)^n/(2n)\).
With interior and circle roots included this is the stated reflected-power formula, also valid for a zero root.

For a correction of depth zero, raising to \(p\) permutes each allowed primitive root orbit, so \((CF^k)_{[p]}=CG^k\) for monic \(F\).
The integral of \(\log|C|\) is zero and factoring over the \(p\)-th preimages bounds \(A(CG^k)\) by \(pA(CF^k)\).
The normalized log of \(CF^k\) has mean \(\mu\), giving its squared norm as the sum of \(\mu^2\) and the squared centered norm.
The positive-part identity followed by Cauchy–Schwarz and the infimum in (3) gives (4) for monic real \(F\).
For a monic integer seed of positive measure, write \(J=1+v_p(a)\).
The distinct full power polynomials satisfy \(G-F\in p^J\mathbb Z[X]\), so \(m(G-F)\ge J\log p\) and \(H\ge J\log p-\log2\).
If \(2H/(p+1)>\mu\), squaring (4) gives \(\mathcal E_0(f)\ge (2H/(p+1)-\mu)^2-\mu^2\).
Thus at \(0<\mu\le v\) the variance is at least a constant times \(J^2\) for all sufficiently large \(J\).
For the additional unit case in physical version 5, reversal preserves the integrated maximum by angle reflection and gives both full power polynomials constant coefficient one.
The first unequal reversed coefficient has magnitude at least \(p^J\), and the first inequality of (3) in the cited power estimate gives \(4H\ge e^{-(p+1)\mu}p^J-1+2(p+1)\mu\).
Consequently \(H\ge e^{-(p+1)v}p^J/8\) once \(p^J\ge2e^{(p+1)v}\).
Substitution into the same squared form of (4) gives \(\mathcal E_0(f)\gg_{p,v}p^{2J}\) for all sufficiently large \(J\).
The measure bound here concerns \(a\,m(P)\), and no degree-preservation or irreducibility assumption enters this implication.

### The joint infimum and the unnormalized obstruction

For \(\gamma=(m(F)+m(G))/2>0\), write \(T=\int t\) with \(t=|\log|F|-\log|G||/2\).
Adding an even mean-zero correction to both logs preserves their summed mean \(2\gamma\) and their integrated maximum \(\gamma+T\).
Both are lower bounds for the sum of positive parts.
When \(T>0\), the proposed correction produces the two pointwise values \((\gamma/T\pm1)t\), up to ordering, whose positive parts attain the larger lower bound.
For \(T=0\), replacing the common log by its mean gives \(2\gamma\).
These corrections belong to \(L^2\), even with common circle roots, since logarithmic singularities are square integrable.
The positive-part map is Lipschitz from \(L^2\) to \(L^1\) on this probability space, so unrestricted normalized products realize the infimum in (5) by approximation.

For \(n\ge2\), each \(X^{Dj}-1\) contains \(X^D-1\) and the total multiplicity in the triangular product is \(n(n-1)/2\).
The Vandermonde determinant on \(1,X^D,\ldots,X^{(n-1)D}\) has row lengths \(\sqrt n\) on the unit circle.
This yields the indicated upper log cost \(M\log n/(n-1)\) after clearing \(Q^k\) and normalizing by \(k=n(n-1)/2\).
Without normalization, use the first nonzero signed grid coefficient \(b_n\).
At frequency \(n\) all contributions from proper divisors vanish, and the Fourier coefficient has modulus \(|b_n|/2\ge1/2\).
This gives the claimed \(L^1\) bound, and Parseval at both \(n\) and \(-n\) gives \(1/\sqrt2\) in \(L^2\).
The unnormalized set is consequently closed in both metrics.
The log of \(C(X)(X-1)\) has zero mean and is separated from the zero function, so its positive integral is at least \(1/4\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Original finding](#old-finding) | independently reviewed |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Original finding](#old-finding) | [Original depth closures](../../claims/Yin_C_G0912_v4.md#closure) | Both closure descriptions and replacement of signed corrections by genuine normalized products. |
| [Original finding](#old-finding) | [Original quadratic cost](../../claims/Yin_C_G0912_v4.md#drift) | Projection and (4) hold. The lower bounds on \(H\) and variance need an integer seed, as the fixed-power counterexample shows. |
| [Original finding](#old-finding) | [Original shared correction](../../claims/Yin_C_G0912_v4.md#shared) | Exact infimum and simultaneous approximation. |
| [Original finding](#old-finding) | [Original unnormalized cost](../../claims/Yin_C_G0912_v4.md#integer) | Both separation constants and the \(X-1\) example. |
| [Original finding](#old-finding) | [Seed condition in the arithmetic floor](../../claims/Yin_C_G0911_v7.md#difference) | Integrality is needed before powering for its coefficient congruence. |
| [Finding](#finding) | [Depth closures](../../claims/Yin_C_G0912_v5.md#closure) | Equality of the constrained closure, unrestricted density and cancellation of a denominator by genuine products. |
| [Finding](#finding) | [Quadratic cost](../../claims/Yin_C_G0912_v5.md#drift) | Weighted projection, reflected coefficients, (4) for real monic inputs and the two levels of arithmetic growth. |
| [Finding](#finding) | [Shared correction](../../claims/Yin_C_G0912_v5.md#shared) | Positive-sum assumption, exact infimum, zero-difference case and one-sided denominator clearing. |
| [Finding](#finding) | [Unnormalized cost](../../claims/Yin_C_G0912_v5.md#integer) | First nonzero grid coefficient, both separation bounds and the example \(X-1\). |
| [Finding](#finding) | [First unequal coefficient for units](../../claims/Yin_C_G0917_v5.md#powers) | Application of (3) with full root lists and \(M=(p+1)a\,m(P)\) to the exponential lower bound. |
| [Finding](#finding) | [Layer energy of one correction](../../claims/Yin_C_G0911_v8.md#layer-energy) | Scope of the fixed-correction comparison with the projection over all allowed corrections. |
| [Finding](#finding) | [Power transfer](../../claims/Yin_C_G0911_v7.md#difference) | Analytic positive-part transfer and the integer-input depth floor. |
| [Finding](#finding) | [Mean-zero minimizer](../../claims/Yin_C_G0911_v7.md#common-correction) | Pointwise minimizer and both cases after generalization to nonzero real polynomials. |
| [Finding](#finding) | [Vandermonde estimate](../../claims/Yin_C_G0345_v730.md#auxiliary) | Supremum bound and triangular multiplicities after substitution \(X^D\). |
