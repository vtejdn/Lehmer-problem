---
author: Yin
---

# A quantitative discriminant bound without restrictions on powered degrees

<a id="bound"></a>
## The bound

Let \(\alpha\) be a nonzero nontorsion algebraic integer with monic minimum \(P\), degree \(d\), \(D=d/|\operatorname{disc} P|^{1/d}\), and \(\mu=\log M(P)>0\).
Fix \(b>-1-\log 2\), put \(L_b=\max(e,e^{1-b})\), and write \(L=\log\max(e^{L_b},D)\).
There is a positive absolute constant \(c_b\), depending only on \(b\), such that
\[
                 \mu\ \ge\ c_b\exp\!\left[-\sqrt{2L(\log L+b)}\right].       \tag{1}
\]
In particular \(b=0\) gives the leading coefficient \(\sqrt{2}\) in an all-degree bound in terms of the discriminant of the original minimum.
Every sequence with \(\mu\to0\) has \(D\to\infty\) and satisfies
\[
 \limsup\left(\frac{\log^2(1/\mu)}{2\log D}
                    -\log\log D\right)\le -1-\log2.                         \tag{2}
\]
Indeed the [bounded-\(D\) estimate](Yin_C_G0219_v2.md#gap) forces \(D\to\infty\).
Taking logarithms in (1), squaring for sufficiently small \(\mu\), and dividing by \(2L\) introduces an error \(O_b(\sqrt{\log L/L})\).
Now let \(b\) decrease to \(-1-\log2\).
A nonunit has \(\mu\ge\log 2\), so we prove (1) for units.

<a id="potential"></a>
## Degree descent at a prime

Write
\[
          x=x(L)=\sqrt{2L(\log L+b)},\qquad
          K=x'(L)=\frac{\log L+b+1}{x(L)}.
\]
The function \(x\) increases and is concave on \(L\ge L_b\), since \(x''=-((\log L+b)^2+1)/x^3\).
As \(L\to\infty\), one has \(K\to0\), \(Kx=\log L+b+1\) and \(K^2x=o(1)\).
Choose constants \(\delta>0\) and \(r>0\) with
\[
                           A=e^{b+1-\delta}(1-e^{-r})>1/2.                  \tag{3}
\]
This is possible precisely because \(e^{b+1}>1/2\).
Use the primes satisfying \(x-r/K<\log p\le x\).
For such a prime write \(h=d/\deg(\alpha^p)\), \(\gamma=(h-1)/(p-1)\), \(H=p\exp(-K\log p+\delta)\), and \(\ell=\log h-\gamma\log p\).
The [prime-fibre formula](Yin_C_G0219_v2.md#partial) gives \(D_p\le De^{-\ell}\) for the parameter \(D_p\) of the minimum of \(\alpha^p\), and its logarithmic measure is \(\mu_p=(p/h)\mu\).
Also \(0\le\ell\le\log p\), by concavity of the logarithm on \([1,p]\).

For all sufficiently large \(L\), uniformly in the indicated primes, \(1<H<p\) and every \(h\in[H,p]\) satisfies
\[
                           K\ell\ \ge\ \log(p/h).                            \tag{4}
\]
Indeed the difference between the two sides is the concave function
\[
            (1+K)\log h-K\frac{h-1}{p-1}\log p-\log p .
\]
It vanishes at \(p\).
At \(H\) its value is
\[
       (1+K)\delta-K^2\log p-K\frac{H-1}{p-1}\log p=\delta+o(1).
\]
Here \(H/p=O_{b,r,\delta}(1/L)\) throughout the interval, since \(K\log p>Kx-r=\log L+b+1-r\).
This proves (4), including the case \(h=p\).

For large \(L\), \(L-\ell\ge L-x\ge L_b\).
Thus \(L_p=\log\max(e^{L_b},D_p)\le L-\ell\), even when the powered discriminant parameter is below the cutoff.
Concavity gives \(x(L)-x(L_p)\ge K(L-L_p)\ge K\ell\).
If any selected prime has \(h\ge H\), it follows that
\[
                       \mu_p e^{x(L_p)}\le \mu e^{x(L)},\qquad
                       \deg(\alpha^p)<d.                                   \tag{5}
\]

<a id="prime-mass"></a>
## The determinant when all relative degrees are smaller

Suppose instead that every selected prime has \(h_p<H_p\).
Then
\[
 \sum_{x-r/K<\log p\le x}\frac1{h_p}
   \ \ge\ e^{-\delta}\sum_{x-r/K<\log p\le x}p^{K-1}
   \ =\ (A+o(1))\,\frac{L}{\log L}.                                       \tag{6}
\]
For the last equality use the [prime number theorem](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz) at modulus one.
In detail, put \(u=x-r/K\), so \(u/x\to1\).
Partial summation against the prime counting function gives two endpoint terms of total size \(O(e^{Kx}/x)\), and an integral asymptotic to
\[
          (1-K)\int_u^x \frac{e^{Ks}}s\,ds
                 \sim \frac{e^{Kx}(1-e^{-r})}{Kx}.
\]
The prime number theorem is uniform for arguments at least \(e^u\to\infty\), the integrand is positive, and the endpoint error is smaller than the main term by \(O_r(K)\).
Substitution of \(Kx=\log L+b+1\) proves (6).

Take \(k=\lceil L/x\rceil\), so \(k^2\sim L/(2\log L)\), and fix any \(\lambda\) with \(1<\lambda<2A\).
By (6) we may stop a partial sum over the selected primes when \(t=\sum 1/h_p\) first reaches \(\lambda k^2\).
Each summand is at most one, so \(t=\lambda k^2+O(1)\) and \(g=\sum p/h_p\le e^x t\).
Apply the [simultaneous determinant estimate for varying fibre sizes](Yin_C_G0219_v3.md#determinant) to this subset.
Its right-hand side is at least
\[
             (2k-1)(x-r/K)t-(k^2+t)\bigl(L+\log(k+t)\bigr)
                         =(\lambda-1+o(1))k^2L.                             \tag{7}
\]
Here \(kx\sim L\), \(r/(Kx)=o(1)\) and \(\log(k+t)=o(L)\).
The factor of \(\mu\) on the left is \(2(k+t-1/d)(k+g)=O_b(e^x k^4)\).
Consequently \(\mu e^x\gg_b L/k^2\gg_b\log L\) in this case.

<a id="uniformity"></a>
## Uniformity in the degree

Choose \(L_1>L_b\) large enough, depending only on \(b\) and the constants chosen from \(b\), that (5) applies or the last bound gives \(\mu e^x\ge1\) whenever \(L>L_1\).
For \(L\le L_1\) the [bounded-\(D\) estimate](Yin_C_G0219_v2.md#gap) gives \(\mu>\log2/[8e^{L_1}(8e^{L_1}+1)]\).
Choose \(c_b\) smaller than this bound, one, and \(\log 2\).
A counterexample of least degree must then satisfy \(L>L_1\).
The determinant case contradicts \(\mu e^x<c_b\), while (5) would give a counterexample of smaller degree.
This proves (1).

## Assessment history

### Decision weighted-prime-discriminant

| Field | Value |
| --- | --- |
| date | 2026-12-11T11:54 |
| status | proved |
| reason | A weighted prime sum and degree descent give a stretched exponential lower bound on the logarithmic measure in the normalized discriminant of the original minimum, including a second-order upper limit along every hypothetical vanishing sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Quantitative bound](#bound) | Hypotheses, discriminant convention, fixed parameter range, leading coefficient, sequence quantifier and second-order upper limit. |
| argument | [Degree descent](#potential) | Concavity, cutoff, uniform endpoint estimates in the moving prime interval, full fibres and strict degree decrease. |
| argument | [Prime weights and determinant](#prime-mass) | Partial summation with varying exponent, uniform errors, threshold for the available weight, subset choice and determinant gain. |
| argument | [Uniformity in the degree](#uniformity) | Common bounded-parameter base case, choice of constants and least-degree contradiction. |
| dependency | [Discriminant comparison at a prime](Yin_C_G0219_v2.md#partial) | Exact unit identity with integral complementary factor and discriminant control for all fibre sizes. |
| dependency | [Bounded discriminant parameter](Yin_C_G0219_v2.md#gap) | Degree-independent positive bound for every bounded range of the original parameter, including the cutoff. |
| dependency | [Multiprime determinant](Yin_C_G0219_v3.md#determinant) | Unit and distinct-prime hypotheses, varying degrees, powered measure, weights and determinant factors as used in (7). |
| dependency | [Modulus-one prime count](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | Statement-level use of the prime number theorem, including relative uniformity beyond a lower endpoint tending to infinity. |
| review | [Independent review of the estimates and their scope](../audits/reviews/Yin_R_G1444_v1.md#finding) | The stated proof and its dependency interfaces. |

## Current assessment

[Selected decision](#decision-weighted-prime-discriminant)
