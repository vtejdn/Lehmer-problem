---
author: Yin
---

# Simultaneous degree loss at primes and the discriminant of the original minimum

<a id="bound"></a>
## An unrestricted estimate

Let \(\alpha\) be a nonzero nontorsion algebraic integer of degree \(d\) with monic minimum polynomial \(P\).
Write \(\mu=\log M(\alpha)\), \(D=d/|\operatorname{disc}P|^{1/d}\) and \(L=\log\max(e^e,D)\).
For every fixed \(b>0\) there is \(c_b>0\), independent of \(\alpha\), such that
\[
                \mu\ge c_b\exp\!\left(-\sqrt{L(\log L+b)}\right).              \tag{1}
\]
In particular \(D\to\infty\) on every sequence with \(\mu\to0\), and
\[
            \limsup\left(\frac{\log^2(1/\mu)}{\log D}-\log\log D\right)\le0.    \tag{2}
\]
The leading constant in the exponent in (1) improves the \(\sqrt2\) in the [single-prime descent](Yin_C_G0219_v4.md#bound).
The [bounded-parameter gap](Yin_C_G0219_v2.md#gap) gives \(D\to\infty\).
For each fixed \(b\), taking logarithms and squaring (1) gives an error \(O_b(\sqrt{\log L/L})\) after division by \(L\), which proves (2) on letting \(b\downarrow0\).
Nonunits have \(\mu\ge\log2\), so the rest of the proof concerns units.

<a id="joint"></a>
## The discriminant charge for a squarefree power

For a nonempty finite set \(S\) of primes put \(m=\prod_{p\in S}p\), \(Q=\min(\alpha^m)\), \(H=d/\deg Q\), and \(h_p=d/\deg(\alpha^p)\).
For the individual primes put
\[
  \gamma_p=\frac{h_p-1}{p-1},\qquad
  \ell_p=\log h_p-\gamma_p\log p,\qquad a_p=\log(p/h_p).
\]
Both \(\ell_p\) and \(a_p\) are nonnegative, the former by concavity of the logarithm on \([1,p]\).
Writing \(D_m=\deg Q/|\operatorname{disc}Q|^{1/\deg Q}\) and \(\mu_m=\log M(\alpha^m)\), we have
\[
     H\ge\prod_{p\in S}h_p,\qquad
     \log D_m\le\log D-\sum_{p\in S}\ell_p,\qquad
     \mu_m\le\mu\exp\!\left(\sum_{p\in S}a_p\right).                          \tag{3}
\]
To prove the first inequality, choose a root of \(Q\) and label its \(m\)-th roots using the coordinates of \(\mu_m^{\rm tor}=\prod_{p\mid m}\mu_p^{\rm tor}\), where \(\mu_j^{\rm tor}\) denotes the group of \(j\)-th roots of unity.
Start at a root of \(P\) in this fibre.
Vary just the coordinate at the first prime while staying among roots of \(P\).
The number of choices is exactly \(h_p\), because this coordinate line consists of the \(p\)-th roots of a common \(p\)-th power and all nonempty fibres on the original orbit have the same cardinality.
At each resulting point repeat with the next coordinate.
The previously chosen coordinates distinguish the branches, so at the end there are at least \(\prod h_p\) distinct roots of \(P\) in the fibre.

The absolute within-fibre product of the ordered differences of the roots of \(P\), over all fibres of \(X^m\), is exactly \(\prod_{p\mid m}p^{d\gamma_p}\).
Indeed the scalar factors in the differences \(y-z=y(1-z/y)\) multiply in absolute value to one by the unit norm.
For each \(r>1\) dividing \(m\), all primitive \(r\)-th roots occur equally often among the ratios of order \(r\) by Galois invariance.
Their contribution for each complete set is \(\Phi_r(1)\).
This equals \(p\) at \(r=p\), and one for squarefree \(r\) with at least two prime divisors, by induction in \(\prod_{1<s\mid r}\Phi_s(1)=r\).
Exactly \(d(h_p-1)\) ordered pairs have ratio of order \(p\).
The complementary-product argument for [arbitrary powers](Yin_C_G0219_v2.md#fibres) bounds the absolute between-fibre product by \(|\operatorname{disc}Q|^H\).
Hence \(D_m\le D\prod p^{\gamma_p}/H\).
Also \(\mu_m=m\mu/H\) by the common fibre multiplicity, proving (3).
In the other direction,
\[
                       \log D_m\ge -2\mu_m                                   \tag{4}
\]
by Hadamard's inequality on the Vandermonde rows of \(Q\), each of norm at most \(\sqrt{\deg Q}\max(1,|z|)^{\deg Q-1}\).

<a id="choice"></a>
## Selecting primes for descent

Put \(x=\sqrt{L(\log L+b)}\), \(K=x/L\), and \(v=x'(L)=(\log L+b+1)/(2x)\).
Thus \(Kx=\log L+b\), \(v/K\to1/2\), and \(x\) is increasing and concave for \(L\ge e\), since \(x''=-((\log L+b)^2+1)/(4x^3)\).
Fix \(\delta,r>0\) so that \(A=e^{b-\delta}(1-e^{-r})>1\).
For large \(L\) use the primes \(x-r/K<\log p\le x\), so \(\log p\sim x\) uniformly.

First suppose that some such prime has \(h_p\ge U_p=p/(\log L)^2\).
Then \(a_p\le v\ell_p\).
In fact the difference \(v\ell_p-a_p\), viewed as a function of \(h_p\), is concave, is zero at \(p\), and at \(U_p\) is
\[
        v\log p-2(1+v)\log\log L
           -v\frac{U_p-1}{p-1}\log p>0
\]
for large \(L\), since \(v\log p\sim\frac12\log L\).
Now \(L-\ell_p\ge L-x\ge e\).
Equation (3) gives \(L_p=\log\max(e^e,D_p)\le L-\ell_p\), and concavity gives \(x(L)-x(L_p)\ge v\ell_p\).
Consequently \(\mu_p e^{x(L_p)}\le\mu e^{x(L)}\), with a strict degree decrease because \(U_p>1\).

It remains to treat the case \(h_p<U_p\) for every prime in the interval.
Select as candidates for the squarefree power those primes satisfying \(a_p\le K\log p-\delta\).
For each candidate \(a_p=O(\log L)\), \(\gamma_p=O(1/(\log L)^2)\), and
\[
     K(\log p-\ell_p)=K a_p+K\gamma_p\log p=o(1).
\]
Hence \(a_p\le K\ell_p-\delta/2\) and \(\ell_p\sim x\), uniformly for all candidates.
If their total \(\ell_p\) is at least \(L+1\), stop adding candidates when their sum first reaches \(L+1\).
The selected set has \(L+1\le\sum\ell_p\le L+1+x\) and at least \(L/x\) primes.
Thus
\[
        \sum a_p\le x+K(1+x)-\frac{\delta L}{2x}=x-\omega(1),
\]
because \(Kx=O(\log L)\) while \(L/x\gg\log L\).
Here \(\omega(1)\) denotes a quantity tending to \(+\infty\).
If \(\mu e^x\le1\), equation (3) gives both \(\mu_m=o(1)\) and \(\log D_m\le-1\), contradicting (4) for large \(L\).

<a id="determinant"></a>
## The determinant when the candidates are too few

If the total \(\ell_p\) of the candidates is below \(L+1\), there are \(O(L/x)\) of them.
For all remaining primes \(1/h_p>e^{-\delta}p^{K-1}\).
Removing \(O(L/x)\) primes changes the sum of \(p^{K-1}\) over the interval by \(o(1)\), since \(\log p\sim x\) and \(K\to0\).
By the [prime number theorem at modulus one](../audits/literature/Ked07/Yin_U001.md#siegel-walfisz), the total available weight on the remaining primes is therefore at least
\[
                (A+o(1))\frac{L}{\log L}.                                   \tag{5}
\]
Indeed, writing \(u=x-r/K\), partial summation gives endpoint terms \(O(e^{Kx}/x)\), and an integral asymptotic to
\[
         (1-K)\int_u^x e^{Ks}\frac{ds}{s}
              \sim\frac{e^{Kx}(1-e^{-r})}{Kx}.
\]
The relative prime-counting error tends uniformly to zero for arguments at least \(e^u\), and the endpoint terms are smaller by \(O_r(K)\).

Set \(k=\lceil L/x\rceil\), so \(k^2\sim L/\log L\), and fix \(1<\lambda<A\).
By (5), a subset of the remaining primes can be selected with \(t=\sum 1/h_p=\lambda k^2+O(1)\), by stopping when the sum first reaches \(\lambda k^2\).
Then \(g=\sum p/h_p\le e^x t\).
The right side of the [varying-degree determinant estimate](Yin_C_G0219_v3.md#determinant) is at least
\[
            (2k-1)(x-r/K)t-(k^2+t)(L+\log(k+t))
                         =(\lambda-1+o(1))k^2 L,
\]
using \(\gamma_p\le1\), \(kx\sim L\) and \(Kx\to\infty\).
The coefficient of \(\mu\) on its left is \(2(k+t-1/d)(k+g)=O(e^x k^4)\).
Consequently \(\mu e^x\gg_b L/k^2\to\infty\).

Choose \(L_1>e\) so that all large-\(L\) estimates hold and both the squarefree and determinant cases force \(\mu e^x>1\) for \(L>L_1\).
For \(L\le L_1\), the [bounded-parameter gap](Yin_C_G0219_v2.md#gap) bounds \(\mu\) below by a positive constant depending only on \(L_1\).
Take \(c_b\) smaller than this constant, one, and \(\log2\).
A least-degree counterexample to (1) would have \(L>L_1\), lie outside both terminal cases and yield a smaller-degree counterexample by the single-prime descent.
This proves (1).

## Assessment history

### Decision squarefree-discriminant-descent

| Field | Value |
| --- | --- |
| date | 2026-12-11T12:47 |
| status | proved |
| reason | A squarefree power charges only the individual prime ratios inside its fibres and preserves all the coordinate choices, improving the leading coefficient in the unrestricted discriminant exponent to one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Unrestricted bound](#bound) | Original minimum, fixed positive parameter, sequence limit, nonunits and leading coefficient. |
| argument | [Squarefree power](#joint) | Mixed fibres, coordinate counts, cyclotomic products, discriminants, measures and the lower bound for the powered parameter. |
| argument | [Selection and descent](#choice) | Full and partial losses, uniform endpoints, lower cutoff, aggregate squarefree charge and stopping margin. |
| argument | [Determinant and uniformity](#determinant) | Discarded weight, prime asymptotic, subset threshold, determinant normalization, bounded base and least-degree conclusion. |
| dependency | [Complementary product](Yin_C_G0219_v2.md#fibres) | Between-fibre divisibility at the actual squarefree power. |
| dependency | [Bounded-parameter gap](Yin_C_G0219_v2.md#gap) | Degree-uniform base bound and divergence of the parameter along shrinking sequences. |
| dependency | [Varying-degree determinant](Yin_C_G0219_v3.md#determinant) | Unit and prime hypotheses, fibre weights, logarithmic cost and measure multiplier. |
| dependency | [Single-prime estimate](Yin_C_G0219_v4.md#bound) | Comparison of leading coefficients at large \(L\). |
| dependency | [Modulus-one prime count](../audits/literature/Ked07/Yin_U001.md#ked07-u001) | The prime counting asymptotic uniformly beyond the moving lower endpoint, at statement scope. |
| review | [Independent review of the estimates and their scope](../audits/reviews/Yin_R_G1449_v1.md#finding) | The stated proof and its dependency interfaces. |

## Current assessment

[Selected decision](#decision-squarefree-discriminant-descent)
