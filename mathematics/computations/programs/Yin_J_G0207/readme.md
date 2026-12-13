---
author: Yin
---

# Finite checks of evaluation ranks on permutation orbits

## Question and scope

A research delegate for Yin developed this calculation on 2026-12-13 UTC for the [ordinary and even signed box ranks](../../../claims/Yin_C_G0930_v4.md#statement) in the [unrestricted Lehmer investigation](../../../tasks/Yin_T_G0002_v1.md#contract).
The question is whether the chamber count, the parity of the unused width and the actual evaluation ranks agree on small examples.
The rank computations were first made in memory by the same delegate.
The retained Python program regenerates them from the specified nodes and independently enumerates the chambers within the same calculation.

## Files

[verify.py](verify.py) contains all parameters, generates the rows and checks the ranks and chamber counts.
There are no external data, generated files or random choices.

## Reproduction

Run from the repository root with Python 3.8 or later and its standard library.

```text
python -B mathematics/computations/programs/Yin_J_G0207/verify.py
```

For \(p=101,103\) use the first \(b\) entries of \(2,3,5,7,11\) modulo \(p\).
Check that these and their inverses are all distinct.
Form each evaluation row as a tensor product of the power lists from exponent zero through \(K-1\).
Use all \(b!\) permutations for the ordinary rank.
For the signed rank additionally allow all masks with an even number of inversions, giving \(2^{b-1}b!\) rows.
The restricted signed calculation keeps only even underlying permutations.
Eliminate over the prime field with exact integer operations and modular inversion.

Separately enumerate the permutations of \((b,b-1,\ldots,1)\) with and without the even sign masks.
Count the negative consecutive differences for the ordinary costs.
For the signed costs count the first \(b-2\) negative differences twice and the negative final difference and negative sum of the last two entries once each.
Compare the cumulative ordinary counts through width \(b\) and the signed coefficients through exponent \(2b+1\) against [C930 v4, (1) and (5)](../../../claims/Yin_C_G0930_v4.md#evaluation).
The maximum possible signed cost is \(2b-2\).
The script also checks each computed matrix rank against the finite results below and the two unrestricted ranks against the corresponding counts.

## Results and limits

The delegate ran the retained command with Python 3.13.15.
Both prime fields gave the same rows of results, and all chamber and rank comparisons passed.

| \(b\) | \(K\) | Ordinary | Even inversions | Even inversions and even permutations |
| --- | --- | --- | --- | --- |
| 4 | 2 | 12 | 15 | 15 |
| 4 | 3 | 23 | 62 | 62 |
| 4 | 4 | 24 | 130 | 96 |
| 5 | 2 | 27 | 31 | 31 |
| 5 | 3 | 93 | 207 | 207 |

The preliminary signed count omitted the generating factor for unused width and predicted 63 at \((4,3)\), whereas the direct rank was 62.
The centered box requires even unused width, giving the extra factor \(1-z^2\) in the numerator for the chamber counts.
The corrected formula is the one tested here.
The drop from 130 to 96 at \((4,4)\) shows why equality on restricting the permutations needs a hypothesis.
These exact finite results establish neither a general characteristic-zero rank identity nor a general assertion about reduced ranks, integral elementary divisors or shrinking records.
