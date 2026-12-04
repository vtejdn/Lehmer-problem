---
author: Yin
---

# The Boyd endpoint gap on Mossinghoff's 72 small Salem numbers

<a id="certificate"></a>
## Exact signs for all 72 inputs

For the positive-sign type IV Boyd representatives of each listed Salem target, the endpoint ratio satisfies
\[
                 J-U_\infty>\frac{8}{3(v+2)} .
\]
Here \(L\) is the exterior trace, \(v\) is the denominator's exterior trace and \(k\) is the least compact root of \(wS(w)\) for the target trace polynomial \(S\).
The [one-residue bound](../../../claims/Yin_C_G0904_v210.md#residue) from the [endpoint identity](../../../claims/Yin_C_G0904_v194.md#record) reduces the assertion to positivity of
\[
 H(x,y)=-3\big((2+x)(y+2)+2b_*xy\big)-8(y-2)(2-x)
\]
at \((x,y)=(k,L)\), with \(b_*=\gcd(2,|S(0)|)/|S(0)|\).

The [integer sign verifier](verify.py) reads the 72 consecutive ranks of the [registered Mos26b original](../../../literature/pdf/Mos26b/SalemList.txt) with the [catalogue reader](../Yin_J_G0173/least_exponents.py).
All 148 lines of that original agree with the [revision specified in the incoming remark](https://github.com/mossinghoff/Mahler-Measure-Database/blob/598fbc5ba96de6094a67e9a928a6f48f4055e02c/SalemList.txt).
The Salem identification and the source's completeness below \(13/10\) through degree 44 are taken from the author.
Substitution at \(13/10\) using the full reciprocal polynomials puts ranks 1 through 47 below that cutoff, including rank 40 of degree 46.

<a id="bounds"></a>
## Rational rectangles for the least compact and exterior traces

Write \(R=z^dS(z+z^{-1})\).
At \(w=p/q\) with \(q>0\), the integers \(C_0=2,\ C_1=p,\ C_{j+1}=pC_j-q^2 C_{j-1}\) give \(C_j=q^j(z^j+z^{-j})\).
Accumulating the half-coefficients of \(R\) from the center outwards gives \(q^dS(p/q)\).
The verifier requires \(S(-2)S(x)<0\) at a negative rational \(x\), and \(S(2)<0<S(y)\) at \(y>2\).
There is a compact root below \(x\), and the unique exterior trace is below \(y\).
Bilinearity puts the minimum of \(H\) on the rectangle \([-2,x]\times[2,y]\) at a corner.

For each rank other than 47, take the first \(x=j/100\), \(j=-199,\ldots,-1\), giving the sign change and take \(y=49/37+37/49\).
For rank 47, where \(S(0)=11\), use \(x=-3993/2000\) and \(y=206913/100000\).
The program checks every sign and all four corners for every row.
The smallest of the 288 corner values is \(66469/200000000\), at rank 47.
Every comparison uses integers or exact fractions.

Run from the repository root with Python 3 and its standard library.

~~~text
python -B mathematics/computations/programs/Yin_J_G0196/verify.py
~~~
