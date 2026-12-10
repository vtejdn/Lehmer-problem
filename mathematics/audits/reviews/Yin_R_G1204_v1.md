---
author: Yin
---

# Review of three short-depth estimates for exterior-power completions

At 2026-12-10T14:47 UTC the reviewer independently examined the three submitted sections on the aggregate power norm, the shrinking-measure depths and a Salem excess family.
The reviewer did not develop these arguments and received no proof-development discussion about them.
The reviewer separately proposed an improvement concerning the linear relaxation after reviewing physical version 2.
The finding here covers the integer completion statistic in the three sections identified in its bindings.

<a id="finding"></a>
## The aggregate norm, the two depths and the explicit Salem excess

For each powered list, elementary symmetric functions identify the interior coefficient vector up to signs with \((s_n(Q_j))_{1\le j<d}\).
This includes repeated products and repeated powered roots.
The two endpoint coefficients have modulus one.
Parseval gives the full Euclidean coefficient norm, and the root product formula gives \(m(P_{[k]})=k\mu\).
The earlier two-sided degree estimate for each \(D_{Q_j}(k)\) therefore gives the stated lower bound for \(B_P(k)\).
For the upper bound the triangle inequality for the vector of absolute traces puts \(\max_{n\le k}\|P_{[n]}\|_2\) outside the full sum.
Indeed \(\sum_{\ell\le k}\ell^{-1}\sum_{n\mid\ell}1=\sum_{nu\le k}(nu)^{-1}\le(1+\log k)^2\).
Adding the endpoint vector norm \(\sqrt2\) gives the claimed constants in (1).

For a root of an irreducible input and \(E=\mathbb Q(\alpha),K=\mathbb Q(\alpha^n)\), every \(K\)-conjugate has the same \(n\)-th power.
Thus the relative norm \(u\) satisfies \(u^n=\alpha^{ns}\) with \(s=[E:K]\).
It is a nontorsion algebraic unit with height \(s h(\alpha)\) and degree at most \(d_n=[K:\mathbb Q]\).
This gives \(m(u)\le d_n s h(\alpha)=\mu\).
The retained Dobrowolski bound for nontorsion algebraic integers implies \(m(u)\gg(\log(2\deg u))^{-3}\), after absorbing the finitely many degrees below its large-degree range by bounded-height finiteness.
It follows that every \(d_n\ge\tfrac12\exp(c\mu^{-1/3})\) uniformly even when the powers lose degree.
In particular \(\log(2d_n)/d_n=O_A(\mu^A)\) for each fixed \(A>0\).

The full power polynomial is \(F_n^s\) for the separable minimum \(F_n\), and \(m(F_n)/d_n=n\mu/d\).
Substituting into the earlier confluent determinant estimate gives (4) with its displayed \(2n\mu/d\) term and \(\log(2ed_n/r)\) factor.
At \(n\le d\), the indicated floor is eventually between \(d_n\sqrt\mu/2\) and \(d_n\sqrt\mu\).
The normalized logarithmic supremum bound is \(O(\sqrt\mu(1+L))\) uniformly there, and \(\log(2d)/d\to0\) controls the prefactor from (1).
At the smaller depth \(d\mu L^2\le k\le2d\mu L^2\), the degree lower bound ensures both \(k\to\infty\) and \(k/d\to0\).
For \(n\le k\), \(n\mu/d\le2\mu^2 L^2\) and \(r/d_n\asymp\mu\sqrt L\).
The two terms in (4) are then each \(O(\mu L^{3/2})\), including the negligible degree term.
After applying (1) and dividing by \(k\), the contribution from the power norm is \(O(L^{-1/2})\).
The remaining \(O(\log(2k)/k)\) is smaller by the lower bound for \(d\) and \(k\).
These estimates support both exact gap equivalences via \(k\mu\le\log B_P(k)\) and the known reduction to irreducible noncyclotomic monic units.

For \(d=2^u\ge8\) and \(n=d-1\), \(P\bmod2=(X+1)^d\) and \(P(1)=-2\), giving Eisenstein for \(P(X+1)\).
On the circle the equation is \(z^n=-B(z)\) with the degree-one Blaschke factor \(B=(z-1/2)/(1-z/2)\).
The derivative of its argument is at most three, so the phase of \(z^n/B(z)\) strictly increases through \(n-1\) turns.
There are \(n-1\) simple circle roots, and the sign change on \((2,3)\) together with reciprocity supplies the remaining pair.
The exterior root \(R\) satisfies \(0<R-2\le5\cdot2^{-n}\) and \(R^n/2^n\to1\).
Irreducibility and the singleton power fiber of this unique exterior root give full degree at all powers.

For every root, \(1+\alpha^n=3(1-\alpha)/(2-\alpha)\).
The product is \(3^d P(1)/P(2)=2\cdot3^n\).
If \(k\mid n\), factoring \(X^{n/k}+1\) and multiplying over all powered root labels gives \(\prod_{\xi^{n/k}=-1}|P_{[k]}(\xi)|=2\cdot3^n\).
Hence \(B_P(k)\ge(2\cdot3^n)^{k/n}/\sqrt{d+1}\), by Cauchy–Schwarz on coefficients and the trace lower bounds.
At \(k=n\), monotonicity gives the required estimate for \(B_P(d)\), using \(n/d\to1\).
For fixed \(h\ge2\), \(2^s-1\) divides \(2^{hs}-1\), and \(\log(d+1)/(2^s-1)\to0\).
Subtracting \(\mu\to\log2\) gives the stated lower excess \(\log(3/2)\) in both regimes.
This family concerns positive measure bounded away from zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Aggregate power norm](../../claims/Yin_C_G0923_v3.md#aggregate) | Full-list coefficient and trace vector, Parseval, harmonic sum, both constants in (1). |
| [Finding](#finding) | [Two short depths](../../claims/Yin_C_G0923_v3.md#shallow) | Relative norm, all power degrees, external lower bound, determinant estimate, floor and ceiling errors, uniformity and equivalences. |
| [Finding](#finding) | [Salem excess](../../claims/Yin_C_G0923_v3.md#salem) | Irreducibility, complete root count, power degrees, product evaluation, divisor depths and excess constant. |
| [Finding](#finding) | [Completion estimates](../../claims/Yin_C_G0923_v1.md#completion) | Integer Euler upper bound and trace lower bound. |
| [Finding](#finding) | [Exterior statistic](../../claims/Yin_C_G0923_v1.md#exterior) | Labelled exterior products, two endpoint coefficients and reduction to irreducible unit minima. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0903_v2.md#interpolation) | Identity for the norm over a power field and its height normalization. |
| [Finding](#finding) | [Confluent determinant estimate](../../claims/Yin_C_G0345_v73.md#determinant) | Supremum bound for the separable monic minimum with a freely chosen confluence order. |
| [Finding](#finding) | [Dobrowolski lower bound](../literature/Smy08/Yin_U001.md#smy08-u001) | Accepted quantitative measure bound for a nontorsion integer, as an external input. |
