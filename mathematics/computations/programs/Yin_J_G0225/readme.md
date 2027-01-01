---
author: Yin
---

# Trace representatives for Lehmer's polynomial

## Question and scope

Take the [degree-ten Salem polynomial](../../../claims/Yin_C_G0399_v1.md#lehmer-infinite-core-proof)
\[
 P(X)=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1.
\]
Let \(z\) be a root and put \(t_j=\operatorname{Tr}_{\mathbb Q(z)/\mathbb Q}(z^j)\).
For each \(1\le k\le10\) and \(0\le j<10\), take \(e_j=0\) for an even \(t_{j+2k}-t_{j+k}\) and either sign of one for an odd difference.
We test the denominator of \(y=(z^{2k}-z^k-E)/2\) for every such choice and a bound on all conjugates of \(E\) for one choice.
The [interpolation formula](../../../claims/Yin_C_G1021_v6.md#trace) gives
\[
 B_e(X)=\left[P(X)\sum_{j=0}^9 e_jX^{-j-1}\right]_{\ge0},
 \qquad E=B_e(z)/P'(z).
\]

## Files

[verify.py](verify.py) contains the polynomial, the complete enumeration and the integer checks.
It reconstructs the traces from the diagonal entries of multiplication by \(X^j\) in the power basis modulo \(P\).
For \(f\) of degree below ten, the rows of the matrix used for its norm are the coefficient vectors of \(X^i f\bmod P\) for \(0\le i<10\).
Evaluation at the ten distinct roots diagonalizes multiplication, so the determinant equals \(\prod_{P(u)=0} f(u)\).
The program sums the signed determinant products by the set of columns already used.
Appending column \(j\) creates one inversion for each earlier column greater than \(j\).

## Reproduction

Run the following command at the repository root with Python 3.10 or later and its standard library.

~~~text
python -B mathematics/computations/programs/Yin_J_G0225/verify.py
~~~

All arithmetic is integral.
The run requires no input files, random choices or tolerances and writes only to standard output.
The polynomial and the generator suffice to reconstruct all matrices and sign choices with an empty output directory.

<a id="control"></a>
## Results and limits

The author run completed with the following output.

~~~text
Supports 12367 246 1259 478 356 2349 28 8 5679 35679
Choices 142 absolute discriminant 1332031009
Product modulo discriminant 807069879 gcd 1
Coefficients 1332031009 0 -43759903 7262903 -929514 264973 -14046 1295 -113 8 -1
Weighted tail 743646186
~~~

Each support string lists the indices \(j\) with odd difference, in order of \(k\) from one to ten.
The program forms every sign vector on each support and verifies that \((X^{2k}-X^k)P'\bmod P\) and \(B_e\) agree coefficientwise modulo two.
For \(K=\mathbb Q(z)\) the product of all 142 field norms of \(B_e(z)\) is coprime to \(\Delta=|N_{K/\mathbb Q}(P'(z))|=36497^2\).
The [denominator calculation](../../../claims/Yin_C_G1021_v6.md#lehmer) therefore gives \(N\mathfrak b_e=\Delta\) for the absolute norm of the denominator ideal of \(y\) throughout.

For \(k=8\) and \(e_8=1\) the program obtains \(B_e=X+1\).
The coefficient list in descending order represents \(-\prod_{\sigma:K\hookrightarrow\mathbb C}(TP'(\sigma z)-\sigma z-1)\).
The verifier checks equality by determinants at all integers \(0\le T\le10\), sufficient because both polynomials have degree at most ten.
Writing \(c_j\) for the coefficient of \(T^{10-j}\), the last line gives \(\sum_{j=1}^{10}3^j|c_j|<c_0\).
Thus every conjugate of this \(E\) has modulus below \(1/3\).
The run certifies only this finite input and the stated choices.
It gives no asymptotic estimate on shrinking records.
