---
author: Yin
---

# Simultaneous excess above the Frobenius floors on prime-conductor Salem polynomials

<a id="family"></a>
## A degree-preserving family with Mahler measures below two

For each prime \(n\ge5\) put \(d=n-1=2k\), \(L_j(z)=1+z+\cdots+z^{j-1}\), and
\[
 P_n(z)=L_n(z)-2zL_{n-2}(z).
\]
It is the irreducible minimal polynomial of a Salem number \(\beta_n\in(1,2)\), with \(\beta_n\to2\) and every positive power preserving degree.
Indeed write \(W_j(2\cos t)=\sin((j+1/2)t)/\sin(t/2)\), so \(z^jW_j(z+z^{-1})=L_{2j+1}(z)\).
These are monic integer trace polynomials by the geometric sum or the three-term recurrence.
The zeros of \(W_{k-1}\) strictly interlace those of \(W_k\) in \((-2,2)\), as follows from the angles \(2\pi j/(2k-1)\) and \(2\pi j/(2k+1)\) in \((0,\pi)\).
The ratio \(W_k/W_{k-1}\) has derivative strictly positive on every real pole-free interval, since its polynomial part has slope one and all its simple residues are negative by interlacing.
It takes every real value once on each such interval, including the two unbounded intervals.
The zeros of \(W_k-2W_{k-1}\) therefore lie to the right of the corresponding zeros of \(W_k\) in the same intervals.
At \(x=2\) the ratio equals \(n/(n-2)<2\), so precisely its largest level-two point lies above two.
The other \(k-1\) traces are in \((-2,2)\).
The full lift has one positive exterior root, its inverse and \(d-2\) simple circle roots.
The identity
\[
 (z-1)P_n(z)=z^{n-1}(z-2)-(1-2z)
\]
gives \(P_n(1)=4-n<0\) and \(P_n(2)=3>0\).
At any fixed \(1<b<2\) the right side is eventually negative, so \(\beta_n\to2\) from below.

Modulo two, \(P_n=\Phi_n\) has squarefree reduction with every root of order \(n\).
A cyclotomic divisor \(\Phi_m\) of \(P_n\) must therefore have odd part of its order equal to \(n\).
Indeed for odd \(q\) the reduction of \(\Phi_{2^e q}\) is that of \(\Phi_q\) to the power \(2^{\max(0,e-1)}\), and \(z^q-1\) is separable in characteristic two.
Squarefreeness excludes \(e\ge2\).
The two possibilities \(m=n,2n\) each have degree \(d\) and would account for the whole polynomial, contradicting the exterior root.
Every irreducible factor is a monic unit, so the exterior root and its inverse must belong to the same factor.
Every other factor would be cyclotomic by [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001).
This proves irreducibility.
For any \(a\ge1\), only the exterior conjugate maps to \(\beta_n^a\), and all fibers on the powered conjugate list have the same size by Galois transitivity.
Thus every power retains degree.

<a id="norms"></a>
## One congruence for all odd primes and two exact norms

