---
author: Yin
---

# A large sieve for convex functions of logarithmic potentials

<a id="el07-u001"></a>
## Theorem 1.1 and its examples

Erdélyi and Lubinsky let the potential have the form \(P(z)=c\exp(\int\log|z-t|\,d\nu(t))\), where \(c\ge0\) and the positive compactly supported measure on the plane has mass at most \(\kappa\).
In particular \(|F|^{1/b}\) belongs to this class with \(\kappa=d/b\) for a nonzero polynomial of degree \(d\) and \(b>0\).
In Theorem 1.1 the nodes satisfy \(0<\tau_1\le\cdots\le\tau_m\le2\pi\) and the nonnegative weights \(w_j\) sum to one.
The discrepancy \(\Delta\) is the supremum of the absolute difference between the weighted node mass on \([0,\theta]\) and \(\theta/(2\pi)\).
For \(\kappa,\alpha>0\) and a nonnegative, nondecreasing convex \(\psi\), equation (5) gives
\[
  \sum_jw_j\psi(\log P(e^{i\tau_j}))
     \le (1+8\kappa\Delta/\alpha)
        \int_0^{2\pi}\psi(\log P(e^{i\theta})+\alpha)\,\frac{d\theta}{2\pi}.
\]
[Publisher's edition, p. 731](../../../literature/pdf/EL07.pdf#page=2)

Example 1 uses the positive part of the logarithm and an exponential test at equal node weights.
Example 2 weights each right endpoint by the length in turns of the preceding interval, with 0 and \(2\pi\) as mesh endpoints.
For this choice the discrepancy is the length of the largest interval in turns.
I checked the potential class, the theorem, the examples and their normalizations on printed pages 731–733, including a rendered example page.
The project takes the global sampling estimate at this stated scope and proves its localized and conductor-specific applications separately. [Examples 1–2](../../../literature/pdf/EL07.pdf#page=3)
