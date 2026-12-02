# Exact local matches at the prescribed exponent on the Mos26 Salem rows

<a id="certificate"></a>
## Four quadratic local factors in 65 prescribed cells

The [native verifier](prescribed_matches.py) reads every row marked with one exterior root in the registered [Mos26 coefficient table](../../../audits/literature/Mos26/readme.md#complete-small-cores).
Line numbers in the table below refer to that original text file.
For each row it chooses the sign substitution giving the positive Salem number.
Of the 47 inputs, precisely 65 ordered pairs have \(\deg A<\deg B,\ A>B\) and \(a=\lfloor\log(2/B)/\log A\rfloor-1\ge1\).
In every case \(a=1\).
The following are all the pairs and all primes with two distinct simple geometric matches for \(AB=2\) in the residue field.
Both roots belong to one Frobenius orbit of length two.

| Lines of \(A,B\) | Degrees | Prime \(p\) | Common irreducible polynomial on the \(A\) coordinate modulo \(p\) |
| --- | --- | ---: | --- |
| 157, 168 | 10, 14 | 13 | \(T^2+6T+4\) |
| 168, 195 | 14, 18 | 19 | \(T^2-3T+4\) |
| 170, 223 | 14, 20 | 151 | \(T^2+34T+4\) |
| 182, 223 | 16, 20 | 107 | \(T^2+6T+4\) |

For these four cells the program computes the exact rectangle resultant \(R=|\operatorname{Res}(f,h)|\), where \(f=\min A,\ g=\min B,\ h=T^{\deg g}g(2/T)\).
It verifies \(v_p(R)=2\), coprimality of \(R\) to both coordinate discriminants, and squarefreeness at the two common residues.
For the first three pairs the trace degrees are coprime.
For the last pair \(g\) is irreducible modulo 41 and \(f\) has simple root 7 there.
These tests force full product degree by the [field argument](../../../claims/Yin_C_G0901_v402.md#fields).
The only cell with \(R\) sharing any prime with the coordinate discriminants is the separate pair of lines 170,203, where that gcd is 5 and \(R\equiv5\bmod25\).
The degree-eight record on line 152 occurs with later lines 154, 155, 168, 169 and 195; all five give scalar quotients.

<a id="computation"></a>
## Root orders and the all-prime integer test

The input parser reconstructs both halves of each monic reciprocal polynomial.
For all 47 chosen rows the verifier checks irreducibility over \(\mathbb Q\), counts exactly \(\deg f/2-1\) trace roots in \((-2,2)\), excludes trace endpoints and checks opposite signs of \(f\) at the tabulated decimal plus and minus \(10^{-12}\).
The rational intervals separate every comparison of different degrees used in the test.
They decide the sign of \(A^2B-2\) on each decreasing pair and give \(A^3B>2\) on all retained pairs.
This is a census of the flagged rows in the fixed file, including its higher-degree entries; the source's statement of completeness for small measures ends at degree 44.

For each retained pair the program computes the unique polynomial \(E\) of degree below \(\deg f\) with \(E=R/h\bmod f\) over \(\mathbb Q\).
It requires integral coefficients and verifies \(Eh\equiv R\bmod f\) over \(\mathbb Z\).
In the monomial basis modulo \(f\), multiplication by \(E\) is the adjugate of multiplication by \(h\) up to sign.
The first column gives the coefficients of \(E\); all other columns are obtained by multiplying by \(T^i\bmod f\).
Thus the integer \(\gcd(R,\operatorname{coefficients}(E))\) is divisible by \(p\) exactly when \(f,h\) have a common factor of degree at least two modulo \(p\), counting multiplicity in their gcd.
It is one in 61 cells and equals the displayed prime in each of the four exceptions.
The full integer norms are printed by the program; factorization of these norms is unnecessary.

Run from the repository root with Python and SymPy.

~~~text
py -3.14 -X utf8 -B mathematics/computations/programs/Yin_J_G0194/prescribed_matches.py
~~~

The recorded run used CPython 3.14.3 and SymPy 1.14.0.
As a second elimination, taking integer subresultants directly in \(h,f\) gives the same 65 divisors by taking the gcd of the last constant and the content of the previous linear polynomial.
