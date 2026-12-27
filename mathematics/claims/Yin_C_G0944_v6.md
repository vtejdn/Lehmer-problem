---
author: Yin
---

# Degree, width and coefficient height of relations over the abelian closure

<a id="origin"></a>
## Combining the two variable inputs

I developed this argument on 27 December 2026 UTC for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and [S19](../strategies/Yin_S_G0019.md#pullbacks).
A delegate proposed treating torsion phases by retaining all embeddings of a cyclotomic field in the local calculations.
Another proposed a [geometric comparison of widths](Yin_C_G0944_v4.md#statement) for varying rational coefficients.
We use that comparison over the actual abelian subfield of a compressed root field, including when that abelian subfield has no basis of roots of unity.
The proof of the width bound below does not assume any upper bound on the height of the coefficients in the given relation.
It uses the coefficients of a minimal linear dependence instead.
For a root of a large power the relevant degree can be much smaller than the original degree, so we keep track of the power at which this compression occurs.

<a id="statement"></a>
## Bounds with a fixed number of terms

Use natural logarithms and the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(h\).
For a nonzero algebraic number \(\alpha\) of infinite multiplicative order let \(P_\alpha\) be its primitive integer minimal polynomial with positive leading coefficient.
Write
\[
  \mu=m(P_\alpha)=[\mathbb Q(\alpha):\mathbb Q]h(\alpha)
\]
for the total logarithmic Mahler measure, including the leading coefficient.
Put \(\mathcal A=\mathbb Q^{\rm ab}\), the maximal abelian extension of \(\mathbb Q\) in the algebraic closure, and set
\[
  D=\min_{q\ge1}[\mathcal A(\alpha^q):\mathcal A],\qquad
  l=\frac{[\mathcal A(\alpha):\mathcal A]}D .
\]
Thus \(l\) is a positive integer.
The [power calculation of C345 v775](Yin_C_G0345_v775.md#compression) gives \(D\to\infty\) whenever \(\mu\to0\).

For a nonzero algebraic vector \(a\), let
\[
 h_{\rm pr}(a)=\sum_v n_v\log\max_i|a_i|_v,\qquad
 h_1(a)=\sum_v n_v\log A_v(a),
\]
where \(A_v\) uses the maximum at finite places and the sum of absolute values at infinity.
The absolute values extend those on the rational numbers with \(|p|_p=p^{-1}\), and \(n_v\) is the local degree divided by the absolute field degree.
The sums are independent of the containing number field and unchanged by a common nonzero scalar.
For \(t\) entries, \(h_{\rm pr}\le h_1\le h_{\rm pr}+\log t\).

Fix integers \(s\ge2,\ b\ge1\).
There are \(c_{s,b}>0\) and \(\mu_{s,b}>0\) such that whenever \(\mu<\mu_{s,b}\), every relation
\[
  \sum_{j=1}^t a_j\alpha^{n_j}=0,\quad
  a_j\in\overline{\mathbb Q}^{\times},\quad
  2\le t\le s,\quad n_1<\cdots<n_t,\quad n_j\in\mathbb Z,\qquad
  [\mathcal A(a_2/a_1,\ldots,a_t/a_1):\mathcal A]\le b
\]
of span \(W=n_t-n_1\) satisfies
\[
 \boxed{\quad
     W h(\alpha)\ge c_{s,b}\log(D+W/l),\qquad
     h_{\rm pr}(a)\ge c_{s,b}\log D .
       \quad}                                                         \tag{1}
\]
If no proper nonempty subsum vanishes we also have
\[
                         h_{\rm pr}(a)\ge c_{s,b}\log(D+W/l).           \tag{2}
\]
In particular every bounded projective height and bounded term count, with bounded degree of the ratios over \(\mathcal A\), imposes a positive gap on the measure of **every** such root.
The coefficients themselves need not be integral.
Arbitrary individual multiplications of the coefficients by roots of unity preserve the height and degree conditions.

For roots of degree \(d\) at which every power retains the full degree over \(\mathbb Q\), \(l=1\) and \(\log D\sim\log d\) as \(\mu\to0\).
This includes [shrinking strict records](Yin_C_G0933_v35.md#records).
For primitive integer coefficient vectors we then have \(\max_j |a_j|\ge d^{c_s}\) for some \(c_s>0\), at all exponent spans.
The argument uses the [relative ramification estimate with denominators](Yin_C_G0944_v5.md#statement) and [the degree estimate on a plane](Yin_C_G0944_v2.md#statement) with the [source qualifications](../audits/literature/ND26/readme.md#independent) of their inputs, including the [external verification scope for Ser26](../audits/literature/Ser26/Yin_U001.md#verification).

<a id="compression"></a>
## Keeping the same field on every remaining power

Consider any sequence with \(\mu\to0\).
Eventually \(\alpha\) is an algebraic unit since the absolute values of both extreme coefficients of \(P_\alpha\) are at most \(\exp\mu<2\).
Put
\[
  z=\alpha^l,\quad K=\mathbb Q(\alpha)\cap\mathcal A,\quad
  e=[K:\mathbb Q],\quad L=\mathbb Q(z),\qquad
  \psi(x)=\frac{(\log\log(5x))^3}{(\log(2x))^4}.
\]
Choose any \(q\) attaining \(D\).
Apply [C345 v775, (3)](Yin_C_G0345_v775.md#compression) with this \(q\).
The extension \(\mathcal A(\alpha)/\mathcal A(\alpha^q)\) is cyclic of degree \(l\mid q\), and
\[
 \begin{gathered}
   \mathcal A(z)=\mathcal A(\alpha^q),\qquad
   L\cap\mathcal A=K,\qquad [L:K]=D,\qquad
   \mu=eD h(z),\\
   [\mathbb Q(\alpha):L]=l .
 \end{gathered}                                                        \tag{3}
\]
For every \(g\ge1\), the field \(\mathcal A(z^g)\subseteq\mathcal A(z)\) has degree at least \(D\) over \(\mathcal A\) by minimality.
It is therefore the whole field \(\mathcal A(z)\).
Also
\[
 D=[\mathcal A(z^g):\mathcal A]\le [K(z^g):K]\le[L:K]=D,
          \qquad K(z^g)=L .                                          \tag{4}
\]
This checks the degree and the root field at the power used later for the discriminant.

By [Amoroso and Delsinne at the rational base](../audits/literature/AD07/Yin_U001.md#rational-base), applied to \(z\) over the abelian field \(K\), we have
\[
             D h(z)\gg\psi(D),\qquad \mu\gg e\psi(D).
\]
Thus \(D\to\infty\), \(e=O((\log D)^4)\), and \(h(z)\gg1/(D(\log D)^4)\) on the tail.
If every power of \(\alpha\) preserves the degree over \(\mathbb Q\), (3) gives \(l=1\) and \(d=eD\), proving the announced degree comparison.
In every case the logarithmic root discriminant of \(K\) satisfies
\[
       \delta_K\le\delta_L
          \le\log(eD)+2(eD-1)h(z)=O(\log D).                           \tag{5}
\]
The first inequality is the discriminant tower formula.
For the second use the [embedding determinant estimate](Yin_C_G0944_v1.md#fields) with the rational basis \(1,z,\ldots,z^{eD-1}\).
In particular no bound on a conductor in terms of \(e\) is needed.

<a id="relative"></a>
## Ruling out very small angular displacements over the base field

We will need an elementary fact for the units in (3) and (4).
Suppose the powers \(z^{m_1},\ldots,z^{m_t}\), with \(0=m_1<\cdots<m_t=X\) and fixed \(t\), have a nontrivial linear relation over \(K\).
Then
\[
                            X h(z)\not\longrightarrow0                 \tag{6}
\]
on any such subsequence.
The coefficients may have very different archimedean sizes at different embeddings of \(K\).
We prove simultaneous angular cancellation within the fibres over most embeddings under the opposite assumption.

Write \(z_{\sigma,j}\) for the \(D\) conjugates extending an embedding \(\sigma:K\to\mathbb C\), and \(\omega_{\sigma,j}=z_{\sigma,j}/|z_{\sigma,j}|\).
For \(1\le r\le X\) use the \(D\) distinct conjugates \(w_j=z_{\sigma,j}^r\) of \(z^r\) above \(\sigma\), by (4).
Write \(b_j=w_j/\max(1,|w_j|)^2\).
Use the [folded discriminant calculation](Yin_C_G0345_v108.md#phases) with \(\rho=\exp(-1/D)\).
At this embedding the logarithm of the absolute discriminant of the monic minimum of \(z^r\) over \(K\) satisfies
\[
 \begin{split}
 \sum_{i\ne j}\log|w_i-w_j|
    &\le 2(D-1)\sum_i\log^+|w_i|+\frac{D-1}{2}
            +\sum_{i\ne j}\log|1-\rho\overline b_i b_j|\\
    &\le 2(D-1)\sum_i\log^+|w_i|+\frac{D-1}{2}
          +D\log\frac1{1-\rho}
          -\rho\Big|\sum_i b_i\Big|^2 .
 \end{split}
\]
Here \(\log^+ x=\max(0,\log x)\) for \(x>0\).
The first step uses the factor \(\rho^{-1/2}\) in bounding each \(|1-\overline b_i b_j|\).
In the second, inserting the diagonal costs at most \(D\log(1/(1-\rho))\).
The series of the full double sum is \(-\sum_{n\ge1}\rho^n|\sum_i b_i^n|^2/n\).

The nonzero discriminant is integral over \(\mathbb Z\).
Its absolute norm from \(K\) is at least one, so the average of the left side over \(\sigma\) is nonnegative.
The average of \(\sum_i\log^+|w_i|\) is \(Drh(z)\).
Also \(|b_i-\omega_{\sigma,i}^r|\le|\log|w_i||\) and the mean of the latter over both indices is \(2rh(z)\), by the unit property.
Writing \(\mathbb E_\sigma\) for the uniform average over the \(e\) embeddings, Cauchy–Schwarz gives
\[
   \mathbb E_\sigma\left|D^{-1}\sum_j\omega_{\sigma,j}^r\right|
            \ll\sqrt{rh(z)+\log(2D)/D}+2rh(z) .
\]
Under \(Xh(z)\to0\) the right side is \(o(1)\) uniformly for \(r\le X\).
Use only the bounded number of positive differences among the \(m_i\).
The sum of these absolute means inside the expectation and the nonnegative quantity \(XD^{-1}\sum_j|\log|z_{\sigma,j}||\) has average \(o(1)\).
Choose one \(\sigma\) where this sum is \(o(1)\).

Normalize the embedded coefficient vector of the relation to have squared norm one and write \(B(Y)\) for the resulting polynomial.
All \(B(z_{\sigma,j})\) vanish.
Expansion of the square using the chosen phase averages gives
\[
                    D^{-1}\sum_j|B(\omega_{\sigma,j})|^2=1+o(1).
\]
On the other hand, for \(|z_{\sigma,j}|\le1\) each monomial changes by at most \(\min(1,X|\log|z_{\sigma,j}||)\) on radial projection.
For \(|z_{\sigma,j}|>1\) apply this same bound to \(Y^X B(1/Y)\) and the reciprocal root.
The coefficient length is at most \(\sqrt t\), so the average of the squares is at most \(tXD^{-1}\sum_j|\log|z_{\sigma,j}||=o(1)\).
This proves (6).

<a id="dependence"></a>
## A minimal dependence and a simple root

First suppose \(b=1\) in the statement, so after scaling all coefficients are in \(\mathcal A\).
We prove \(Wh(\alpha)\gg_s\log D\).
Otherwise there is a sequence with \(\mu\to0\) and \(Wh(\alpha)=o(\log D)\).
Since \([\mathcal A(\alpha):\mathcal A(z)]=l\), the powers \(1,\alpha,\ldots,\alpha^{l-1}\) are linearly independent over \(\mathcal A(z)\).
Group the terms of the given relation by their exponents modulo \(l\).
Each nonempty group gives a relation on powers of \(z\) over \(\mathcal A\), after removing the common residue.
Pick one and then choose a minimally linearly dependent subset of these powers over \(\mathcal A\).
The coefficients of this new relation can differ from the original ones.

Translate the least new exponent to zero and pass to a subsequence so that the number of terms \(t'\) is fixed.
Write the exponents as \(0=m_1<\cdots<m_{t'}=X\).
We have
\[
                X\le W/l,\qquad Xh(z)=o(\log D).                       \tag{7}
\]
All ranks of the lists of powers of \(z\) are the same over \(K\) and \(\mathcal A\).
Indeed the basis \(1,z,\ldots,z^{D-1}\) of \(L/K\) remains independent over \(\mathcal A\) by (3), so linear dependence can be checked on the same matrix of coordinates in \(K\).
Choose a vector \(c\in(K^\times)^{t'}\) for this unique relation up to scaling.
We have \(t'\ge3\) eventually by (4), which rules out dependence of two distinct powers.

The [minor calculation for rational relations](Yin_C_G0345_v1000.md#rows) works here over \(K\).
The evaluation matrix on the \(D\) extending embeddings has rank \(t'-1\) because the evaluation matrix for the basis above is an invertible Vandermonde matrix.
Choose \(t'-1\) independent rows.
Their signed maximal minors are proportional to \(c\) over a splitting field.
The local maximum of their moduli is bounded by the product of the row maxima times \((t'-1)!\) at infinity, without the factorial at finite places.
The row at a conjugate \(z'\) costs at most \(Xh(z')=Xh(z)\) in logarithmic height.
Taking the projective sum gives
\[
          h_1(c)\le\log(t'!)+(t'-1)Xh(z)=o(\log D).                    \tag{8}
\]
Minimal linear dependence excludes every nonempty proper zero subsum.
The vector \((m_j c_j)_j\) is independent of \(c\), so the root of \(\sum c_j T^{m_j}\) at \(z\) is simple.

Put \(g=\gcd(m_2,\ldots,m_{t'})\), \(N=X/g\), and \(\beta=z^g\).
The equation with the same coefficients and exponents \(m_j/g\) has a simple zero at \(\beta\) and still has no proper zero subsum.
By (4) and the lower height bound,
\[
      D\le N\le X=o(D(\log D)^5),\qquad \log N\sim\log X\sim\log D.      \tag{9}
\]
In particular \(D\gg N/(\log N)^5\).
The two uses of the same relative degree in (9) and the following argument are essential.

<a id="plane"></a>
## At the primitive width and at the original width

Apply [C944 v5, (2)](Yin_C_G0944_v5.md#statement) to \(\beta\) over \(K\), using the primitive exponent column of maximum entry \(N\).
The size and degree conditions follow from (5), (8) and (9).
The coefficient vector is \(c\), the root field is \(K(\beta)=L\), and its relative degree is \(D\).
We obtain
\[
                        \delta_L-\delta_K\ge (1-o(1))\log D .
\]
Return to \(z\), with monic irreducible minimum \(H\) of degree \(D\) over \(K\).
Apply the [finite discriminant comparison](../audits/literature/ND26/Yin_U003.md#nd26-u003-local) to this minimum, using \(K(z)=L\) and the [tower identity](../audits/literature/ND26/Yin_U003.md#nd26-u003-discriminant-use).
This gives
\[
         D_K(H)\ge D(\delta_L-\delta_K)\ge (1-o(1))D\log D .            \tag{10}
\]
The root whose minimum occurs in (10) is the one at width \(X\).

Apply the [coordinate choice](Yin_C_G0944_v4.md#coordinates) to the relation \(\sum c_j z^{m_j}=0\) over \(K\) with size parameter \(D\).
Indeed \(X=D^{1+o(1)}\) and we have verified the nondegeneracy of this relation.
The rank is at least two by (4), since every nonzero power of \(z\) has relative degree \(D\).
Use the [component choice](Yin_C_G0944_v4.md#lattice) and the [plane construction](Yin_C_G0944_v4.md#plane) there with the same \(z\).
The field may vary and the term count is fixed.
On a subsequence we obtain positive integers \(B,L_x\), a fixed \(0<\sigma<1\) and a divisor \(J_0\mid J\) in \(K[x,y]\), with \(J_0\) divisible by neither variable and
\[
 \begin{gathered}
     N_4=B\deg_y J_0\asymp_s X,\qquad
     \deg_x J\le L_x\le B N_4^{-\sigma},\qquad H\mid J_0(T,T^B),\\
     J_0(x,x^{B\bmod q}Y^q)\ \text{irreducible in }K[x^{\pm1},Y^{\pm1}]
                  \quad (1\le q\le\lfloor N_4^{\sigma/1000}\rfloor).
 \end{gathered}
\]
Here the lower bound on \(N_4\) uses the [coefficient-independent comparison of widths](Yin_C_G0944_v4.md#statement) on the component through the actual point.
No two terms of the parent coincide in the plane, so \(h_1(J)=h_1(c)=o(\log N_4)\) by (8).
The divisor \(H\) is squarefree with nonzero constant term.
Since \(\log N_4\sim\log D\), (10) gives the required lower bound with \(N_4\) in the logarithm.
By [C944 v2](Yin_C_G0944_v2.md#statement) with \(d=D\) there, \(D/N_4\to1\).

Consequently \(X\ll_s D\), giving
\[
                         Xh(z)\ll_s D h(z)=\mu/e\longrightarrow0 .
\]
This contradicts (6).
We have proved \(W h(\alpha)\gg_s\log D\) in the case \(b=1\), without assuming degree preservation over the rationals.

<a id="coefficients"></a>
## The coefficient field and the height of the given relation

For general \(b\) divide by \(a_1\) and take the product of the Laurent polynomial over the embeddings of its coefficient field over \(\mathcal A\).
With \(b'\le b\) the actual degree, this is a nonzero polynomial over \(\mathcal A\), after a monomial shift if necessary.
It vanishes at \(\alpha\) because one factor is the given relation.
The number of terms is at most \(s^{b'}\) and the extreme exponents give span \(b'W\).
Thus the bound just proved, with \(s^b\) in place of \(s\), gives \(Y=Wh(\alpha)\gg_{s,b}\log D\).

By the lower bound on \(h(z)\), \(W/l=Y/h(z)\ll YD(\log D)^4\).
It follows that
\[
      \log(D+W/l)\le\log D+\log(1+O(Y(\log D)^4))\ll_{s,b}Y .
\]
This proves the first inequality of (1).
For a relation without a proper vanishing subsum, divide the upper terms at each successive gap by the first power in that block.
The product formula applied to this nonzero sum gives
\[
                   (n_{j+1}-n_j)h(\alpha)\le h_1(a)
                       \qquad(1\le j<t),
\]
using the lower terms at \(|\alpha|_v>1\) and the upper terms elsewhere.
The same argument works for arbitrary algebraic coefficients in a common number field with \(\alpha\).
Summing and using \(h_1(a)\le h_{\rm pr}(a)+\log s\) gives (2) after decreasing the constant and the measure threshold.
For any relation take a minimal nonempty vanishing sublist.
The ratio degree bound persists because all new ratios lie in the same field.
The projective height of a sublist is at most that of the full vector, by the local maxima.
Thus the second inequality of (1) follows from (2) on this sublist.
For a primitive integer vector the finite maximum at every prime is one, giving \(h_{\rm pr}(a)=\log\max_j |a_j|\).
This completes the proof.

<a id="limits"></a>
## Scope

There is no bound here uniform as \(s\) or \(b\) grows.
Particularly, the norm step permits \(s^b\) terms.
A polynomial of small positive measure would itself supply a relation, but its coefficient count is unrestricted.
The estimate gives no procedure to extract a relation with the stated simultaneous bounds from such a polynomial.

## Assessment history

### Decision relations-over-the-abelian-closure

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:54 |
| status | proved |
| reason | I accept (1) and (2) after R2359 and the separate checks of v1, v2, v4 and v5.
The minimum power degree keeps the same relative field after division of the exponent gcd.
This transfers the field discriminant to the minimum at the original width, where the covering comparison gives a contradiction with angular cancellation within the fibres.
I checked the projective cost of the new minimal dependence separately from that of the given relation.
The conclusion allows arbitrary powers and fields of bounded degree over the abelian closure at fixed term count.
It retains the recorded source and external verification scope of the arithmetic estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C944 v6](#statement) | Span and coefficient height for bounded term count and bounded degree of the coefficient ratios over the abelian closure. |
| argument | [Power compression](#compression) | The least degree over the abelian closure, every remaining root field and the base discriminant. |
| argument | [Angular cancellation](#relative) | The separate discriminants and simultaneous choice of one base embedding. |
| argument | [Minimal dependence](#dependence) | Residue classes, projective minors, a simple root and the degree at primitive width. |
| argument | [Two widths](#plane) | The same field discriminant and the plane at original width. |
| argument | [Coefficients](#coefficients) | Norm over the abelian closure and the gap argument on the given list. |
| argument | [Scope](#limits) | Fixed number of terms and relative coefficient degree. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | The absolute height and the total measure. |
| dependency | [C345 v775](Yin_C_G0345_v775.md#compression) | The exact cyclic compression, including its ground field. |
| dependency | [AD07](../audits/literature/AD07/Yin_U001.md#rational-base) | The degree and height lower bound over an abelian field. |
| dependency | [C944 v1](Yin_C_G0944_v1.md#fields) | The embedding determinant for a rational power basis. |
| dependency | [C345 v108](Yin_C_G0345_v108.md#phases) | The folded pair estimate in the discriminant energy bound. |
| dependency | [C345 v1000](Yin_C_G0345_v1000.md#rows) | The determinant method for a minimal dependence. |
| dependency | [C944 v5](Yin_C_G0944_v5.md#statement) | Relative ramification at primitive width with the actual coefficients. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-local) | The local index comparison. |
| dependency | [ND26 U003](../audits/literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | The discriminant tower identity. |
| dependency | [C944 v4](Yin_C_G0944_v4.md#statement) | The uniform width bound for the component through the point. |
| dependency | [C944 v4](Yin_C_G0944_v4.md#coordinates) | Compression to a line with a sufficiently long shortest relation. |
| dependency | [C944 v4](Yin_C_G0944_v4.md#lattice) | The selected factor on the common lattice. |
| dependency | [C944 v4](Yin_C_G0944_v4.md#plane) | Plane specialization over a varying ground field, retaining the original coefficient vector. |
| dependency | [C944 v2](Yin_C_G0944_v2.md#statement) | Degree recovery for the squarefree divisor at original width. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The power preserving specialization to strict records. |
| support | [R2355](../audits/reviews/Yin_R_G2355_v1.md#finding) | The labelled ramification argument. |
| support | [R2353](../audits/reviews/Yin_R_G2353_v1.md#finding) | The moving-field plane estimate. |
| support | [R2356](../audits/reviews/Yin_R_G2356_v1.md#finding) | Factor width and the geometric constructions. |
| support | [R2358](../audits/reviews/Yin_R_G2358_v1.md#finding) | The passage to denominators and arbitrary ground fields. |
| support | [Ser26](../audits/literature/Ser26/Yin_U001.md#verification) | The external verification scope retained by (2.1). |
| review | [R2359](../audits/reviews/Yin_R_G2359_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-relations-over-the-abelian-closure)
