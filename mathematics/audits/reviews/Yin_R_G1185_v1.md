---
author: Yin
---

# Review of the boundary tail for complex exterior roots

At 2026-12-10T13:30 UTC an agent outside the development of \(G0909\), physical version 6, independently checked its three submitted sections and cited interfaces.
The reviewer had previously reviewed the real-root tail and its row estimates in physical version 5.
The reviewer received the complete proof without development dialogue, an author explanation or an earlier finding on the new complex-root argument.
At 2026-12-10T13:31 UTC the reviewer compared the submitted text with the registered physical version 6 and found all three sections unchanged.

<a id="finding"></a>
## The complex crossing, the weak exterior roots and the truncated tail

Under either alternative of (1), the crossing supplies \(\gg_K b^{-1}\) divisor tests of uniformly positive size on the centered corrected logarithm.
The resulting tail and quadratic norm estimates hold independently of the arguments, the signed cyclotomic factors and the common multiplicity \(h\).
The hypotheses count exterior occurrences of \(P\), and the smallness condition concerns \(\mu=h m(P)\).

### Existence and propagation of the crossing

Under the squared radial bound, each member of \(H\) contributes at least \(1/4\) to the sum in (1), so \(l\le4K\).
Under the count bound \(l\le K\) directly, and in both cases \(H\) is conjugation-invariant and contains an occurrence of logarithmic radius \(b\) for \(X\) large.
Since \(hb=y\le\mu\), the required lower bound on \(X=\log(1/y)\) is uniform.
For \(1\le bn\le X/2\) one has \(h|S_n|/n\le l y e^{bn}/(bn)\le l\sqrt y<1/4\) at sufficiently small \(\mu\).

In the stride \(v=\lfloor1/b\rfloor\), the scaled roots \(z_i=e^{-vb}\alpha_i^v\) lie in the closed disk with one on its boundary.
The short Turán estimate applies to this list with multiplicities, including \(l=1\).
Here \(1/2\le vb\le1\) and \(M\asymp_K X\) for large \(X\).
For the index \(a\in[M,M+l)\) furnished by that estimate, \(x=bva\) lies between \(X+(l+3)\log(2+X)\) and this expression plus \(O_l(1)\).
The identity \(S_{va}=e^x\sum_i z_i^a\) gives \(h|S_{va}|/(va)\gg_l (2+X)^{l+3}/(x(M+1)^{l-1})\gg_l X^3\).
This proves existence and both bounds in (3).

For each permitted integer \(u\), the characteristic polynomial on \(\alpha_i^u\) expresses \(S_{n_*}\) in terms of the preceding \(l\) strided values.
Their coefficient absolute sum is at most \(\prod_i(1+|\alpha_i|^u)\le C_l\).
Some preceding \(n=n_*-ju\) thus has \(h|S_n|/n\ge1/(4C_l)\).
All these indices lie in \(I\) and exceed \(\lceil1/b\rceil\) at sufficiently large \(X\), so the first-crossing rule gives \(h|S_n|/n<1/4\).
For each fixed \(n\), specifying \(1\le j\le l\) determines \(u\), leaving \(\gg_K b^{-1}\) distinct qualifying indices.
Conjugation makes all \(S_n\) real; no simultaneous alignment of the phases is assumed.

### The radial approximation in the integral Euler coordinate

At \(n\in I\), \(x=nb\asymp X\) obeys the upper bound of (3).
For the identity divisor on \(H\), subtracting \(S_n\) from the radial sum introduces terms of modulus at most \(|e^{-nb_i}-2|\le2\) per root.
The total normalized error is at most \(2l y/x\).
For divisors \(d\ge2\), \(\phi(nb_i/d)\le(x/d)^2 e^{x/2}\), giving \(O_l(yx e^{x/2})=o_K(1)\) after summation.
The logarithmic correction to \(x\) in (3) contributes at most a fixed power of \(2+X\) against the factor \(e^{-X/2}\).

For all other roots, \(\phi(nb_i/d)\le d^{-2}\phi(nb_i)\) termwise in the positive even-power series.
In the first case \(b_i<b/2\) implies \(\phi(nb_i)\le4(b_i/b)^2\phi(x/2)\).
Summing therefore costs at most \(4K\zeta(2)y\phi(x/2)/x=o_K(1)\).
In the second case \(nb_i<x/X\le2\) for sufficiently small \(\mu\), so quadratic growth on this bounded interval costs \(O(hn\sum_{i\notin H}b_i^2)\).
Using \(b_i<b/X\) there and \(h\sum_i b_i=\mu\) bounds this by \(O((x/X)\mu)=o_K(1)\).
This verifies (4) with the multiplicity \(h\) entering exactly once.
On the selected indices \(hS_n/n\) has absolute value bounded below in terms of \(K\) and less than \(1/4\).
By (4), its perturbation \(hU_n(R)\) stays at positive distance \(\gamma_K\) from all integers.

