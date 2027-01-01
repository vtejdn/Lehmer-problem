---
author: Yin
---

# Critical values at every finite place and the height of their trace lifts

<a id="origin"></a>
## A conditional test for individual factors

On 1 January 2027 UTC I developed this deduction for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The discriminant investigation in [S86](../strategies/Yin_S_G0086.md#several-powers) led a strategy delegate to use the vanishing derivative at the critical points.
I recognized a connection with the [local charge of Jha and Thangadurai](../audits/literature/JT26b/readme.md#critical) and the [two-layer result of OpenAI](../audits/literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening).
For this application we can work in the first-order ring directly.
The vanishing derivative will be used in a separate integral coordinate at every place.
To pass through \(z+z^{-1}\) we must also control the charges at the two branch points of this map.

<a id="statement"></a>
## The conditional height bounds

**External hypothesis.**
Assume the first inequality of [OpenAI, Absolute spectral height inequalities on the projective line, 14 December 2026, Theorem 1.1, p. 1](../literature/pdf/Ope26w.pdf#page=1) with its stated period ring conventions.
All gap conclusions below use this hypothesis.
The [recorded inspection](../audits/literature/Ope26w/Yin_U001.md#audit-scope) covers its deduction conditional on the global comparison.
I do not assume numerical optimization or any new height theorem from the Jha and Thangadurai preprint.

Use the [absolute logarithmic Weil height](../audits/literature/BGH21/Yin_U001.md#normalization) \(h\) and natural logarithms.
For a nonzero algebraic number \(z\) of degree \(d\), use the [primitive integer minimal polynomial](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(P_z\) with positive leading coefficient \(a\).
In particular
\[
             d h(z)=m(P_z)=\log a+\sum_\beta\log^+|\beta|,
\]
where \(\beta\) runs through all roots of \(P_z\).
This is the total logarithmic Mahler measure, with \(\log^+ t=\max(0,\log t)\) for \(t>0\).

Let \(f:\mathbb P^1\to\mathbb P^1\) be a nonconstant rational map over \(\mathbb Q\) given by two integral binary forms of the same degree, without a common projective zero over \(\overline{\mathbb Q}\) or over \(\overline{\mathbb F}_p\) after reduction for any rational prime \(p\).
Let \(y\in\overline{\mathbb Q}\) be any finite critical value, so at some \(c\in\mathbb P^1(\overline{\mathbb Q})\) above \(y\) the local degree exceeds one.
We have
\[
 \begin{aligned}
 y&\in\mathbb Q\quad\text{or}\quad h(y)>0.0828,\\
 z+z^{-1}&=y,\quad z\text{ not a root of unity}
              \quad\Longrightarrow\quad
                    \boxed{h(z)>0.0024.}
 \end{aligned}                                                       \tag{1}
\]
The bounds apply without any assumption of algebraic integrality on \(c,y,z\).
In particular every nontorsion lift \(z\) in (1) satisfies \(m(P_z)>0.0048\).
The conclusion concerns each root and hence each such factor individually, with unrestricted degree of the map and of the algebraic points.

The hypothesis on \(f\) includes \(f=A/B\) with monic \(A,B\in\mathbb Z[X]\), \(\deg A>\deg B\ge0\), \(|\operatorname{Res}(A,B)|=1\).
It includes all monic integer polynomials.
In [the polynomial construction](Yin_C_G1022_v1.md#statement) or [the rational construction](Yin_C_G1022_v3.md#statement), every noncyclotomic irreducible factor of the primitive lift has total measure greater than \(0.0048\).
A positive measure of the full primitive lift is therefore greater than \(0.0048\) in either construction.
For the rational construction with \(\deg B\ge1\) we also have the stronger full bound
\[
                m(P)=0\qquad\text{or}\qquad
                  m(P)\ge \tfrac15\log(4/3),                       \tag{2}
\]
where \(P\) denotes the full primitive lift of the finite critical values in C1022 v3.
This includes the [exceptional composition](Yin_C_G1022_v5.md#exception).

<a id="charge"></a>
## The size of a first-order denominator

Take a finite Galois extension \(E/\mathbb Q\) containing all the points in question, and fix at each finite place \(v\mid p\) an embedding into \(\mathbb C_p\) inducing that place.
Write \(\nu_v=-\log|\cdot|_v,\ \nu_v(p)=\log p,\ \nu_v(0)=+\infty\), and \(n_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]\).
For nonzero \(x\in E\) take the integral coordinate \(t_v(x)=x\) if \(|x|_v\le1\) and \(1/x\) otherwise.
Use [the first-order ring of Ope26w, pp. 1, 8 and 10](../audits/literature/Ope26w/Yin_U001.md#first-order-ring).
At the chosen place, denote its integral period ring by \(A_{\rm inf}\), with surjective evaluation \(\theta:A_{\rm inf}\to\mathcal O_{\mathbb C_p}\), kernel \((\xi)\) and multiplicative representatives \(\langle t\rangle\) of integral elements.
Write
\[
 \mathcal H=A_{\rm inf}[1/p]/(\xi^2),\qquad
     \partial t=\theta\left((\widetilde t-\langle t\rangle)/\xi\right).
\]
Here \(\widetilde t\) denotes the image under the algebraic lift into \(\mathcal H\), a \(\mathbb Q_p\)-algebra map splitting evaluation on \(\overline{\mathbb Q}_p\).
The evaluation ideal of \(\mathcal H\) has square zero.
Division in this expression is unique modulo \(\xi\).
Any integral representative in \(A_{\rm inf}\) of the same \(t\) changes \(\partial t\) by an element of \(\mathcal O_{\mathbb C_p}\), since the representatives differ by \(\xi\) times an element of \(A_{\rm inf}\).
Put
\[
        j_v(x)=\max\{0,-\nu_v(\partial t_v(x))\},\qquad
        J_0(x)=\sum_{v\nmid\infty} n_v j_v(x).
\]
This notation uses only the spectral derivative.
No comparison with a presentation of Kähler differentials is required.

For \(x\notin\mathbb Q\), put \(c_v=|\nu_v(x)|,\ d_v=\min(c_v,\nu_v(\partial t_v(x)))\).
The [assumed inequality](../audits/literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) has the form
\[
 \sum_{v\nmid\infty} n_v\, b_2(c_v,d_v)<2h_2(x)-0.8588,\qquad
 b_2(c,d)=d-\left(\sqrt{2d_+}-\sqrt{2c-d}\right)_+^2 ,
\]
where \(a_+=\max(a,0)\), and \(h_2\) uses the Euclidean norm of \((1,\sigma x)\) at each archimedean embedding, with the same finite contributions as \(h\).
Only finitely many of the pairs are nonzero in the input theorem.
If \(d_v<0\), the local term is exactly \(-j_v(x)\).
If \(0\le d_v\le c_v\), then \(2c_v-d_v\ge d_v\), so the subtracted term is at most \((\sqrt2-1)^2 d_v\).
In particular the local term is nonnegative.
Using \(h_2(x)\le h(x)+\tfrac12\log 2\), from the corresponding pointwise comparison of the two norms, gives
\[
                     2h(x)+J_0(x)>0.8588-\log2>0.1656.              \tag{3}
\]
The last comparison follows from \(\log 2<0.6932\), as is seen by summing the exponential series at \(0.6932\) through degree seven.

<a id="chain"></a>
## A critical point in integral coordinates

Let \(t\in\overline{\mathbb Q}_p\) be integral, and \(G=U/V\) a quotient of integer polynomials with \(V(t)\) a local unit.
For \(a=\langle t\rangle\) the element \(V(a)\) is a unit of \(A_{\rm inf}\) by the unit test of [Ope26w, p. 10](../literature/pdf/Ope26w.pdf#page=10).
Thus \(G(a)\) is an integral representative of \(G(t)\).
Inside \(\mathcal H\) the algebraic lift and the square-zero expansion give
\[
         \widetilde{G(t)}=G(\widetilde t)
                     =G(a)+G'(a)(\widetilde t-a).
\]
For the quotient this follows by inverting \(V(a)+V'(a)(\widetilde t-a)\) to first order, with all higher terms zero.
Subtract an integral representative of \(G(t)\), divide by \(\xi\) and evaluate.
The difference between that representative and \(G(a)\) contributes an integral element, and \(\theta(G'(a))=G'(t)\).
Hence
\[
           \partial(G(t))-G'(t)\partial t\in\mathcal O_{\mathbb C_p}.
                                                                         \tag{4}
\]

Suppose \(y\ne0\).
At each finite place choose the source coordinate \(t\) equal to \(c\) or \(1/c\) to be integral, taking zero when \(c=\infty\) in the reciprocal chart.
In this chart specialize the defining forms at \((t,1)\) or \((1,t)\) as appropriate.
Their reductions cannot vanish together, by the hypothesis on the forms.
Therefore the quotient giving \(t_v(y)\) has a unit denominator.
When both values are units take the quotient giving \(y\).
The derivative of this quotient at \(t\) is zero, since passing to the chosen local coordinates preserves the order of the first nonconstant term.
Equation (4) gives \(j_v(y)=0\) at every finite place.
Equation (3) proves the first assertion of (1) for nonrational \(y\).
The omitted value zero belongs to the rational alternative.

<a id="lift"></a>
## Passing through the trace map

Suppose \(z+z^{-1}=y\) with \(z\) nontorsion.
Then \(y\ne0\) and \(z^2\ne1\).
At a finite place put \(t=t_v(z)\).
If \(|z|_v=1\) then \(t=z,\ t_v(y)=y\) and the function \(G(t)=t+t^{-1}\) has unit denominator at \(t\).
By (4) and the vanishing charge of \(y\), \((1-z^{-2})\partial z\) is integral.
Consequently \(j_v(z)\le \nu_v(z^2-1)\) there.
If \(|z|_v\ne1\), then \(|t|_v<1,\ |y|_v>1\) and
\[
            t_v(y)=\frac{t}{1+t^2},\qquad
            G'(t)=\frac{1-t^2}{(1+t^2)^2}
\]
for this quotient \(G\).
Its denominator and derivative are units.
Thus \(j_v(z)=0\) in this case.
In particular, at every finite place,
\[
       j_v(z)\le \log^+|z^2|_v-\log|z^2-1|_v.                        \tag{5}
\]
The right side is zero outside the unit case by the ultrametric inequality.

Apply [C345 v730, (1)](Yin_C_G0345_v730.md#statement) with argument \(z^2\), which is still nontorsion, using its [consecutive powers](Yin_C_G0345_v730.md#auxiliary).
Its \(t=1\) term has weight one and all remaining terms are nonnegative.
The right side of (5) sums with weights \(n_v\) to \(L_1(z^2)\) in that formula.
Since \(h(z^2)=2h(z)\) by the local height formula, we get for every integer \(N\ge2\)
\[
                 J_0(z)\le\frac{\log N}{N-1}
                           +\frac{2(N+1)}3h(z).                      \tag{6}
\]
In particular no assumption about the degree of \(z^2\) is made.

If \(z\notin\mathbb Q\), use \(N=42\) and combine (3) and (6).
They imply
\[
        \frac{92}3 h(z)>0.1656-\frac{\log42}{41}
                       >0.1656-\frac{3.74}{41}
                       >\frac{92}3\cdot0.0024.
\]
For the middle bound, the sum of the exponential series at \(3.74\) through degree ten exceeds \(42\).
If \(z\in\mathbb Q\), its nonzero numerator and denominator in lowest terms cannot both have modulus one, so \(m(P_z)=h(z)\ge\log2\).
This proves (1), and the degree of each nonrational \(z\) is at least two, giving the asserted lower bound on total measure.

<a id="outputs"></a>
## All critical values of a monic polynomial or a monic quotient

For the indicated \(A,B\), put \(a=\deg A\) and homogenize both polynomials to degree \(a\).
At the point at infinity the numerator has leading value one in every characteristic.
At every finite point the pair cannot vanish simultaneously.
Indeed [multiplication by \(B\) modulo the monic \(A\)](Yin_C_G1022_v3.md#elimination) has integer determinant \(\operatorname{Res}(A,B)=\pm1\), using the [root product convention](../audits/literature/JT26/Yin_U001.md#polynomial-conventions).
Thus \(B\) has a polynomial inverse modulo \(A\) over the integers and in every residue field.
This also covers \(B=1\).

By the [polynomial elimination](Yin_C_G1022_v1.md#content) and the [rational elimination](Yin_C_G1022_v3.md#statement) the lifted polynomial has nonzero constant coefficient, and each root arises from a finite critical value as in (1).
Every noncyclotomic irreducible factor of positive degree therefore has the stated bound by the characterization of [measure one](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
The outputs are primitive and the total logarithmic measure is additive, including the leading coefficients.
Thus a positive total measure is greater than \(0.0048\).
For a linear polynomial the lift is one by convention.

For (2), use the [unconditional bound outside the exception](Yin_C_G1022_v5.md#statement).
It remains to consider \(A=B^2+1\) with monic lifted output.
By [the exceptional factorization](Yin_C_G1022_v5.md#exception), for \(b=\deg B,\ G=\gcd(B,B')\) monic and \(U=B'/(bG)\),
\[
             Q(T)=\prod_{U(\xi)=0}(T-B(\xi))\in\mathbb Z[T],
             \qquad |Q(0)|=1,\qquad m(P)=2m(Q).
\]
Here \(Q\) is monic, with the empty product interpreted as one.
Apply the first part of (1) to the polynomial map \(B\) itself.
Each root of \(Q\) is a critical value of that map and an algebraic unit.
The rational ones are \(1\) or \(-1\).
Every nonrational one has height greater than \(0.0828\).
If \(m(Q)>0\) there is such a nonrational root, and its minimal polynomial has degree at least two and divides \(Q\).
Thus \(m(Q)>0.1656\) and \(m(P)>0.3312\), more than the required bound.
This finishes (2).

<a id="scope"></a>
## What this excludes

Under the stated spectral hypothesis the two constructions cannot supply a sequence of positive measures tending to zero, even by taking individual factors.
Conversely, if unrestricted strict records shrink, the traces of their roots eventually cannot be critical values of any of the stated maps under that hypothesis.
The maps may vary with the record.
For example \(f(X)=X^2-1\) has finite critical value \(-1\), giving only torsion lifts, consistent with (1).
The map \(X^2+3\) has finite critical value \(3\) and two nontorsion lifts, so the positive case need not be empty.
No representation of arbitrary small-height points by critical values has been established.
This is a restriction on one construction and leaves the full problem unresolved.

## Assessment history

### Decision conditional-critical-heights

| Field | Value |
| --- | --- |
| date | 2027-01-01T07:51 |
| status | proved |
| reason | I accept (1), the individual factor consequence and (2) as implications from the stated first inequality of Theorem 1.1 after R3215 and R3216. Integral representatives differ by integral first-order terms, and the change of chart at a nonunit respects the derivative bound even at a point above infinity in the source. The branch cost uses a nontorsion square, with no restriction on its degree. The stronger bound uses the units in the exceptional factorization. The global spectral hypothesis is unverified here. This decision provides neither a representation of arbitrary traces nor a uniform bound for all inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1022 v9](#statement) | Conditional height and total measure bounds for critical values and their trace lifts, including individual factors and the full exceptional quotient construction. |
| argument | [Finite denominators](#charge) | One inequality of the spectral theorem and the comparison of the two archimedean norms. |
| argument | [Integral charts](#chain) | Vanishing derivative at a critical point and the pointwise test at every finite place. |
| argument | [Inverse trace](#lift) | Contribution from the branch points, consecutive powers and the numerical threshold. |
| argument | [Monic inputs](#outputs) | Elimination, leading coefficients and the exceptional unit factors. |
| argument | [Range of the implication](#scope) | Shrinking records under the stated hypothesis and the missing representation. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Local degrees and absolute logarithmic height. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, its leading coefficient and the zero case. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#first-order-ring) | Evaluation, the algebraic lift and the unit criterion in the first-order ring. |
| dependency | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | Identification of the explicit external hypothesis and its variables. |
| dependency | [C345 v730](Yin_C_G0345_v730.md#statement) | The one-term bound with argument the square of a nontorsion point. |
| dependency | [C345 v730](Yin_C_G0345_v730.md#auxiliary) | Consecutive powers in the local sum. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#statement) | Polynomial construction with its boundary convention. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#content) | Primitive lift and finite critical values in the polynomial construction. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#statement) | Rational construction and its eliminated output. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#elimination) | Multiplication determinant and interpretation of its roots. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Root formula for the resultant. |
| dependency | [C1022 v5](Yin_C_G1022_v5.md#statement) | Full-lift alternative outside the composition. |
| dependency | [C1022 v5](Yin_C_G1022_v5.md#exception) | Unit values and doubled measure in the composition. |
| support | [Ope26w](../audits/literature/Ope26w/Yin_U001.md#audit-scope) | Limit of the inspection of the global comparison. |
| support | [JT26b](../audits/literature/JT26b/readme.md#critical) | Motivation for using the local denominator at a critical point. |
| review | [R3215](../audits/reviews/Yin_R_G3215_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3216](../audits/reviews/Yin_R_G3216_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-conditional-critical-heights)
