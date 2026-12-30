---
author: Yin
---

# The norm and the ten root squarings for an eighth-root difference

<a id="statement"></a>
## Question and scope

I checked the [degree-ten example in C979 v6](../../../claims/Yin_C_G0979_v6.md#example) for Sheng Yin on 30 December 2026 UTC.
The input is [Lehmer's polynomial](../../../audits/literature/Leh33/readme.md#yin), with \(n=10,\ g=5,\ h=15,\ u=\zeta\) in [the eighth-root construction](../../../claims/Yin_C_G0979_v6.md#eighth).
The check concerns the norm of the third entry over the four embeddings and the extreme coefficient sizes needed to bound its logarithmic measure.

## Files

[The verification program](verify.py) contains the eleven coefficients in increasing order and all parameters.
It multiplies by \((1-X^{10})^2\) and \((1+X^{10})^2\) to produce \(F,G\).
For \(Y^4=-1\) the coefficient at index \(j\) in the normalized difference is
\[
       (F_j-G_j)\frac{1+Y+Y^2+Y^3}{2}
                    +G_j\sum_{b=0}^jY^b .
\]
This follows from \((1-Y)(1+Y+Y^2+Y^3)=2\).
Every \(F_j-G_j\) is even.
The program forms all four conjugates by substituting \(Y,Y^3,Y^5,Y^7\) and multiplies them with reduction modulo \(Y^4+1\).
It checks the absence of nonconstant \(Y\)-terms.
For \(K_r(X)=E(X^2)+X O(X^2)\), it computes \(K_{r+1}(X)=E(X)^2-XO(X)^2\) and checks both end coefficients and the degree at every step.

## Reproduction

Run the following command at the repository root with Python 3.
It uses only the standard library and integer arithmetic.
There are no external data, generated files or prerequisite runs.

~~~text
python -X utf8 -B mathematics/computations/programs/Yin_J_G0223/verify.py
~~~

<a id="result"></a>
## Results and limits

The run completed and printed the following maximum absolute coefficient at step zero and the bit lengths of the maxima at steps zero through ten.

~~~text
B0 3932
bit lengths 12 20 28 58 105 205 412 794 1561 3116 6220
~~~

These agree with the coefficient recurrence of the [example](../../../claims/Yin_C_G0979_v6.md#example).
Only this finite norm and these root squarings are checked.
The bounds on the measure and the limiting assertion require the separate mathematical arguments in the Claim.
