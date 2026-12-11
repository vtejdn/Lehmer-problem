---
author: Yin
---

# Independent review of the squarefree-power discriminant bound

<a id="finding"></a>
## The squarefree descent and its uniform estimates hold

At 2026-12-11T12:13 UTC an independent reviewing agent for Yin checked the complete statement and proof prepared for G0219 v6.
The reviewer received the fixed proof and its review scope, took no part in developing it, and consulted neither development discussion nor previous review conclusions on this candidate.
The bound holds for every fixed \(b>0\) and every nonzero nontorsion algebraic integer with the parameter formed from its own minimum polynomial.

In a nonempty fibre of the squarefree power, changing only the \(p\)-coordinate gives the full set of \(p\)-th roots of the point's \(p\)-th power.
Exactly \(h_p\) of them belong to the original orbit, by transitivity.
Successive changes of different coordinates preserve every previously chosen coordinate, giving \(H\ge\prod h_p\) even when the fibre contains additional points with coupled coordinates.
The ordered within-fibre differences have scalar factor \(\lvert N(\alpha)\rvert^{H-1}=1\).
The ratio multiplicities are Galois invariant across all fibres, giving complete sets of primitive \(r\)-th roots for each occurring \(r\mid m\).
At order \(p\) there are \(d(h_p-1)/(p-1)\) such sets, and each contributes \(p\).
Every composite squarefree order contributes one by the divisor product for cyclotomic values at one.
Combining the resulting charge with the nonzero integral complementary product gives \(D_m\le D\prod p^{\gamma_p}/H\), with the denominator in the required direction.
The exact identity \(\mu_m=m\mu/H\) and the Vandermonde estimate \(\log D_m\ge-2(1-1/\deg Q)\mu_m\) give the two remaining power estimates.

Writing \(x^2=L(\log L+b)\) gives the stated positive derivative \(v\) and negative second derivative.
The logarithms of primes in the chosen interval are \(x(1+O_b(1/\log L))\).
At \(h=U_p\) the positive term \(v\log p\sim(\log L)/2\) dominates both \(2(1+v)\log\log L\) and the \(O(1/\log L)\) correction from \((U_p-1)/(p-1)\).
Concavity in \(h\) includes the endpoint \(h=p\), where the measure multiplier is one and \(\ell_p=0\).
Throughout this range \(h>1\), so the degree strictly falls, even in the endpoint case.
The lower cutoff in \(L_p\) causes no loss because \(L-\ell_p\ge L-x\ge e\).

In the remaining range the candidates have \(a_p=O(\log L)\) and \(\gamma_p=O((\log L)^{-2})\).
Both \(K a_p\) and \(K\gamma_p\log p\) tend uniformly to zero, leaving at least \(\delta/2\) of the margin per candidate.
The stopping sum overshoots \(L+1\) by at most \(x\).
The number of selected primes exceeds \(L/x\), and their accumulated margin dominates the \(O(\log L)\) cost of the overshoot.
Thus \(\mu e^x\le1\) would force \(\mu_m=o(1)\) at a squarefree power with \(\log D_m\le-1\), contradicting the Vandermonde bound.

If that sum falls short, \(\ell_p\sim x\) bounds the discarded count by \(O(L/x)\).
Their total \(p^{K-1}\) weight is at most \(O((L/x)\exp(-(1-K)(x-r/K)))=o(1)\).
Partial summation at modulus one on the remaining logarithmic interval has endpoint terms \(O(e^{Kx}/x)\), and the positive integral has main term \(e^{Kx}(1-e^{-r})/(Kx)\).
The prime number theorem gives uniform relative error \(o(1)\) above the moving lower endpoint.
The resulting coefficient \(A=e^{b-\delta}(1-e^{-r})\) can exceed one for each fixed \(b>0\).
Since \(k^2\sim L/\log L\), the threshold \(\lambda k^2\) for \(1<\lambda<A\) is reached with excess at most one.
In the varying-degree determinant the positive term contributes \((2\lambda+o(1))k^2L\) and the subtracted term costs \((1+\lambda+o(1))k^2L\).
The multiplier of \(\mu\) is \(O_b(e^x k^4)\), yielding \(\mu e^x\gg_b L/k^2\to\infty\).
This also covers collections with \(h_p=1\).

The bounded-parameter gap gives one positive base constant for all degrees, and nonunits have \(\mu\ge\log 2\) by their integer norm.
A least-degree counterexample among units would either violate one of the two terminal bounds or give a nontorsion unit of smaller degree with no greater value of \(\mu e^{x(L)}\).
For a sequence with vanishing \(\mu\), the base bound forces \(L=\log D\to\infty\).
For fixed \(b\), the additive constant in \(\log(1/\mu)\le x+O_b(1)\) contributes \(O_b(\sqrt{\log L/L})\) after squaring and dividing by \(L\).
Taking the upper limit before sending \(b\) to zero gives the asserted second-order inequality.
The comparison with v4 uses its leading coefficient \(\sqrt{2}\).
The review covered the interfaces of the established bounded-parameter gap and determinant estimate and the stated modulus-one prime number theorem.
It did not audit the source proof of the prime number theorem or establish a uniform positive lower bound independent of \(D\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Unrestricted bound](../../claims/Yin_C_G0219_v6.md#bound) | Original minimum, fixed positive parameter, sequence limit, nonunits and leading coefficient. |
| [Finding](#finding) | [Squarefree power](../../claims/Yin_C_G0219_v6.md#joint) | Mixed fibres, coordinate counts, cyclotomic products, discriminants, measures and the lower bound for the powered parameter. |
| [Finding](#finding) | [Selection and descent](../../claims/Yin_C_G0219_v6.md#choice) | Full and partial losses, uniform endpoints, lower cutoff, aggregate squarefree charge and stopping margin. |
| [Finding](#finding) | [Determinant and uniformity](../../claims/Yin_C_G0219_v6.md#determinant) | Discarded weight, prime asymptotic, subset threshold, determinant normalization, bounded base and least-degree conclusion. |
| [Finding](#finding) | [Complementary product](../../claims/Yin_C_G0219_v2.md#fibres) | Between-fibre divisibility at the actual squarefree power. |
| [Finding](#finding) | [Bounded-parameter gap](../../claims/Yin_C_G0219_v2.md#gap) | Degree-uniform base bound and divergence of the parameter along shrinking sequences. |
| [Finding](#finding) | [Varying-degree determinant](../../claims/Yin_C_G0219_v3.md#determinant) | Unit and prime hypotheses, fibre weights, logarithmic cost and measure multiplier. |
| [Finding](#finding) | [Single-prime estimate](../../claims/Yin_C_G0219_v4.md#bound) | Comparison of leading coefficients at large \(L\). |
| [Finding](#finding) | [Modulus-one prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | The prime counting asymptotic uniformly beyond the moving lower endpoint, at statement scope. |
