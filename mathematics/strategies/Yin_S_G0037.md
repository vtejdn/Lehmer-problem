---
author: Yin
---
# Upper-bound invariants separating shrinking reciprocal units from fixed-measure controls

<a id="upper-bound-separation"></a>
## Task associations

| Task | Scope |
| --- | --- |
| [Unrestricted Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Construct an arithmetic upper bound on degree-preserving reciprocal integer units with total logarithmic Mahler measure tending to zero that separates them from fixed-measure binomial and Salem controls and opposes the proved lower-bound walls. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary active discovery and upper-bound front. Test prime-decoupled two-row modular collisions at power scale inverse to the measure, Chebyshev trace-subfield compression under uniform archimedean confinement, and a targeted agent-S search for an upper-bound functional separating shrinking reciprocal units from fixed-measure binomials and Salem controls. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Macro-strategic rebalancing in S1](Yin_S_G0001.md#adaptive-allocation) | Opened on 2026-12-28 UTC after C345v1016--v1017, C948v5, C933v178 and C147v284 isolated the shared missing-upper-construction barrier and showed that fixed-positive-measure binomial controls already attain the leading return-degree lower bounds. |

<a id="mechanisms"></a>
## Breakthrough Target and Mechanism

2026-12-28T03:26 UTC.
Across the strategy forest, proved lower-bound walls are already in place for rational return degrees ([C345v1016](../claims/Yin_C_G0345_v1016.md#statement), [C345v1017](../claims/Yin_C_G0345_v1017.md#statement)), prime-decoupled two-row modular collisions ([C948v5](../claims/Yin_C_G0948_v5.md#statement)), shift-Gram prediction determinants ([C933v178](../claims/Yin_C_G0933_v178.md#statement) in [S34](Yin_S_G0034.md#volumes)), and twisted rational-power short multiples ([C147v284](../claims/Yin_C_G0147_v284.md#comparison) in [S22](Yin_S_G0022.md#mechanism-and-duality)).
Closing the [Task](../tasks/Yin_T_G0001_v1.md#contract) by contradiction requires an opposing **arithmetic upper-bound construction** on hypothetical shrinking strict records \(P\in\mathbb Z[z]\) of even degree \(d=2g\) and positive total logarithmic Mahler measure \(\mu=m(P)\to 0\).

The [sharp binomial examples](../claims/Yin_C_G0345_v1017.md#sharp) \(Z^D-2\) (\(m=\log 2\)) show that any upper-bound mechanism capable of crossing the \(d/4\) return-degree floor or the \(l^{1+o(1)}\) modular ceiling must simultaneously use three hypotheses that hold on [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) and fail on fixed-measure controls:
1. **Exact unit reciprocity:** \(P(0)=1\) and \(z^d P(z^{-1})=P(z)\), so \(\alpha^{-1}\) is Galois conjugate to \(\alpha\) and every Dickson--Chebyshev power trace \(\theta_q=\alpha^q+\alpha^{-q}=\mathcal T_q(\theta_1)\) lies in the degree-\(g\) integral trace ring \(\mathbb Z[\theta_1]\), whereas \(2^{1/D}\) has non-unit norm and non-conjugate inverse.
2. **Uniform archimedean trace confinement at growing power scale:** choosing \(q\asymp 1/\mu\to\infty\) keeps the total exterior logarithmic budget \(q\mu=O(1)\), so all \(g\) real and complex-circle trace conjugates satisfy \(\sum_{r=1}^g \operatorname{arcosh}_+(|\theta_q^{(r)}|/2)\le q\mu=O(1)\) and \(\max_r |\theta_q^{(r)}|=O(1)\) simultaneously without degree normalization, whereas any fixed-positive-measure Salem or Pisot unit suffers exponential blow-up \(e^{q m(P)}\to\infty\) at \(q\asymp 1/\mu\).
3. **Global \(\mathbb Z[z]\)-integrality with full power-degree preservation:** \([\mathbb Q(\alpha^q):\mathbb Q]=d\) and \([\mathbb Q(\theta_q):\mathbb Q]=g\) hold at every integer \(q\ge 1\) ([C345v1010](../claims/Yin_C_G0345_v1010.md#images)), together with strict-record minimality \(m(Q)\ge\mu\) on lower-degree noncyclotomic integer polynomials.

Two concrete upper-bound mechanisms and one bounded `agent-S` discovery search are selected under this route:
- **Prime-decoupled two-row modular collisions at \(q\asymp 1/\mu\):** in [C948v5](../claims/Yin_C_G0948_v5.md#shifts) and [C345v1016, (6)](../claims/Yin_C_G0345_v1016.md#records), the polynomial \(A_p(Z)=U_p(Z^q)-Z^j V_p(Z^q)\) supported on \(S_l=\{iq,iq+j:0\le i\le l\}\) may depend on the prime \(p\) without a common global lift over \(\mathbb Z\).
  Taking \(q=\lfloor 1/\mu\rfloor\to\infty\) and \(l=o(d)\) with \(lq\gg d\) keeps \(q\mu\le 1=O(\log d)\) while allowing ambient degree \(lq+j\gg d\);
  test whether uniform \(O(1)\) confinement of \(\theta_q\) and Frobenius/Chebyshev reduction modulo primes \(p\) (or prime powers \(p^b\)) force \(\Delta_p\ge\delta>1/2\) or \(A_p\in(P,p^b)\) across a modulus product exceeding \(l^{1/(2\delta-1)+\varepsilon}\) or \(l^{1+\varepsilon}\).
- **Chebyshev trace-subfield compression on \(K^+=\mathbb Q(\theta_1)\):** test whether simultaneous \(O(1)\) archimedean bounds on all conjugates of \(\theta_q=\mathcal T_q(\theta_1)\) as \(q\asymp 1/\mu\to\infty\), combined with \(\mathbb Z[\theta_1]\)-integrality, force an upper bound either on the rational return degrees between \(\theta_q\) and lower traces \(\theta_j\) (pulling the induced return on \(\alpha^q\) below \(d/4\) in [C345v1017](../claims/Yin_C_G0345_v1017.md#records)) or on the shift-Gram prediction functional \(\gamma_s(P)\) below the \((1-o(1))k\log k\) floor of [C933v178](../claims/Yin_C_G0933_v178.md#statement).
- **Targeted `agent-S` upper-bound invariant search:** run a bounded `agent-S` exploration pinned strictly to finding an integral or determinant functional \(\Phi(P)\) with an explicit upper bound as \(\mu=m(P)\to 0\) on degree-preserving reciprocal units that fails on both \(Z^d-2\) and fixed-measure Salem units.

<a id="obstruction"></a>
## Central Obstruction and Key Open Points

- Classical pigeonhole and Siegel auxiliary constructions over \(\mathbb Z[z]\) pay an unavoidable archimedean coefficient-sum or dimension factor that loses either \(\log d\) or a factor of \(1/2\) in the exponent when clearing denominators across conjugates.
- Over \(\mathbb F_p\), the linear space of polynomials supported on \(S_l\) has dimension \(2(l+1)=o(d)\), so a generic degree-\(d\) polynomial has \(\Delta_p=O(l/d)=o(1)\);
  overcoming this dimension deficit requires arithmetic resonance between \(P\bmod p\), reciprocity, and \(q\mu=O(1)\) rather than linear-algebraic counting alone.
- Proposals that produce only another lower bound on degrees, heights, resultants or determinants without an opposing upper bound from \(\mu\to 0\) leave the central obstruction unmoved and are excluded from this route.

<a id="next-step"></a>
## Next Discriminating Step and Decision Conditions

1. **Test prime-decoupled two-row Frobenius and Chebyshev congruences against `C948v5`:** for \(q\asymp 1/\mu\) (including prime-power choices \(q=p^k\asymp 1/\mu\) and composite \(q\) with many small prime factors) and \(l=o(d)\) with \(lq\gg d\), check whether \(P\bmod p^b\) admits unit-coefficient two-row polynomials \(A_p\in(P,p^b)\) or \(\Delta_p>1/2\) whose product over primes violates \(Q\le l^{1+o(1)}\), testing any candidate upper bound immediately against fixed-measure Salem polynomials and \(Z^D-2\).
2. **Test Chebyshev trace-moment Hankel/Padé compression at \(q\asymp 1/\mu\):** determine whether \(\max_r |\theta_q^{(r)}|\le 2\cosh(q\mu)=O(1)\) on \(\mathbb Z[\theta_1]\) compresses the Hankel determinants or rational return degrees of \((\theta_j)_{1\le j<q}\) relative to \(\theta_q\) beyond what holds for fixed-measure Salem controls;
   if a real prediction upper bound emerges at length \(d+dk/2\) or \(H\), feed it directly into [S34](Yin_S_G0034.md#volumes).
3. **Run the bounded `agent-S` three-hypothesis separation search:** require every candidate returned by `agent-S` to specify the exact upper-bound quantity, verify where it uses unit reciprocity together with \(q\mu=O(1)\) and \(\mathbb Z[z]\)-integrality, and show which step breaks on \(Z^d-2\) and on fixed-measure Salem controls.
   Curtail and pause any sub-proposal whose upper estimate reduces to single-lift global gluing already blocked in [S12](Yin_S_G0012.md#route)/[S17](Yin_S_G0017.md#route) or loses the full \(d/2\) trace dimension before reaching the lower-bound threshold.

<a id="evidence"></a>
## Evidence Pointers

- Sharp multi-target return-degree count, sum lower bound and fixed-measure binomial equality controls: [C345v1016](../claims/Yin_C_G0345_v1016.md#statement) ([R2421](../audits/reviews/Yin_R_G2421_v1.md#finding)), [C345v1017](../claims/Yin_C_G0345_v1017.md#statement) ([R2422](../audits/reviews/Yin_R_G2422_v1.md#finding)).
- Prime-decoupled two-row modular product and partial-gcd ceiling \(Q\le l^{1+o(1)}\): [C948v5](../claims/Yin_C_G0948_v5.md#statement) ([R2418](../audits/reviews/Yin_R_G2418_v1.md#finding)), using [Che26c-U001](../audits/literature/Che26c/Yin_U001.md#multiplicity).
- Shift-Gram determinant and prime-power prediction lower bounds awaiting an opposing upper bound: [C933v178](../claims/Yin_C_G0933_v178.md#statement) in [S34](Yin_S_G0034.md#volumes).
- Twisted rational-power short-multiple criterion and missing residue-concentration upper bound: [C147v284](../claims/Yin_C_G0147_v284.md#comparison) in [S22](Yin_S_G0022.md#mechanism-and-duality).
