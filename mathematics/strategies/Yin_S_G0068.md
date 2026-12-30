---
author: Yin
---

# Generating a third small-measure pencil line from a single shrinking record

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Candidate arithmetic supply mechanism (staged as proposed while Task Yin_T_G0001 remains paused) to generate a third non-proportional small-measure line in a coprime two-dimensional polynomial pencil from one hypothetical shrinking strict record, feeding the proved three-line Mahler-gap theorems C345v1036 and C978v8. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | First-priority arithmetic supply candidate under S4 upon human resumption of Yin_T_G0001; activate only when Yin_T_G0001 is resumed. |
| parent | [Arithmetic heights and three-line pencil route](Yin_S_G0004.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Small polynomials related by rotations over number fields](Yin_S_G0057.md#weights) | Separates the open single-record arithmetic supply of a third small-measure pencil direction after C345v1036 and C978v8 established the unrestricted three-line Mahler gap over bounded extensions of all roots of unity. |
| predecessor | [Successive scales in an integral three-term relation](Yin_S_G0054.md#pause) | Inherits the three-line supply obligation after cyclotomic power identities and type IV Salem interlacings were shown in C968v1 to v3 to leave an uncontrolled factor. |

<a id="mechanism"></a>
## Breakthrough Target and Mechanism

The [unrestricted rational three-line gap](../claims/Yin_C_G0345_v1036.md#statement) and its [extension over all roots of unity](../claims/Yin_C_G0978_v8.md#statement) prove that for every fixed relative degree \(D\ge 1\) there exists a positive threshold \(\epsilon_D>0\) such that no coprime two-dimensional polynomial pencil over a degree-\(D\) extension of \(\mathbb Q(\mu_\infty)\) can contain three pairwise non-proportional lines whose normalized logarithmic Mahler measures sum to less than \(\epsilon_D\) across embeddings, regardless of polynomial degrees or scalar contents.
On any hypothetical sequence of [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) \(P\in\mathbb Z[X]\) with \(0<\mu=m(P)\to 0\), [two small-measure lines](../claims/Yin_C_G0976_v2.md#records) are always trivially available, such as \(P(X)\) and \(X^b\) or two rotations \(P(X)\) and \(P(\zeta X)\).
The breakthrough target of this route is an algebraic or arithmetic operation using actual integer coefficients \(P\in\mathbb Z[X]\) that forces a **third** non-proportional small-measure line \(u A(X)+v B(X)\) of maximal embedding measure \(o(1)\) inside a coprime pencil \(\langle A,B\rangle\) derived from \(P\).
Unlike pure root-location arguments, which apply equally to real-coefficient polynomials \(P_{\mathbb R}\in\mathbb R[X]\) with \(m(P_{\mathbb R})\to 0^+\) where no uniform gap holds, the construction must consume \(\mathbb Z[X]\) integrality so that the resulting triple \(A,B,uA+vB\) avoids a common polynomial factor absorbing all nontorsion roots.

<a id="obstruction"></a>
## Central Obstruction and Key Open Points

1. **Two-line collapse on purely geometric rotations and interlacings.**
   Replacing \(X\) by \(\zeta X\) produces arbitrarily many small-measure polynomials \(P(\zeta^j X)\), yet linear dependence of three rotations requires the support of \(P\) or of a small-measure multiple \(F=QP\) to collapse into two residue classes or a low-rank union of cosets, which [costs bounded positive measure](../claims/Yin_C_G0979_v3.md#rotations) or reduces to [rigid initial models](../claims/Yin_C_G0979_v5.md#statement).
   Similarly, classical cyclotomic identities and type IV Salem interlacings leave at least one line of measure bounded below or require an unproved shifted identity constrained by [strict congruences](../claims/Yin_C_G0968_v3.md#statement).
2. **Unbounded relative field degree.**
   Taking conjugates over the splitting field of \(P\) yields many small lines, but [the unit linear example](../claims/Yin_C_G0978_v8.md#scope) shows that the three-line gap fails when the relative degree over \(\mathbb Q(\mu_\infty)\) is unbounded.
   Any candidate pencil must keep its coefficients and the ratio \((u:v)\) inside an extension of \(\mathbb Q(\mu_\infty)\) of fixed relative degree \(D\).
3. **Coprimality after content and common-factor reduction.**
   Dividing \(A(X),B(X),C(X)\) by \(\gcd(A,B)\) cannot erase all nontorsion factors if the three-line contradiction is to exclude positive \(m(P)\), unless exact vanishing \(m(A/\gcd)=m(B/\gcd)=m(C/\gcd)=0\) itself forces an impossible cyclotomic factorization of \(P\).

<a id="next-step"></a>
## Next Discriminating Step and Decision Conditions

1. **Frobenius and small-prime parity pencils.**
   For fixed small primes \(p\in\{2,3\}\), test decompositions connected with the congruence \(P(X)^p\equiv P(X^p)\pmod p\), writing \(P(X)^p-P(X^p)=p R_p(X)\), and test phase splittings of short small-measure multiples \(F=QP\).
   Determine on explicit low-measure Salem polynomials and synthetic shrinking models whether any linear combination in a bounded-degree extension of \(\mathbb Q(\mu_\infty)\) yields a third line of measure \(O(\mu)\) after dividing out \(\gcd\), or prove a general lower bound showing that \(m(R_p)\ge c_p>0\) uniformly along shrinking records.
2. **Pencils spanned by two independent short small-measure multiples.**
   Couple the [short bounded-coefficient recurrence lattice](Yin_S_G0062.md#generators) and [near-full ternary multiples](Yin_S_G0069.md#mechanism) to select two coprime cofactors \(Q_1,Q_2\) with \(m(Q_1 P)+m(Q_2 P)=o(1)\) whose difference or cyclotomic twist \(Q_1(X)P(X)-\zeta Q_2(X)P(X)=P(X)(Q_1(X)-\zeta Q_2(X))\) admits a nontrivial factorization or rational pullback where a reduced pencil retains three small lines; check directly whether dividing by \(P(X)\) collapses the reduced triple to cyclotomic measures without contradicting \(m(P)>0\).
3. **Bounded `agent-S` falsification and search.**
   Before multi-round analytical work on any candidate algebraic identity \((A(P),B(P),C(P))\), verify first that it fails on real perturbations \(P_{\mathbb R}\in\mathbb R[X]\) with \(m(P_{\mathbb R})\to 0^+\) precisely because integrality of \(P\) enters the measure bound on the third line.
   Curtail and pause the candidate immediately if either \(\gcd(A,B)\) absorbs \(P\) leaving only cyclotomic quotients with no contradiction, or the required field degree over \(\mathbb Q(\mu_\infty)\) grows with \(\deg P\).

<a id="evidence"></a>
## Evidence Pointers

- Unrestricted rational three-line Mahler-gap theorem after scalar content removal: [C345v1036](../claims/Yin_C_G0345_v1036.md#statement).
- Three-line Mahler-gap theorem over bounded-degree extensions of \(\mathbb Q(\mu_\infty)\) and unit counterexample at unbounded degree: [C978v8](../claims/Yin_C_G0978_v8.md#statement), [C978v8 scope](../claims/Yin_C_G0978_v8.md#scope).
- Two-line sufficiency on shrinking records and tower-degree ceiling for shrinking multiples: [C976v2](../claims/Yin_C_G0976_v2.md#records), [C976v12](../claims/Yin_C_G0976_v12.md#statement).
- Failure modes of cyclotomic power identities, type IV Salem interlacings and low-rank rotation padding: [C968v1](../claims/Yin_C_G0968_v1.md#powers), [C968v2](../claims/Yin_C_G0968_v2.md#statement), [C968v3](../claims/Yin_C_G0968_v3.md#statement), [C979v3](../claims/Yin_C_G0979_v3.md#rotations), [C979v5](../claims/Yin_C_G0979_v5.md#statement).
