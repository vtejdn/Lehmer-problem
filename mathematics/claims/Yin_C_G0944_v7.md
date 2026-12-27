---
author: Yin
---

# An upper bound for the span of every short relation over an extension of the abelian closure

<a id="origin"></a>
## Question

I developed this argument on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
A delegate studying [returns of high powers](Yin_C_G0345_v1006.md#limits) proposed testing an equation of degree one in two powers by forming a triple with another conjugate.
Here we bound the span for any fixed number of powers and any coefficient heights.
We fix all but one row of a determinant of conjugate powers.
For each remaining row, a vanishing subsum in the determinant expansion must cross a large gap among the exponents.
A single bound for sums of units will force a positive fraction of the conjugates to lie very close together in the metric given by the height of a quotient.
Transitivity and the height over the abelian closure rule out this concentration.

<a id="statement"></a>
## The span at the least degree of a power

Let \(\alpha\) be a nonzero algebraic number of infinite multiplicative order with [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
 \mu=m(P_\alpha)=[\mathbb Q(\alpha):\mathbb Q]h(\alpha),
\]
where \(P_\alpha\) is the primitive integer minimum with positive leading coefficient and \(h\) is the absolute logarithmic Weil height.
Use natural logarithms and put
\[
  \mathcal A=\mathbb Q^{\rm ab},\quad
  D=\min_{q\ge1}[\mathcal A(\alpha^q):\mathcal A],\qquad
  l=[\mathcal A(\alpha):\mathcal A]/D .
\]
Then \(D\to\infty\) whenever \(\mu\to0\) by [C345 v775](Yin_C_G0345_v775.md#compression).

Fix integers \(s\ge2,\ b\ge1\).
Consider relations
\[
     \sum_{j=1}^t a_j\alpha^{n_j}=0,\qquad
     2\le t\le s,\quad n_1<\cdots<n_t,\quad n_j\in\mathbb Z,\quad
     a_j\in\overline{\mathbb Q}^{\times},\quad
     [\mathcal A(a_2/a_1,\ldots,a_t/a_1):\mathcal A]\le b .
\]
Assume that no nonempty proper sublist of these actual summands has sum zero.
Let \(W=n_t-n_1\) and \(g=\gcd_{j>1}(n_j-n_1)\).
Then uniformly as \(\mu\to0\), for **every** fixed \(\epsilon>0\),
\[
 \boxed{\qquad
       W h(\alpha)=o(D^\epsilon),\qquad
                W/g=o(D^{1+\epsilon}).
       \qquad}                                                         \tag{1}
\]
Every list admitting a zero sum splits into minimal vanishing sublists, and the conclusion applies to each of them with its own span and gcd.
No restriction on \(W\) for a disconnected sum follows from these individual bounds.
The proof of (1) uses the [fixed sum estimate C933 v53, (2)](Yin_C_G0933_v53.md#statement), including its [source scope for the arithmetic Jacobian inequality](../audits/literature/Ope26u/Yin_U001.md#jacobian-evidence).

For comparison, combining (1) with the separate [lower bounds from C944 v6](Yin_C_G0944_v6.md#statement) gives on the same nondegenerate relations
\[
                   \log D\ll_{s,b} W h(\alpha)=o(D^\epsilon).
                                                                         \tag{2}
\]
The lower bound retains the additional source and verification requirements of C944 v6.
In particular that result is not used to obtain the upper bounds.

<a id="powers"></a>
## Reducing the field and the common exponent

It suffices to work on sequences with \(\mu\to0\).
Eventually \(\alpha\) is a unit, since \(\exp\mu<2\) bounds both extreme coefficients of its primitive minimum in absolute value.
Let \(z=\alpha^l\) and \(e=[\mathbb Q(\alpha)\cap\mathcal A:\mathbb Q]\).
By [the compression at a minimizing power](Yin_C_G0345_v775.md#compression),
\[
   [\mathcal A(z):\mathcal A]=D,\quad
   [\mathbb Q(z):\mathbb Q]=eD,\quad
   [\mathbb Q(\alpha):\mathbb Q(z)]=l,\quad
   m(P_z)=\mu .
\]
Indeed if \(q\) attains \(D\), the conjugates over \(\mathcal A(\alpha^q)\) multiply \(\alpha\) by the elements of a cyclic group of order \(l\).
In particular \(l\mid q\) and \(\mathcal A(\alpha^q)=\mathcal A(z)\).
The [relative lower bound over an abelian base](../audits/literature/AD07/Yin_U001.md#rational-base), applied at \(z\), gives
\[
       D h(z)=\mu/e\gg\frac{(\log\log(5D))^3}{(\log(2D))^4}.
                                                                         \tag{3}
\]
Thus \(D\to\infty\), \(e=O((\log D)^4)\).

Divide the original relation by \(a_1\) and put \(F=\mathcal A(a_2/a_1,\ldots,a_t/a_1)\).
Let
\[
                l_0=[F(\alpha):F(z)],\qquad w=\alpha^{l_0}.
\]
The extension splits \(T^l-z\) because \(F\) contains all roots of unity.
Its group embeds into the cyclic group of \(l\)-th roots of unity by the ratio of each image of \(\alpha\) to \(\alpha\).
Thus \(l_0\mid l\) and \(w\in F(z)\).
Also \(l\le [F(\alpha):\mathcal A(z)]\le b l_0\), so
\[
       F(w)=F(z),\quad D/b\le n=[F(w):F]\le D,\qquad
       d_w=[\mathbb Q(w):\mathbb Q]\le b eD,\quad m(P_w)\le\mu .         \tag{4}
\]
Here the lower bound on \(n\) follows from \([F(z):\mathcal A]\ge D\), and \([\mathbb Q(w):\mathbb Q(z)]\le l/l_0\) by the power equation.
The last inequality follows by multiplying this degree bound by \(h(w)=h(z)l_0/l\).

By the basis \(1,\alpha,\ldots,\alpha^{l_0-1}\) over \(F(z)\), each residue class of exponents modulo \(l_0\) has sum zero separately.
Consequently all exponents lie in one such class.
In particular \(l_0\mid g\).
After dividing out a common power and replacing \(\alpha^{l_0}\) by \(w\), the powers have exponents
\[
            0=m_1<m_2<\cdots<m_t=X=W/l_0,\qquad
                        Xh(w)=Wh(\alpha).
\]
Since \(h(w)\ge h(z)/b\), (3) shows that the first bound of (1) implies the second by first taking \(\epsilon/2\) in the former and using \(W/g\le X\).

Choose a largest consecutive exponent gap, of length at least \(X/(t-1)\).
The spans over \(F\) of the powers on the two sides have a nonzero intersection since the two partial sums are nonzero and opposite.
Select a basis from each side.
Their union is dependent and any minimally linearly dependent sublist in that union meets both sides.
Translate the least exponent in this sublist to zero.
Its new span \(T\) satisfies \(X/(t-1)\le T\le X\).
This permits us to work with a minimal linear dependence over \(F\), with no assumptions on the coefficients of this new dependence.

<a id="units"></a>
## Bounded products of conjugates

Suppose the first estimate in (1) fails.
After passing to a subsequence and making the preceding choices, the minimal dependent list has a fixed size \(2\le r\le s\), exponents
\[
           0=k_1<k_2<\cdots<k_r=T,\qquad
           H=T h(w)\gg D^\epsilon .
\]
Let \(\Omega\) be the \(n\) distinct conjugates of \(w\) over \(F\).
Take any list of at most \(r\) members of \(\Omega\) with repetition allowed and let \(E\) be the field they generate **over the rationals**.
The field \(F\) need not be contained in \(E\).
Writing \(d_E=[E:\mathbb Q]\), we have
\[
    d_E\le d_w^r,\qquad
    \delta_E=\frac{\log|\operatorname{Disc}E|}{d_E}
                  \le\log d_E+2r(d_w-1)h(w)=O_s(\log D)                \tag{5}
\]
on the tail for fixed \(b\).
For this, the monomials in the chosen entries with each exponent in \([0,d_w-1]\) span the field by successive reductions modulo the rational minimum.
A basis among them consists of algebraic integers.
The squared absolute determinant of their embedding matrix is at least the absolute field discriminant by the integral index.
At each embedding its row norm is at most \(\sqrt{d_E}\) times the product of the maxima of one and the moduli of the chosen entries, each to power \(d_w-1\).
Hadamard and (4) give (5).

Consider products of these entries, with exponents between zero and \(T\), and with signs.
They are algebraic units in \(E\), each of height at most \(rH\).
In any minimal nonempty vanishing sublist of at most \(r!\) such signed products, the quotient of any two terms has height
\[
                                  o(H),                                \tag{6}
\]
uniformly over the choices.
For two terms the quotient is \(-1\).
Otherwise take the negative of one term as \(g_0\) equal to the sum of the others.
No proper nonempty subsum of the latter vanishes.
Apply [C933 v53, (2)](Yin_C_G0933_v53.md#statement) with field \(E\), scale \(H\), number of summands one less than the size of the sublist, and \(u=\epsilon/(4r)>0\).
Indeed \(d_w\le b eD\le D^2\) eventually, so by (5) we have \(d_E^u(1+\delta_E)=o(H)\).
The projective height of the whole tuple is \(O_s(H)\), by summing individual heights.
Its common ideal is the unit ideal, all finite truncations and excesses vanish, and the archimedean expression \(P\) there is precisely the projective height by the product formula for \(g_0\).
Thus the projective height is \(o(H)\).
Projection to two coordinates bounds the height of their quotient by the same quantity.
If uniformity failed we could select one counterexample and specified pair at each index, fixing the sizes on a subsequence and applying the same argument.

This is the unit specialization of the reviewed estimate, including [R1994](../audits/reviews/Yin_R_G1994_v1.md#finding).
Its [arithmetic Jacobian input](../audits/literature/Ope26u/Yin_U001.md#jacobian) is used at the recorded statement and applicability depth.
The relative theorem and the external checks of the solution using that input do not give a separate challenge comparison for the Jacobian declaration.
No fixed bound on the degrees of the fields \(E\) has been substituted.

<a id="last"></a>
## One varying row

For \(v\in\Omega\) use the row \((v^{k_j})_{j=1}^r\).
The matrix of these rows has rank \(r-1\) and its kernel is spanned by a vector with every entry nonzero.
Indeed the coordinate matrix in the power basis of \(F(w)/F\) has these properties by minimal dependence.
Multiplying it by the square Vandermonde matrix on \(\Omega\) preserves the rank and gives the evaluation matrix.
These facts hold over \(\overline{\mathbb Q}\) by rank invariance under extending scalars.

Choose \(r-1\) independent rows once for this input and append the row of each \(v\in\Omega\) in turn.
The determinant is zero, and each summand in its permutation expansion is a signed product of the preceding type.
The vector of cofactors for the last row spans the kernel and is proportional to the vector of the original **minimal** dependence over \(F\).
Here the minimal dependence refers to the selected \(r\) powers.
For every nonempty proper subset of the last-row columns the sum of the determinant terms assigning the last row to that subset is nonzero.
Otherwise the same subset of the \(F\)-linear dependence vanishes at \(v\), hence at \(w\) by transporting it back over \(F\).
This would contradict minimality.

Fix a gap \(k_{a+1}-k_a\ge T/(r-1)\).
Partition the determinant terms into minimal nonempty vanishing sublists by successive removals.
At least one sublist meets both sides of this cut in the last-row columns by the nonzero partial sum just proved.
Choose two terms in that sublist assigning their last row on opposite sides, with the larger exponent in the numerator.
By (6) their quotient gives
\[
             h(c\,v^m)=o(H),\qquad m\ge T/(r-1) .                     \tag{7}
\]
For this input there are at most \((r!)^2\) possible pairs \((c,m)\), independent of \(v\), because \(c\) involves only the signs and the fixed \(r-1\) entries from the other rows in each term.
This remains true for a repeated row.
At least \(n/(r!)^2\) members of \(\Omega\) therefore obey (7) for a common pair.
For any two of these members \(v,v'\),
\[
                m h(v/v')\le h(c v^m)+h(c(v')^m)=o(H).
\]
Since \(H=T h(w)\), these pair distances are \(o(h(w))\) uniformly.

<a id="graph"></a>
## The product of a component

Let \(\tau\) be the maximum of \(h(v/v')/h(w)\) over the pairs in that subset.
Then \(\tau\to0\).
Join different members of \(\Omega\) when their quotient has height at most \(\tau h(w)\).
The graph on \(\Omega\) is transitive under the Galois group of the splitting field over \(F\), by invariance of absolute height.
Every closed neighborhood therefore has at least \(n/(r!)^2\) vertices.
The components are permuted transitively and there are at most \((r!)^2\) of them.
Each component has diameter at most \(3(r!)^2\).
Indeed on a shortest path the closed neighborhoods of every third vertex are disjoint, since the distances between them are at least three.

Fix a component \(B\) and put \(\gamma_B=\prod_{v\in B}v\).
Its orbit over \(F\) has size at most \((r!)^2\), so
\[
     [\mathcal A(\gamma_B):\mathcal A]\le b(r!)^2,\qquad
       h(\gamma_B)\le |B|h(w)\le d_w h(w)\le\mu .
\]
The [relative lower bound](../audits/literature/AD07/Yin_U001.md#rational-base) makes \(\gamma_B\) a root of unity eventually.
One can apply it over a finite abelian subfield containing the coefficients of the minimum over \(\mathcal A\), since that gives the same relative degree.
For any \(v\in B\) the triangle inequality along paths in the component now gives
\[
  |B|h(w)=h(v^{|B|}/\gamma_B)
      \le\sum_{v'\in B} h(v/v')
      \le 3(r!)^2 |B|\,\tau h(w).
\]
This is impossible for \(h(w)>0\) and \(\tau\to0\).
It proves (1).

<a id="limits"></a>
## Remaining range

The large-span argument is uniform in the heights of the original coefficients because they do not occur in the determinant terms.
It still requires bounded term count to bound the number of row patterns and the degrees of the fields used in the height estimate by a fixed power of the compressed degree.
It leaves the interval (2) open and supplies no short dependence for a general polynomial.

## Assessment history

### Decision spans-from-conjugate-rows

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:30 |
| status | proved |
| reason | I accept (1) and the separate comparison (2) after R2365. The terms of each determinant are units in a field generated by a bounded number of conjugates, regardless of the coefficient field of the original relation. The uniform height bound on each minimal zero sum therefore applies with a fixed positive exponent. The exceptional concentration would force a torsion product in each component and contradict the triangle inequality for height. I checked the reviewed prefix of C933 v53 and retain its statement and applicability scope for the Jacobian input. Only the lower side of (2) uses C944 v6. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C944 v7](#statement) | Uniform upper bounds on the span times height and the span divided by its exponent gcd. |
| argument | [Compression](#powers) | Relative extension, one residue class and a minimal dependence crossing a largest gap. |
| argument | [Unit sums](#units) | The rational compositum of a bounded list of conjugates and the height of each minimal subsum. |
| argument | [Last row](#last) | The cofactor vector, a crossing pair and a positive fraction of the conjugates. |
| argument | [Transitivity](#graph) | The diameter and degree bounds on the components and the contradiction with height. |
| argument | [Scope](#limits) | Independence of the original coefficient heights at fixed term count. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | The total measure convention. |
| dependency | [C345 v775](Yin_C_G0345_v775.md#compression) | Compression to a power of least relative degree. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#rational-base) | The lower bound over abelian fields, also used for products of components. |
| dependency | [C933 v53](Yin_C_G0933_v53.md#statement) | The projective unit specialization of (2). |
| dependency | [Ope26u](../audits/literature/Ope26u/Yin_U001.md#jacobian) | The input to C933 v53, with its quantified place selection. |
| dependency | [Ope26u](../audits/literature/Ope26u/Yin_U001.md#jacobian-evidence) | Verification scope for the relative arithmetic Jacobian. |
| dependency | [C944 v6](Yin_C_G0944_v6.md#statement) | The separate lower estimate in (2). |
| support | [R1994](../audits/reviews/Yin_R_G1994_v1.md#finding) | The fixed sum inequality and its source boundary. |
| review | [R2365](../audits/reviews/Yin_R_G2365_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-spans-from-conjugate-rows)
