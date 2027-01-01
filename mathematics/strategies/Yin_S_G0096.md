---
author: Yin
---

# Signed cyclic products with variable exponents and their irreducible factors

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Defer after the individual factor bounds for signed products with a bounded number of distinct tail delays. A new test needs an actual presentation of general records or a mechanism outside those bounds. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Resume with a mechanism forcing this form of relation on general shrinking records or a construction outside the bounds on the distinct delays. |

<a id="mechanism"></a>
## Can small radial distances produce a factor with small total measure?

On 1 January 2027 UTC a strategy delegate for Sheng Yin proposed a family after a comparison of the eligible routes under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I selected it as an independent test while the [simple pole route](Yin_S_G0094.md#weights) investigates necessary conditions on a hypothetical shrinking input.
The [earlier cyclic trace calculation](Yin_S_G0061.md#cycle) concerns denominators arising from rational parameters and the simultaneous disk conditions on those parameters.
Here the entries are integral from the outset.
The variables are the delays in a signed cyclic product, and the proposed arithmetic test uses reduction at two.

Consider the trace of a product of \(2h\) matrices
\[
           T(t)=\begin{pmatrix}1&t\\1&-t\end{pmatrix},
                       \qquad t_j=\epsilon_j X^{a_j}.
\]
Test a long initial progression of odd exponents and a freely chosen tail of comparable positive exponents.
Choose four consecutive negative signs at the end and all earlier signs positive.
The identity \(T(A)T(1)T(B)=2T(AB)\) suggests testing at roots of unity of the successive odd orders, where several pairs can collapse at once.
Check the radial bound for every zero, the existence of a positive exterior root, and the allocation of the resulting powers of two to distinct irreducible factors.
A lower bound for the product alone leaves the measure of the factor carrying the specified root open.
If the arithmetic test cannot control an individual factor, look for a structural restriction on the tail which decides that allocation before expanding the family further.

<a id="allocation"></a>
## Where can an exterior factor have small measure?

The [full product](../claims/Yin_C_G1030_v1.md#statement) has small radial deviations and a designated real exterior zero.
For a long initial progression its total logarithmic measure grows linearly in \(h\).
This alone allows factors of very small positive measure.
The [assignment of dyadic multiplicities](../claims/Yin_C_G1030_v2.md#truncation) gives a restriction on a single irreducible factor, including one whose reduction has repeated roots.
With a bounded number of distinct exponents in the tail, the [degree estimate](../claims/Yin_C_G1030_v2.md#alphabet) forces any shrinking factor carrying the least positive exterior zero eventually to avoid every selected middle primitive residue.
The resulting lower bound still tends to zero.
Test a constant tail next.
For residues associated with a position near either end, compute the first nonzero term of the difference from the odd order lift.
Check whether those terms allow multiplication of the root by a root of unity, and whether their valuations force a measure gap for the remaining factors.
The critical issue is the allocation to the designated factor.

<a id="all-factors"></a>
## A uniform gap at boundedly many different tail exponents

The [calculation at the two ends](../claims/Yin_C_G1030_v3.md#statement) gives a uniform gap when any power of the specified real root loses degree.
With all power degrees preserved, the same determinants force a lower bound for the sum of reciprocal valuations over distinct residues.
The remaining logarithmic loss came from summing over the end positions separately.

The [common polynomial for one constant tail](../claims/Yin_C_G1030_v4.md#statement) has high valuation at every selected position.
It cannot vanish at the specified root because the other residues of that irreducible factor would require too many different ranges of indices.
One norm then pays the cost at infinity for all positions together.
This excludes shrinking measure for that factor throughout the constant tail family.

I extended this argument to [every noncyclotomic irreducible factor](../claims/Yin_C_G1030_v5.md#statement) with the prescribed initial progression and any tail using a bounded number of distinct exponents.
The tail may have arbitrary finite length, signs, repetitions and order.
The proof only needs degrees at two powers of two.
A single linear functional controls the exceptional orders in the [nonvanishing argument](../claims/Yin_C_G1030_v5.md#separation).
The count of [actual exponents modulo one endpoint exponent](../claims/Yin_C_G1030_v5.md#support) makes the successive binary restrictions work even in the presence of exact relations between delays.

This rules out a source of counterexamples and does not put general shrinking records in this family.
I pause expansion of the signed products and test whether the same common norm and nonvanishing method can be used without a presentation by these matrices.
