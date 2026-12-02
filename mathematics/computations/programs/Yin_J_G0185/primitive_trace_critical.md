---
author: Yin
---

# Integer and modular evaluations of the primitive trace discriminant

<a id="evaluation"></a>
## Signed scalar and absolute discriminant

[The Python evaluator](primitive_trace_critical.py) uses standard-library integer arithmetic for \(q\ge2,\ u\ge1,\ (u,v)=1,\ v>(2q+1)u\).
In exact mode it prints the signed integer \(S\) of the critical trace resultant and the absolute discriminant \(\Delta\).
With \(\texttt{--modulus }M\), \(M\ge2\), it prints the least nonnegative residue of \(S\) modulo \(M\).
In this mode all quadratic powers and the scalar \(b^v\) are reduced during powering, and the program returns before constructing \(\Delta\).
The formula, parity conventions, and sign of \(S\) are those of the [primitive critical resultant](../../../claims/Yin_C_G0901_v336.md#statement).

Write \(p=q+1,\ L=2q+1,\ c=(u+v,2),\ n=(u+v-c)/2\).
The evaluator reduces the critical trace to \(a/b\) in lowest terms, with \(g_0=(q,v-u)(p,v+u)(L,v)\).
It computes the two pairs in \(U=SV\) by [binary powering](../../../claims/Yin_C_G0901_v336.md#algorithm) in the basis \(1,Z\), where \(Z^2=aZ-b^2\).
In exact mode division of one coordinate recovers \(S\); the program checks both coordinates, the negative sign and the exact division for \(\Delta\).

<a id="denominator"></a>
## Recovering the residue when the quadratic denominator is a nonunit

Let \(V=(b^c-Z^c)Z^n\).
Its two integer coordinates have gcd \(d_0=1\), except that \(d_0=2\) if \(c=2\) and \(a\) is even.
For a prime \(r\mid b\), reducing \(V\) modulo \(r\) gives \(-a^{n+c-1}Z\), whose second coordinate is nonzero.
At \(r\nmid b\), multiplication by \(Z\) has determinant \(b^2\), so the common valuation of the two coordinates is the one for \(b^c-Z^c\).
The latter pair is \((b,-1)\) for \(c=1\) and \((2b^2,-a)\) for \(c=2\).
Coprimality of \(a,b\) proves the stated gcd, including its exact dyadic valuation.

The program computes the pairs modulo \(d_0 M\), then divides all four resulting coordinates by \(d_0\) to obtain the divided pairs modulo \(M\).
If \(V/d_0=(x,y)\bmod M\), then \(\gcd(x,y,M)=1\).
A Bézout combination of \(x,y\) giving their gcd therefore evaluates to an invertible integer modulo \(M\).
The same combination on \(U/d_0\), followed by inversion of that integer, gives \(S\bmod M\).
Both coordinate congruences are checked before a result is printed.
This division works at denominator primes, at powers of two and for composite \(M\).

<a id="checks"></a>
## Exact rows, denominator primes and the two residues modulo 125

| \(q,u,v\) | \(c,n\) | \(g_0,a,b\) | Exact \(S\) | Exact \(\Delta\) |
| --- | --- | --- | ---: | ---: |
| \(3,2,17\) | \(1,9\) | \(3,137,68\) | \(-53281238818416469\) | \(16646581327982402529\) |
| \(2,3,19\) | \(2,10\) | \(2,116,57\) | \(-356472441902662930\) | \(396769326639485696\) |

| \(q,u,v\) | \(M\) | \(S\bmod M\) | Arithmetic checked |
| --- | ---: | ---: | --- |
| \(3,2,17\) | \(17^2\) | \(110\) | \(17\mid b=68\), so \(Z\) is a nonunit. |
| \(2,3,19\) | \(2^8\) | \(238\) | The two coordinates of \(V\) have gcd two; the run used precision \(2^9\). |
| \(8,2,37\) | \(5^3\) | \(25\) | \(c=1,\ n=19,\ (g_0,a,b)=(3,1777,888)\). |
| \(16,2,83\) | \(5^3\) | \(25\) | \(c=1,\ n=42,\ (g_0,a,b)=(17,2657,1328)\). |

At five the last two scalars both have valuation two and \(S/25\equiv1\bmod5\).
The separate local splitting formula multiplies this last residue by \(3\) and \(1\), respectively, giving distinct local behavior. [Good-prime square class](../../../claims/Yin_C_G0901_v336.md#split)

For an independent arithmetic comparison I constructed \(Q=qA_n-pA_{n-u}\) by the trace recurrence and used integer polynomial resultants and discriminants in SymPy 1.14.0.
The exact program outputs satisfied \(\Delta=|\operatorname{disc}Q|\) and \((-S)g_0^n=|\operatorname{Res}(Q,\Lambda)|\) in all four displayed rows.
The same two tests passed for all 75 rows with \(2\le q\le6,\ 1\le u\le4,\ 1\le v-Lu\le5,\ (u,v)=1\).
For each of those 75 rows the modular program output agreed with reduction of the exact signed scalar at \(M=2,4,8,16,17,24,125,221,289,625\).
For example the two small exact cases have \(Q\)-coefficient vectors in descending degree
\[
 (3,3,-28,-25,87,65,-100,-54,31,7),\qquad
 (2,0,-18,-3,56,18,-70,-30,30,12,-2).
\]
SymPy was used only for the comparison; the evaluator itself has no third-party dependency.

<a id="long"></a>
## A 301-digit exponent checked in two residue rings

Take \(q=8,\ u=2,\ v=3\cdot10^{300}+37\).
The modular runs returned \(S\equiv25\bmod125\) and \(S\equiv1975\bmod2197\), where \(2197=13^3\).
Only these local conditions were evaluated for this row.

For an exact check at five, \(g_0=3\) at both \(v\) and \(37\), and their values of \(a,b\) agree modulo 125.
The rank-two ring reduces to \(\mathbb F_{25}\) modulo five since \(a^2-4b^2\equiv3\bmod5\).
The bases \(Z,pb-qZ,pZ-qb,b\) are all units.
Raising a unit to the 24th power gives one modulo five; raising twice more to the fifth power gives one modulo 125.
Both \(v-37\) and the difference of the two \(n\)'s are divisible by 600, so the two modular pairs agree with the \(v=37\) reference row.

For a separate scalar check modulo 2197 the long row gives \(a\equiv1987,\ b\equiv765\).
The integer \(w=1512\) satisfies \(b(w^2+1)\equiv aw\) and \(\gcd(w(1-w),2197)=1\).
Substituting it directly in the defining scalar identity gives
\[
 765^n\big(w^v(9-8w)^2-(9w-8)^2\big)
          \big((1-w)w^n\big)^{-1}\equiv1975\pmod{2197},\qquad n=(v+1)/2.
\]
This check uses only modular powers and inversion of scalar integers.

<a id="reproduction"></a>
## Running the evaluator

From the repository root, the following PowerShell commands reproduce the exact and modular tables and the long row.
The retained runs used CPython 3.14.3.

~~~powershell
$tool = 'mathematics/computations/programs/Yin_J_G0185/primitive_trace_critical.py'
py -3.14 -B $tool 3 2 17
py -3.14 -B $tool 2 3 19
py -3.14 -B $tool 3 2 17 --modulus 289
py -3.14 -B $tool 2 3 19 --modulus 256
py -3.14 -B $tool 8 2 37 --modulus 125
py -3.14 -B $tool 16 2 83 --modulus 125
$longV = '3' + ('0' * 298) + '37'
py -3.14 -B $tool 8 2 $longV --modulus 125
py -3.14 -B $tool 8 2 $longV --modulus 2197
~~~

The domain checks returned exit code 2 with no result for the noncoprime input \(q=3,u=2,v=16\) and for \(q=8,u=2,v=37,M=1\).
