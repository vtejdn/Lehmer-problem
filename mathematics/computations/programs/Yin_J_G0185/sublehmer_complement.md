# Testing for a unit below Lehmer's measure by the degree of the nonunit complement

<a id="census"></a>
## The original signed parents

For coprime integers \(2\le q<p\), integers \(0<U<V\), and \(\epsilon,\sigma=\pm1\), put
\[
 F=q(X^{U+V}+\epsilon)-\sigma p(X^V+\epsilon X^U).
\]
Let \(D\) be the total degree of the irreducible factors whose roots are not algebraic units, counting multiplicities, and let \(\rho\) denote Lehmer's degree-ten measure.
The [integer verifier](sublehmer_complement.py) checks all four signs, including exponents with a common divisor.
At \(D\le128\) none of these parents has a factor of multiplicative Mahler measure strictly between one and \(\rho\).
In fact, every nontorsion irreducible unit factor of degree at least 56 on these rows has measure at least \(1177/1000\).
All 25 factor occurrences which passed the original coefficient, complementary-degree and actual irreducible-degree tests are listed below.
Put
\[
 S=X^6-X^5-X^3-X+1,\qquad T=X^4-3X^3-X^2-3X+1,\qquad Q=X^2-3X+1 .
\]
Throughout the table \(q=2,\ (U,V)=(g,gv)\); each listed factor is irreducible of multiplicity one.

| \(p\) | \(v\) | \(g\) | \((\epsilon,\sigma)\) | \(D\) | Actual nontorsion factors of degree at least 56 | Occurrences |
| ---: | ---: | --- | --- | ---: | --- | ---: |
| 3 | 13 | \(10,\ldots,16\) | \((1,\pm1)\) | \(8g\) | \(S(\sigma X^g)\) | 14 |
| 5 | 4 | 63 | \((1,1),(-1,-1)\) | 126 | \(Q(\sigma X^{63})\) | 2 |
| 5 | 4 | 64 | \((-1,-1)\) | 128 | \(Q(-X^{64})\) | 1 |
| 5 | 4 | 64 | \((1,1)\) | 128 | \(X^{64}-X^{32}-1,\ X^{64}+X^{32}-1\) | 2 |
| 7 | 6 | \(62,63,64\) | \((1,1),(-1,-1)\) | \(2g\) | \(T(\sigma X^g)\) | 6 |

The split at \(g=64\) in the fourth row accounts for two factor occurrences in a single signed parent.
The \(D\le80\) run leaves only the first row at \(g=10\), with both signs and degree 60.
Since nonunit roots occur in inverse pairs, a factor of measure strictly between one and Lehmer's measure would require \(D\ge130\).

<a id="bounds"></a>
## Integer bounds at the original exponents

