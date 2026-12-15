---
author: Yin
---

# Binary ranks for angular cuts with odd denominators through 4095

<a id="statement"></a>
## Question and scope

This project computation for Yin supplies the [finite rank result in C933 v25](../../../claims/Yin_C_G0933_v25.md#range) for [G0001](../../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../../../tasks/Yin_T_G0002_v1.md#contract) and the [tower question in S20](../../../strategies/Yin_S_G0020.md#tower).
The delegate developing that argument implemented and ran the verifier.

Fix \(N=16384\) and \(D=N/4=4096\).
For every odd \(1\le d\le4095\), let \(r_d\) count the orbits of doubling modulo signs on the nonzero residues modulo \(d\), including the nonunits.
Let \(\tau(d)\) count all positive divisors.
Using the [spaces and transform in C933 v25](../../../claims/Yin_C_G0933_v25.md#statement), test over \(\mathbb F_2\) whether
\[
  \dim\big(V_{d,N}+W_N([d]V_{d,N})\big)=2r_d-\tau(d)+1 .
\]
This covers all choices of orbits by linear algebra.

<a id="program"></a>
## Files

[verify.py](verify.py) contains the parameters, column generation, elimination and checks.
The program reconstructs every column and result row in memory from the two integer parameters.
It needs no external data, previous outputs or temporary files.

<a id="run"></a>
## Reproduction

From the repository root use Python 3.10 or later with the standard library.

```text
python -B mathematics/computations/programs/Yin_J_G0211/verify.py
```

All operations are deterministic and exact.
The program writes only to standard output and raises an exception on a failed check.
It compares each computed dimension with the formula before reporting success.
The digest identifies the resulting rows and plays no role in the rank test.

<a id="columns"></a>
### Cyclic multiplication and angular prefixes

The [change of coordinates in C933 v25](../../../claims/Yin_C_G0933_v25.md#matrix) gives two columns per folded doubling orbit \(O\),
\[
 z_O=B^*w_{O,N},\qquad [(3d)^{-1}]z_O^* .
\]
Bit \(i\) of a nonnegative integer represents the coefficient of \([3^i]\) for \(0\le i<D\).
The program checks that the representatives of these powers give every odd \(1\le b<N/2\) once.
Left rotation by \(h\) multiplies by \([3^h]\).
Reversing all \(D\) bits sends \(i\) to \(D-1-i\), so a further one-place rotation implements the involution.
The code reverses the order of bytes and the eight bits in each byte.

Use [C933 v12, (5)](../../../claims/Yin_C_G0933_v12.md#coefficients) to set bit \(-i\bmod D\) in \(B^*\) when the angular representative \(b\) of \(3^i\) satisfies \(b+N\not\equiv0\bmod3\).
The coefficient sum is checked to be odd.
For each successive odd angular index \(a\), add the rotation \([a]B^*\) by exclusive or to obtain the convolution for the next prefix, starting with zero.
For an entrywise check of every increment, the reflected column at \([s]\) must have coefficient \(B_{[as]}\).
By [C933 v17, the calculation preceding (3)](../../../claims/Yin_C_G0933_v17.md#pairing), this bit is one exactly when \(3b<N\) for the angular representative \(b\) of \(as/3\bmod N\).
The verifier computes these bits by direct modular multiplication for all \(a,s\), reading the resulting binary digits in descending bit order.
It also checks the final all-ones prefix.

For each odd \(m>1\) in range the program partitions \(1\le a\le(m-1)/2\) coprime to \(m\) by iterating doubling and taking the representative up to sign.
It checks that each traversal returns to its starting point.
The cut \(a/m\) uses the prefix of length \(k=\lfloor(\lfloor aN/m\rfloor+1)/2\rfloor\), checked by
\[
             (2k-1)m<aN<(2k+1)m .
\]
Adding these prefixes within an orbit gives \(z_O\).
These columns are computed once for \(m\) and reused at each odd multiple \(d\) of \(m\).
The second column uses the shift \(h=-\log_3[3d]\bmod D\) in the cyclic group, checked by \(3d\cdot3^h\equiv\pm1\bmod N\).

<a id="checks"></a>
### Coverage and elimination

For each \(d\), a separate traversal of all nonzero residues modulo \(d\) marks both signs at each step.
The odd starting residues meet every pair since \(d\) is odd.
The verifier checks coverage of \(d-1\) residues and equality of this orbit count with both the number and the rank of the first columns.
It checks that the sums of the two column families agree, using the [identity for all cuts of denominator dividing \(d\)](../../../claims/Yin_C_G0933_v25.md#complete).
At \(d=1\) both families are empty.

Elimination stores one vector per occupied leading bit.
Cancelling that bit by exclusive or preserves the span with the stored vectors and moves the leading bit strictly toward the other end unless the vector becomes zero.
The stored vectors have distinct leading bits, hence are independent.
The program compares the rank obtained using highest bits with the rank in reverse column order using lowest bits.

<a id="outcome"></a>
## Results and limits

On 2026-12-15T12:16 UTC the authoring delegate ran the command above with Python 3.13.15.
Every check passed for all 2048 odd integers in the stated interval.
The sums of \(r_d,\tau(d)\) and the measured ranks were \(22696,10108,37332\), respectively.
The largest rank was \(335\) at \(d=4095\).

| \(d\) | \(r_d\) | \(\tau(d)\) | Rank |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 1 | 0 |
| 3 | 1 | 2 | 1 |
| 17 | 2 | 2 | 3 |
| 1023 | 55 | 8 | 103 |
| 2047 | 93 | 4 | 183 |
| 4095 | 179 | 24 | 335 |

In increasing order of \(d\), each row consists of \(d,N,r_d,\tau(d)\) and the measured rank as ASCII decimal integers separated by commas without spaces and followed by one LF.
There is no header.
The SHA-256 digest of these concatenated rows is `dbc5d59a1f3ed052cba6895e26bf18100058c121f85853a25ac7efb71c85b467`.

As a separate arithmetic check the same delegate obtained this digest for the target rows by summing \(\varphi(m)/(2t_m)\) over \(m\mid d,\ m>1\) to compute \(r_d\).
Here \(t_m\) is the least positive \(t\) with \(2^t\equiv\pm1\bmod m\), the common orbit length on the reduced fractions since their numerators are invertible.
Counting the coprime residues gives \(\varphi(m)\), and each such \(m\) contributes one divisor in addition to the divisor \(1\).
This checks the target dimensions and row conventions.
The computed ranks come from the eliminations above.

The calculation uses one dyadic level and gives no rank result beyond the stated odd range.
The [mathematical reduction](../../../claims/Yin_C_G0933_v25.md#criterion) supplies the implication for an eventual realization on the same denominator grid.
The program does not establish that realization from bounded variation or give a bound for ideal norms.
