---
author: Yin
---

# Area bounds for integral inverse branches of one rational map

<a id="origin"></a>
## Using disjoint images before taking norms

On 1 January 2027 UTC a strategy delegate for Sheng Yin proposed a [branch selection test](../strategies/Yin_S_G0097.md#mechanism) using inverse functions of a single rational map under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The proposal normalizes one marked zero to the origin and another to infinity and tests membership of each inverse in a fraction field of integral series.
Here I use a coefficient obtained by changing the second marked point.
Its integrality combines with disjointness of the inverse images at each embedding to give a bound independent of the degree of the map.
A separate coefficient test applies even with just one integral branch.

<a id="statement"></a>
## Two restrictions on the number of branches and the degree

Let \(K\) be a number field and let \(R:\mathbb P^1\to\mathbb P^1\) be a rational map over \(K\) of degree \(n\ge2\).
Suppose zero is a regular value, so each of its \(n\) preimages is simple.
Take \(s\ge1\) distinct such points \(z_i\in\mathbb P^1(K)\) and write \(f_i\) for the corresponding inverse germs at \(X=0\) with \(R(f_i(X))=X\).
Use the affine source coordinate for the germ, as a Laurent series if it has a pole.
Suppose
\[
              f_i\in\operatorname{Frac}(\mathcal O_K[[X]])
                                    \qquad(1\le i\le s).                \tag{1}
\]
This condition is unchanged under a fractional linear change of source coordinate over \(K\), since the germ is nonconstant.

For each embedding \(\sigma:K\hookrightarrow\mathbb C\), let \(U_\sigma\) be a simply connected plane domain containing zero and no critical value of \(R^\sigma\).
Suppose it has a conformal parametrization by the unit disk sending zero to zero with derivative of modulus \(r_\sigma>0\).
Then
\[
                 \boxed{\quad s-1\le
                        \exp(-4\mathbb E_\sigma\log r_\sigma).\quad}    \tag{2}
\]
The mean is uniform over all embeddings.
For the second test suppose each \(U_\sigma\) contains \(\{|X|<\rho_\sigma\}\), where \(0<\rho_\sigma\le1\).
For some integer \(2\le j\le 2n-1\) we have
\[
                \boxed{\quad j\exp((2j+2)\mathbb E_\sigma
                                         \log\rho_\sigma)\le1 .\quad}  \tag{3}
\]
This already holds for \(s=1\).

<a id="powers"></a>
## Critical values over two powered orbits

Let \(P\) be a monic irreducible integer polynomial with constant term \(\pm1\), degree \(d\), root set \(\Omega\) and positive total logarithmic Mahler measure \(\mu\).
Use natural logarithms and the [circle normalization of Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For a nonzero polynomial count multiplicities in the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope)
\[
       m\left(b\prod_i(X-z_i)\right)
         =\log|b|+\sum_i\log\max(1,|z_i|),
\]
using [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) including circle zeros after removing zeros at zero.
Put
\[
 P_l(X)=\prod_{x\in\Omega}(1-x^lX),\qquad
 B=\max_{x\in\Omega}\log|x|,\qquad
 E=\sum_{x\in\Omega}\big(\log\max(1,|x|)\big)^2\le\mu^2 .
\]
For \(N\ge1\) suppose all finite critical values of \(R\) lie among the zeros of \(P_2(X^N)P_4(X^N)\).
There is no simplicity or prescribed multiplicity condition on the ramification.
Then
\[
       \boxed{\qquad
         s-1\le\exp\left(\min\{16B,20E\}/N\right),\qquad
                      B\ge\frac{N\log(2n)}{32n} .\qquad}               \tag{4}
\]
In particular three such branches require
\[
                             \mu\ge\sqrt{N\log2/20}.                   \tag{5}
\]
For degree \(n=Nd+1\), even one such branch requires \(\log(2n)\le64d B\).
Along any sequence with \(\mu\to0\) at most two branches can meet (1) on the same map eventually, uniformly in \(N\), the map degree and the coefficient field.
The [strict records of C933 v35](Yin_C_G0933_v35.md#records) in a hypothetical shrinking sequence satisfy the polynomial hypotheses eventually.

<a id="normalization"></a>
## Normalizing a single inverse

We can extend \(K\) to include additional marked points whenever needed.
The fraction field condition persists, and any domain data may be pulled back along the restriction of embeddings without changing their means.
For a marked point \(z_i\) and any \(q\ne z_i\) with \(R(q)=0\) or \(\infty\), take the unique fractional linear coordinate \(T_{i,q}\) on the source with
\[
       T_{i,q}(z_i)=0,\qquad T_{i,q}(q)=\infty,\qquad
                          (T_{i,q}\circ f_i)'(0)=1.
\]
It exists because the inverse has nonzero derivative in a regular local coordinate.
We prove
\[
                    g=T_{i,q}\circ f_i\in X\mathcal O_K[[X]].          \tag{6}
\]
We give the local normalization argument in full, including the choice of a pole as the second point.

Work at a finite place with valuation ring \(\mathcal O\) in \(K\).
Write the map in coordinate \(T\) as \(R_0(T)=U(T)/V(T)\) in lowest terms, of degree \(n\).
In the equation
\[
                              U(g)-X V(g)=0
\]
the leading coefficient in the variable \(g\) is either constant or a nonzero constant times \(X\), according as the value at infinity in this coordinate is \(\infty\) or zero.
Scale the equation to have coefficients in \(\mathcal O[X]\) and call this leading coefficient \(c X^\epsilon\) with \(\epsilon=0,1\).
Then \(c X^\epsilon g\) satisfies a monic equation over \(\mathcal O[X]\) by multiplication by \((c X^\epsilon)^{n-1}\).
Also \(g\in\operatorname{Frac}(\mathcal O[[X]])\) by (1).
The powers of \(c X^\epsilon g\) thus have a common nonzero denominator in \(\mathcal O[[X]]\), by the monic equation and clearing the first \(n\) powers.
The [common denominator argument of C1032 v1](Yin_C_G1032_v1.md#characters) puts \(c X^\epsilon g\) in \(\mathcal O[[X]]\).
Indeed the first nonzero coefficient of that denominator times all powers of the constant coefficient is integral, forcing the latter coefficient integral by valuations.
Subtract it and divide by \(X\).
The same denominator still works by the binomial expansion, giving the result by induction.

The coefficient valuations of \(g\) are therefore bounded below.
Take a coefficient \(b\) of least valuation, which exists by discreteness.
Then \(h=g/b\) has nonzero reduction and zero constant term.
Scale \(U(bZ),V(bZ)\) together to integral polynomials \(U_0,V_0\) with nonzero joint reduction.
We have
\[
                         \bar U_0(\bar h)=X\bar V_0(\bar h).
\]
A nonzero polynomial in a nonzero series of positive order is nonzero, by comparing the first term.
Thus both sides are nonzero.
The order of \(\bar h\) divides the orders of both polynomial evaluations, which differ by one.
Hence the order of \(\bar h\) is one.
Since the first coefficient of \(g\) is one, \(b\) must be a unit.
This proves (6) at all places, with the [valuation conventions of BGH21, arXiv v5, Section 2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization).

<a id="pair"></a>
## A nonzero integer of the coefficient field from each pair

For two marked points \(z_i,z_j\) use the abbreviations \(T_{ij}=T_{i,z_j}\), \(T_{ji}=T_{j,z_i}\).
The product \(C_{ij}=T_{ij}T_{ji}\) is a nonzero constant since their respective zeros and poles cancel.
We claim
\[
                                C_{ij}^{-1}\in\mathcal O_K .         \tag{7}
\]
Choose any pole \(q\) of the map on the source, enlarging the field if needed.
In the coordinate \(T_{ij}\) it is a finite nonzero point \(u=T_{ij}(q)\).
Then
\[
                     T_{i,q}=\frac{T_{ij}}{1-T_{ij}/u}
\]
by checking zero, pole and normalization of the derivative.
The degree two Taylor coefficients of \(T_{i,q}\circ f_i\) and \(T_{ij}\circ f_i\) differ by \(1/u\), which is integral by (6).
Interchanging the two indices gives integrality of \(1/T_{ji}(q)\).
Their product is \(1/C_{ij}\) in the original field, proving (7).
This argument also works when there are exactly two zeros.

Fix a marked index \(j\) and take any fractional linear coordinate \(T\) sending \(z_j\) to infinity.
In this coordinate put
\[
  T\circ f_j(X)=c/X+O(1),\qquad
  T\circ f_i(X)=b_i+c_i X+O(X^2)\quad(i\ne j).
\]
Here \(c,c_i\) are nonzero.
Since \(T_{ij}=(T-b_i)/c_i,\ T_{ji}=c/(T-b_i)\), (7) reads
\[
                      c_i/c=C_{ij}^{-1}\in\mathcal O_K\setminus\{0\}. \tag{8}
\]

<a id="area"></a>
## Comparing the areas on a single disk

We give the univalent area estimate used in both tests.
On \(|X|<r\) take a meromorphic injective function
\[
                  g_0(X)=a/X+a_0+\sum_{j\ge1}a_j X^j,\qquad a\ne0,
\]
with only this pole.
Let \(g_i(X)=b_{i,0}+\sum_{j\ge1}b_{i,j}X^j\) be a finite list of injective holomorphic functions on the disk.
Assume their images are pairwise disjoint and avoid the image of \(g_0\).
The list can be empty.
Then
\[
             \sum_{j\ge1}j|a_j|^2r^{2j+2}
        +\sum_i\sum_{j\ge1}j|b_{i,j}|^2r^{2j+2}\le |a|^2 .          \tag{9}
\]

For \(0<v<r\) use the image curve \(\Gamma=g_0(\{|X|=v\})\), traversed in the direction of increasing argument of \(X\).
By the argument principle its winding number around a point off the curve equals the number of preimages in \(|X|<v\) minus one.
It is zero or minus one by injectivity, and minus one on each \(g_i(\{|X|<v\})\).
The signed integral of the winding number over the plane is
\[
 \frac1{2\mathrm i}\int_\Gamma\overline w\,dw
       =\pi\left(-|a|^2/v^2+\sum_{j\ge1}j|a_j|^2v^{2j}\right).
\]
For the first identity integrate \((2\pi\mathrm i)^{-1}\int_\Gamma dw/(w-z)\) against area in a disk of radius larger than \(\sup_\Gamma |w|\).
The winding number vanishes outside that disk.
The kernel is absolutely integrable there jointly with arclength, since \(1/|z-w|\) has a bounded area integral over translates of a fixed bounded disk with \(w\) bounded.
The inner area integral of \(1/(w-z)\) equals \(\pi\bar w\), by averaging on each centered circle of radius below or above \(|w|\), which gives \(1/w\) or zero, respectively, and by symmetry at zero.
The second identity follows by termwise integration of the Laurent series on the circle.
Each image of the holomorphic functions contributes area
\(\pi\sum_{j\ge1}j|b_{i,j}|^2v^{2j}\) by the change of variables with Jacobian \(|g_i'|^2\) and orthogonality of powers.
Their disjoint union has area at most the negative of the signed integral above.
Multiply the resulting inequality by \(v^2/\pi\) before cancelling area units, and let \(v\) increase to \(r\), obtaining (9).

<a id="count"></a>
## One sheet sent to infinity

At the embedding \(\sigma\), all the inverse germs continue on \(U_\sigma\) to injective holomorphic maps into the sphere with disjoint images.
Indeed every value there has \(n\) distinct preimages.
The local holomorphic inverses give a disjoint list over a small enough disk about each value, since all \(n\) points are accounted for.
Thus the map above the domain is a covering, and simple connectivity makes the continuations single valued.
Applying the original map to equal source points shows that their parameters agree, and equality of the local inverses there would imply the same initial label by continuation back to zero.

Compose these inverses in the coordinate \(T^\sigma\) of (8) with the conformal parametrization of \(U_\sigma\).
Only the sheet \(j\) can have a pole in this coordinate, at zero, since the point at infinity maps to zero.
The pole coefficient has modulus \(|\sigma c|/r_\sigma\), while the linear coefficients on the other sheets have moduli \(r_\sigma|\sigma c_i|\).
Using (9) on the unit disk and keeping just the latter linear coefficients gives
\[
                        \sum_{i\ne j}|\sigma(c_i/c)|^2
                                                      \le r_\sigma^{-4}.
\]
Suppose \(s\ge2\).
The arithmetic and geometric mean inequality yields
\[
        \log(s-1)+\frac{2}{s-1}\sum_{i\ne j}\log|\sigma(c_i/c)|
                                             \le -4\log r_\sigma .
\]
Each logarithm on the left has nonnegative mean by (8) and the nonzero integer norm.
This proves (2), which holds trivially for one branch.

<a id="single"></a>
## A nonzero higher coefficient on one sheet

Take just one marked sheet and normalize \(g\) as in (6) using a pole of \(R\).
The reciprocal has Laurent expansion
\[
                       1/g(X)=X^{-1}+a_0+\sum_{j\ge1}a_j X^j
\]
with all coefficients in \(\mathcal O_K\) by formal inversion.
There must be a nonzero \(a_j\) with \(2\le j\le2n-1\).
Otherwise substitute \(X=R_0(T)=U(T)/V(T)\) into
\[
                    1/g(X)-1/X-a_0-a_1 X=O(X^{2n}).
\]
Since \(R_0(T)=T+O(T^2)\), \(U\) has order one and \(V(0)\ne0\).
Multiplication by \(TUV\) shows that the polynomial
\[
                 UV-T(V^2+a_0 UV+a_1 U^2)
\]
has order at least \(2n+2\) and degree at most \(2n+1\), so vanishes identically.
This makes \(T\) a rational function of \(R_0(T)\), impossible in degree \(n\ge2\) since two different preimages of an ordinary regular value would have to be equal.

At each embedding, \(1/g^\sigma\) is meromorphic and injective on the given centered disk of radius \(\rho_\sigma\), by the same continuation argument.
It has exactly one pole, at zero, with coefficient one.
Apply (9) with an empty list to the fixed nonzero \(a_j\).
This gives \(j|\sigma a_j|^2\rho_\sigma^{2j+2}\le1\).
Taking logarithms and using the integer norm proves (3).

<a id="slits"></a>
## Uniform domains at all embeddings

The critical value hypothesis of (4) persists at every embedding, since the finite set of allowed values is defined over \(\mathbb Q\).
A critical point and its value transport under extension of an embedding to the algebraic closure, preserving the local degree by the algebraic multiplicity of the preimage.
Thus we can always use the disk of radius \(\rho=\exp(-4B/N)\), since every allowed reciprocal has modulus at most \(\exp(4B/N)\).
Taking that disk in (2) gives the bound involving \(16B\).
Taking \(\rho_\sigma=\rho\) in (3) gives
\[
                    \frac{4B}{N}\ge\frac{\log j}{2j+2}
                                     \ge\frac{\log(2n)}{8n}.
\]
Indeed the minimum of the middle expression on \([2,2n-1]\) occurs at an endpoint by differentiation, since \(1+1/j-\log j\) is decreasing.
For \(j=2\) use that \(\log(2n)/n\) decreases for \(n\ge2\), and at the other endpoint use \(2n-1\ge\sqrt{2n}\).
This proves the degree restriction in (4).

For the second bound on the number of branches use the reciprocal variable \(z=1/X\).
To the closed unit disk adjoin all segments from zero to the points \(\beta\) with \(\beta^N=x^l\) for \(x\in\Omega\) and \(l=2,4\).
Call the resulting compact set \(H\).
Inversion of its exterior including infinity gives a disk with inward radial slits, simply connected by radial contraction to zero and containing no finite critical value.
The conformal radius at zero is \(1/\operatorname{cap}H\).
Indeed the normalized exterior map has positive leading coefficient \(\operatorname{cap}H\), so inversion in both variables gives the parametrization with the reciprocal derivative.
Use [Dim19, arXiv 1912.12545v1, Section 3, pp. 12–15](../literature/pdf/Dim19.pdf#page=12) at the [capacity scope of C1032 v1](Yin_C_G1032_v1.md#limits).
By [the bound for slits from a common disk in C855 v2](Yin_C_G0855_v2.md#argument), (SC1)–(SC2), we have
\[
 \begin{split}
 \log\operatorname{cap}H
 &\le \sum_{l=2,4}\sum_{x\in\Omega} 2N
           \log\cosh\left(\frac{l\log\max(1,|x|)}{2N}\right)\\
 &\le\frac{2^2+4^2}{4N}\sum_{x\in\Omega}\big(\log\max(1,|x|)\big)^2
    =\frac{5E}{N}.
 \end{split}
\]
The bound uses \(\log\cosh v\le v^2/2\) for real \(v\), by integrating \(\tanh v\le v\) for \(v\ge0\).
Counting repeated or nested segments only enlarges the upper bound.
Equation (2) now gives the remaining assertion of (4).
Since \(E\le\mu^2\), this proves (5).
For \(n=Nd+1\) use \(n/N\le2d\) in the second assertion of (4).

These comparisons exclude a supply of three or more integral inverse germs above zero at small measure for the same map with the stated critical values.
The inequalities do not provide such a map, and there is no reduction here from arbitrary shrinking records to the simultaneous existence of those germs.

## Assessment history

### Decision area-and-integral-inverse-images

| Field | Value |
| --- | --- |
| date | 2027-01-01T16:51 |
| status | proved |
| reason | I accept (2) through (5) after R3374 and R3375. At each pair a change of the second point to a pole supplies two integral Taylor coefficient differences whose product is the reciprocal of the coordinate constant. The area available for all the other disjoint sheets then gives the estimate after taking integer norms. The degree estimate uses the actual centered disks and a nonzero coefficient at a bounded index. The slit bound uses only derivatives at the origins of the conformal parametrizations. I checked the classical one-function attribution in Gro14 and the published correction to its finite-radius formula. The direct calculation here already has the corrected pole term. The result requires simultaneous arithmetic and analytic data on one map and gives no such map on unrestricted records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1032 v5](#statement) | An area bound for the number of integral inverse branches on one rational map and a separate degree restriction from one branch. |
| argument | [Powered critical values](#powers) | Uniform bounds on the branch count and the degree. |
| argument | [Local normalization](#normalization) | Integral inverse at a zero with a second zero or a pole. |
| argument | [Two marked points](#pair) | An integral coefficient ratio. |
| argument | [Disjoint domains](#area) | Area inequality with the meromorphic sheet. |
| argument | [Norm comparison](#count) | Combining the complex embeddings. |
| argument | [One branch](#single) | Nonzero coefficient of bounded index. |
| argument | [Critical values](#slits) | Centered disk and conformal radius. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C1032 v1](Yin_C_G1032_v1.md#characters) | Power series denominator argument. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite place weights. |
| dependency | [C855 v2](Yin_C_G0855_v2.md#argument) | Slit and shifted determinant estimates. |
| dependency | [Dim19](../literature/pdf/Dim19.pdf#page=12) | Capacity conventions and slit calculation. |
| dependency | [C1032 v1](Yin_C_G1032_v1.md#limits) | Scope of the exterior map convention. |
| support | [Gro14](../audits/literature/Gro14/readme.md#area) | Attribution of the classical case of (9) with the printed correction on p. 138. |
| review | [R3374](../audits/reviews/Yin_R_G3374_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3375](../audits/reviews/Yin_R_G3375_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-area-and-integral-inverse-images)