Write \(K\) for the limit on \(D\), \(W=U+V\), and \(R=1177/1000\).
The [Mossinghoff–Rhin–Wu degree theorem](../../../audits/literature/MRW08/Yin_U001.md#mrw08-u001) gives \(d\ge56\) for the degree of an irreducible factor of measure strictly between one and \(\rho\); the [rational isolation of the Lehmer root](../../../claims/Yin_C_G0901_v377.md#records) gives \(\rho<R\).
A primitive irreducible nonunit factor has measure at least two by its leading or constant coefficient.
For a nontorsion unit factor of degree \(d\ge56\) and measure \(1<M<R\), the [nonunit degree bounds](../../../claims/Yin_C_G0901_v395.md#degree) and [rational coefficient-height inequality](../../../claims/Yin_C_G0901_v397.md#arch) require
\[
     2U\le K,\qquad q^{V-U}\le(p+q)^K,\qquad (p/2)^{56}<R^W.
\]
Moreover \(W-D\ge56\).
For each fixed gap \(s=V-U\), the program takes the smallest integer \(l\) with \((p+q)^l\ge q^s\), and requires \(W-\max(2U,l)\ge56\).
The height comparison uses the exact integers \(2^{56}1177^W\) and \(p^{56}1000^W\).

Since \(R^4<2\), the height inequality gives \(224(\log_2 p-1)< W\).
Since \(p+q<2p\) and \(q\ge2\), the degree inequality gives \(W<D(2+\log_2 p)\).
Thus for \(K\le128\) one has \((224-K)\log_2 p<224+2K\), and in particular \(p<32\).
The program loops through every coprime \(2\le q<p\le31\).

<a id="factors"></a>
## Trace factorization, change of sign and inflation

The initial tests are performed at \(U,V\).
Only then does the program set \(g=(U,V),\ u=U/g,\ v=V/g\) and collect the eligible \(g\)'s for that primitive direction.
Removing a common exponent multiplies the nonunit degree by \(1/g\), since a root is an algebraic unit precisely when each of its \(g\)-th roots is an algebraic unit, with multiplicities preserved under taking preimages.

For \(t=X+X^{-1}\), each sequence \(P_i(t)\) below satisfies \(P_{i+1}=tP_i-P_{i-1}\).
The table gives the trace polynomial \(qP_a-\sigma pP_b\) of the primitive parent after removing the indicated forced endpoint factor.
Writing its degree as \(n\), the lift of a trace polynomial \(T\) is \(X^nT(X+X^{-1})\).

| Primitive row | \(P_0,P_1\) | \(a,b\) | Removed factor |
| --- | --- | --- | --- |
| \(u+v\) even, \(\epsilon=1\) | \(2,t\) | \((v+u)/2,(v-u)/2\) | \(1\) |
| \(u+v\) even, \(\epsilon=-1\) | \(1,t\) | \((v+u)/2-1,(v-u)/2-1\) | \(X^2-1\) |
| \(u+v\) odd | \(1,t-\epsilon\) | \((v+u-1)/2,(v-u-1)/2\) | \(X+\epsilon\) |

These are Laurent identities from the initial values and the recurrence; any further endpoint multiplicities are retained in the trace.
At primitive exponents, substituting \(-X\) transports \((\epsilon,\sigma)\) to \(((-1)^{u+v}\epsilon,(-1)^u\sigma)\).
The code factors two representatives and restores both signs before substituting \(X^g\), including for even \(g\).
It multiplies every integral trace factorization back to the input.
An irreducible trace factor \(T\) contains an integral trace exactly when its positive leading coefficient is one.
The solutions of \(X+X^{-1}=t\) are units exactly when \(t\) is integral.
Consequently each nonmonic trace factor contributes twice its degree times its multiplicity to the primitive nonunit degree \(D_0\).

The code requires \(gD_0\le K\) and \(2g\deg T\ge56\) before factoring each candidate monic lift and its reflected version at the original dilation.
If the primitive lift is cyclotomic, every preimage is torsion.
Otherwise the program tests the actual irreducible factors of the inflated lift for degree and torsion, and preserves their multiplicities.
There is no lower cutoff on primitive unit degree.

<a id="measure"></a>
## Integer certificates for the surviving measures

For a monic polynomial \(H\), passing from \(H(X^s)\) to \(H(X)\), and replacing \(X\) by \(-X\) with monic normalization, preserve Mahler measure.
The code uses these identities to share certificates.
Starting with the resulting monic polynomial \(C\) of degree \(n\), the \(k\)-th Graeffe iterate has roots \(\alpha^{2^k}\) as \(\alpha\) runs through the roots of \(C\).
Writing \(C=E(X^2)+XO(X^2)\), one iteration replaces \(C\) by \((-1)^n(E(X)^2-XO(X)^2)\).
Any coefficient of that iterate satisfies \(|c_j|\le\binom nj M(C)^{2^k}\) by the elementary symmetric function formula.
A certificate \((k,j)\) is the strict integer inequality
\[
       |c_j|\,1000^{2^k}>\binom nj\,1177^{2^k}.
\]
It proves \(M(C)>R>\rho\).
The following four integer inequalities cover the table, after sign reflection and exponent compression.

| Monic \(C\) | \(k\) | \(j\) | \(\lvert c_j\rvert\) | \(\binom nj\) |
| --- | ---: | ---: | ---: | ---: |
| \(S\) | 3 | 1 | 29 | 6 |
| \(T\) | 1 | 1 | 11 | 4 |
| \(Q\) | 0 | 1 | 3 | 2 |
| \(X^2-X-1\) | 1 | 1 | 3 | 2 |

<a id="reproduction"></a>
## Running the verifier

Run from the repository root with Python and python-flint.

~~~sh
python -B mathematics/computations/programs/Yin_J_G0185/sublehmer_complement.py --limit 80 --rows
python -B mathematics/computations/programs/Yin_J_G0185/sublehmer_complement.py --limit 128 --rows
~~~

The Windows runs used CPython 3.14.3, python-flint 0.9.0 and FLINT 3.6.0.
The argument \(\texttt{--rows}\) prints the original exponents, both signs, the actual nonunit degree and each surviving monic polynomial in the form \(C(X^s)\), with the coefficients of \(C\) in ascending powers.

| \(K\) | Original \((q,p,U,V)\) rows | Primitive \((q,p,u,v)\) groups | Signed primitive traces factored | Largest \(q,p,W\) respectively | Signed parents with a factor in the table | Factor occurrences |
| ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 80 | 3,480 | 2,996 | 5,992 | \(2,3,265\) | 2 | 2 |
| 128 | 28,644 | 24,010 | 48,020 | \(4,11,601\) | 24 | 25 |

A separate integer count used \(s=V-U\ge56\) and \(q^s\le(p+q)^{\min(K,W-56)}\) in place of the ceiling search and reproduced both parameter counts.
Direct factorization of the 24 successful original polynomials \(F(X)\) also reproduced exactly the 25 factors in the table.
The three trace formulas were separately checked as polynomial identities in 268 signed primitive examples with \(u\le7,\ v\le18\).
