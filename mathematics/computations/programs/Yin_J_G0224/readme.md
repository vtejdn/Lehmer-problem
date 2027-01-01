---
author: Yin
---

# Ten powers in the area estimate of an inverse polynomial branch

<a id="statement"></a>
## Question and exact result

I carried out the coefficient check for Sheng Yin on 1 January 2027 UTC under [the test of critical values](../../../strategies/Yin_S_G0086.md#mechanism).
Consider an indeterminate \(t\) that is positive and small in exponent comparisons.
Only the constant, linear and quadratic terms of each coefficient are retained.
The question is the sign after cancellation at the first two orders of the following expression.

Write \(H=j+pt\) and \(y_H=v+ut\), with the ten tuples \((j,p,v,u)\) in [the program](verify.py).
Define the formal series
\[
  L=-\sum_{1\le i+k\le6}\binom{i+k}{i}^{\!2}
      \frac{X^{-(i+k)-(k-i)t}}{i+k+(k-i)t},\qquad
  P=\sum_H y_H X^H\exp(HL).
\]
Here \(i,k\) are nonnegative integers.
Use the pair of integers specifying an exponent, ordered lexicographically.
With \(P_r\) the coefficient at exponent \(r\), the program computes
\[
           \sum_H H y_H^2+\sum_{r>0} r P_r P_{-r}.
\]
In each product the two losses of integer degree add up to at most six, since the two initial integer degrees sum to at most six.
Thus discarding terms of higher integer degree from the exponential cannot change the computation.
An exploratory approximation of finite quadratic forms suggested the ten entries.
The sign below uses only exact finite algebra.

## Reproduction

Run the following command at the repository root with Python 3 and the standard library.

```text
python -X utf8 -B mathematics/computations/programs/Yin_J_G0224/verify.py
```

There are no file inputs or generated files.
The program forms products modulo \(t^3\) with rational coefficients and expands the exponential by its successive powers through order six.
It checks the total before printing the following rows.
Each block groups the terms \(rP_rP_{-r}\) according to the constant part of \(r\).
The three entries in each row are the coefficients in increasing order.

```text
diagonal 80 302 1158
block 0 0 0 1384/3
block 1 -56 -808 -2518
block 2 -6 1130 11050/3
block 3 -18 -624 -41776/15
total 0 0 -2/5
```

The total has negative quadratic coefficient.
This calculation supplies a finite test for the displayed series and weights.
It does not establish that the coefficients arise from a polynomial, that univalence forces any inequality or that a limiting parameter has the required size.
