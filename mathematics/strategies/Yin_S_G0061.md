---
author: Yin
---

# Clearing denominators in the trace of a cyclic matrix product

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer contract](../tasks/Yin_T_G0001_v1.md#contract) | Construct integral reciprocal polynomials of small positive measure by choosing the parameters in a matrix product. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Determine when the trace is integral at a denominator prime and whether the available cancellations allow a small positive measure. |
| parent | [Coordinating strategy](Yin_S_G0001.md#adaptive-allocation) |

<a id="cycle"></a>
## Can the trace be integral before a target polynomial is specified?

On 29 December 2026 UTC I opened this construction for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The strategy delegate proposed taking the trace of a cyclic product of matrices
\[
           L(a_i,z)=\begin{pmatrix}1&a_i z\\ a_i& z\end{pmatrix}.
\]
Take one parameter just below \(-1\) and all the others strictly between \(-1\) and \(1\).
Varying the exceptional parameter gives a candidate [interval with all roots on the circle](../claims/Yin_C_G0980_v9.md#interval) from [the study of reciprocal sums](Yin_S_G0058.md#intervals).
A negative value at one would give an exterior root.
The new step would be to select the entries so that cyclic symmetry and the cancellation of terms at each denominator give integral coefficients directly.

The delegate proposed opposite residues at positions reflected about a denominator.
The first test suggests that such congruences may force too many individual sums over the dihedral group to be integers.
I will compare them with the conditions on the trace coefficients, especially when another matrix becomes singular at the same prime.
In parallel I will test whether a constraint on separate sums still leaves room for small positive measures at composite lengths.
A construction must make the whole trace integral and retain the interval bound for every exterior root.
