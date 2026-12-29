---
author: Yin
---

# The least measure of a product using every specified record

<a id="statement"></a>
## Multiplication of the degree costs

On 29 December 2026 UTC I continued the [relative projection test](../strategies/Yin_S_G0056.md#relative) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [bound in terms of the largest active degree](Yin_C_G0901_v103.md#statement) treats radicals with unrestricted support.
The [degree product for Mahler values](Yin_C_G0901_v159.md#statement) uses a particular choice of the factors and positive integer powers.
We give a product lower bound allowing arbitrary nonzero contributions from the conjugates of each specified record, including rational powers and roots of unity.
We also allow an arbitrary earlier contribution.

Write \(m(x)=(\deg x)h(x)\), with \(h\) the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), and \(u_D\) for the least positive logarithmic Mahler measure through degree \(D\) among nonzero integer polynomials.
Fix a ceiling \(M\ge\log 2\).
Use the [normal base \(K_{\le D}\) of C901 v87](Yin_C_G0901_v87.md#filtration) at this ceiling, namely the compositum \(F\) of the splitting fields of every \(z\) with \(0<m(z)\le M\) whose [torsion class product](Yin_C_G0345_v264.md#labels) has degree at most \(D\).
Take \(D\) sufficiently large in terms of \(M\).
Let \(a_1,\ldots,a_k\) be roots of [strict degree records](Yin_C_G0933_v35.md#records) of distinct degrees \(D<d_1<\cdots<d_k\), with \(k\ge1\).
Write \(\mu_i=m(a_i)\).
They are [reciprocal units with distinct multiplicative classes](Yin_C_G0901_v163.md#rows) among the conjugates.
Work modulo roots of unity and use additive notation for classes.
Let \(V_i\) be the rational span of all conjugates of \([a_i]\), and \(V_0\) the rational span of the classes of \(F^\times\).
Consider the set of numbers \(x\) satisfying
\[
       [x]=v_0+\cdots+v_k,\qquad
               0\ne v_i\in V_i\quad(0\le i\le k).
\]
Thus some positive power of \(x\) is, up to torsion, a product of an element of \(F^\times\) and a monomial in conjugates of the records.
The projections are unique, as proved below.
With \(C(d)=128(29920\log(8d^{3/2}))^{36}\), one has
\[
 \boxed{\quad
     u_D\prod_{i=1}^k\frac{d_i}{C(d_i)\mu_i^2}
       \ \le\ \inf_x m(x)\
       \le\ (k+1)u_D\prod_{i=1}^k d_i .\quad}                          \tag{1}
\]
In particular
\[
        \log\left(\frac{\inf_x m(x)}{u_D}\right)
              =(1+o(1))\sum_{i=1}^k\log d_i                           \tag{2}
\]
as \(D\to\infty\), uniformly in the length and spacing and without a bound on the degrees of the radical extensions.
If \(D\) itself is the degree of a strict record \(a_0\), (1) and (2) also hold when \(V_0\) is replaced by the span of the classes of its conjugates.
Both infima are attained.

<a id="relative"></a>
## The last contribution can be isolated over every earlier field

For \(1\le i\le k\), let \(E_i\) be the compositum of \(F\) with the splitting fields of \(a_j\) for \(1\le j\le i\), and put \(E_0=F\).
All are normal over \(\mathbb Q\).
Write \(J_i\) for the group of pure even permutations on each canonical block of \(a_i\), augmented by even flips on each block in the independent inversion case, as in [C971 v1](Yin_C_G0971_v1.md#statement).
On the roots of \(a_i\) the group fixing \(E_{i-1}\) contains \(J_i\).
Indeed the [new alternating group over earlier fields](Yin_C_G0901_v87.md#statement) still acts on the labels, since every generator of our base has smaller compressed degree, hence cannot [match](Yin_C_G0901_v87.md#small) \(a_i\).
Apply the [lifting argument of C901 v159](Yin_C_G0901_v159.md#orbits) to the normal subgroup fixing this base.
Fourth powers of lifts of three-cycles are supported on their three pairs.
In the oriented case they are pure cycles.
In the other case commutators with double flips on a moved and a spare position give all double flips in the relative group, allowing removal of the even signs on each lifted cycle.

Consequently any relation among the \(V_i\) has zero last component.
Indeed the earlier classes are fixed by the group fixing \(E_{k-1}\), and the [coordinate model](Yin_C_G0901_v84.md#modules) has no nonzero vector fixed by \(J_k\).
Repeating proves the asserted direct sum.

<a id="iteration"></a>
## Passing to the earlier contributions

For any \(x\) under consideration let \(\gamma\) be the product over its conjugates equal to \(x\) modulo torsion.
By [compression](Yin_C_G0345_v264.md#labels),
\[
                m(\gamma)=m(x),\qquad [\gamma]=f[x]
\]
for a positive integer \(f\).
We may take a finite normal subfield \(L_0\subseteq E_{k-1}\) containing representatives of a positive integer multiple of every earlier component, since only finitely many generators are used.
Let \(L\) be its compositum with the splitting field of \(a_k\).
Every automorphism fixing \(L\) fixes \([x]\), so it permutes the factors of \(\gamma\), proving \(\gamma\in L\).
The action of \(\operatorname{Gal}(L/L_0)\) on the last record still contains \(J_k\) by restriction from the group fixing \(E_{k-1}\).

The [removal estimate (2)](Yin_C_G0971_v1.md#statement) therefore gives an algebraic number \(w\) satisfying
\[
           [w]=Q f\sum_{i=0}^{k-1}v_i,\qquad
           m(x)\ \ge\ \frac{d_k}{C(d_k)\mu_k^2}\,m(w),                \tag{3}
\]
where \(Q\) is the corresponding positive integer there.
Here the input \(\gamma\) can be a nonunit.
For this extension of the estimate, the [two differences](Yin_C_G0971_v1.md#stabilizers) still have unit representatives, since the first difference already kills the earlier class and a number in the rational span of units modulo torsion is a unit.
Thus [the oriented denominator proof](Yin_C_G0971_v1.md#oriented) and the inversion calculation apply unchanged.
In [the field and height step](Yin_C_G0971_v1.md#removal), \(w=\gamma^Q/Z\) for a unit \(Z\), and the proof of the degree bound uses only stabilizers.
At infinity use the convexity of \(t\mapsto\max(0,t)\) on the same averaged logarithms to bound the archimedean contribution to \(h(w)\) by \(Q\) times that for \(\gamma\).
At finite places the contribution is exactly multiplied by \(Q\).
This gives \(h(w)\le Qh(\gamma)\) and proves (3) in the stated generality.

Every earlier component remains nonzero.
Apply (3) again with one fewer record, compressing anew at every step.
At the end the remaining nonzero class belongs to \(V_0\).
Its class product is therefore in \(F\) by the same stabilizer argument.
By [stability of the spectrum of \(F\)](Yin_C_G0901_v87.md#filtration) its measure is at least \(u_D\).
Indeed if its measure is at most \(M\), its compressed degree cannot exceed \(D\), while above \(M\) the bound follows from \(u_D\le\log 2\).
This proves the lower estimate of (1).

<a id="upper"></a>
## A product attaining the degree scale

Take \(a_0\) realizing \(u_D\) in degree \(d_0\le D\).
Such a nonzero algebraic number exists by the [factor reduction](Yin_C_G0933_v35.md#records) if \(u_D<\log 2\), and one can use \(2\) if equality holds.
It belongs to \(F\).
In the restricted family use the specified record at \(D\).
The product \(x=a_0a_1\cdots a_k\) has every projection nonzero by the direct sum.
Its degree is at most \(d_0\prod_{i=1}^k d_i\) and its height is at most \((k+1)u_D/d_0\) by the height inequality for products.
This gives the upper estimate.
As \(\mu_i\le M\), the logarithmic loss in the lower estimate is at most \(\sum_i\log(C(d_i)M^2)\), which is \(o(\sum_i\log d_i)\) uniformly as \(D\to\infty\).
The additive \(\log(k+1)\) in the upper estimate has the same property since \(\log(k+1)\le k\).
This gives (2).

To see attainment, fix the degrees and records and take a new ceiling \(\Lambda\) at least \(M\) and at least the upper bound in (1).
The class product of every \(x\) under consideration belongs to \(E_k\) and remains in the same family since all projections are scaled by the same positive integer.
Choose a degree cutoff \(D'\ge d_k\) sufficiently large for [spectrum stability](Yin_C_G0901_v87.md#filtration) at ceiling \(\Lambda\).
The corresponding normal base \(K_{\le D'}\) contains \(E_k\).
Every class product of measure at most \(\Lambda\) therefore has degree at most \(D'\), as its conjugates have distinct classes.
For fixed degree and measure bounds there are only finitely many primitive minima by the [coefficient bound](Yin_C_G0933_v35.md#records).
Hence there is a least measure in each family.

The estimates permit any number of mixed contributions.
They provide no operation forcing an individual shrinking record to be such a mixture.

## Assessment history

### Decision product

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:04 |
| status | proved |
| reason | I accept both estimates, their uniform logarithmic consequence and attainment. The relative degree survives each new compression, and the extension of the removal argument to nonunits handles all earlier classes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C971 v2 statement](#statement) | Both families, all nonzero projections, fixed ceiling, degree threshold, (1), (2), uniformity and attainment. |
| argument | [Relative action](#relative) | All earlier fields, supported lifts in both models and the direct sum. |
| argument | [Iteration](#iteration) | Finite descent, nonunit extension, constants in (3), repeated compression and the terminal lower bound. |
| argument | [Upper estimate](#upper) | Witnesses, relative logarithmic errors, enlarged ceiling, finite compressed set and both minima. |
| dependency | [Height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, local weights, invariance under field extension and coefficient bounds. |
| dependency | [Strict minima](Yin_C_G0933_v35.md#records) | Through-degree minimum, strictness in (9), factorization and bounded coefficients. |
| dependency | [Late records](Yin_C_G0901_v163.md#rows) | Reciprocal units and separation of conjugate classes at sufficiently late strict decreases. |
| dependency | [Class products](Yin_C_G0345_v264.md#labels) | Degree, height, torsion separation and measure preservation for nonunits as well as units. |
| dependency | [Block models](Yin_C_G0901_v84.md#modules) | Signed basis, even flips, oriented halves, common signs and blockwise zero sums. |
| dependency | [Alternating action](Yin_C_G0901_v87.md#statement) | Independent alternating factors over the full unmatched base at a fixed ceiling. |
| dependency | [Matching](Yin_C_G0901_v87.md#small) | Matching implies equality of compressed degrees, excluding each earlier defining input. |
| dependency | [Filtration](Yin_C_G0901_v87.md#filtration) | Normal bases and exclusion of larger compressed degrees at the original and the increased ceilings. |
| dependency | [Lifts](Yin_C_G0901_v159.md#orbits) | Relative normal image, fourth powers, commutators and correction of signs. |
| dependency | [Unit estimate](Yin_C_G0971_v1.md#statement) | Relative group, nonzero last component, \(Q\), orbit size and numerical estimate (2) under its unit hypothesis. |
| dependency | [Two differences](Yin_C_G0971_v1.md#stabilizers) | Both stabilizer arguments, torsion removal and unit representatives after the first difference. |
| dependency | [Common denominator](Yin_C_G0971_v1.md#oriented) | Transport, primitivity, norm and independent coordinates for the curve bound. |
| dependency | [Projected representative](Yin_C_G0971_v1.md#removal) | Equivariant unit monomial, relative degree, orbit constants and adaptation of the height average. |
| review | [R2632](../audits/reviews/Yin_R_G2632_v1.md#finding) | Isolated independent review of the relative actions, each removal including finite places, the terminal class, witnesses, uniformity and attainment. |

## Current assessment

[Selected decision](#decision-product)
