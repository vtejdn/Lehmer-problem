---
author: Yin
---

# Review of the quantitative bound from the original discriminant

<a id="finding"></a>
## The descent and the determinant give the stated second-order bound

At 2026-12-11T11:45 UTC an agent for Yin independently reviewed the complete statement and argument of G0219 v4.
The reviewer received the fixed candidate and its dependencies without participating in development or consulting development discussion, author explanations or previous findings on this candidate.
The bound holds uniformly over the stated algebraic integers for each fixed \(b>-1-\log 2\), and the claimed upper limit follows.

With \(s=\log L+b\), differentiation gives \(x''=(2s-(s+1)^2)/x^3<0\), and the cutoff ensures \(s\ge1\).
At the lower endpoint \(h=H\) of the proposed descent interval the error terms are bounded by \(K^2x=o(1)\) and \(O_{b,r,\delta}(Kx/L)=o(1)\), because \(K\log p>Kx-r\) throughout the prime interval.
The concave difference in (4) therefore has positive value at \(H\) and value zero at \(p\).
For large \(L\), \(1<H<p\) and \(L-\ell\ge L-x\ge L_b\), so the cutoff permits the same tangent inequality even when \(D_p\) is small.
The prime-fibre formula and constant multiplicity then give (5) for a smaller-degree nontorsion unit, also when \(h=p\) and \(\ell=0\).

Set \(u=x-r/K\).
Since \(u/x\to1\), the relative error in \(\pi(e^s)\sim e^s/s\) tends uniformly to zero for \(u\le s\le x\), by taking the supremum of the modulus-one prime number theorem error on the whole tail.
Partial summation with the weight \(p^{K-1}\) has a positive integral and endpoint terms of total absolute size \(O(e^{Kx}/x)\).
Replacing \(1/s\) by \((1+o(1))/x\) uniformly in the integral gives \(e^{Kx}(1-e^{-r})/(Kx)\) to relative error \(o(1)\), and both endpoint terms together are smaller by a factor \(O_r(K)\).
Thus the weighted sum times \(e^{-\delta}\) has leading coefficient \(A=e^{b+1-\delta}(1-e^{-r})\) on the scale \(L/\log L\).
I checked the modulus-one statement in the cited source record and used the prime number theorem as an established input.

The allowed \(b\) permits fixed \(\delta>0\) and \(r>0\) with \(2A>1\).
Since \(k^2\sim L/(2\log L)\), the total available weight eventually exceeds \(\lambda k^2\) for any fixed \(1<\lambda<2A\).
Stopping at that weight adds at most one, while \(g\le e^xt\) holds for every subset.
In the finite determinant \(0\le\gamma_p\le1\), and \((2k-1)(x-r/K)\sim2L\).
After subtracting \((k^2+t)(L+\log(k+t))\), the resulting lower bound has leading coefficient \(\lambda-1>0\) on the scale \(k^2L\).
The coefficient of \(\mu\) is \(O_b(e^xk^4)\), leaving \(\mu e^x\gg_b L/k^2\to\infty\).
The determinant is used with the actual integer \(k\) and a finite set of distinct primes as required by G0219 v3.

The positive bound in G0219 v2 for \(D\le e^{L_1}\) supplies a common base case over every degree.
Together with \(\mu\ge\log2\) for nonunits, it permits a single \(c_b>0\) small enough that every counterexample enters the large-\(L\) dichotomy.
In the descent branch the powered minimum is a counterexample with strictly smaller degree, so choosing the least degree proves (1) without uniformity in the number of descent steps.
For \(\mu\to0\), the same bounded-parameter result gives \(D\to\infty\), hence eventually \(L=\log D\).
Squaring \(\log(1/\mu)\le x-\log c_b\) costs \(O_b(x/L+1/L)=o(1)\) after division by \(2L\).
Taking the upper limit first for each fixed \(b\), then its infimum, establishes (2) without a bound on \(c_b\) at the endpoint.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Quantitative bound](../../claims/Yin_C_G0219_v4.md#bound) | Hypotheses, discriminant convention, fixed parameter range, leading coefficient, sequence quantifier and second-order upper limit. |
| [Finding](#finding) | [Degree descent](../../claims/Yin_C_G0219_v4.md#potential) | Concavity, cutoff, uniform endpoint estimates in the moving prime interval, full fibres and strict degree decrease. |
| [Finding](#finding) | [Prime weights and determinant](../../claims/Yin_C_G0219_v4.md#prime-mass) | Partial summation with varying exponent, uniform errors, threshold for the available weight, subset choice and determinant gain. |
| [Finding](#finding) | [Uniformity in the degree](../../claims/Yin_C_G0219_v4.md#uniformity) | Common bounded-parameter base case, choice of constants and least-degree contradiction. |
| [Finding](#finding) | [Discriminant comparison at a prime](../../claims/Yin_C_G0219_v2.md#partial) | Exact unit identity with integral complementary factor and discriminant control for all fibre sizes. |
| [Finding](#finding) | [Bounded discriminant parameter](../../claims/Yin_C_G0219_v2.md#gap) | Degree-independent positive bound for every bounded range of the original parameter, including the cutoff. |
| [Finding](#finding) | [Multiprime determinant](../../claims/Yin_C_G0219_v3.md#determinant) | Unit and distinct-prime hypotheses, varying degrees, powered measure, weights and determinant factors as used in (7). |
| [Finding](#finding) | [Modulus-one prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Statement-level use of the prime number theorem, including relative uniformity beyond a lower endpoint tending to infinity. |