Write \(D_p=\prod_{P_n(\alpha)=0}P_n(\alpha^p)\) and \(P_{[p]}=\prod_\alpha(z-\alpha^p)\).
The norms \(D_p\) are positive, since the two real conjugates map outside the interval between them and nonreal conjugate pairs contribute positive squares of moduli.
There are no common roots of \(P_n,P_{[p]}\) because a positive power \(p>1\) increases the positive absolute logarithmic height.
For every odd prime \(p\ne n\), simultaneously,
\[
                    (2p)^d\mid D_p .
\]
The coefficient map for taking all \(p\)-th powers is integral by symmetric functions.
Working modulo two, the \(p\)-th power permutes the primitive \(n\)-th roots, so \(P_{[p]}\equiv P_n\bmod2\).
Also \(P_{[p]}\equiv P_n\bmod p\), by the [full power congruence](Yin_C_G0911_v1.md#digits).
Thus \((P_{[p]}-P_n)/(2p)\) is integral.
Evaluating at the roots of \(P_n\) and taking the norm gives the assertion, since interchanging the resultant arguments preserves its absolute value.

For \(p=2,3\) the formulas are
\[
       D_2=6^d(n-4)^2/9,\qquad
       D_3=6^d(n-4)^2/c_n,\qquad
       c_n=\begin{cases}9&n\equiv1\bmod3,\\1&n\equiv2\bmod3.\end{cases}
\]
Put \(f(z)=z-2,\ g(z)=1-2z\), so \(\alpha^{n-1}=g(\alpha)/f(\alpha)\).
Direct multiplication gives
\[
 g(z)^2f(z^2)-f(z)^2g(z^2)=6(z-1)^3(z+1),\qquad
 g(z)^3f(z^3)-f(z)^3g(z^3)=-6(z-1)^3(z+1)^3 .
\]
At \(z=\alpha\), divide these identities by \((\alpha^p-1)f(\alpha)^p\) to obtain \(P_n(\alpha^p)\).
The norm evaluations \(P_n(1)=4-n,\ P_n(-1)=P_n(2)=3\) give the first formula and all factors of the second except \(\Phi_3\).
At a primitive cube root \(\omega\), the defining geometric sums give \(P_n(\omega)=3\) for \(n\equiv1\bmod3\) and \(P_n(\omega)=1+\omega\) for \(n\equiv2\bmod3\).
Their absolute norms give \(c_n\).
It follows that for \(n\ge7\) and all primes \(p\ne n\),
\[
                     d^{-1}\log D_p-\log p\ge\log2 .
\]
Every prescribed finite nonempty set of primes is simultaneously covered for all sufficiently large \(n\).
If it contains three, the minimum excess over that set tends to \(\log2\).
The exact excess for two tends to \(\log3\).

<a id="arcs"></a>
## Bounded signed arc counts at the same comparisons

Use angles in turns and give a half-open arc \(I\) its normalized length \(|I|\).
The projected angular list of \(P_n\) differs from the primitive \(n\)-th roots by at most two in its count on each \(I\).
To see this, label the positive-half angles of the primitive points by \(0<t_1<\cdots<t_k<1/2\).
The trace interlacing above places the positive-half compact angles of \(P_n\), one each, strictly between consecutive \(t_j,t_{j+1}\).
The negative angles are their reflections, and the two positive real conjugates project to zero.
On \((0,1/2)\) the difference of the counts in \([0,t)\), including both new points at zero, is one or two, and on \((1/2,1)\) the difference is zero or one.
The extreme difference is consequently at most two even when the arc crosses zero.
For \(p\ne n\) multiplication by \(p\) permutes the primitive reference list, and the preimage of a proper arc is the disjoint union of \(p\) half-open arcs.
The absolute signed imbalance of \(P_n\) against \(P_{[p]}\) is therefore at most \(2(p+1)\) on every arc.
The [signed arc inequality](Yin_C_G0911_v16.md#counts) gives a uniform upper bound for \(d^{-1}\log D_p\) for every fixed \(p\).
Thus bounded arc imbalance and a fixed positive excess above the arithmetic floor coexist at all the prescribed primes, throughout a family of positive logarithmic measures tending to \(\log2\).

## Assessment history

### Decision prime-conductor-excess

| Field | Value |
| --- | --- |
| date | 2026-12-10T17:27 |
| status | proved |
| reason | The prime-conductor Salem examples have uniformly bounded signed arc counts at each prescribed prime and the simultaneous Frobenius excess asserted in the norm comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prime-conductor family](#family) | Prime-conductor family. |
| argument | [Congruences and exact norms](#norms) | Congruences and exact norms. |
| argument | [Arc bounds](#arcs) | Arc bounds. |
| dependency | [Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Kronecker's theorem. |
| dependency | [Full power congruence](Yin_C_G0911_v1.md#digits) | Full power congruence. |
| dependency | [Signed arc inequality](Yin_C_G0911_v16.md#counts) | Signed arc inequality. |
| review | [Independent review of prime-conductor Salem examples](../audits/reviews/Yin_R_G1239_v1.md#finding) | Independent review of prime-conductor Salem examples. |

## Current assessment

[Selected decision](#decision-prime-conductor-excess)
