---
author: Yin
---

# Removing partial torsion orbits from determinants on mixed conjugates

<a id="origin"></a>
## Can partial torsion orbits improve a determinant on mixed conjugates?

A research delegate for Sheng Yin tested this question in working draft D52 on 28 December 2026 UTC under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [translation argument](Yin_C_G0954_v4.md#translation) motivates using several independent twists on a dense univariate input.
The [weighted power comparison](Yin_C_G0147_v280.md#statement) and the [comparison with torsion and rational powers](Yin_C_G0147_v284.md#comparison) concern one base orbit with specified finite contributions.
Here the base points can mix arbitrarily many conjugates, and their sets of twists can overlap without being equal.
The test combines the [Fourier factorization of a complete orbit](Yin_C_G0345_v404.md#determinant) with the [minor-square comparison](Yin_C_G0226_v1.md#projection-cost-identity).
The obstruction concerns the way a determinant is estimated and leaves the unrestricted gap open.

<a id="test"></a>
## Removing the twists from a proposed comparison

Work over a number field \(K\) containing all the entries below.
Use the absolute values extending the ordinary ones on \(\mathbb Q\) and [local weights](../audits/literature/BGH21/Yin_U001.md#normalization) \(\lambda_v=[K_v:\mathbb Q_v]/[K:\mathbb Q]\), writing \(\mathbb Q_v\) for the corresponding completion of \(\mathbb Q\).
For \(a\ne0\) put \(b_v(a)=-\log|a|_v\) at finite places and \(b(a)=\sum_{v\nmid\infty}\lambda_v b_v(a)\).
The product formula gives \(b(a)=\sum_{v\mid\infty}\lambda_v\log|a|_v\).

Let \(\Gamma\) be a finite abelian group with all its character values in \(K\).
At each base \(i\) use rows indexed by a nonempty subset \(A_i\subseteq\Gamma\) of size \(k_i\).
Partition the columns into nonempty groups \(J_\chi\) indexed by distinct characters of \(\Gamma\), with \(n_\chi=|J_\chi|\) and \(\sum_\chi n_\chi=\sum_i k_i=N\).
Consider
\[
 D=\det[\,\chi(a)x_{ij}\,]_{(i,a),\,j\in J_\chi}\ne0,\qquad
 F_i=[\,\chi(a)\,]_{a\in A_i,\chi}.
\]
For example, the \(x_{ij}\) may be Laurent monomials evaluated at tuples of conjugates and the columns grouped by their characters under coordinate twists.
There is no requirement that the selected rows form Galois orbits.

An assignment \(s\) chooses a set \(S_i\) of \(k_i\) characters at each \(i\), with \(I_\chi=\{i:\chi\in S_i\}\) of size \(n_\chi\).
Write
\[
 f_s=\prod_i\det F_i[:,S_i],\qquad
 M_{s,\chi}=\det[\,x_{ij}\,]_{i\in I_\chi,\,j\in J_\chi},\qquad
 T_s=\pm f_s\prod_\chi M_{s,\chi}.
\]
Keep the assignments \(\mathcal S\) with \(T_s\ne0\).
Then \(D=\sum_{s\in\mathcal S}T_s\) with signs given by the order of the rows and columns.
Indeed factor the matrix through the intermediate indices \((i,\chi)\), with the first factor block diagonal in \(i\) with blocks \(F_i\), and the second supported on columns \(J_\chi\) in row \((i,\chi)\).
Cauchy–Binet forces both size conditions and gives the expansion.

For every finite place take any lower bounds \(\beta_{s,\chi,v}\le b_v(M_{s,\chi})\), zero outside finitely many places.
Set
\[
 B=\sum_{v\nmid\infty}\lambda_v
      \min_{s\in\mathcal S}\left(b_v(f_s)+\sum_\chi\beta_{s,\chi,v}\right).
\]
Thus \(B\le b(D)\) by the ultrametric inequality, allowing a different minimizing assignment at every prime.
At each infinite place choose positive numbers \(w_{i\chi,v}\) and put
\[
 \begin{split}
 G_{i,v}^2&=\sum_{|S|=k_i}|\det F_i[:,S]|_v^2
                       \prod_{\chi\in S} w_{i\chi,v}^2,\\
 U&=\sum_{v\mid\infty}\lambda_v\sum_i\log G_{i,v},\\
 R_s&=\sum_\chi\left(\sum_{v\nmid\infty}\lambda_v\beta_{s,\chi,v}
      -\sum_{v\mid\infty}\lambda_v\sum_{i\in I_\chi}\log w_{i\chi,v}\right).
 \end{split}
\]
If \(w_{i\chi,v}\) bounds the Euclidean norm of \((x_{ij})_{j\in J_\chi}\) at \(v\), then \(U\) bounds the average log modulus of \(D\).
In fact the Gram matrix at base \(i\) is \(F_i\operatorname{diag}(\sum_{j\in J_\chi}|x_{ij}|_v^2)F_i^*\) at that embedding.
Cauchy–Binet gives its determinant by the displayed sum with the exact norms, and projecting away the preceding row groups can only decrease volume.
Thus the comparison retains the full Gram volume at each base.
Each \(R_s\) sums the finite lower bounds less the Hadamard costs of the untwisted minors.

For arbitrary positive \(w\), even trial bounds depending on a proposed value of the Mahler measure, one has
\[
 \boxed{\quad B-U\ \le\ -\tfrac12\log\sum_{s\in\mathcal S}\exp(-2R_s).\quad}       \tag{1}
\]
Indeed at each infinite place set
\[
 q_{s,v}=\frac{|f_s|_v^2\prod_i\prod_{\chi\in S_i}w_{i\chi,v}^2}
                   {\prod_iG_{i,v}^2}.
\]
Summing over the assignments gives at most one by expanding the denominator, since dropping the column counts and the nonvanishing restrictions permits every choice of the \(S_i\).
For each fixed \(s\), use it at every finite place and apply the product formula to \(f_s\).
This gives \(2(B-U-R_s)\le\sum_{v\mid\infty}\lambda_v\log q_{s,v}\).
Exponentiate and use the weighted arithmetic mean bound, then sum over \(s\) to obtain (1).

In particular a positive difference \(B-U\) requires a positive sum of untwisted differences for every assignment, hence some successful untwisted minor in each.
If all \(R_s\le0\), any extra finite divisibility and any saving across the archimedean row groups must together exceed \(\tfrac12\log|\mathcal S|\) to yield a positive difference.
This conclusion applies to nonnegative combinations of these comparisons by adding their respective bounds.

<a id="products"></a>
## Overlapping determinants and relative norms

Multiply \(x_{ij}\) in group \(J_\chi\) by a formal variable \(Y_{i\chi}\).
The resulting determinant polynomial has distinct monomials \(\prod_i\prod_{\chi\in S_i}Y_{i\chi}\) with coefficients \(T_s\).
With the exact finite values for the minors, \(B\) therefore uses the minimum valuation of the coefficients at each finite place.
Products of such polynomials can share variables, including when several determinants use the same rows.
Their minimum coefficient valuations add at every finite place, since dividing each factor by a coefficient of maximal absolute value leaves a nonzero reduction and the product of those reductions stays nonzero.
The same reasoning applies to a product of field conjugates forming a relative norm with the variables fixed.
It still gives additivity for a product in which the variables are permuted within each factor.
One may work in a common normal extension and use the normalized weights there.
Thus multiplication before taking coefficientwise divisibility gives exactly the sum of the individual finite contributions.
Specializing the variables to one, or identifying variables within a factor so that distinct assignments coincide, can supply additional cancellation outside this test.

<a id="univariate"></a>
## A scalar orbit and the missing arithmetic

Let \(p\) be prime.
For \(z_i=\prod_j\alpha_j^{e_{ij}}\) with integral exponents on the conjugates of a unit, independent \(p\)-th root twists of the \(\alpha_j\) give at most \(p\) distinct values at each \(i\).
The multiplier is \(\zeta^{\sum_j e_{ij}a_j}\) for a primitive \(p\)-th root \(\zeta\).
Even if different subsets of multipliers are chosen at each base, the ordinary Vandermonde on the selected points is covered by (1).
The columns of degrees \(0,\ldots,N-1\) split by residues \(c\bmod p\).
Each untwisted minor is an ordinary Vandermonde on the \(z_i^p\) for \(i\in I_c\), times \(\prod_{i\in I_c}z_i^c\).
The guaranteed factor from differences within base \(i\) is present in every term, since \(\det F_i[:,S_i]\) is alternating in its \(k_i\) row parameters \(\zeta^a\) and divisible over the integers by their Vandermonde.
This accounts for at least \(\binom{k_i}{2}\log p/(p-1)\) in \(b(f_s)\) from that base, since the nonzero differences are associates of \(1-\zeta\) and \(\prod_{j=1}^{p-1}(1-\zeta^j)=p\).

When all subsets are singletons and the \(z_i^p\) are distinct, every allocation of the \(N\) bases to the residue classes with counts \(n_c\) gives a nonzero term.
Thus if \(R_s\le0\) for every \(s\), the loss in (1) is at least \(\tfrac12\log(N!/\prod_c n_c!)\).
For complete orbits on \(d\) bases there is just one assignment and the exact absolute determinant at each embedding is
\[
         p^{dp/2}\left(\prod_i|z_i|^{p(p-1)/2}\right)
         \left|\prod_{i<j}(z_i^p-z_j^p)\right|^p .
\]
Here the row factors have product of absolute values one when \(\prod_i|z_i|=1\), as on a full unit orbit.
The Fourier factors of absolute value \(p^{p/2}\) per base follow from orthogonality.
The same unique assignment occurs on full \(\Gamma\)-orbits whenever \(D\ne0\), since each base must use every character.

<a id="measure"></a>
## Consequence for total Mahler measure

Suppose the original unit has degree \(d\) and total logarithmic Mahler measure \(\mu\), and set \(L_i=\sum_j|e_{ij}|\).
Enlarge \(K\) to contain all its conjugates.
The number of bases is now arbitrary.
The average of \(\log^+|z_i|_v\) over the infinite places is at most \(L_i\mu/d\), since every conjugate and its inverse have that average \(\mu/d\).
Let \(U_0\) be \(U\) with \(w_{ic,v}=\sqrt{n_c}\).
Taking instead \(w_{ic,v}=\sqrt{n_c}\max(1,|z_i|_v)^{N-1}\) bounds all row norms and adds at most \((N-1)(\mu/d)\sum_i k_i L_i\) to \(U_0\).
Hence a trial value \(t\ge0\) is excluded if
\[
                B>U_0+(N-1)(t/d)\sum_i k_i L_i.
\]
Apply (1) with \(w_{ic,v}=\sqrt{n_c}\exp((N-1)tL_i/d)\) to this numerical condition.
For every assignment it forces some residue \(c\) with
\[
 \sum_{v\nmid\infty}\lambda_v\beta_{s,c,v}
     >\tfrac12 n_c\log n_c+p(n_c-1)(t/d)\sum_{i\in I_c} L_i ,
\]
since \(p(n_c-1)\le N-1\).
This already excludes \(\mu\le t\) by ordinary Hadamard on the untwisted Vandermonde of the \(z_i^p\), since the prefactor \(\prod_{i\in I_c}z_i^c\) is a unit.
The implication uses the actual finite lower bounds supplied for that assignment and requires no a priori height bound on a smaller polynomial.

Actual cancellation can be arbitrarily large already with two singleton subsets.
For \(k\ge2\) take the conjugate units \(x,x^{-1}\) solving \(X^2-2^kX+1=0\) and the two rows at \(x,-x^{-1}\) with columns \(1,Z\).
The quadratic is irreducible since its rational roots would have to be \(1\) or \(-1\).
Both terms are units but the determinant is \(-2^k\).
This example has growing measure and supplies no gain for small measures.
A stronger test could use a finite lower bound using interactions between assignments on the actual shrinking inputs, or an archimedean saving between bases.
A deformation mixing several characters within one column also requires a separate estimate.

## Assessment history

### Decision partial-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-28T06:24 |
| status | proved |
| reason | I accept the implication at a fixed trial measure because each surviving assignment already contains a successful untwisted minor. This removes the indicated use of partial orbits and leaves open extra divisibility after specialization or volume savings between bases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Removal](#test) | Comparison (1) with arbitrary positive trial weights for nonzero determinants. |
| argument | [Removal](#test) | Expansion, volume of each group, product formula and the sum over surviving assignments. |
| argument | [Products](#products) | Exact coefficient minima with shared variables and relative norms. |
| argument | [Scalar orbits](#univariate) | Vandermonde reduction, singleton count and complete orbits. |
| statement | [Total measure](#measure) | Exclusion at the same trial value by an untwisted minor in each surviving assignment. |
| argument | [Total measure](#measure) | Local costs of monomials, row factors and the example of extra cancellation. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Absolute values and local weights. |
| support | [Kni14](../audits/literature/Kni14/readme.md#edition) | Cauchy–Binet and the use of the complex adjoint. |
| support | [Smy08](../audits/literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Vandermonde row estimates. |
| support | [C954 v4](Yin_C_G0954_v4.md#translation) | Motivation for the coordinate twists. |
| support | [C147 v280](Yin_C_G0147_v280.md#statement) | Comparison with weighted powers of one orbit. |
| support | [C147 v284](Yin_C_G0147_v284.md#comparison) | Specified finite contributions in the comparison. |
| support | [C345 v404](Yin_C_G0345_v404.md#determinant) | Comparison with the complete orbit factorization. |
| support | [C226](Yin_C_G0226_v1.md#projection-cost-identity) | Earlier comparison through real minor squares. |
| review | [R2442](../audits/reviews/Yin_R_G2442_v1.md#finding) | Isolated independent review of the determinant comparison, products, scalar applications, example and direct inputs. |

## Current assessment

[Selected decision](#decision-partial-orbits)
