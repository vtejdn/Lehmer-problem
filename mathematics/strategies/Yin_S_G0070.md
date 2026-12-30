---
author: Yin
---

# Integral outputs of finite free addition near the interval of trace values

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Try to produce small positive total logarithmic Mahler measures by averaging additive couplings before lifting to reciprocal polynomials, or prove that simultaneous integrality and the required spectral limit exclude this mechanism. |

## Route

| Field | Value |
| --- | --- |
| disposition | refuted |
| priority | The whole-lift gap excludes two nonscalar integral real-rooted inputs. Preserve the spectral separation and the classification at zero. |

<a id="inputs"></a>
## Inputs and arithmetic test

On 30 December 2026 UTC I selected this independent construction test under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples).
The [earlier comparison](../ledger/Yin_L_G0460_v1.md#scope-and-source-interfaces) gives examples of failures of integer closure and a sufficient divisibility class.
I keep the full [symmetric additive formula](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) without assuming that class.
The [existing matrix and counterexample routes](Yin_S_G0041.md#route) retain their own restart conditions.
Here the denominator of an average and the spectrum of that average are the two simultaneous requirements.

Take two monic integral real-rooted inputs \(p,q\) of the same degree \(n\), initially with roots in \([-2,2]\).
For \(F=p\boxplus_n q\) use the entire reciprocal polynomial
\[
                        Z^n F(Z+Z^{-1}).
\]
Its monicity and integrality are required.
The cost is the sum of \(\operatorname{arcosh}(|x|/2)\) over the roots \(x\) of \(F\) with \(|x|>2\), with multiplicities.
Each such root contributes one reciprocal pair.
Even a vanishing sum in a rational example leaves the denominator of the leading coefficient after clearing to be paid.
A counterexample sequence requires positive sums tending to zero with no such loss.

<a id="tests"></a>
## Which distributions can persist?

A strategy delegate proposed coupling a single pair of coordinates and averaging over the choice of the pair.
I selected the exact denominator and the variation of the second and fourth coefficients for a first test.
For two varying inputs I compare the limiting root distributions with the integral output constraint.
This also tests growing couplings where there is no predetermined sparse differential operator.
If both limiting inputs can be nonscalar, the next test is whether the finite multiplicities realize the required distribution while preserving all coefficients.
If one input has to concentrate at a single point, the remaining question is what its exceptional roots can contribute at the scale of total measure.

This is one possible refutation mechanism under the [unrestricted joint contract](../tasks/Yin_T_G0002_v1.md#contract).
Failure of this procedure alone would leave other integer polynomials and the original question unrestricted.

<a id="decision"></a>
## Exclusion of the two-input construction on 30 December 2026 UTC

I close this mechanism as refuted after [R2967](../audits/reviews/Yin_R_G2967_v1.md#finding) and the [whole-lift decision](../claims/Yin_C_G1003_v5.md#decision-two-input-gap).
This concerns two nonscalar monic integer inputs of the same degree with all roots real.
The proof permits arbitrary input ranges, arbitrary means and nonzero scalar multiples making the whole lift integral.

The [single edge calculation](../claims/Yin_C_G1003_v1.md#statement) separates a small exterior excess in a rational example from the cost of clearing its coefficients.
For general inputs, [concentration](../claims/Yin_C_G1003_v2.md#statement) reduces either a zero measure or a shrinking positive one in increasing degree to one input having all but \(r=o(n)\) roots at one integer.
With at least two exceptions the [degree bound](../claims/Yin_C_G1003_v3.md#bounds) forces their number to grow.
The [coefficient estimate](../claims/Yin_C_G1003_v4.md#statement) then excludes this range.
With just one exception, [integral moments](../claims/Yin_C_G1003_v5.md#support) constrain the second input to a finite support along a subsequence and exclude a shrinking excess of the spectral radius above two.
The [description at zero](../claims/Yin_C_G1003_v5.md#weights) gives the converse as well.

A second delegate tested embedding the trace factor of a given record with common padding.
One diagnostic is immediate even before the gap theorem.
For \(p=X^{n-r}U\), \(q=X^{n-s}V\), \(U(0)V(0)\ne0\) and \(r+s\le n\), the lowest term of the [sum](../claims/Yin_C_G1003_v5.md#statement) is
\[
           \frac{\binom{n-s}{r}}{\binom nr}U(0)V(0)X^{n-r-s}
\]
because the contributing pair of indices is unique.
In this range, a common factor \(X^{n-r}\) of the output and the first input already forces \(s=0\).
The full gap theorem rules out even unrelated extra factors whose combined measure tends to zero when the desired factor has shrinking positive measure.

A scalar input just translates the other polynomial.
The conclusion leaves open extraction of a factor from a sum whose other factors have positive measure bounded away from zero.
A proposed replacement would have to control that cost or change the construction and exhibit a new arithmetic test.
The [original Task](../tasks/Yin_T_G0001_v1.md#contract) remains open.
