---
author: Yin
---

# Integer rounding of coefficients after removing the outer factor

## Task associations

| Task | Scope |
| --- | --- |
| [Lehmer's problem](../tasks/Yin_T_G0001_v1.md#contract) | Test whether the first nonzero integer coefficient is compatible with a normalized finite Blaschke product arbitrarily close to one in coefficient two-norm. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Lead proof test on the full integer shift orbit. Seek simultaneous rounding on one genuine nonzero residue class, retaining both ends of the coefficient sequence. |

<a id="mechanism"></a>
## Separation and the missing rounding

2026-12-26T02:56 UTC.
Assuming failure of the gap, take [shrinking strict records](../claims/Yin_C_G0933_v35.md#records) \(P\) of total logarithmic measure \(\mu\), with \(P(0)=1\).
Divide \(P\) by its constant-one outer factor \(O\), reflecting the zeros strictly inside the disk.
The [normalized finite Blaschke product](../claims/Yin_C_G0475_v1.md#statement) \(A=P/O\) has constant term one and strictly positive Taylor indices of squared mass \(e^{2\mu}-1\).
The [first-coefficient argument](../claims/Yin_C_G0147_v199.md#separation) separates \(Q/O\) from \(A\mathbb Z[X]\) by at least one in coefficient supremum whenever \(P\nmid Q\) and \(Q\) is integral.
Both facts are at the original degree.
There is no subsequent charge for an auxiliary determinant.

The [unrestricted real rounding estimate fails](../drafts/Yin_D_G0039.md#counter) even for a single disk zero.
Its counterexample has a small initial value that forces a long prefix before the terminal obstruction.
The [signing comparison](../drafts/Yin_D_G0039.md#estimates) controls every coefficient of the convolution tail, but restoring the diagonal still permits a discrepancy of one.

<a id="next"></a>
## Discriminating test

Use the [arithmetic inputs](../drafts/Yin_D_G0039.md#reduction) approximating \(Q/O\) and their integer combinations of shifts.
For each fixed record choose the truncation and the multiple together so that the approximation error times its coefficient sum stays below the intended strict gain.
An [entrywise correction](../drafts/Yin_D_G0039.md#event) leaves freedom at all fractional parts separated from zero.
One admissible combination for each member of a subsequence of every shrinking sequence, with the entire corrected tail below the remaining margin, would contradict separation.
Test whether both endpoints can be paid while imposing this condition.
Rule out an argument that also works for an arbitrary real expanding root with only a past endpoint.
If that obstruction persists with the full arithmetic constraints, curtail the corresponding rounding test.
