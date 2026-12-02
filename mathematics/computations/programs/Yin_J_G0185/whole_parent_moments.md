---
author: Yin
---

# Exact fractional parts of the whole-parent trace moments

<a id="moments"></a>
## Two complete trace moments

For \(p=q+1\), let \(Q\) be the complete degree-\(n\) trace remainder defined by
\[
 q(1+X^{v+2})+p(X^2+X^v)=(1+X)X^n Q(X+X^{-1}),\qquad n=(v+1)/2.
\]
With \(D_j(X+X^{-1})=X^j+X^{-j}\), the [native Python evaluator](whole_parent_moments.py) computes the exact rational moment
\[
      A_m=\sum_{Q(t)=0}\bigl[t^2(D_v(t)+2)\bigr]^m
\]
over every root with its multiplicity. Its command-line output certifies the following intervals.

| \(q\) | \(v\) | \(n\) | \(m\) | \(\lfloor1000\{A_m\}\rfloor\) | Interval for \(\{A_m\}\) |
| ---: | ---: | ---: | ---: | ---: | --- |
| 3 | 10001 | 5001 | 8 | 406 | \([406/1000,407/1000)\) |
| 3 | 9999 | 5000 | 6 | 855 | \([855/1000,856/1000)\) |

In the first row the fractional part exceeds the necessary upper bound \(5001/65536\) for a nontorsion unit factor. [Whole-parent moment test](../../../claims/Yin_C_G0901_v378.md#example)

<a id="expansion"></a>
## Sparse integer coefficients

Write \(s=p/q\). For \(d>0\), the sum \(b_d\) of the \(d\)-th powers of the roots of the original polynomial after deleting its single endpoint \(-1\) is
\[
 b_d=-d[y^d]\log(1+s y^2+s y^v+y^{v+2})-(-1)^d.
\]
Indeed the series inside the logarithm is the product of \(1-\beta y\) over all original roots.
Direct multinomial expansion gives one contribution for each \(a,b,c\ge0\) with \(2a+vb+(v+2)c=d\).
Putting \(k=a+b+c\), that contribution is
\[
         (-1)^k \frac{d}{k}\binom{k}{b+c}\binom{b+c}{c}\,s^{a+b}.
\]
The coefficient before \(s^{a+b}\) is integral: multiplying the multinomial by \(d/k=(2a+vb+(v+2)c)/k\) expresses its magnitude as the sum of three integer multinomials of size \(k-1\), with weights \(2,v,v+2\), respectively.
The evaluator loops over the number \(b+c\) of long terms and then over \(c\); \(a\) is fixed by the degree equation.

The [trace identity](../../../claims/Yin_C_G0901_v378.md#moments) gives \(p^2 t^2(D_v(t)+2)=D_{v+2}(t)+2\) at every trace root.
Expanding its \(m\)-th power and pairing reciprocal roots yields
\[
 p^{2m} A_m=n\binom{2m}{m}+
          \sum_{j=1}^m\binom{2m}{m-j}\,b_{j(v+2)} .
\]
In particular there is one constant term per trace root, while the nonconstant terms use the root power sums of the original remainder.
The program collects the integer coefficients \(c_e\) of \(s^e\) on the right, chooses the largest stored exponent \(E\), and returns the rational number with numerator \(\sum_e c_e p^e q^{E-e}\) and denominator \(q^E p^{2m}\).
For a reduced value \(u/w\), \(w>0\), the printed cell is the integer quotient \(1000(u\bmod w)\mathbin{//}w\), which also implements the fractional part at negative \(u\).

<a id="reproduction"></a>
## Running and checking the evaluator

From the repository root, run either command with Python 3 and its standard library.

~~~powershell
python -B mathematics/computations/programs/Yin_J_G0185/whole_parent_moments.py 3 10001 8
python -B mathematics/computations/programs/Yin_J_G0185/whole_parent_moments.py 3 9999 6
~~~

The three positional integer arguments are \(q\ge3\), odd \(v>2\), and \(m\ge1\). Importing \(\mathtt{whole\_parent\_moment(q,v,m)}\) gives the full Python \(\mathtt{Fraction}\).
Both table entries were run with Python 3.13.15 and their complete rational values were compared with the separate two-logarithm expansion in [the coefficient calculation](../../../claims/Yin_C_G0901_v378.md#example).
As a second check, for all 36 triples \(q\in\{3,4,7\}\), \(v\in\{3,5,7,9\}\), \(m\in\{1,2,4\}\), exact multiplication by \(\bigl[t^2(D_v(t)+2)\bigr]^m\) on \(\mathbb Q[t]/(Q)\) gave the same rational trace in SymPy 1.14.0.
The native evaluator also rejected the three invalid calls with arguments \((2,3,1)\), \((3,8,1)\), and \((3,3,0)\).
