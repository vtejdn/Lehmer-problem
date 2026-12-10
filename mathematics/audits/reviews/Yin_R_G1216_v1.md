---
author: Yin
---

# Review of the intermediate-field power fiber bound

On 2026-12-10T15:43 UTC a reviewer outside the development of G0923 physical version 6 independently examined its two fixed sections and the directly applied interfaces below.
The reviewer had previously inspected the prime-substitution and single-dyadic results.
No development conversation, exploration notes or prior review conclusion for the present proof were supplied or consulted.

<a id="finding"></a>
## Intermediate multiplicities amplify the shortened power range

Both the propagation inequality and its simultaneous inverse restrictions hold with the stated absolute constants.
The proof also gives the claimed single-exponent estimate at each admissible dyadic multiple.

The field \(\mathbb Q(\alpha^a)\) is a subfield of \(\mathbb Q(\alpha)\), and every embedding has exactly \(s_a\) extensions in characteristic zero.
The latter degree is at most \(a\) since \(\alpha\) solves \(X^a-\alpha^a\) over that subfield.
The list identity \(P_{[ab]}=((F_a)_{[b]})^{s_a}\) follows even when the subsequent \(b\)-power creates additional equal roots.
The complete \(a\)-th power has measure \(a\mu\), giving \(m(F_a)=a\mu/s_a>0\).
This minimum is monic integral with unit endpoints and degree at least two, since \(\alpha^a\) is a nontorsion algebraic unit.
On the probability circle the \(L^{2s_a}\) norm dominates the \(L^2\) norm, so the lower logarithmic bound for \(F_a\) can be multiplied by \(s_a\).

The earlier maximum estimate at integer depth \(b_0=\lfloor k/a\rfloor\) gives
\(W_P(k)\ge c s_a\min(b_0,s_a/(a\mu))\), since the maximizing powered index of \(F_a\) has its corresponding multiple within \(k\).
For \(1\le a\le k\), \(b_0\ge k/(2a)\), giving the advertised minimum with a universal change of constant, also at \(a=k\).
Separately Jensen at exponent \(k\) gives \(W_P(k)\ge k\mu\).
When \(k\mu\le s_a\), the smaller term is \(ks_a/a\), which is at least \(\delta k\) under the stated fiber condition.
The earlier fractional bound controls every powered norm up to \(k\), and the integer completion dominates the fractional one.
For a dyadic \(b\), the precise small-measure hypothesis on \(F_a\) reads \(b\,m(F_a)=ab\mu/s_a\le1\); passing from the reversed polynomial to the forward form preserves its norm.
This establishes the individual claim without any further field assumption.

Bounding the minimum by \(O(W)\) allows either \(s_a\ll aW/k\) or \(s_a\ll\sqrt{a\mu W}\), with the same universal constants at every \(a\).
When \(W=O(\sqrt{k})\), Jensen gives \(\mu W=O(1)\), and \(a/\sqrt k\le\sqrt a\) throughout \(a\le k\).
Taking \(d/s_a\) gives the simultaneous asserted lower bound for the degrees.
When \(W=o(k)\) and \(s_a\ge\delta a\) with fixed \(\delta>0\), the first alternative in the minimum cannot be \(O(W)\) for large \(k\); the other implies \(a\ll\mu W/\delta^2\).
The previous single-fiber comparison gives only \(s_a=O(W)\) from its individual powered norm.

The cited arbitrary fixed reciprocal seed substitutions are irreducible at all sufficiently large odd primes and preserve the seed measure by the circle power map.
At \(a=\ell\) the intermediate minimum is the prescribed seed and the field ratio is exactly \(\ell\), hence the linear lower bound runs through the stated nonempty integer interval, including its lower endpoint.
For fixed \(0<\mu<1\), \(\ell\mu\) diverges while the inequality remains applicable.
For full degree at every power there is only \(s_a=1\), consistent with the stated range limitation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fiber propagation](../../claims/Yin_C_G0923_v6.md#propagation) | All fibers and powers, shorter-depth floor, universal maximum and dyadic pointwise estimate. |
| [Finding](#finding) | [Degree restrictions](../../claims/Yin_C_G0923_v6.md#restriction) | Inversion, simultaneous small-spectrum consequences, prime substitutions and full-degree boundary. |
| [Finding](#finding) | [Maximum powered norm](../../claims/Yin_C_G0923_v4.md#spectrum) | Minimum in depth and inverse measure, and domination by both exterior completions. |
| [Finding](#finding) | [Single fiber](../../claims/Yin_C_G0923_v4.md#fibers) | Earlier fixed-exponent lower bound and its weaker inverse estimate. |
| [Finding](#finding) | [One dyadic power](../../claims/Yin_C_G0917_v7.md#one-power) | Uniform norm bound for an individual dyadic exponent with \(bm(F_a)\le1\). |
| [Finding](#finding) | [Prime substitutions](../../claims/Yin_C_G0923_v5.md#substitution) | Irreducibility for the fixed seed and the full fiber at the substitution prime. |
