# All nontorsion units at consecutive coefficients and nonunit degree at most 32

<a id="census"></a>
## The eight signed rows

For \(q\ge2,\ 0<U<V\) integers and \(\epsilon,\sigma\in\{-1,1\}\), take the polynomial
\[
 F_{q,U,V,\epsilon,\sigma}(X)=
 q(X^{U+V}+\epsilon)-\sigma(q+1)(X^V+\epsilon X^U).
\]
Let \(D\) be the total degree of its irreducible factors whose roots are not algebraic units, counting multiplicities.
The [native integer census](complement_census.py) finds exactly eight signed rows with \(D\le32\) and a nontorsion unit root.
All have \(q=2,\ \epsilon=1,\ (U,V)=(g,13g)\), with either value of \(\sigma\).
In every row the only nontorsion unit factor is the irreducible
\[
      S_{\sigma}(X^g)=X^{6g}-\sigma X^{5g}-\sigma X^{3g}-\sigma X^{g}+1
\]
with multiplicity one.

| \(g=\gcd(U,V)\) | \(U,V\) | \(D\) | Unit factor degree | Number of signed rows |
| ---: | --- | ---: | ---: | ---: |
| 1 | \(1,13\) | 8 | 6 | 2 |
| 2 | \(2,26\) | 16 | 12 | 2 |
| 3 | \(3,39\) | 24 | 18 | 2 |
| 4 | \(4,52\) | 32 | 24 | 2 |

Consequently the minimum nonunit degree over **all** consecutive-coefficient rows bearing a nontorsion unit is eight.
Every other primitive signed row bearing such a unit has nonunit degree at least 34, since \(D\) is even.
After a common dilation \(g\) that lower bound becomes \(34g\).
The earlier [degree-44 search](salem_directions.md#classification) restricted the signature and the degree of the primitive unit; this census permits every signature and bounds the degree of the complementary factors.
The positive-sign sextic and its pullbacks also occur in the [exact factorization of the height-two tower](../../../claims/Yin_C_G0901_v352.md#statement).

<a id="ranges"></a>
## Completeness of the finite loops

Fix a positive limit \(K\) on the nonunit degree.
Write \(U=gu,\ V=gv,\ (u,v)=1\) and \(D_0\) for the nonunit degree of the primitive parent.
For every root \(\alpha\) of that parent, the roots of \(X^g=\alpha\) are units precisely when \(\alpha\) is a unit.
Indeed, if \(\alpha\) and its inverse are integral, the monic equations for a \(g\)-th root and its inverse give their integrality by transitivity.
Being torsion is likewise preserved in both directions.
All parent roots are nonzero and the \(g\) preimages are distinct; a repeated parent root passes its multiplicity to every preimage.
Thus \(D=gD_0\), and every eligible row comes from a primitive nontorsion hit with \(D_0\le K\) and \(1\le g\le\lfloor K/D_0\rfloor\).

The [nonunit degree inequality](../../../claims/Yin_C_G0901_v395.md#degree) gives
\[
             2u\le K,\qquad q^{\,v-u}\le(2q+1)^K.
\]
These are the exact integer tests on the primitive direction.
Writing \(W=u+v\), one has \(W<(10/3)K\), since \((2q+1)^3\le(5q/2)^3<q^7\) for \(q\ge2\).
If \(q\ge7\), a primitive nontorsion algebraic unit has degree at least two and the [coefficient-height bound](../../../claims/Yin_C_G0345_v869.md#statement) yields
\[
             q\log((q+1)/2)\le 3W/2 .
\]
Both signs are allowed in that bound.
Since \(\log((q+1)/2)\ge\log4>1\), one has \(q<5K\) in this range.
The program loops through \(\max(6,5K)\) inclusively and additionally requires
\[
              (q+1)^{2q}<2^{2q}\,3^{3W}\qquad(q\ge7),
\]
which follows by exponentiation and \(e<3\).
All exclusion tests in the implementation use integer arithmetic.

<a id="reproduction"></a>
## Reproducing the integer factorizations

Run the following command at the repository root with Python and python-flint.

~~~sh
python -B mathematics/computations/programs/Yin_J_G0185/complement_census.py --limit 32
~~~

The recorded 64-bit Windows execution used CPython 3.14.3, python-flint 0.9.0 and FLINT 3.6.0.
The program factors each signed primitive parent over \(\mathbb Z\), multiplies back all factors with their content and multiplicities, and checks the total nonunit degree.
For a primitive irreducible factor, both leading and constant coefficients must have absolute value one for its roots to be units.
FLINT's exact cyclotomic test on these factors removes all torsion roots.
Each nontrivial pullback admitted by \(gD_0\le K\) is separately factored and its nonunit degree checked against \(gD_0\).
The output includes every signed row with the full coefficient vector of each nontorsion factor in ascending powers.

| Independently run limit \(K\) | Primitive signed parents factored | Additional signed pullbacks factored | Largest \(q\) passing the integer bounds | Successful original rows |
| ---: | ---: | ---: | ---: | ---: |
| 16 | 6,408 | 2 | 23 | 4 |
| 24 | 17,932 | 4 | 30 | 6 |
| 32 | 37,712 | 6 | 38 | 8 |

As a second calculation, exact factorization of the eight successful parents in SymPy 1.14 gave degrees \(6g,8g\), leading and constant coefficient pairs \((1,1),(2,2)\), and multiplicity one throughout.
For example at \(g=1,\sigma=1\) the complementary factor is \(2X^8-X^7-X^6+X^5+X^3-X^2-X+2\).
