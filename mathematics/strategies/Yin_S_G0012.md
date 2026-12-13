---
author: Yin
---
# Arithmetic tensor geometry, placewise adelic gluing and Witt-jet rigidity

<a id="tensor-witt-rigidity"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Develop a rational-base (`K = Q`) global arithmetic rigidity mechanism using planar placed-tensor spectral functionals, place-dependent adelic decompositions and dual-weight Witt-vector Frobenius jets without number-field discriminant loss. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Coordinate and gate substrategies S13, S14 and S15 on degree-scaling and double-countermodel calibration over Q, testing three-point half-perimeter tensor rigidity, placewise multi-prime Frobenius decompositions and bounded-variable Witt-jet equalizers before auditing external tensor-functional proofs or polishing constants. |

2026-12-13.
This root strategy is active under the [current G0001 decision](../tasks/Yin_T_G0001_v1.md#current-decision) and [macro-strategic portfolio](Yin_S_G0001.md#adaptive-allocation).
Whereas [S11](Yin_S_G0011.md#adelic-pluriform-rigidity) pursues a continuous differential-geometric and Arakelov potential-theoretic pairing over \(\operatorname{Spec}\mathbb Z[[z]]\) via planar \(L^{2/m}\) logarithmic pluriforms, S12 introduces an algebraic-combinatorial and spectral-complexity paradigm distilled from OpenAI's December 2026 arithmetic tensor geometry and \(abc\)/Vojta preprints ([Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001), [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001), [Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), [Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001)).

<a id="mechanism-and-obstacle"></a>
## Core mechanism, verified inputs and the degree-versus-discriminant obstacle

Classical determinant, resultant and Padé/Hankel approaches to Lehmer's problem suffer from two distinct structural bottlenecks when \(P\in\mathbb Z[z]\) is monic, reciprocal and irreducible of unbounded degree \(d\) with \(P(0)=\pm 1\) and small positive logarithmic Mahler measure \(\mu=m(P)\to 0\):
1. **Bipartite cut-rank blindness.**
   Scalar Hankel, Toeplitz, Padé and bipartite companion matrices place all row indices at one site and all column indices at a second site, measuring only two-point wire rank.
   In [S9](Yin_S_G0009.md#route), the exact 2-adic rational-approximation minimum rank ([C860v8](../claims/Yin_C_G0860_v8.md#statement)) has leading asymptotic scale smaller than the one-dimensional compact-cut slit capacity \(\ln\operatorname{cap}(K)\ge\mu^2/\ln d\) ([C855v6](../claims/Yin_C_G0855_v6.md#statement)), and in [S6](Yin_S_G0006.md#route) bipartite integral companion padding pays compulsory boundary and cover charges ([C75](../claims/Yin_C_G0075_v1.md#statement), [C520v2](../claims/Yin_C_G0520_v2.md#minimum-bipartite-padding-cost)).
2. **Scalar product-formula rigidity across primes.**
   At distinct primes \(p\in\mathcal P\), the Frobenius quotients \(Q_p(z)=(P(z^p)-P(z)^p)/p\in\mathbb Z[z]\) and trace differences \((T_{p^e n}-T_{p^{e-1}n})/p^e\in\mathbb Z\) ([C147v171](../claims/Yin_C_G0147_v171.md#bounds), [C147v195](../claims/Yin_C_G0147_v195.md#minimum), [C217v2](../claims/Yin_C_G0217_v2.md#statement)) supply local \(p\)-adic divisibility on prime-specific integral probes, while small \(\mu\) supplies archimedean smallness on a separate exterior-root or cyclotomic-comparison probe.
   Because the minimizing probe changes from place to place, the classical scalar product formula \(\sum_v\ln|N|_v=0\) does not apply, and forcing a characteristic-zero linear equalizer explodes coefficient heights.

At the same time, effective truncated Vojta ([Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001), Theorem A) **cannot** be invoked as a black box on a root \(\alpha\) over \(F=\mathbb Q(\alpha)\): its inequality carries the additive root-discriminant penalty \(d(F)=\frac{1}{d}\ln|\operatorname{disc} F|\) with coefficient \(1\), which remains near \(\ln d\) ([C219v10](../claims/Yin_C_G0219_v10.md#bound)) and overwhelms \(h(\alpha)=\mu/d\), alongside tower-type degree constants.

**The rational-base placed-tensor bypass.**
Every coefficient of \(P(z)\in\mathbb Z[z]\), every power-sum trace \(T_n\in\mathbb Z\), and every Frobenius quotient \(Q_p(z)\in\mathbb Z[z]\) already lives over the fixed rational base \(\mathbb Q\) (embedded as fixed scalars into \(K=\mathbb Q(i)\) when invoking Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001), where no field-discriminant penalty enters).
Placing tensor legs at three or four noncollinear points \(S\subset\mathbb R^2\) replaces matrix rank by Strassen--Bryant--Tupper geometric spectral functionals \(H\) ([Str88](../literature/references.bib), [BT14](../literature/references.bib), [Ope26i](../audits/literature/Ope26i/readme.md)), which are nonincreasing under single-point local linear maps, value a \(q\)-state index shared across \(S\) by half the convex-hull perimeter \(W(S)\ln q\) (strictly exceeding two-point wire length), and admit place-dependent decompositions \(X=E_v+Y_v\) glued across all places simultaneously ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.3).

**Conditional status of external inputs.**
The proofs of Lemma 9.2, Proposition 9.3 and Proposition 9.4 in [Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) have been checked conditional on Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001), while the internal proofs of Theorem 1.1 in [Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001) and Theorem A.1 in [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001) remain uninspected external premises.
Under the [route-selection rule](../../framework/rules/strategies.md#choosing-and-revising-a-route), candidate exploration tests whether Lehmer tensors satisfy the required degree-uniform scaling and countermodel filters *before* investing in a full source audit of `Ope26j` and `Ope26k`.

<a id="branch-roles"></a>
## Reuse and branch roles

S12 coordinates three independently selectable substrategies that test distinct mechanisms and can also compose into a single contradiction pipeline:

1. **[S13: Multi-point planar tensor functionals and two-error dyadic Frobenius rigidity](Yin_S_G0013.md#route)** *(standalone single-modulus / dyadic test).*
   Applies the two-error planar stability bound \(Y=Z+G+L\) (\(Z\in 2^{-b}\mathbb Z\), \(G\in 2^q\mathbb Z\), small \(\|L\|_F\); [Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001), Theorem 1.1) to three-point equilateral-triangle convolutional and Frobenius tensors built from \(P,P_{[2]},P_{[4]}\), testing whether \(\frac{3}{2}\log_2 r-\log_2 r=\frac{1}{2}\log_2 r\) half-perimeter rigidity overcomes [S9](Yin_S_G0009.md#route)'s bipartite cut-rank ceiling without requiring multi-prime adelic machinery.
2. **[S14: Placewise adelic tensor choice and multi-prime Frobenius quotient gluing](Yin_S_G0014.md#route)** *(all-place upper-bound glue).*
   Applies the placewise-choice inequality \(X_m=E_v+Y_v\) ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.3) over \(K=\mathbb Q(i)\) to a menu combining an archimedean small-\(\mu\) probe with multi-prime Frobenius probes \(S^{(p)}\) (\(p\in\mathcal P\)), overcoming [S6](Yin_S_G0006.md#route) and [S11](Yin_S_G0011.md#adelic-pluriform-rigidity)'s cross-prime gluing barrier and enforcing all-prime integrality against arbitrary prime denominators \(q\).
3. **[S15: Dual-weight Witt-vector Frobenius jets and auxiliary residue-field decoding](Yin_S_G0015.md#route)** *(carry control and mod-\(p_{\mathrm{cert}}\) lower-bound decoder).*
   Applies dual-weight Witt-vector jets (\(\operatorname{wt}(\Delta_j)=p^j\), \(\operatorname{en}(\Delta_j)=j p^j\)) and residue-field functional approximation \(H_p(\overline X_m)=H(X_m)+o(1)\) as an auxiliary certificate prime \(p\to\infty\) ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.4; [Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001), Section 6) to window-compressed trace or cyclotomic-packet summaries of dimension \(f=O(1/\mu)\), seeking the multi-point GHZ index-locking lower bound \(H(X_m)\ge m H(U)+c\ln m-O(1)\) that contradicts S14's global upper bound.

<a id="calibration-gates"></a>
## Mandatory filters, parameter-choice order and continuation gates

Across all three subroutes, parameters must obey a strict noncircular order:
\[
(P\in\mathbb Z[z],\ d,\ \mu=m(P))
\longrightarrow
\text{compressed tensor/probe family over }\mathbb Q\text{ of complexity controlled by }1/\mu
\longrightarrow
\text{auxiliary certificate prime }p_{\mathrm{cert}}\to\infty.
\]
Before opening multi-round derivations or full-paper external audits on any subroute, its candidate construction must pass three inexpensive discriminating checks:
- **Filter 1 (One-prime-denominator rational pseudo-Salems):** identify the exact hypothesis or placewise norm bound that fails on \(\mathbb Z[1/q][z]\) pseudo-Salem models ([C910v6](../claims/Yin_C_G0910_v6.md#range), [C916v5](../claims/Yin_C_G0916_v5.md#model)), distinguishing bounded odd denominators \(q\) (detected at fixed dyadic precision \(b\) in S13) from arbitrarily large prime denominators \(q\) (detected by non-archimedean integrality outside \(\Sigma\) in S14).
- **Filter 2 (Reducible integer cyclotomic products):** verify that reducible products \(P_0\prod\Phi_{m_i}\in\mathbb Z[z]\) ([C147v27](../claims/Yin_C_G0147_v27.md#gaussian), [C147v125](../claims/Yin_C_G0147_v125.md#tests)) decouple into block-diagonal or degenerate probe components and fail the transitive index-locking lower bound.
- **Filter 3 (Ambient-degree cancellation):** confirm that neither the tensor entry-count factor \(\log D_Y\) in S13 nor the Witt variable dimension \(f\) in S15 introduces an uncompensated factor of \(d\) that overwhelms the fixed-\(\mu\) signal as \(d\to\infty\).

Any subroute whose discriminating calculation fails Filter 3 after packet or trace compression must record the exact \(d\)-scaling obstruction in fixed ledger evidence and transition immediately to `paused`.