### Selection of bounded rows and the tail levels

Conjugation and inversion pair a root \(e^{b_i}\omega_i\) with \(e^{-b_i}\omega_i\).
The signed correction is already on the circle, so \(t_j-s_j=hR_j\) for the complete lists.
The unit-constant reversal is an integral rational Taylor series; its formal Euler exponents are integral and give \(U_n(t)\in\mathbb Z\).
Hence \(|U_n(s)|\ge\gamma_K\).
The projected logarithm has \(\widehat g(j)=-s_j/(2j)\) by reality of the power sums, and its centered \(L^1\) error is at most \(2\mu\) by the nonnegative radial excess of \(P^h\).
These give \(B_n g=-U_n(s)/2\) and the stated transfer on rows of bounded \(\sigma_1(n)/n\).

The sum of \(\sigma_1(n)/n\) over \(I\) is \(O(L+\log(2n_*))=O_K(L)\), since \(L\asymp1/b\), \(X\le\log(1/b)\) and \(n_*\ll_K X/b\).
A sufficiently large \(A_K\) therefore discards fewer than half of the selected indices.
On the remainder \(|B_nf|\ge\gamma_K/4\) for small \(\mu\).
Summing absolute Gram entries over rows gives \(O(n_*^{-2}(L\sigma_1(n)+n^2\zeta(2)))=O_K(1)\) because \(n\asymp n_*\), \(\sigma_1(n)\le A_K n\) and \(L/n_*\ll1\).
Symmetry bounds the corresponding column sums, and Parseval yields the joint quadratic estimate.
The untruncated calculation gives \(\|f\|_2\gg_K b^{-1/2}\) and in particular \(\|f\|_1>0\).
Discarding less than \(\gamma_K/(8A_K)\) in absolute first moment retains signal at least \(\gamma_K/8\) on every remaining row.
The squared truncated norm must then be at least \(c'_K/b\).
On the \(b^{-1/2}\) branch its upper bound is \(c_K^2/b\), and on the \(1/(b\|f\|_1)\) branch the other upper bound is \(c_K/b\).
This proves (2) by choosing the stated small constant and preserves the dependence on \(K\) in both alternatives.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Complex-root tail](../../claims/Yin_C_G0909_v6.md#complex-tail) | Both sufficient radial hypotheses, multiplicities, arbitrary signed corrections, tail levels and quadratic growth. |
| [Finding](#finding) | [Complex crossing](../../claims/Yin_C_G0909_v6.md#complex-crossing) | Turán localization, strided distinct indices, both complementary radial bounds and uniform nonintegrality. |
| [Finding](#finding) | [Complex rows](../../claims/Yin_C_G0909_v6.md#complex-rows) | Integral and projected sums, row pruning, Gram bound and tail truncation. |
| [Finding](#finding) | [Turán block](../../claims/Yin_C_G0917_v3.md#block) | Application with \(M\asymp_K X\), closed-disk roots and multiplicities. |
| [Finding](#finding) | [Strided recurrence](../../claims/Yin_C_G0904_v179.md#propagate) | Propagation and count of distinct predecessors with scaled threshold. |
| [Finding](#finding) | [Weak radial contributions](../../claims/Yin_C_G0904_v180.md#radial) | Conjugate-inverse pairing and absolute divisor bounds for both complementary estimates. |
| [Finding](#finding) | [Euler integrality](../../claims/Yin_C_G0904_v176.md#integrality) | Unit-constant reversed product and signed rational Euler coordinates. |
| [Finding](#finding) | [Radial projection](../../claims/Yin_C_G0916_v1.md#projection) | Nonnegative radial excess and the centered \(L^1\) comparison after signed correction. |
| [Finding](#finding) | [Real-root scope](../../claims/Yin_C_G0909_v5.md#real-tail) | Earlier unrestricted count of real exterior pairs, for comparison. |
| [Finding](#finding) | [Real-root row estimates](../../claims/Yin_C_G0909_v5.md#real-rows) | Previously reviewed short-interval joint estimate and truncation rechecked for the present rows. |
