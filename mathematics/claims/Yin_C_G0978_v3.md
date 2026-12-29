---
author: Yin
---

# Rational presentations over varying cyclotomic fields

On 29 December 2026 UTC I investigated [the rotation test](../strategies/Yin_S_G0057.md#many) in draft D187 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
We extend [the reduction over fields of bounded degree](Yin_C_G0972_v4.md#statement) when the varying coefficients are evaluations of a group ring of cyclotomic integers.
A bound for the average height suffices to shorten a Taylor presentation.
We recover coefficients from linear equations after fixing only the exponent positions.
The result assumes a long initial agreement and analytic continuation with two omissions under the indicated twists.
It does not produce those data from a small polynomial.
The coordinating researcher suggested using linear equations for the coefficients and polynomial prime descent before the integer norm calculation.

<a id="statement"></a>
## Agreement with a formal quotient

Let \(\mathcal O\) be the ring of integers in \(\mathbb Q^{\rm cyc}=\mathbb Q(\mu_\infty)\), let \(\Delta\) be a countable torsion-free abelian group and put
\[
             R=\mathcal O[\Delta],\qquad L=\operatorname{Frac}(R).
\]
Each finite list of elements of \(R\) uses only a finitely generated free subgroup of \(\Delta\), so \(R\) is a domain.
For a circle-valued character \(\chi\) of \(\Delta\), evaluation at \(\chi\) sends the monomial \(Y^\delta\) of \(R\) to \(\chi(\delta)\).
Take homomorphisms \(\eta_i:\Delta\to\mu_\infty\) such that each fixed nonzero \(h\in R\) satisfies \(h(\eta_i)\ne0\) eventually.

Let \(\Gamma\) be free abelian of finite rank, possibly zero, with monomials \(X^v\).
For \(N_i\ge1\) take homomorphisms \(e_i:\Gamma\to\mathbb Z\) with \(\|e_i\|=O(N_i)\) in a fixed basis and \(e_i(v)\ne0\) eventually for each fixed \(v\ne0\).
For a formal sum \(H=\sum_v H_vX^v\) with \(H_v\in R\) write
\[
 H^\sigma_{i,\chi,\omega}(z)=
         \sum_v H_v^\sigma(\chi)\,\omega(v)z^{e_i(v)},\qquad
                   H_i=H^{\rm id}_{i,\eta_i,1}.
\]
Here \(\sigma\) embeds \(\mathbb Q^{\rm cyc}\) in \(\mathbb C\), acting only on constants, and \(\chi,\omega\) are circle-valued characters of \(\Delta,\Gamma\), respectively.
Use the same notation for other sums, with \(a_i=a(\eta_i)\) for \(a\in R\).

Take nonzero \(a,b,c,Z\in R\) and nonzero formal sums \(H,H^\dagger,Q\) over \(R\) on \(\Gamma\) with \(aQ=bH+cH^\dagger\) coefficientwise.
Take nonzero \(A_i,B_i,C_i\in\mathcal O[z]\) with
\[
 a_iA_i=b_iB_i+c_iC_i,\qquad A_i(0)=C_i(0)=1,\qquad
 B_i=z^{r_i}+O(z^{r_i+1}),\qquad r_i\ge0.
\]
Use [logarithmic Mahler measure](Yin_C_G0917_v20.md#determinant) and the uniform average over embeddings of a finite cyclotomic field containing the input polynomials at \(i\).
Assume
\[
 M_i=\mathbb E_\sigma\big(m(A_i^\sigma)+m(B_i^\sigma)+m(C_i^\sigma)\big)\longrightarrow0.
\]

Impose the following conditions for all sufficiently late \(i\).

* On the union of the three formal supports, \(e_i\) is nonnegative with finite fibers.
  For each \(t>0\) all supported \(v\) with \(e_i(v)\le tN_i\) lie in a fixed finite set for all sufficiently late \(i\) depending on \(t\).
  The initial terms in order of increasing \(e_i\) are \(X^{v_i},1,1\) for \(H,H^\dagger,Q\), respectively, with \(e_i(v_i)=r_i\).
* Whenever \(Z^\sigma(\chi)\ne0\), for every \(\omega\) the Taylor quotients
  \[
       \frac{H^\sigma_{i,\chi,\omega}}{Q^\sigma_{i,\chi,\omega}},
       \qquad
       \frac{(H^\dagger)^\sigma_{i,\chi,\omega}}{Q^\sigma_{i,\chi,\omega}}
  \]
  are holomorphic in the open unit disk with no zeros in the punctured disk.
* The order
  \[
                J_i=\operatorname{ord}_0\left(B_i/A_i-H_i/Q_i\right)
  \]
  satisfies \(J_i/N_i\to\infty\), allowing infinite order.
  The two relations give the same order for \(C_i/A_i-H_i^\dagger/Q_i\) since \(b_i c_i\ne0\) eventually.

For all sufficiently late indices with \(J_i=\infty\), divide \(A_i,B_i,C_i\) by their greatest common divisor normalized to have constant term one.
Each resulting polynomial has logarithmic measure zero at every embedding.

On any infinite subsequence with \(J_i<\infty\), after passing to a further subsequence there are nonzero \(P_*,Q_*\in R[\Gamma]\) with
\[
                 Q_*H=P_*Q,\qquad
       |\operatorname{supp}_\Gamma P_*|+|\operatorname{supp}_\Gamma Q_*|\le B       \tag{1}
\]
for an absolute \(B\).
There are also nonzero \(P',Q',T'\in R[\Gamma]\) with \(P',Q'\) coprime over \(L[\Gamma]\) and
\[
             aQ'=bP'+cT',\qquad Q'H=P'Q,\qquad Q'H^\dagger=T'Q.           \tag{2}
\]
All formal equalities hold coefficientwise.
For all sufficiently late \(i\) on this subsequence the initial terms of \(P',Q',T'\) in order of increasing \(e_i\) are \(X^{v_i},1,1\), respectively.
For every \(\sigma,\chi\), including those with \(Z^\sigma(\chi)=0\), each reduced entry has logarithmic measure zero on the torus of \(\Gamma\) after acting by \(\sigma\) and evaluating at \(\chi\).
For all sufficiently late \(i\) the three reduced polynomials specialized by \(\sigma,\chi,\omega,e_i\) have logarithmic measure zero for every choice of the twists.
In particular the actual specializations have measure zero at every embedding and satisfy
\[
            Q'_i(0)=T'_i(0)=1,\qquad P'_i=z^{r_i}+O(z^{r_i+1}).            \tag{3}
\]
The bound in (1) counts only exponents of \(\Gamma\) before reduction.

<a id="comparison"></a>
## Averaging the comparison at finite order

We have \(r_i=O(N_i)\) by testing any fixed exponent in the support of \(H\).
For large \(i\) we have \(a_ib_ic_i Z(\eta_i)\ne0\).
Every embedding of a finite cyclotomic field extends to an embedding \(\sigma\) of \(\mathbb Q^{\rm cyc}\) by extending successively along a nested exhaustion by finite cyclotomic fields, using [extension in characteristic zero](Yin_C_G0944_v15.md#valuation).
The actual specialized series under this embedding use the twists \(\chi=\sigma\circ\eta_i,\ \omega=1\), with \(Z^\sigma(\chi)=\sigma(Z(\eta_i))\ne0\).
Every coefficient of the two actual quotients \(H_i/Q_i,H_i^\dagger/Q_i\) belongs to \(\mathcal O\) by division by a series of constant one.

For \(J_i=\infty\) the Taylor identities persist at every embedding.
After the common division each pair is coprime since all three scalars are nonzero.
A nonzero interior root of the reduced denominator would give a pole, and the two omissions exclude nonzero interior roots of the reduced numerators.
Their first coefficients and that of the denominator are one, so [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives the assertion.

For \(J_i<\infty\) put \(j_i=\lfloor J_i/2\rfloor\), so \(j_i/N_i\to\infty\) and \(J_i>2r_i\) eventually.
Use the rows
\[
             x=(A_i,B_i,C_i),\qquad y=(1,H_i/Q_i,H_i^\dagger/Q_i).
\]
The minor \(x_1y_2-x_2y_1\) has order \(J_i\) since \(A_i(0)=1\).
The cross product is proportional to \((a_i,-b_i,-c_i)\), so all three minors \(x_jy_k-x_ky_j\), \(j<k\), have first nonzero coefficients \(d_{jk}\) at order \(J_i\).
Choose a finite cyclotomic field containing the input polynomials, the three scalars and the three nonzero algebraic integers \(d_{jk}\).
For each embedding of this field choose one extension to \(\mathbb Q^{\rm cyc}\) for the series.

The [cross product argument of C972 v2](Yin_C_G0972_v2.md#cross) applies to this finite family of analytic rows.
Indeed its comparison on smaller disks is pointwise in the embeddings before averaging and uses just the two relations, the initial coefficients and the indicated zero conditions, with total averaged zero cost bounded by \(M_i\).
The norm inequalities \(\mathbb E_\sigma\log|\sigma d_{jk}|\ge0\) hold over the chosen finite field.
They supply both the contraction in that argument and the bounds on the negative logarithms for the [recovery of row heights](Yin_C_G0972_v2.md#rows).
These steps use no common finite field for the later Taylor coefficients.
The mean \(M_i\) is unchanged on extending the field, by equal embedding multiplicities.
Thus [estimate (1) there](Yin_C_G0972_v2.md#statement) holds for these chosen extensions, and
\[
         \mathbb E_\sigma h_{1/j_i}(A_i^\sigma,B_i^\sigma)
                   \ll 1+M_i+\log^+(j_i/J_i)\ll1 .
\]
Here \(h_s\) integrates the logarithm of the maximum modulus at radius \(e^{-s}\) against probability arclength.
The height of \(y\) is nonnegative since this row contains one.

Apply [the short Taylor presentation of C975 v3](Yin_C_G0975_v3.md#statement) with \((U,V)=(A_i,B_i)\), \(n=j_i+1\) and \(s=1/j_i\).
The finite-place contribution vanishes by integrality and \(A_i(0)=1\), and \((n-1)s=1\).
The height parameter is therefore bounded absolutely for sufficiently late \(i\).
We obtain polynomials \(D_i,E_i\) over the chosen finite field with at most \(B\) terms in all, \(D_i(0)=1\), and
\[
                  D_iH_i-E_iQ_i\equiv0\bmod z^{j_i+1}.                 \tag{4}
\]
Indeed \(D_iB_i-E_iA_i\) vanishes through \(j_i<J_i\), and \(A_i,Q_i\) have constant one.

<a id="lifting"></a>
## Recovering the coefficients from the surviving positions

Use the [diagonal selection in C345 v1033](Yin_C_G0345_v1033.md#lifting) on the positions alone.
Fix the two support sizes on a subsequence and list positions in each polynomial by increasing exponent.
For each position with exponent \(l_i\) and each \(v\in\Gamma\), stabilize the truth of \(l_i=e_i(v)\) by countable diagonal selection.
Retain the position at \(v\) if equality holds eventually and discard the position if there is no such \(v\).
Separation gives uniqueness, and positions in the same polynomial have distinct retained exponents.
In particular the constant of \(D_i\) is retained at zero.

Put unknown coefficients in \(L\) at the retained positions of \(D_i,E_i\), giving Laurent polynomials \(D,E\), and prescribe \([X^0]D=1\).
Consider the linear equations
\[
                      [X^w](DH-EQ)=0\qquad(w\in\Gamma).               \tag{5}
\]
For each fixed \(w\), the coefficient at \(e_i(w)\) in (4) vanishes eventually since \(e_i(w)=O_w(N_i)\), with negative exponents counted as zero.
Only a fixed finite set of supported \(v\) of \(H,Q\) can contribute, since \(e_i(v)\le e_i(w)\) is necessary.
Include also all supported \(w-v'\) for retained positions \(v'\) in the appropriate multiplier.
For each candidate \(v\) the relevant test is exactly \(l_i=e_i(w-v)\).
Thus the equation at \(e_i(w)\) eventually agrees with (5) when its matrix entries are evaluated at \(\eta_i\) and its unknowns are assigned the actual coefficients of the retained positions.
This works simultaneously for every fixed finite subsystem.

The coefficient and augmented matrices of such a subsystem, including the prescribed constant, have entries in \(R\).
Their ranks over \(L\) agree with their respective specialized ranks for all sufficiently late \(i\), since a fixed nonzero minor remains nonzero eventually.
Hence each finite subsystem is consistent over \(L\).
The augmented rows span a finite-dimensional space, so solving for a finite basis of rows solves all the equations.
Clear a common nonzero denominator in \(R\) to obtain \(Q_*,P_*\) from \(D,E\).
The polynomial \(Q_*\) is nonzero by the prescribed constant.
In any sufficiently late nonzero grading by \(e_i\), multiplication by \(H\) is injective on Laurent polynomials, as the finite fibers give a nonzero Laurent series over the domain \(R[\ker e_i]\) after dividing the grading by its positive generator.
For \(\Gamma=0\) this is just multiplication in \(R\).
Consequently \(P_*\ne0\), proving (1).

<a id="grading"></a>
## Cancelling over the fraction field

If \(\Gamma=0\), the three initial terms give \(H=H^\dagger=Q=1\) and \(r_i=0\), and all three reduced entries can be taken equal to one.
Otherwise cancel common factors of \(P_*,Q_*\) in \(L[\Gamma]\), a unique factorization domain by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) and inversion of the variables.
As in [the grading of C972 v4](Yin_C_G0972_v4.md#grading), pass to a subsequence fixing the unique exponent minimizing \(e_i\) on the remaining denominator support.
Divide both polynomials by that monomial with its scalar coefficient to get \(P',Q'\in L[\Gamma]\).
Set \(T'=(aQ'-bP')/c\).

Fix a sufficiently late \(i\), take \(d>0\) generating \(e_i(\Gamma)\), put \(e=e_i/d\) and choose \(u\in\Gamma\) with \(e(u)=1\).
Write \(x=X^u\) and \(\Lambda=\ker e\), so \(\Gamma=\mathbb Zu\oplus\Lambda\).
Finite fibers give
\[
 F=H/Q,\quad G=H^\dagger/Q\ \in R[\Lambda][[x]],\qquad
                   Q'\in1+xL[\Lambda][x].
\]
The two quotients exist since \(Q\) has constant one in \(x\).
Cancellation in the domain \(L[\Lambda]((x))\) and the two linear relations yield
\[
                        Q'F=P',\qquad Q'G=T'.                        \tag{6}
\]
Thus (2) holds and \(P',T'\) are nonzero polynomials in \(x\) over \(L[\Lambda]\).
Their lowest terms are those of \(H,H^\dagger\), since both denominators have constant one.
In particular \(P'\) starts with \(x^{r_i/d}X^{v_i-(r_i/d)u}\) and \(T'\) with one.

Choose a finite cyclotomic field \(K\) and finitely generated \(\Delta_0\le\Delta\) such that \(P',Q',T'\) have coefficients in \(\operatorname{Frac}(K[\Delta_0])\) and \(a,b,c,Z\) belong to \(\mathcal O_K[\Delta_0]\).
Put \(W=\Delta_0\oplus\Lambda\) and \(A=\mathcal O_K[W]\).
The pair \(P',Q'\) is coprime over \(\operatorname{Frac}(K[W])[x]\).
Indeed a common factor of positive degree would remain one over \(\operatorname{Frac}(L[\Lambda])[x]\) and by Gauss's lemma would give a common factor in \(L[\Lambda][x]\) surviving inversion of \(x\), since \(Q'(0)=1\) in this grading.

Clear denominators in a [polynomial Bézout identity](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) to obtain
\[
           UQ'+VP'=D_0\in A\setminus\{0\},\qquad U,V\in A[x].
\]
Thus \(Q'S=D_0\) for \(S=U+VF\in R[\Lambda][[x]]\).
Since \(Q'(0)=1\), recursion also puts each coefficient of \(S\) in \(\operatorname{Frac}(K[W])\).
Inside the common fraction field we have
\[
                  R[\Lambda]\cap\operatorname{Frac}(K[W])=A.          \tag{7}
\]
Indeed multiplying a member of this intersection by a nonzero denominator in \(K[W]\) preserves its decomposition by cosets of \(W\) in \(\Delta\oplus\Lambda\) and kills no nonzero component.
Only the trivial coset can occur.
On that coset expand the finitely many scalar coefficients in a basis over \(K\) containing one, in a finite cyclotomic extension containing them all.
Multiplication by the same denominator is injective on each component of this expansion, so only the component at one occurs.
Integrality of the scalars now proves (7).
In particular \(S\in A[[x]]\).

<a id="norm"></a>
## Removing polynomial and integer denominators

Apply the product \(\mathcal N\) over all automorphisms of \(K/\mathbb Q\) to \(Q'S=D_0\), fixing the variables.
As in [the norm argument of C972 v4](Yin_C_G0972_v4.md#norm), coefficients of the product of formal series involve only finite sums.
For \(A_0=\mathbb Z[W]\) we get
\[
 \mathcal N(Q')\in1+x\operatorname{Frac}(A_0)[x],\qquad
 \mathcal N(S)\in A_0[[x]],\qquad
 \mathcal N(Q')\mathcal N(S)=\mathcal N(D_0)\in A_0\setminus\{0\}.
\]
For the rational functions this follows by first multiplying by the product of the conjugates of a common denominator and using invariance of the resulting Laurent coefficients.

The group \(W\) is free of finite rank, so \(A_0\) is a unique factorization domain.
Choose a common denominator \(h\in A_0\setminus\{0\}\) for which \(U_0=h\mathcal N(Q')\in A_0[x]\) is primitive.
Indeed any common factor of its coefficients divides its constant \(h\) and can be removed from \(h\).
If an irreducible \(p\) divides \(h\), reduction modulo \(p\) gives a nonzero polynomial \(\overline{U_0}\) of positive order in \(x\).
Use the [prime descent of C345 v1033](Yin_C_G0345_v1033.md#reduction) in the domain \((A_0/pA_0)[[x]]\).
In
\[
                    U_0\mathcal N(S)=h\mathcal N(D_0)
\]
the constant right side must vanish modulo \(p\), and then so must \(\mathcal N(S)\).
Divide the series and the right side by \(p\) and repeat with \(U_0\) fixed.
The nonzero element \(h\mathcal N(D_0)\) cannot be divisible by all powers of \(p\), so \(h\) is a unit.
This gives \(\mathcal N(Q')\in A_0[x]\).

Over the fraction field of \(K[W]\), write this polynomial as the product of \(Q'\) and the remaining conjugates.
Both factors have constant one.
Clear denominators and remove contents in the two factors over the unique factorization domain \(K[W]\).
The resulting primitive polynomials have primitive product by Gauss's lemma.
Since \(\mathcal N(Q')\) is primitive by its constant one, the scalar relating it to that product is a unit of \(K[W]\).
Thus the constant of each primitive factor is a unit, so normalizing it to one gives \(Q'\in K[W][x]\) for the first factor.

Choose an integral linear form \(\ell\) on \(W\) separating the finitely many \(W\)-exponents of \(Q'\), by avoiding finitely many proper hyperplanes.
Send each monomial of exponent \(w\in W\) to \(t^{\ell(w)}\) and \(x\) to \(t^m\) for an integer \(m\) larger than twice the maximum of \(|\ell(w)|\) on those exponents.
This separates every term of \(Q'\) and sends each nonconstant term in \(x\) to positive degree, also for every conjugate.
Hence the image of \(Q'\) is a polynomial with constant one dividing the image of \(\mathcal N(Q')\), an integer polynomial of constant one.
By reversal the reciprocals of the roots of the latter are algebraic integers.
The coefficients of the former are elementary symmetric expressions up to signs in a sublist of those reciprocals, including the empty list for the constant polynomial.
Separation now gives \(Q'\in A[x]\).
By (6) the other two entries belong to \(R[\Lambda][x]\), so all three lie in \(R[\Gamma]\).
Their coefficients also lie in \(A\) in this grading by (7).

<a id="measure"></a>
## Extending the conclusion across the exceptional phases

Fix an embedding \(\sigma\) and a sufficiently late \(i\) with the grading above.
For almost every character of \(W\), both \(D_0^\sigma\) and \(Z^\sigma\) evaluate to nonzero numbers by [integrability of the logarithm on a torus](Yin_C_G0345_v1026.md#least).
This includes rank zero.
Write such a character as \((\chi_0,\theta)\) on \(\Delta_0\oplus\Lambda\).
Extend \(\chi_0\) to \(\chi\) on \(\Delta\) by adjoining one element at a time.
If the new element has finite order \(n\) modulo the previous subgroup, take any \(n\)-th root of the prescribed value on its \(n\)-fold multiple.
For infinite order choose any value on the circle.
Extend \(\theta\) to \(\omega\) on \(\Gamma\) with \(\omega(u)=1\).

After evaluating at this character the Bézout identity excludes any common root of \(P',Q'\) in \(x\).
At \(x=z^d\), (6) holds on the disk by the Taylor identities and the analytic hypotheses at \(Z^\sigma(\chi)\ne0\).
A nonzero interior root of \(Q'\) would therefore give a common root by taking a \(d\)-th root.
The two omissions then exclude such roots of \(P',T'\) as well.

At every character of \(W\) the first coefficients in \(x\) have modulus one by the initial monomials in (6).
Thus none of these polynomials vanishes identically.
As in [the extension argument of C972 v4](Yin_C_G0972_v4.md#measure), a nonzero interior zero at an exceptional character would persist for all nearby characters by [Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) on a small closed disk away from zero with zero-free boundary.
This contradicts the full-measure conclusion.
For each fixed \(\chi\), Jensen in \(x\) now gives mean zero for every \(\theta\).
Integration over \(\theta\) yields measure zero on the torus of \(\Gamma\).
Replacing \(x\) by \(\omega(u)z^d\) preserves the circle mean and gives every twisted specialization.
The actual embeddings use \(\chi=\sigma\circ\eta_i,\ \omega=1\), giving (3).

## Assessment history

### Decision reduction

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:42 |
| status | proved |
| reason | I accept both cases of agreement. R2664 confirms that the averaged comparison only needs finitely many leading coefficients and that the prime descent covers every polynomial denominator. The absolute bound concerns the first pair before cancellation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C978 v3 statement](#statement) | All hypotheses and quantifiers, both orders, further subsequence, (1)–(3), absolute support bound before cancellation and all phases. |
| argument | [C978 v3 comparison](#comparison) | Exact reduction, chosen extensions, leading coefficients, averaged comparison, height and (4). |
| argument | [C978 v3 lifting](#lifting) | Position tests, finite fibers at scale, (5), both ranks, infinite system and nonvanishing. |
| argument | [C978 v3 grading](#grading) | Rank zero, normalization, (6), coprimality, Bézout, recursion and intersection (7). |
| argument | [C978 v3 norm](#norm) | Conjugates, primitive denominator, all irreducibles, unit constants, separating substitution and integrality of all entries. |
| argument | [C978 v3 measure](#measure) | Extension of characters, analytic identities, exceptional phases, integration, embeddings and twisted specializations. |
| support | [C972 v4 statement](Yin_C_G0972_v4.md#statement) | Comparison with bounded degree, coefficient rings, hypotheses and support before reduction. |
| support | [C972 v4 grading](Yin_C_G0972_v4.md#grading) | Choice of minimizing term, primitive grading and cancellation as a model for (6). |
| support | [C972 v4 norm](Yin_C_G0972_v4.md#norm) | Finite conjugate product, integer prime case and recovery from reciprocal roots. |
| support | [C972 v4 measure](Yin_C_G0972_v4.md#measure) | Bézout exclusion and persistence of roots at exceptional phases. |
| dependency | [C917 v20 means](Yin_C_G0917_v20.md#determinant) | Radius, probability arclength, Jensen weights and initial monomials in (4). |
| dependency | [C944 v15 embeddings](Yin_C_G0944_v15.md#valuation) | Extension by adjoining roots, multiplicities and norm in characteristic zero. |
| dependency | [C972 v2 statement](Yin_C_G0972_v2.md#statement) | Hypotheses, order, absolute constants and (1) at positive depth. |
| dependency | [C972 v2 cross products](Yin_C_G0972_v2.md#cross) | Pointwise disk estimates, dilation, norm averages, strict contraction and (5). |
| dependency | [C972 v2 rows](Yin_C_G0972_v2.md#rows) | Negative logarithms, choice of pair at each embedding, (6) and row heights. |
| dependency | [C975 v3 statement](Yin_C_G0975_v3.md#statement) | Arbitrary number field, \(U=A_i,V=B_i\), depth, height, normalization and support in (1). |
| dependency | [C345 v1033 lifting](Yin_C_G0345_v1033.md#lifting) | Diagonal position tests and coefficient recovery compared with fixed coefficient lists. |
| dependency | [C345 v1033 reduction](Yin_C_G0345_v1033.md#reduction) | Repeated prime descent with the polynomial factor held fixed. |
| dependency | [C345 v1026 torus integral](Yin_C_G0345_v1026.md#least) | Integrability for nonzero Laurent polynomials and null zero sets. |
| dependency | [Hay59 U001](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, (1.2), centered log modulus, multiplicity and circle zeros. |
| dependency | [Hun74 primitive products](../audits/literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, content and primitive products over factorial rings. |
| dependency | [Hun74 U007](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial example and III.3.9, III.3.11 for the Bézout identity over a field. |
| dependency | [Sha23 U001](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 for strict comparison on a zero-free boundary. |
| review | [R2664](../audits/reviews/Yin_R_G2664_v1.md#finding) | Independent review of the comparison, lifting, reduction and zero measure conclusions. |

## Current assessment

[Selected decision](#decision-reduction)
