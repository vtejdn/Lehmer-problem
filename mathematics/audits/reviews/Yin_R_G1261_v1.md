---
author: Yin
---

# Review of the universal threshold for primitive sampling at logarithmic powers

At 2026-12-10T18:41 UTC the reviewer independently examined the final threshold section for G0147 physical version 9 and subsequently confirmed that the registered text matched the reviewed candidate.
The reviewer did not develop this section and received its completed text without the author's derivation.
The first three sections were consulted for the exact statements used by the threshold proof and were outside the independent review scope of this finding.

<a id="finding"></a>
## Superlogarithmic powers, the guaranteed Haar mass and sharpness

The universal sampling limit, the finite-parameter Haar component and the lower bound for the Selmer resultants hold in their respective ranges.
For a fixed nontrivial character \((a,b)\), \(h=a+bn\) is eventually nonzero even when \(b=0\), and \(\log(2+|h|)=O_{a,b}(\log n)\).
The number of distinct primes \(p>y\) dividing \(h\) is at most \(\log(2+|h|)/\log y\).
Counting the multiples through \(M\) of each such prime therefore costs at most \(M\log(2+|h|)/(y\log y)\), without a rounding loss for real \(M\).
Every divisor of \(h\) through \(M\) outside this count is \(y\)-smooth.
If \(\log M/\log\log n\to\infty\), the choice \(y=\lfloor M^{1/U}\rfloor\) for any fixed \(U>1\) gives \(y/\log n\to\infty\) and \(\log M/\log y\to U\).
The stated moving-parameter smooth count consequently bounds \(\limsup D_M(h)/M\) by \(\rho(U)\).
The identity \(U\rho(U)=\int_{U-1}^{U}\rho(t)\,dt\le1\) permits \(U\to\infty\) after that limsup.
The earlier sampling criterion now gives weak convergence for every exponent sequence in this regime.
The fixed-polynomial resultant limit inherits the torus-zero hypotheses and the finite-order nonvanishing hypothesis from version 7.
The least-common-multiple examples with fixed \(u>0\) have \(M\sim(\log n)^u\) and retain \(\rho(u)>0\) on a Haar-null graph, giving the asserted failure of a universal fixed power.

For \(\log M/\log\log n\to u\in(0,\infty)\), setting \(y=\lfloor\log n\rfloor\) also gives \(\log(M/d)/\log y\to u\) at each fixed \(d\ge1\).
In the weighted smooth mass the Möbius term is bounded by \(1/d^2\), and each fixed \(d\) is eventually smooth, so dominated summation gives the total limit \(\rho(u)/\zeta(2)\).
Subtracting from the total mass gives the constant character in (5).
For a nontrivial character the conductors divisible by any \(p>y\) dividing \(h\) contribute \(O(\log(2+|h|)/(y\log y))=o(1)\), since their individual masses are at most \(1/M\).
Each remaining conductor in the restricted measure contains a prime \(p>y\) prime to \(h\).
At its exact power \(p^e\) the Ramanujan sum is \(-1\) if \(e=1\) and zero if \(e>1\).
Multiplicativity and the trivial bound on the coprime part give \(|c_m(h)|/m\le1/p\), and division by \(M\) bounds the combined error from at most \(M\) conductors by \(1/y\).
Uniform trigonometric approximation gives (5) for all continuous functions, including the zero limiting mass when \(u\le1\).
The positive complementary measures then show that each subsequential limit dominates the stated Haar multiple.
Its singular mass is bounded by the remaining mass \(\rho(u)/\zeta(2)\).
For the earlier explicit graph limit the graph has Haar measure zero by Fubini, so both the Haar and singular masses are attained as claimed.

The restricted measures are dominated by their original primitive measures, hence inherit the uniform negative-tail control for the Selmer logarithm at the supplied scope.
Truncations are continuous, and the Haar integral of the full logarithm is \(c_*\) by integration in the second coordinate.
One may thus use weak convergence and then remove the truncation, including when the limiting Haar coefficient is zero.
Every omitted conductor has a nonzero integer resultant, since at a possible singular first coordinate of order three the required \(1+x\) has order six whereas \(x^n\) has order dividing three.
Its normalized logarithm is nonnegative, which gives the direction of (6).
There is positive limiting lower mass precisely for \(u>1\), using \(c_*>0\) and the stated Dickman range.
At shifts zero and one the test on the graph is \(\log|-x|\) or \(\log|-1|\), identically zero, so the previously established full limits attain the lower bound also for \(0<u\le1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Universal logarithmic-power threshold](../../claims/Yin_C_G0147_v9.md#threshold) | Superlogarithmic-power criterion, fixed logarithmic powers, mandatory Haar mass, singular remainder, conditional polynomial limit and sharp Selmer lower bound. |
| [Finding](#finding) | [Torus and graph limit](../../claims/Yin_C_G0147_v9.md#limit) | Used explicit limit, scale of the least-common-multiple sequence and prime-power character estimate. |
| [Finding](#finding) | [Smooth numbers](../../claims/Yin_C_G0147_v9.md#smooth) | Used moving-parameter counts, weighted smooth mass and Dickman integral identity. |
| [Finding](#finding) | [Selmer resultants](../../claims/Yin_C_G0147_v9.md#resultants) | Used uniform logarithmic tail, torus mean and equality at shifts zero and one. |
| [Finding](#finding) | [Primitive sampling criterion](../../claims/Yin_C_G0147_v7.md#sampling) | Total mass normalization and sufficiency of the vanishing divisor proportions. |
| [Finding](#finding) | [Fixed-polynomial resultant limit](../../claims/Yin_C_G0147_v7.md#resultants) | Exact hypotheses inherited in the superlogarithmic-power regime. |
