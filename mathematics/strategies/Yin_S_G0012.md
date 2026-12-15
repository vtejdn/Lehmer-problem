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
| priority | Couple S14 and S15 strictly on single-lift probe matrices of observation rank at least d/2 built from an intrinsic characteristic-zero functional identity, keeping S13 paused and suspending abstract multi-lift or invariance Witt-counting repetitions. |

2026-12-15.
Under the [macro-strategic convergence](Yin_S_G0001.md#adaptive-allocation), S12 keeps [S13](Yin_S_G0013.md#route) `paused` and suspends further general Witt-jet and minor-counting obstruction variants under added multi-lift, endomorphism or fiber-invariance hypotheses ([C928v11](../claims/Yin_C_G0928_v11.md#statement), [C928v20](../claims/Yin_C_G0928_v20.md#statement), [C928v22](../claims/Yin_C_G0928_v22.md#statement), [C928v23](../claims/Yin_C_G0928_v23.md#statement), [C928v24](../claims/Yin_C_G0928_v24.md#statement)).
Those results establish that because the [full powered coefficient probes](../claims/Yin_C_G0928_v2.md#probes) achieve their negative placewise height sum by sampling max-modulus coefficients at separate high powers without an algebraic functional equation linking the placewise slices, generic linear transports and multi-target Witt decoders hit rank and target-count ceilings ([C928v3](../claims/Yin_C_G0928_v3.md#rank), [C928v17](../claims/Yin_C_G0928_v17.md#probe), [C928v24](../claims/Yin_C_G0928_v24.md#statement)).
Continuation in [S14](Yin_S_G0014.md#route) and [S15](Yin_S_G0015.md#route) is therefore restricted to one joint discriminating test: construct single-lift characteristic-zero probe matrices of observation rank at least \(d/2\) ([C910v16](../claims/Yin_C_G0910_v16.md#statement)) carrying an intrinsic full-polynomial Frobenius or resultant identity across \(S^{(\infty)}\) and \(S^{(p)}\), verify that the constrained probes retain a uniform negative placewise height sum, and test whether that identity supplies single-lift mod-\(p_{\mathrm{cert}}\) slice separation without pulling in \(\Omega(d)\) independent Witt variables; otherwise pause S14 and S15.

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

For the direct substitution \(F=\mathbb Q(\alpha)\) with \(d=[F:\mathbb Q]\to\infty\), the [discriminant in Theorem A of Ope26m](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001) already exceeds \(h(\alpha)=\mu/d\) by the Minkowski lower bound.
This term uses the field discriminant.
The [polynomial discriminant of C219 v10](../claims/Yin_C_G0219_v10.md#bound) includes the square of the index of the power basis and gives no such logarithmic growth assertion for the field.
The degree cap can also enter the constant and exceptional set.

**The rational-base placed-tensor bypass.**
Every coefficient of \(P(z)\in\mathbb Z[z]\), every power-sum trace \(T_n\in\mathbb Z\), and every Frobenius quotient \(Q_p(z)\in\mathbb Z[z]\) already lives over the fixed rational base \(\mathbb Q\) (embedded as fixed scalars into \(K=\mathbb Q(i)\) when invoking Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001), where no field-discriminant penalty enters).
Placing tensor legs at three or four noncollinear points \(S\subset\mathbb R^2\) replaces matrix rank by Strassen--Bryant--Tupper geometric spectral functionals \(H\) ([Str88](../literature/references.bib), [BT14](../literature/references.bib), [Ope26i](../audits/literature/Ope26i/readme.md)), which are nonincreasing under single-point local linear maps, value a \(q\)-state index shared across \(S\) by half the convex-hull perimeter \(W(S)\ln q\) (strictly exceeding two-point wire length), and admit place-dependent decompositions \(X=E_v+Y_v\) glued across all places simultaneously ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.3).

**Conditional status of external inputs.**
The proofs of Lemma 9.2, Proposition 9.3 and Proposition 9.4 in [Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001) have been checked conditional on Theorem A.1 of [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001), while the internal proofs of Theorem 1.1 in [Ope26j-U001](../audits/literature/Ope26j/Yin_U001.md#ope26j-u001) and Theorem A.1 in [Ope26k-U001](../audits/literature/Ope26k/Yin_U001.md#ope26k-u001) remain uninspected external premises.
Under the [route-selection rule](../../framework/rules/strategies.md#choosing-and-revising-a-route), candidate exploration tests whether Lehmer tensors satisfy the required degree-uniform scaling and countermodel filters *before* investing in a full source audit of `Ope26j` and `Ope26k`.

<a id="branch-roles"></a>
## Reuse and branch roles

S12 coordinates the following three routes, which can also be tested together.

1. **[S13: Multi-point planar tensor functionals and two-error dyadic Frobenius rigidity](Yin_S_G0013.md#route)** *(standalone single-modulus / dyadic test).*
   The [fixed comparison](../ledger/Yin_L_G0465_v1.md#allocation) records the pause after testing compressed traces, two errors and upper bounds from sums of wire products.
   Revisit an upper bound outside that class or a target with extra shared factors.
2. **[S14: Placewise adelic tensor choice and multi-prime Frobenius quotient gluing](Yin_S_G0014.md#route)** *(all-place upper-bound glue).*
   Applies the placewise-choice inequality \(X_m=E_v+Y_v\) ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.3) over \(K=\mathbb Q(i)\) to a menu combining an archimedean small-\(\mu\) probe with multi-prime Frobenius probes \(S^{(p)}\) (\(p\in\mathcal P\)).
   The [two-prime choice from full powers](../claims/Yin_C_G0928_v2.md#statement) achieves the saving, with a sign reversal on a single prime denominator and loss of rank under cyclotomic padding.
   The [modified Hermite transport](../claims/Yin_C_G0928_v14.md#statement) separates slices under its packet assumptions.
   Actual recovery is a further requirement, with a [two-basis criterion](../claims/Yin_C_G0928_v15.md#statement) at a fixed mask.
3. **[S15: Dual-weight Witt-vector Frobenius jets and auxiliary residue-field decoding](Yin_S_G0015.md#route)** *(carry control and mod-\(p_{\mathrm{cert}}\) lower-bound decoder).*
   Applies dual-weight Witt-vector jets (\(\operatorname{wt}(\Delta_j)=p^j\), \(\operatorname{en}(\Delta_j)=j p^j\)) and residue-field functional approximation \(H_p(\overline X_m)=H(X_m)+o(1)\) as an auxiliary certificate prime \(p\to\infty\) ([Ope26l-U001](../audits/literature/Ope26l/Yin_U001.md#ope26l-u001), Proposition 9.4; [Ope26m-U001](../audits/literature/Ope26m/Yin_U001.md#ope26m-u001), Section 6) to window-compressed trace or cyclotomic-packet summaries of dimension \(f=O(1/\mu)\), seeking the multi-point GHZ index-locking lower bound \(H(X_m)\ge m H(U)+c\ln m-O(1)\) that contradicts S14's global upper bound.

<a id="calibration-gates"></a>
## Mandatory filters, parameter-choice order and continuation gates

On all three routes take the data in the following order.
\[
(P\in\mathbb Z[z],\ d,\ \mu=m(P))
\longrightarrow
\text{compressed tensor/probe family over }\mathbb Q\text{ of complexity controlled by }1/\mu
\longrightarrow
\text{auxiliary certificate prime }p_{\mathrm{cert}}\to\infty.
\]
Check the following points before undertaking a full external proof audit.
- **Filter 1 (One-prime-denominator rational pseudo-Salems).**
  Locate the precise entry or hypothesis that detects an input denominator, including arbitrarily high powers of a fixed prime as well as arbitrarily large primes.
  The [fixed-degree comparison](../claims/Yin_C_G0910_v16.md#statement) keeps the whole observed list for any rational linear projection of rank below half the degree.
  Test the subsequent nonlinear operations at those same values, including all reductions at later certificate primes.
  Check the [simultaneous resultant controls](../claims/Yin_C_G0910_v6.md#range) separately when the observations include long powers.
  A [single denominator](../claims/Yin_C_G0910_v15.md#statement) can preserve the required real product inequalities at every power and primitive order in that test.
  Individual algebraic-integral values at [orders up to an absolute constant times the square root of the degree](../claims/Yin_C_G0910_v15.md#detection) would detect the denominator.
- **Filter 2 (Reducible integer cyclotomic products):** verify that reducible products \(P_0\prod\Phi_{m_i}\in\mathbb Z[z]\) ([C147v27](../claims/Yin_C_G0147_v27.md#gaussian), [C147v125](../claims/Yin_C_G0147_v125.md#tests)) decouple into block-diagonal or degenerate probe components and fail the transitive index-locking lower bound.
- **Filter 3 (Ambient-degree cancellation):** confirm that neither the tensor entry-count factor \(\log D_Y\) in S13 nor the Witt variable dimension \(f\) in S15 introduces an uncompensated factor of \(d\) that overwhelms the fixed-\(\mu\) signal as \(d\to\infty\).
  The [dimension-independent obstruction for small excess](../claims/Yin_C_G0928_v17.md#statement) and the [symmetric power test](../claims/Yin_C_G0928_v13.md#packets) apply to the specified decoding identities.
  For larger fixed ratios the [label-height requirement](../claims/Yin_C_G0928_v19.md#height-convention) still depends on the dimensions.
  These are obstructions to the tested identities and parameter choices.
  No general degree loss after every allowed compression has been established.

Any subroute whose discriminating calculation fails Filter 3 after packet or trace compression must record the exact \(d\)-scaling obstruction in fixed ledger evidence and transition immediately to `paused`.
