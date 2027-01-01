---
author: Yin
---

# Simultaneous representatives of inverse Frobenius and the cost of the numerator over a substituted polynomial

<a id="origin"></a>
## Corrections over the original number field

On 1 January 2027 UTC I developed this test for Sheng Yin in [S100](../strategies/Yin_S_G0100.md#mechanism) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate observed the compulsory residue of each section of a numerator over \(P(X^p)\) and proposed testing products of representatives with equal index sums.
I use ordered products to bound all complementary quantiles of their heights.
For a simultaneous bound I use minors of a matrix of translated sections.
The key point is that one can discard a positive fraction of the sections for each fixed size of the minor, uniformly in the input.
This gives a lower bound for the sum of absolute coefficients even when the large coefficients are distributed very unevenly.

<a id="statement"></a>
## Individual and joint heights

Use natural logarithms and the [absolute logarithmic height of Smy08, arXiv v2, Sections 1–4, pp. 322–327](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Use the [finite valuations of BGH21, arXiv v5, Section 2, p. 4](../audits/literature/BGH21/Yin_U001.md#normalization).
For a nonzero vector \(z\) over a number field \(F\), let
\[
 H(z)=\frac{1}{[F:\mathbb Q]}
 \left(\sum_{\sigma:F\hookrightarrow\mathbb C}\log\max_i|\sigma z_i|
       +\sum_{\mathfrak q}\log\max_i|z_i|_{\mathfrak q}\right),
 \qquad h(w)=H(1,w).
\]
Here \(|w|_{\mathfrak q}=(\mathrm N\mathfrak q)^{-\operatorname{ord}_{\mathfrak q}w}\) for nonzero \(w\), with value zero at zero.
We use the [product formula and extension rule](Yin_C_G0904_v313.md#places).
In particular multiplying every entry by the same nonzero scalar preserves \(H\).

Let \(p\) be an odd prime, \(K\) a number field, \(x\) an algebraic unit of \(K\) with \(x\notin K^{\times p}\), and \(t\in\mathcal O_K/p\mathcal O_K\) with \(t^p=\bar x\).
Thus \(t\) is invertible.
For every \(0\le i<p\), take any \(v_i\in K\) integral at every prime above \(p\) with
\[
                    \bar v_i=t^{-i}.
\]
Reduction uses the whole ideal \(p\) after localization away from it.
Let \(y\) be any \(p\)th root of \(x\) and put \(b_i=y^iv_i\).
Order the heights \(h(b_i)\), \(1\le i<p\), as \(q_1\le\cdots\le q_{p-1}\), retaining repetitions.
Then
\[
 \boxed{\quad q_j+q_{p-j}\ \ge\ \tfrac12\log(p/2)
          \quad(1\le j<p),\qquad
       \frac1{p-1}\sum_{i=1}^{p-1}h(v_i)
          \ \ge\ \tfrac14\log(p/2)-\tfrac12 h(x).\quad}              \tag{1}
\]
The term \(v_0\) in the joint estimate below may be any lift of one.

For \(1\le k\le p\) let \(A\subseteq\mathbb Z/p\mathbb Z\) omit \(t_0\) classes with \(3k^3t_0<p\).
Then
\[
       \boxed{\quad H((b_i)_{i\in A})\ \ge\
           (1-1/k)\log p-\tfrac12\log k .\quad}                       \tag{2}
\]
In particular at the full set of indices this gives
\(\log p-\frac12\log\log p-O(1)\), by taking \(k=\lceil 2\log p\rceil\).
The conclusions are independent of the chosen root \(y\).

<a id="application"></a>
## A simple pole at every member of an orbit

Let \(P\) be the monic minimal polynomial of a nontorsion algebraic unit \(x\), put \(K=\mathbb Q(x)\), \(d=\deg P\), and assume \(x\notin K^{\times p}\) and \(\bar P\) squarefree modulo the odd prime \(p\).
Use the [circle integral of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) and its [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) from [Hay59, Part I, (1.2), pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including zeros on the circle.
Thus \(m(c\prod_i(X-z_i))=\log|c|+\sum_i\log\max(1,|z_i|)\) and \(\mu=m(P)=d h(x)>0\).
The power hypothesis is automatic at every [strict record of positive measure below \(\log2\)](Yin_C_G0933_v35.md#records).
Indeed a \(p\)th root in \(K\) would be a unit of degree at most \(d\) and positive measure at most \(\mu/p\).

Put \(Q=P(X^p)\).
Consider every integral Laurent polynomial \(R\) for which
\[
             f=\frac{F}{PQ},\qquad
             p f=\frac{XP'}{P}+\frac RQ,\qquad
             F=\frac{XP'Q+PR}{p}\in\mathbb Z[X,X^{-1}].             \tag{3}
\]
Since a root of \(P\) and its \(p\)th power have different heights, \(P\) and \(Q\) are coprime.
At every root \(z\) of \(P\), the coefficient of \(u^{-1}\) in \(f(z(1+u))\) is \(1/p\).
Conversely an integral Laurent numerator \(F\) giving those coefficients supplies an integral \(R\) by division of \(pF-XP'Q\) by the monic polynomial \(P\), after clearing negative powers.

Write
\[
 R(X)=\sum_{j}a_j X^j=\sum_{i=0}^{p-1}X^i R_i(X^p),\qquad
 C_i=\sum_{j\equiv i\bmod p}|a_j| .
\]
Every \(R_i(x)\) is nonzero.
Let \(D\) be the largest exponent of \(R\) minus its smallest, set \(W=D\mu/(pd)\), and let \(\|R\|_1=\sum_i C_i\).
For every \(1\le k\le p\) we have
\[
 \begin{split}
 \#\{i:e^W C_i\ge p^{1-1/k}/\sqrt k\}
       &\ \ge\ p/(3k^3),\\
 e^W \|R\|_1&\ \ge\ \frac{p^{2-1/k}}{3k^{7/2}} .
 \end{split}                                                         \tag{4}
\]
In particular
\[
          \boxed{\quad \log\|R\|_1+\frac{D\mu}{pd}
                    \ \ge\ 2\log p-\tfrac72\log\log p-O(1).\quad}     \tag{5}
\]
All constants are absolute.
There are always choices with \(D\le pd\) and \(\|R\|_1\le (pd+1)(p-1)/2\).
Consequently at fixed \(P\) the infimum of the left side in (5) is \((2+o(1))\log p\) along the indicated primes tending to infinity.

<a id="products"></a>
## Ordered products and a lower bound for the kernel

In \(K(y)^\times\) consider the subgroup generated by all the \(b_i\).
Every product with integer exponents takes the form \(y^r v\) with \(r\in\mathbb Z\), \(v\in K^\times\) a unit at all primes over \(p\), and \(\bar v=t^{-r}\).
Its label \(r\bmod p\) is intrinsic.
Indeed if \(y^a\in K\) for \(p\nmid a\), Bézout's identity and \(y^p=x\) give \(y\in K\).
Labels add on multiplication.
An element \(w\) of label zero thus belongs to \(K\), with \(w\equiv1\bmod p\) at every prime above \(p\), since \(t^p=\bar x\).
For \(w\ne1\),
\[
                       \log p\le h((w-1)^{-1})=h(w-1)
                              \le h(w)+\log2 .                       \tag{6}
\]
The lower bound uses the contributions at the primes above \(p\), including their ramification indices.
The upper bound follows from the ordinary triangle inequality at the embeddings and the ultrametric inequality elsewhere.
The same place formulas give subadditivity of height under products.

No nonidentity element of the kernel is torsion by (6).
A torsion element in the whole group therefore has \(p\)th power one.
Writing it as \(y^r v\) gives \(x^r v^p=1\), impossible for \(p\nmid r\) since \(x\notin K^{\times p}\).
This proves that the group is torsion free.
For the finite set of generators one can embed the group in a finite dimensional rational vector space by quotienting the free exponent space over \(\mathbb Q\) by the rational span of all integral relations.
An integer vector in this span has a positive multiple which is a relation, and hence is itself a relation.
Lexicographic order in a basis gives a translation invariant order.
Two nonempty finite subsets of sizes \(a,b\) thus have at least \(a+b-1\) distinct products, by first increasing the first factor with the second fixed at its least element and then increasing the second at the largest first factor.

Take the identity and the \(j\) elements of least height among the \(b_i\) with \(i\ne0\).
Take the identity and the \(p-j\) least in the same list for the second subset.
There are at least \(p+1\) distinct products, two of which have the same label.
Their quotient is a nonidentity kernel element of height at most \(2(q_j+q_{p-j})\).
This proves the first inequality in (1).
Sum over \(j\) and use \(h(b_i)\le h(v_i)+(i/p)h(x)\) for the second one.

<a id="minor"></a>
## Nonzero minors avoiding a prescribed set of indices

The following argument is over \(K\).
Let \(f_i=v_i\) for \(0\le i<p\), extend by \(f_{i+p}=x^{-1}f_i\) to \(i\in\mathbb Z\), and form the row vectors
\[
               u_i=(f_{i+j})_{0\le j<p},\qquad i\in\mathbb Z .
\]
Let \(T\) act on rows by shifting entries one place to the left, taking the first entry times \(x^{-1}\) as the last.
Thus \(Tu_i=u_{i+1}\) and \(u_{i+p}=x^{-1}u_i\).
For \(E=(\mathbb Z/p\mathbb Z)\setminus A\), a forbidden column of row \(i\) lies in \(E-i\).
We claim there is a nonzero minor of size \(k\) using only entries with \(i+j\bmod p\in A\).

Choose a set \(I\) of rows among \(0,\ldots,p-1\), of maximum size \(r\le k\), with the following property.
For every set \(J\subseteq\mathbb Z/p\mathbb Z\) with \(I\subseteq J\), \(|J|\le k\), these rows are linearly independent on the columns outside
\[
                          \bigcup_{a\in J}(E-a).
\]
The empty set qualifies.
If \(r=k\), take \(J=I\) and choose \(k\) independent columns there.

Suppose \(r<k\).
For each \(i\) outside \(I\) the larger set \(I\cup\{i\}\) fails the property for some \(J_i\).
On the corresponding columns the old rows remain independent, so \(u_i\) is a linear combination of the old rows there.
For \(i\in I\) use the row itself.
Consequently, for the matrix \(U\) of the \(r\) selected rows we have row vectors \(c_i\in K^r\) and column sets \(Z_i\) such that
\[
        u_i=c_i U\ \text{ outside } Z_i,\qquad
        Z_i\ \text{is a union of at most }k\text{ translates of }E.    \tag{7}
\]
Here and below the \(c_a\) indexed by the rows still in \(U\) are the corresponding coordinate rows.
Extend by \(c_{i+p}=x^{-1}c_i\) and \(Z_{i+p}=Z_i\).

We successively remove rows of \(U\), retaining all the representations (7) outside \(Z_i\cup Z\), for one common set \(Z\), initially empty.
The sets \(Z_i\) stay fixed.
At each stage \(U\) has rows indexed by a subset \(I'\subseteq I\) of size \(s\).
When \(s>0\), form the \(s\) by \(s\) matrix \(B\) whose row for \(a\in I'\) is the current \(c_{a+1}\).
We cannot have \(c_{i+1}=c_iB\) for all \(i\).
Otherwise \(c_i B^p=x^{-1}c_i\) for every \(i\), hence \(B^p=x^{-1}\operatorname{Id}_s\) by the coordinate rows.
Taking determinants would give \(x^{-s}\in K^{\times p}\) with \(0<s<p\), which is impossible.

Take \(i\) with \(c_{i+1}-c_i B\ne0\).
Shift \(u_i=c_i U\) by \(T\), then substitute the representations of \(u_{a+1}\) and \(u_{i+1}\).
We obtain a nontrivial relation
\[
                        (c_{i+1}-c_i B) U=0
\]
on the columns outside
\[
 Z'= Z\cup(Z-1)\cup(Z_i-1)\cup Z_{i+1}
                   \cup\bigcup_{a\in I'} Z_{a+1} .                    \tag{8}
\]
The shifted error sets use the minus sign because the entry at \(j+1\) moves to \(j\), also across the end of the row.
On those columns solve for a row having a nonzero coefficient in the relation.
Substitute this single expression in every \(c_j U\) and delete that row, replacing \(Z\) by \(Z'\).
The remaining coordinate rows are unchanged apart from the deletion of the coordinate.
This preserves the periodic scaling of the \(c_j\) and all the required representations.

At most \(k-1\) deletions are made.
Across the entire procedure the last union in (8) uses sets from the fixed list \((Z_{a+1})_{a\in I}\), accounting for at most \(k^2\) translates of \(E\).
The two sets involving the chosen \(i\) insert at most \(2k\) translates per deletion.
Every inserted translate occurs with at most \(k\) shifts in the final set, since each later step retains it and shifts it by minus one.
Including \(Z_j\) for any one last representation, there are at most
\[
                  k\big(k^2+2k(k-1)\big)+k\le 3k^3
\]
translates.
At size zero this would force \(u_j\) to vanish off a set of size at most \(3k^3 t_0<p\).
Every entry of \(u_j\) is nonzero.
The contradiction proves the claim about minors.

<a id="determinant"></a>
## Reduction at the full ideal

Choose the nonzero minor just obtained.
Its entries \(f_{i+j}=x^{-\lfloor(i+j)/p\rfloor}v_{(i+j)\bmod p}\) reduce to \(t^{-i}t^{-j}\) at \(p\).
They are units there.
Subtract multiples of the first row to clear the first column below the first entry.
All entries of the remaining rows are now divisible by \(p\) at every prime above it, including the full ramification index.
The determinant is therefore divisible by \(p^{k-1}\) there.

Multiply the rows by \(y^i\) and columns by \(y^j\).
The entries become \(b_{(i+j)\bmod p}\) in \(K(y)\), with no change in finite absolute values of the determinant.
At every finite place the determinant is bounded by the \(k\)th power of the maximum entry modulus, using the full vector in (2) to take this maximum.
Above \(p\) that maximum is one and there is the additional factor \(|p|_{\mathfrak q}^{k-1}\).
At an embedding the additional factor is at most \(k^{k/2}\), since each row has Euclidean norm at most \(\sqrt k\) times the maximum entry modulus and orthogonal projection can only decrease each successive row length in the volume formula.
Applying the product formula to the nonzero determinant gives
\[
             0\le k H((b_i)_{i\in A})+\tfrac k2\log k-(k-1)\log p .
\]
This proves (2).
Replacing \(y\) by another root multiplies each coordinate by a root of unity, preserving the heights in (1) and (2).

<a id="sections"></a>
## The compulsory residue of each section

In (3), reduction modulo \(p\) gives the equivalent condition
\[
                     \bar R=-X\bar P'\bar P^{p-1}.                   \tag{9}
\]
Indeed \(\bar Q=\bar P^p\), and we can cancel \(\bar P\) in the Laurent polynomial ring.
The right side has degree at most \(pd\).
Taking the centered integer representative of every coefficient gives the asserted upper bounds.

Over a splitting field of \(\bar P\) in characteristic \(p\) one has
\[
       X\bar P'\bar P^{p-1}
            =\sum_{\bar P(\gamma)=0}
                 \frac{X}{X-\gamma}
                 (X^p-\gamma^p)
                 \prod_{\eta\ne\gamma,\ \bar P(\eta)=0}(X^p-\eta^p).
\]
Here the factor \(X(X^p-\gamma^p)/(X-\gamma)\) is
\(\sum_{\ell=1}^{p}X^\ell\gamma^{p-\ell}\).
For the section with exponent \(i>0\), evaluating its polynomial in \(X^p\) at \(\gamma^p\) leaves only the summand with this \(\gamma\).
The value is \(\gamma^{p-i}\bar P'(\gamma^p)\), since raising to \(p\) permutes the roots.
For section zero the term \(X^p\) gives \(\gamma^p\bar P'(\gamma^p)\).

The algebra \(\mathbb F_p[Z]/(\bar P(Z))\) is reduced and finite, so taking \(p\)th powers is injective and hence bijective.
Let \(t\) denote the inverse image of \(Z\), also writing \(t\) for its evaluation at \(\bar x\) in \(\mathcal O_K/p\mathcal O_K\).
At \(Z=\gamma^p\) its value is \(\gamma\).
The section equalities for all roots imply the corresponding identities in this algebra by squarefreeness, hence also after evaluation at \(\bar x\).
The element \(xP'(x)\) is invertible modulo \(p\) by the unit hypothesis and coprimality of \(\bar P,\bar P'\).
Thus (9) yields
\[
                      v_i=-\frac{R_i(x)}{xP'(x)},\qquad
                      \bar v_i=t^{-i}\quad(0\le i<p).
\]
All sections are nonzero at \(x\).
This also proves \(R\ne0\).

<a id="length"></a>
## From the common denominator to absolute coefficients

For any nonempty set \(A\) of indices, cancel the common scalar in the projective height and multiply by \(y^{-j_0}\), where \(j_0\) is the smallest exponent of \(R\).
The new coordinates are
\[
                    \sum_{j\equiv i\bmod p} a_j y^{j-j_0},
                     \qquad i\in A.
\]
At every finite place these are integral.
At an embedding their moduli are at most
\((\max_{i\in A} C_i)\max(1,|\sigma y|)^D\).
Consequently
\[
              H((b_i)_{i\in A})\le\log\max_{i\in A} C_i+W .
\]
Take \(A\) to be all indices with \(e^W C_i<p^{1-1/k}/\sqrt k\).
If \(3k^3(p-|A|)<p\), the set is nonempty and this contradicts (2).
Counting the other indices gives (4).
Taking \(k=\lceil 2\log p\rceil\le p\) proves (5) and the upper bound after (5) gives the fixed input asymptotic.

The lower bound concerns the numerator \(R\) of the auxiliary summand with its span term.
Absolute coefficients and values of sections can be large even when contributions to the original rational function cancel.
The proof gives no upper estimate on the [joint circle integral](Yin_C_G1028_v20.md#statement) for the integral pair in (3) and supplies no conclusion on the unrestricted gap.

## Assessment history

### Decision inverse-frobenius-sections-and-absolute-length

| Field | Value |
| --- | --- |
| date | 2027-01-01T17:29 |
| status | proved |
| reason | I accept (1) through (5), the characterization (9) and the upper bound after R3383 and R3384. The carry in the power of the unit makes every row congruent to a scalar multiple of the first modulo the full ideal. Away from the omitted entries the shift would act on a smaller space with an impossible determinant unless a full minor survives. Each replacement uses only the fixed lists of error sets for the original rows and their successive translates, preserving the bound even after every row has been removed. The projective comparison cancels the entire derivative factor. The resulting coefficient estimate agrees to leading order with the centered lift at fixed input. It applies to the auxiliary numerator with its exponent span and gives no upper estimate for the original circle integral. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1036 v2](#statement) | Quantiles of individual heights, a projective lower bound after omissions, and a nearly quadratic absolute coefficient cost with the indicated span term. |
| argument | [Orbit](#application) | All integral choices and both bounds. |
| argument | [Height pairs](#products) | Kernel and ordered products. |
| argument | [Deleted entries](#minor) | Independence on the remaining columns. |
| argument | [Finite divisibility](#determinant) | Propagation at the full ideal. |
| argument | [Residue classes](#sections) | Section computation and centered lift. |
| argument | [Total length](#length) | Common scalar and exponent span. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Finite place weights. |
| dependency | [C904 v313](Yin_C_G0904_v313.md#places) | Height conventions. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C1028 v20](Yin_C_G1028_v20.md#statement) | Circle integral for comparison only. |
| review | [R3383](../audits/reviews/Yin_R_G3383_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3384](../audits/reviews/Yin_R_G3384_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-inverse-frobenius-sections-and-absolute-length)
