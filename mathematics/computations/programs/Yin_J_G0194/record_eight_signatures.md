# Exact below-two cells of the degree-eight record with mixed-signature later sources

<a id="certificate"></a>
## The selected measure polynomials and the 28 derivative tests

Fix the positive exterior root \(A\) of \(X^8-X^5-X^4-X^3+1\).
In the 10,236-row [Mos26 file](../../../audits/literature/Mos26/readme.md#complete-small-cores), the [native verifier](record_eight_signatures.py) finds precisely the following source polynomials with Mahler measure \(1<B\le2/A^2\).
It uses their actual coefficients throughout the selection.
The three signature counts below give the numbers of negative real exterior roots, positive real exterior roots and conjugate pairs of nonreal exterior roots of the **original** listed source.
The sign multiplies the product of those exterior roots to obtain the positive \(B\).
For \(j=1,2\), let \(R_j(T)=\prod_{y,b}(T-yb)\) over the roots of the minima of \(A^j,B\); the last two columns give \(\gcd(R_j(2),R'_j(2))\).

| Mos26 line | Source degree | Exterior signature | Product sign | Degree of \(B\) | \(j=1\) | \(j=2\) |
| ---: | ---: | --- | ---: | ---: | ---: | ---: |
| 154 | 10 | \(0,1,0\) | \(+1\) | 10 | 1 | 1 |
| 155 | 10 | \(1,0,0\) | \(-1\) | 10 | 1 | 1 |
| 168 | 14 | \(1,0,0\) | \(-1\) | 14 | 1 | 1 |
| 169 | 14 | \(1,0,0\) | \(-1\) | 14 | 1 | 289 |
| 195 | 18 | \(1,0,0\) | \(-1\) | 18 | 1 | 1 |
| 196 | 18 | \(0,0,1\) | \(+1\) | 144 | 1 | 1 |
| 197 | 18 | \(1,0,1\) | \(-1\) | 672 | 1 | 1 |
| 219 | 20 | \(0,0,1\) | \(+1\) | 180 | 1 | 1 |
| 220 | 20 | \(0,0,1\) | \(+1\) | 180 | 1 | 1 |
| 221 | 20 | \(0,0,1\) | \(+1\) | 180 | 1 | 1 |
| 255 | 22 | \(0,0,1\) | \(+1\) | 220 | 1 | 1 |
| 304 | 24 | \(0,0,1\) | \(+1\) | 264 | 1 | 1 |
| 305 | 24 | \(0,0,1\) | \(+1\) | 264 | 1 | 1 |
| 413 | 28 | \(0,0,1\) | \(+1\) | 364 | 1 | 1 |

At line 169, \(j=2\), the program checks \(v_{17}(R_2(2))=2\) and that 17 divides neither coordinate discriminant.
The earlier minimum and the scaled reverse of the later one have the irreducible common factor \(T^2-3T+4\bmod17\) as their entire gcd.
The earlier minimum is irreducible modulo 11; the later minimum has simple root 3 modulo 11 with derivative 7.
Thus this cell has full degree 112, and the original maximal-order quotient loses exactly a factor 17 in characteristic.

<a id="cut"></a>
## Exact selection from the full registered file

Polynomial signs give \(1.280638<A<1.280639\) and
\[
        1.21947<2/A^2<1.2195<2^{287/1000}.
\]
The last comparison uses integer powers.
The \(k\)-th Graeffe iterate of a degree-\(n\) source has roots \(\alpha^{2^k}\); its coefficient of \(X^i\) is bounded in absolute value by \(\binom ni M^{2^k}\).
The program excludes a row when a coefficient exceeds \(\binom ni 2^{\lceil287\,2^k/1000\rceil}\) in absolute value.
At steps 6 through 12 the respective exclusion counts are 9, 117, 587, 1,152, 2,932, 4,948 and 475.
For each of the 16 remaining original polynomials the program uses 192-bit Arb complex-root enclosures, keeps every multiplicity and bounds the product of \(\max(1,|\alpha|)\).
Fourteen balls lie strictly between one and \(1.21947\); the balls for lines 198 and 624 lie strictly above \(1.2195\).
The displayed measures in the source file are not used in either comparison.
The earlier [degree-55 cut](../Yin_J_G0188/readme.md#cut) gives the fourteen small primitive cores using the per-degree minima for 46 through 54.
Here the checker also matches the first half of each minimizing polynomial in MRW08 Table 1 at degrees \(46,48,50,52,54\) to source lines \(1115,1223,1304,1381,1448\), respectively.
They pass the integer exclusion at steps \(11,11,10,11,11\). [MRW08, Theorem 1 and Table 1](../../../audits/literature/MRW08/Yin_U001.md#degree)

<a id="products"></a>
## Recovering the positive measure and the two resultants

For each retained irreducible reciprocal source \(f\), Sturm counts of its trace polynomial below \(-2\), inside \((-2,2)\) and above two, together with the remaining nonreal trace count, give the exterior signature.
For exterior count \(k=2,3\), power sums of all \(k\)-fold products of distinct roots give the coefficients of their monic polynomial by Newton's identities, with every Newton division checked.
Removing the inverse-pair products gives a quotient by \((T-1)^{\deg f/2}\) for \(k=2\) or by \(f(T)^{\deg f/2-1}\) for \(k=3\).
The residual polynomial in each of the nine rows is irreducible over \(\mathbb Q\) by integer factorization.
The product of all exterior roots has modulus exceeding both one and every single root modulus in these nine cases, so it remains in that factor.
Reflecting the variable when the number of negative real exterior roots is odd gives the positive-measure minimum.
All fourteen returned minima are distinct.
The program also counts the actual signatures of the larger measure fields.
Among the surviving inverse-pair-free subsets, a product is real precisely when conjugation fixes its subset, and has modulus one precisely when inversion followed by conjugation fixes its subset.
This uses separability of the irreducible residual polynomial to distinguish the products.
Reciprocity then gives the exterior counts from these two totals.

| Lines | Real conjugates of \(B\) | Nonreal conjugate pairs | Real exterior conjugates | Nonreal exterior pairs |
| --- | ---: | ---: | ---: | ---: |
| 196 | 2 | 71 | 1 | 14 |
| 197 | 4 | 334 | 2 | 121 |
| 219, 220, 221 | 2 | 89 | 1 | 16 |
| 255 | 2 | 109 | 1 | 18 |
| 304, 305 | 2 | 131 | 1 | 20 |
| 413 | 2 | 181 | 1 | 24 |

For a fixed \(j\) in the eight-dimensional power basis modulo \(\min A^j\), evaluate the multiplication matrix of \(X^{\deg B}(\min B)(T/X)\) and its entrywise \(T\)-derivative at \(T=2\).
The matrix determinant is \(R_j(2)\), also checked by an ordinary integer resultant.
The sum of eight determinants obtained by differentiating each column in turn gives \(R'_j(2)\).
All gcds use integers and allow arbitrarily large prime divisors.

Run from the repository root with Python, SymPy and python-flint.

~~~text
python -B mathematics/computations/programs/Yin_J_G0194/record_eight_signatures.py
~~~

The recorded Windows run used CPython 3.14.3, SymPy 1.14.0, python-flint 0.9.0 and FLINT 3.6.0 with assertions enabled.
