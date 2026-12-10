---
author: Yin
---

# A single cyclotomic layer in the angular traces of a type IV representation

<a id="frequency"></a>
## A trace identity for each of the two inputs

Let \(R\) be the minimum of a Salem output in a monic McKee–Smyth type IV representation with inputs \(P,Q\) and cleared polynomial \(F=2(X-1)P-(X+1)Q\).
Choose \(I=P\) or \(I=Q\), let \(H\) be the minimum of its exterior root \(r>1\), and write \(k=\deg H\).
As in the [type IV angular comparison](Yin_C_G0914_v5.md#transfer), write \(F=C_F R,\ I=C_I H\) and express the ratio in two ways,
\[
 C=C_I/C_F=\prod_{m\ge1}(X^m-1)^{b_m}=\prod_{m\ge1}\Phi_m(X)^{c_m}.
\]
Both lists of integer exponents have finite support and may have either sign.
For a polynomial \(B\) with nonzero roots let \(s_n(B)=\sum_\beta(\beta/|\beta|)^n\) over all root occurrences, and use subtraction for a ratio.
Fix a prime \(p\) and set \(\Delta_n(B)=s_{pn}(B)-s_n(B)\) for \(n\ge1\).
If \(n=p^{e-1}m\), \(p\nmid m\), then
\[
 \left|\Delta_n(R)-\Delta_n(H)-p^e\sum_{h\mid m}h b_{p^e h}\right|
                      \le C_0(p+1)n                                  \tag{1}
\]
for an absolute \(C_0\), for each input with its own cofactor ratio.
Indeed the nonzero \(n\)-th Fourier coefficient of the difference of centered angular primitives under powering has modulus \(|\Delta_n|/(2\pi n)\), and its complex sign convention is common to all three lists.
Apply the supremum estimate for \(D_p(R)-D_p(H)-D_p(C)\) in the cited comparison.
The \(n\)-th power sum of the complete order-\(v\) grid is \(v{\bf1}_{v\mid n}\).
In \(\Delta_n(C)\) the only surviving indices divide \(pn\) without dividing \(n\), precisely the \(p^eh\) with \(h\mid m\), proving (1).

One can express the same trace using actual primitive orders.
Put \(\mathfrak c_u(m)=\sum_{\operatorname{ord}z=u}z^m\) and \(M_e=\sum_{p\nmid u}\varphi(p^eu)|c_{p^eu}|\) for \(e\ge1\).
Then
\[
 \Delta_n(C)=p^e\sum_{p\nmid u}(c_{p^eu}-c_{p^{e+1}u})\mathfrak c_u(m),
 \qquad
 |\Delta_n(C)|\le\frac{p}{p-1}\bigl(M_e+M_{e+1}/p\bigr).             \tag{2}
\]
Multiplicativity of the primitive-root sum follows by separating coprime root orders, and multiplication of the exponent by \(p\) permutes the primitive \(u\)-th roots for \(p\nmid u\).
For \(s\ge1\) the sum at order \(p^s\) is \(p^s{\bf1}_{p^s\mid n}-p^{s-1}{\bf1}_{p^{s-1}\mid n}\).
Its change from \(n\) to \(pn\) is \(p^e\) at \(s=e\), \(-p^e\) at \(s=e+1\), and zero elsewhere.
Since \(|\mathfrak c_u(m)|\le\varphi(u)\), this proves (2).

<a id="input"></a>
## A lower bound paid by the irreducible input or one divisor sum

Suppose \(R=P_{0,[a]}\) is the full power polynomial of the minimum \(P_0\) of a Salem seed, so it is the minimum of its \(a\)-th power.
Put \(J=1+v_p(a)\), \(L=p^J\), and \(\mu=m(R)\).
The same statements apply whenever \(R\) is such a full power of a reciprocal unit minimum with all powers preserving degree.
Indeed if a positive power is Salem under this assumption, the seed has exactly one exterior conjugate, since all conjugates give distinct powered values.
This conjugate must be real by complex conjugation and can have either sign, while the exterior conjugate of \(R\) is positive.
Only the single positive exterior occurrence in the powered list is needed below.

For \(T_n=e^{pn\mu}+e^{-pn\mu}-e^{n\mu}-e^{-n\mu}\), the [trace congruence before radial projection](Yin_C_G0917_v3.md#trace) gives
\[
 |\Delta_n(R)|\ \ge\ \operatorname{dist}\bigl(T_n,Lp^{v_p(n)}\mathbb Z\bigr). \tag{3}
\]
Indeed \(T_n\) is the exact difference of the radial contributions of the two positive real conjugates.
The integral trace difference lies in the indicated lattice by the coefficient congruence at \(an\).
The two positive real conjugates of \(H\) cancel in its own projected trace difference.
Writing \(K_H=k(\log(2k)+\log r)\), one has
\[
  |\Delta_n(H)|\le 2(k-2),\qquad
  |\Delta_n(H)|\ll\sqrt{pnK_H},\qquad
  |\Delta_n(H)|\le2\pi n\,w_p(H).                                    \tag{4}
\]
For the second bound let \(z_b\) be the power sum at \(b\) of the \(k-2\) compact conjugates.
The [input discriminant estimate at smoothing radius \(e^{-1/k}\)](Yin_C_G0914_v5.md#input-degrees) yields \(\sum_{b\le k}|z_b|^2/b\ll K_H\), and hence \(|z_b|\ll\sqrt{bK_H}\) there.
For \(b>k\) the same bound follows from \(|z_b|\le k-2\).
Apply this at \(b=n,pn\).
The last inequality in (4) follows by integrating the \(2\pi n\)-Lipschitz function \(x\mapsto e^{2\pi i n x}\) along an optimal matching in turns.

Fix \(0<u<v\) and assume \(u<\mu<v\).
For \(J\) sufficiently large in terms of \(p,u,v\), choose
\[
         n_*=\left\lfloor\frac{\log(L/2)}{p\mu}\right\rfloor,
          \qquad e_*=1+v_p(n_*),\qquad m_*=n_*/p^{e_*-1}.
\]
Then \(n_*\asymp_{p,u,v}J\), and the [single positive exterior root estimate](Yin_C_G0917_v3.md#salem) gives \(|\Delta_{n_*}(R)|\ge e^{-pv}L/4\).
Combining (1), (3) and (4) absorbs the \(O_p(J)\) error and yields
\[
                2(k-2)+p^{e_*}\left|\sum_{h\mid m_*}h b_{p^{e_*}h}\right|
                      \gg_{p,u,v} L .                                \tag{5}
\]
If this single weighted divisor sum, including its factor \(p^{e_*}\), is \(o(L)\) along a sequence with \(J\to\infty\), then that input satisfies
\[
 k\gg_{p,u,v}L,\qquad
 K_H\gg_{p,u,v} L^2/J,\qquad
 w_p(H)\gg_{p,u,v}L/J.                                                \tag{6}
\]
For \(r\) bounded, (6) gives \(k\gg_{p,u,v,r_{\max}}L^2/J^2\), by splitting at \(k=L^2\) and using \(\log(2k)=O_p(J)\) below that point.
Conversely \(k=o(L)\) requires \(M_{e_*}+M_{e_*+1}/p\gg_{p,u,v}L\) by (2).
These statements hold for each input separately, at the same \(n_*\).

There is a quadratic constraint on the degrees of the actual cyclotomic factors in these two specified primitive-order layers.
For \(M=M_{e_*}+M_{e_*+1}\), one has
\[
                       K_H+M\log(2+M)\gg_{p,u,v}L^2/J.                \tag{7}
\]
If \(k=o(L)\), the second summand alone has that lower bound and \(M\gg_{p,u,v}L^2/J^2\).
If \(r\) is bounded, at least one of \(k,M\) is \(\gg_{p,u,v,r_{\max}}L^2/J^2\).

To prove this, the input circle roots are simple, and the [semicircle pairing](Yin_C_G0901_v575.md#circle) leaves at most seven units of degree of the complete output \(F\) in excess of the number of distinct roots.
Every cyclotomic multiplicity in \(C_I\) is therefore at most one and every such multiplicity in \(C_F\) at most eight.
In particular \(|c_v|\le8\).
At \(n=p^{e-1}m\) expression (2) permits replacing \(C\) by its signed product over orders with \(p\)-adic valuation \(e,e+1\).
With \(M=M_e+M_{e+1}\), split the positive and negative multiplicities of this product into their eight successive levels.
This writes its power sum as a signed sum of those of at most sixteen squarefree cyclotomic products of combined degree \(M\).
For one such nonconstant product of degree \(D\), let \(z_b\) denote its power sum.
Its distinct unit-circle roots have discriminant a nonzero integer.
At radius \(\rho=e^{-1/D}\), the expansion of \(-\log|1-\rho z\bar w|\) yields \(\sum_{b\ge1}\rho^b |z_b|^2/b\) after summation over ordered root pairs.
The diagonal is \(O(D\log(2D))\), and off the diagonal \(|1-\rho z\bar w|^2\ge\rho|z-w|^2\) gives \(O(D)\) in addition to the nonpositive negative log discriminant.
For \(b\le D\) it follows that \(|z_b|\ll\sqrt{bD\log(2D)}\), and for \(b>D\) use \(|z_b|\le D\).
Summing the bounds at \(n,pn\) over the at most sixteen factors gives
\[
                       |\Delta_n(C)|\ll\sqrt{pn M\log(2+M)}.
\]
The bound is zero for \(M=0\).
Combine it with (1) and (4) at \(n_*\), square and use \(n_*\asymp_{p,u,v}J\) to get (7).
When \(k=o(L)\) use the trivial bound on \(\Delta_{n_*}(H)\) before squaring, and split at \(M=L^2\) to remove the logarithm.
When \(r\) is bounded, the same split for both \(k,M\) proves the last assertion.

<a id="several"></a>
## Many prescribed layers and an isolated grid exponent

Still assume \(u<\mu<v\).
Fix \(0<\eta<1\) and take \(J\) sufficiently large.
For each \(e\ge1\) with \(2v p^e\le(\eta/4)\log L\), take the largest positive integer \(n_e\le\log(L/2)/(p\mu)\) with \(v_p(n_e)=e-1\).
It lies within \(2p^{e-1}\) of the upper endpoint, since in the sequence of positive integers coprime to \(p\) the gaps are at most two.
The displayed condition ensures such a positive \(n_e\) exists for large \(J\).
In particular \(n_e\ll_{p,u}J\) and
\[
                L^{1-\eta/4}/2\ \le e^{pn_e\mu}\le L/2 .
\]
Writing \(x=e^{pn_e\mu}\), one has \(x-x^{1/p}-1\le T_{n_e}\le x\).
Thus \(T_{n_e}\gg L^{1-\eta/4}\) and \(T_{n_e}\le L/2\), so it equals its distance to the lattice in (3).
If \(k\le L^{1-\eta}\), equations (1) and (2) imply simultaneously at all these layers that
\[
 p^e\left|\sum_{h\mid n_e/p^{e-1}}h b_{p^e h}\right|
      \gg_{p,u,v,\eta} L^{1-\eta/4},\qquad
             M_e+M_{e+1}/p\gg_{p,u,v,\eta} L^{1-\eta/4}.             \tag{8}
\]
The number of available layers is \(\log_p J+O_{p,v,\eta}(1)\).
Taking alternate \(e\)'s gives disjoint pairs of primitive-order layers in (8).
The bounds concern the actual signed multiplicity differences for the chosen input.
The same squarefree discriminant bound used in (7) strengthens this to
\((M_e+M_{e+1})\log(2+M_e+M_{e+1})\gg_{p,u,v,\eta} L^{2-\eta/2}/J\) at each of these layers.

There is also a pure power frequency at which only one signed grid exponent occurs.
Choose \(n\) to be the largest power of \(p\), including \(1\), satisfying \(e^{pn\mu}\le Ln/2\).
For large \(J\) such a power exists, and finiteness follows from exponential growth.
One has \(n\asymp_{p,u,v}J\).
Indeed the largest power of \(p\) below \(\log(L/2)/(pv)\) is an admissible lower comparison, while \(pn u\le\log L+\log n\) bounds \(n\) above by \(O_{p,u}(J)\).
The failure of the defining inequality at \(pn\) gives \(e^{pn\mu}>(Lpn/2)^{1/p}\).
Now \(Lp^{v_p(n)}=Ln\), so (3) and \(e^{pn\mu}\le Ln/2\) imply \(|\Delta_n(R)|\gg_{p,u,v}(LJ)^{1/p}\).
Since \(n\) is a power of \(p\), (1) has cofactor contribution \(pn\,b_{pn}\).
Consequently, for each input,
\[
                    2(k-2)+pn\,|b_{pn}|\gg_{p,u,v}(LJ)^{1/p}.         \tag{9}
\]
If \(k=o((LJ)^{1/p})\), then the individual exponent satisfies \(|b_{pn}|\gg_{p,u,v} L^{1/p}/J^{1-1/p}\).
The choice of \(n\) in (9) can differ from the choice in (5).

<a id="isolated"></a>
## Isolating one grid exponent at the largest trace scale

The common trace modulus for frequencies in one layer permits a stronger conclusion even when the frequency has several prime factors.
Write \(n=p^{e-1}m\), \(p\nmid m\), and \(d(m)=\#\{h:h\mid m\}\).
At the explicit \(n=n_*\) above, for all sufficiently large \(J\),
\[
                  2(k-2)d(m)+pn\,|b_{pn}|\gg_{p,u,v}L.              \tag{10}
\]
In particular if \(k\le L^{1-\eta}\) for fixed \(0<\eta<1\), then \(|b_{p n_*}|\gg_{p,u,v,\eta} L/J\).
For the same small-input hypothesis, at *every* \(n_e\) selected in (8) one has
\[
                 |b_{p n_e}|\gg_{p,u,v,\eta}L^{1-\eta/4}/J.          \tag{11}
\]
These indices belong to distinct prescribed valuation layers.

To see this put \(n_h=p^{e-1}h\) for \(h\mid m\) and let \(\mu_{\rm M}\) be the Möbius function.
The signed sum \(\sum_{h\mid m}\mu_{\rm M}(m/h)\Delta_{n_h}(C)\) is exactly \(p^e m b_{p^em}=pn b_{pn}\) by inversion of the grid formula in (1).
For \(R\), the corresponding signed sum differs from \(-\sum_{h\mid m}\mu_{\rm M}(m/h)T_{n_h}\) by an integer multiple of \(L p^{e-1}\), since all \(n_h\) have the same \(p\)-adic valuation.
This congruence uses the integral traces themselves before taking absolute values in (3).
Every proper divisor \(h<m\) gives \(n_h\le n/2\), hence \(0\le T_{n_h}\le e^{pn\mu/2}\).
The distance of the signed radial sum to that lattice is therefore at least
\(\operatorname{dist}(T_n,Lp^{e-1}\mathbb Z)-d(m)e^{pn\mu/2}\) by the triangle inequality for distance to a closed set.
Here \(n_*,n_e\ll_{p,u}J\), so \(d(m)\le m\ll_{p,u}J\) and \(d(m)e^{pn\mu/2}=O_{p,u}(J\sqrt L)\).
This is negligible compared to \(L\) at \(n_*\), and to \(L^{1-\eta/4}\) at every \(n_e\).

The signed sum of the input traces has modulus at most \(2(k-2)d(m)\) by (4).
The errors of (1) add to \(O_p(\sum_{h\mid m}n_h)=O_p(n(1+\log m))\), using \(\sum_{h\mid m}h/m\le\sum_{j\le m}1/j\).
These bounds prove (10).
At the \(n_e\), \(d(m)L^{1-\eta}=O_{p,u}(J L^{1-\eta})=o(L^{1-\eta/4})\), which proves (11).
Thus the conclusion identifies particular signed grid exponents even when sums within a layer can cancel.

<a id="seeds"></a>
## Scope for sequences of Salem seeds

For a hypothetical sequence of positive Salem seeds of logarithmic measure \(\varepsilon\to0\), the [divisible exponent in a prescribed interval](Yin_C_G0917_v3.md#interval) gives \(a\) with \(u<a\varepsilon<v\), \(L\asymp_{p,u,v}\varepsilon^{-1}\) and \(J\asymp_{p,u,v}\log(1/\varepsilon)\).
Each positive power preserves the Salem degree because the exterior conjugate is unique at its modulus, and raising to \(a\) preserves the circle conjugates, with no torsion among them.
For every type IV representation of that powered output, (5) forces one input degree or the indicated single-layer divisor sum to be of order at least \(1/\varepsilon\), for each of the two inputs separately.
If the sum is \(o(1/\varepsilon)\) and \(r\) stays bounded, the degree is at least a constant times \(\varepsilon^{-2}/\log^2(1/\varepsilon)\).
If \(k=o(1/\varepsilon)\), (7) forces total cyclotomic degree at least a constant times \(\varepsilon^{-2}/\log^2(1/\varepsilon)\) in the two identified primitive-order layers of the signed ratio.
If \(k\le L^{1-\eta}\) for some fixed \(0<\eta<1\), (10) forces \(|b_{p n_*}|\gg_{p,u,v,\eta}\varepsilon^{-1}/\log(1/\varepsilon)\), together with the simultaneous restrictions (11).
If an input has \(k=o((\varepsilon^{-1}\log(1/\varepsilon))^{1/p})\), (9) forces an individual grid exponent of magnitude at least a constant times \(\varepsilon^{-1/p}/(\log(1/\varepsilon))^{1-1/p}\).
These consequences require a type IV representation of the actual powered output.
In particular one may fix the interval with \(e^v<1+\epsilon_0\), where \(\epsilon_0>0\) is the [gap for the first three types](Yin_C_G0901_v575.md#statement).
Then every such powered Salem number has a representation and every representation is type IV, so the restrictions apply to every witness without a choice of type.
For an arbitrary positive measure interval the existence of a type IV representation does not follow from the seed being Salem.

## Assessment history

### Decision single-cyclotomic-layer

| Field | Value |
| --- | --- |
| date | 2026-12-10T11:39 |
| status | proved |
| reason | At the detected frequencies the power traces confine the cyclotomic contribution to two neighboring primitive-order layers, with the stated alternatives for each input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact grid and primitive-order layers](#frequency) | Exact grid and primitive-order layers. |
| argument | [Input degree or layer mass at the selected frequency](#input) | Input degree or layer mass at the selected frequency. |
| argument | [Simultaneous frequencies and a pure prime power](#several) | Simultaneous frequencies and a pure prime power. |
| argument | [Individual grid exponents by Möbius inversion](#isolated) | Individual grid exponents by Möbius inversion. |
| argument | [Scope on Salem power windows](#seeds) | Scope on Salem power windows. |
| dependency | [Bounded angular discrepancy of full polynomials](Yin_C_G0914_v5.md#transfer) | Bounded angular discrepancy of full polynomials. |
| dependency | [Discriminant bounds for compact input traces](Yin_C_G0914_v5.md#input-degrees) | Discriminant bounds for compact input traces. |
| dependency | [Trace frequency for one expanding root](Yin_C_G0917_v3.md#salem) | Trace frequency for one expanding root. |
| dependency | [Root multiplicities of the cleared output](Yin_C_G0901_v575.md#circle) | Root multiplicities of the cleared output. |
| dependency | [Type restriction near one](Yin_C_G0901_v575.md#statement) | Type restriction near one. |
| review | [Independent review](../audits/reviews/Yin_R_G1160_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-single-cyclotomic-layer)
