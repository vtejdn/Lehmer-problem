---
author: Yin
---

# Near-full ternary multiples, dyadic cyclotomic perturbations and multi-root sign control

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Candidate combinatorial-arithmetic mechanism (staged as proposed while Task Yin_T_G0001 remains paused) extending the o(n*mu)-omission ternary-multiple theorem C990v11 from single real exterior roots to general shrinking strict records and testing 2-adic / resultant rigidity of ultra-sparse hole perturbations of (X^n-1)/(X-1). |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | First-priority combinatorial-arithmetic candidate under S1 upon human resumption of Yin_T_G0001; activate only when Yin_T_G0001 is resumed. |
| parent | [Algebraic entropy and power-sum route](Yin_S_G0001.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Disjoint representations of the same sum of powers](Yin_S_G0067.md#signs) | Builds directly on C990v11 (exponentially many ternary multiples of P(X)(X-1) with at most (2+o(1))*n*mu/log(1/mu) zero coefficients on Salem records) to target multi-root coverage and 2-adic cyclotomic perturbation obstructions. |

<a id="mechanism"></a>
## Breakthrough Target and Mechanism

On any hypothetical shrinking sequence of Salem records \(P\in\mathbb Z[X]\) of logarithmic Mahler measure \(\mu\to 0^+\), [C990v11](../claims/Yin_C_G0990_v11.md#statement) proves that every sufficiently long exponent window \([0,n)\) carries at least \(\exp(n\log 2-(1+o(1))n\mu)\) multiples \(F(X)\in\{-1,0,1\}[X]\) of \(P(X)(X-1)\) of degree below \(n\) having at most
\[
  h \le (2+o(1))\frac{n\mu}{\log(1/\mu)} = o(n\mu)
\]
zero coefficients, strictly beating the \(O(n\mu)\) hole bound available for generic real weights.
Every such multiple satisfies the exact mod-\(2\) decomposition
\[
  F(X) \equiv \frac{X^n-1}{X-1} - H(X) \pmod 2,
\]
where \(H(X)=\sum_{j\in Z(F)} X^j\) is an ultra-sparse polynomial supported on only \(h=o(n\mu)\) hole exponents \(Z(F)\subset [0,n)\).
This route pursues a two-part contradiction against \(\mu\to 0^+\):
1. Extend the \(o(n\mu)\)-hole ternary-multiple supply from a single real exterior root to arbitrary [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) with multiple expanding conjugate pairs by multi-root block sign-reversal control.
2. Prove an arithmetic upper obstruction (via \(2\)-adic cyclotomic divisibility, Witt/Frobenius congruences, or pairwise elimination among the \(\exp(n\log 2-(1+o(1))n\mu)\) distinct near-full multiples on the same window) forbidding so many ultra-sparse perturbations of \((X^n-1)/(X-1)\) from lying in the principal ideal \(P(X)(X-1)\mathbb Z[X]\).

<a id="obstruction"></a>
## Central Obstruction and Key Open Points

1. **Multi-root expanding conjugate control.**
   In [C990v11](../claims/Yin_C_G0990_v11.md#finite), one sign flip per block corrects the drift of a single real root \(\alpha>1\), whereas naive coordinatewise correction of \(r\) expanding conjugates costs exponentially or linearly in \(r\), degrading \(o(n\mu)\) back to \(\Omega(n\mu)\) when \(r\to\infty\).
2. **Missing arithmetic upper bound against near-full \(\{-1,0,1\}\) multiples.**
   Even on Salem records where \(h\le (2+o(1))n\mu/\log(1/\mu)\) is already unconditionally proved, we do not yet have an opposing arithmetic theorem showing that \(P(X)(X-1)\mid F(X)\) is incompatible with \(\exp(n\log 2-(1+o(1))n\mu)\) choices of \(h\)-hole \(\pm 1\) polynomials; exact zero omissions (\(h=0\), pure \(\{\pm 1\}\) multiples) are not yet forced.
3. **Avoidance of real-weight relaxation.**
   As shown by the [congruence and arbitrary-weight comparisons](../claims/Yin_C_G0990_v10.md#limits), any counting upper bound that ignores the algebraic power-relation \(P(\alpha)=0\) in \(\mathbb Z[X]\) cannot refute the existence of these near-full multiples; the opposing obstruction must genuinely exploit mod-\(2\) / \(2\)-adic divisibility by \(P(X)\) or feed a coprime pencil in [S68](Yin_S_G0068.md#mechanism).

<a id="next-step"></a>
## Next Discriminating Step and Decision Conditions

1. **Test the arithmetic upper obstruction on Salem records first (downstream-barrier gate).**
   Because \(h\le (2+o(1))n\mu/\log(1/\mu)\) is already proved for Salem records in [C990v11](../claims/Yin_C_G0990_v11.md#statement), test first whether \(P(X)(X-1)\mid F(X)\) over \(\mathbb Z[X]\) imposes an incompatible \(2\)-adic, resultant, or short-difference constraint on \(\exp(n\log 2-(1+o(1))n\mu)\) polynomials of the form \(F\equiv (X^n-1)/(X-1)-H\pmod 2\) with \(|Z(F)|=h=o(n\mu)\), or whether two such multiples \(F_1,F_2\) with controlled hole sets generate a small-measure pencil input for [S68](Yin_S_G0068.md#next-step).
   Do not invest multiple rounds in multi-root coverage unless an arithmetic obstruction at \(h=o(n\mu)\) (or a reduction to \(h=0\) where a known cyclotomic/2-adic obstruction applies) is identified on Salem records.
2. **Bounded probe of grouped multi-root block sign control.**
   In parallel at low cost, test whether partitioning expanding roots \(\{\alpha_j: |\alpha_j|>1\}\) into angular sectors on blocks of length \(L\) allows \(O(k)\) sign changes in an \(L\)-block to contract the simultaneous drift of \(k\) nearby conjugates at total hole density \(o(\mu)\).
   If angular crowding still forces \(\Omega(n\mu)\) holes on non-Salem shrinking records, restrict the near-full multiple mechanism to bounded-exterior-count regimes and redirect general-record effort to [S68](Yin_S_G0068.md#route).

<a id="evidence"></a>
## Evidence Pointers

- Near-full ternary multiples with \(h\le (2+o(1))n\mu/\log(1/\mu)\) holes on Salem records and multi-conjugate cost barrier: [C990v11](../claims/Yin_C_G0990_v11.md#statement), [C990v11 finite conjugates](../claims/Yin_C_G0990_v11.md#finite).
- Exact prescribed-length disjoint power-sum rates and rank-block coverage near full occupancy: [C990v8](../claims/Yin_C_G0990_v8.md#statement), [C990v9](../claims/Yin_C_G0990_v9.md#statement), [C990v10](../claims/Yin_C_G0990_v10.md#statement), [C990v10 limits](../claims/Yin_C_G0990_v10.md#limits), using [Ope26ad-U001](../audits/literature/Ope26ad/Yin_U001.md#ope26ad-u001).
- Short bounded-integer recurrence-solution equivalence and arbitrary-denominator quotient energy lower bound: [C986v5](../claims/Yin_C_G0986_v5.md#statement), [C986v39](../claims/Yin_C_G0986_v39.md#statement) in [S62](Yin_S_G0062.md#route).
