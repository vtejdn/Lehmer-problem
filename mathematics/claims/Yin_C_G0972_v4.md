---
author: Yin
---

# Rational presentations of a long agreement over number fields

<a id="statement"></a>
## A uniform bound on the number of terms before reduction

On 29 December 2026 UTC I investigated [relations from rotations](../strategies/Yin_S_G0057.md#rotations) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
We need the [short presentations of C345 v1033](Yin_C_G0345_v1033.md#statement) over a varying field.
The analytic comparison and shortening use different aspects of the coefficient field.
To reduce the resulting fraction I use the product of the conjugate denominators and a one-variable specialization.
This avoids any assumption of unique factorization of algebraic integers.

Fix \(D\ge1\) and a number field \(K\subset\mathbb C\).
For \(K\subseteq K_i\subset\mathbb C,\ [K_i:\mathbb Q]\le D\) consider nonzero \(A_i,B_i,C_i\in\mathcal O_{K_i}[z]\) with
\[
 aA_i=bB_i+cC_i,\qquad A_i(0)=C_i(0)=1,\qquad
                   B_i=z^{r_i}+O(z^{r_i+1}),\qquad r_i\ge0
\]
for fixed \(a,b,c\in K^\times\).
Use [logarithmic Mahler measure](Yin_C_G0917_v20.md#determinant) at each embedding and assume
\[
       \mathbb E_\sigma\big(m(A_i^\sigma)+m(B_i^\sigma)+m(C_i^\sigma)\big)\to0,
          \qquad f_i=B_i/A_i,\qquad g_i=C_i/A_i .
\]
Here and below use the uniform mean over embeddings of the indicated field.

Let \(\Gamma\) be a free abelian group of finite rank, possibly zero, \(e_i:\Gamma\to\mathbb Z\) homomorphisms, and \(N_i\ge1\).
Assume \(\|e_i\|=O(N_i)\) in a fixed basis and \(e_i(v)\ne0\) eventually for each fixed \(v\ne0\).
For a formal sum \(H=\sum_v H_v X^v\), a character \(\omega:\Gamma\to\mathbb T\) and an embedding \(\sigma\) of \(K\), write
\[
             H_{i,\omega}^\sigma=\sum_v \sigma(H_v)\omega(v)z^{e_i(v)}.
\]
Write \(H_i\) for the identity embedding and trivial character, and use the same subscript convention for other sums, including \(H_i^\dagger=(H^\dagger)_i\).

Take nonzero formal sums \(H,H^\dagger\) over \(\mathcal O_K\) and \(Q\in\mathcal O_K[\Gamma]\) with \(aQ=bH+cH^\dagger\).
Assume the following for all sufficiently late \(i\).

* On the supports of \(H,H^\dagger,Q\) the indices \(e_i(v)\) are nonnegative with finite fibers.
  For each \(L>0\) all supported \(v\) with \(e_i(v)\le L N_i\) lie in a fixed finite set for all sufficiently late \(i\) depending on \(L\).
* \(Q_i(0)=1\).
  The quotients \(H_{i,\omega}^\sigma/Q_{i,\omega}^\sigma,\ (H^\dagger)_{i,\omega}^\sigma/Q_{i,\omega}^\sigma\) as Taylor series at zero are holomorphic in the open disk with no punctured disk zeros for every \(\omega,\sigma\).
  The denominator has constant one for all these twists by separation on its fixed support together with the origin.
* The order \(J_i=\operatorname{ord}_0(f_i-H_i/Q_i)\) satisfies \(J_i/N_i\to\infty\), allowing infinite order.
  This order is also that of \(g_i-H_i^\dagger/Q_i\) by the relations.

If \(J_i=\infty\), the actual triple after removal of its common polynomial factor, normalizing that factor to constant one, has zero measure at every embedding in each entry for all sufficiently late such indices.

On an infinite subsequence with \(J_i<\infty\), after further subselection there is a presentation
\[
  0\ne P_*\in\mathcal O_K[\Gamma],\qquad 0\ne Q_*\in\mathbb Z[\Gamma],
  \qquad Q_*H=P_* Q,\qquad
       |\operatorname{supp}P_*|+|\operatorname{supp}Q_*|\le B_D           \tag{1}
\]
coefficientwise, where \(B_D\) depends only on \(D\).
There is also a reduced presentation by nonzero \(P',Q',T'\in\mathcal O_K[\Gamma]\) with \(P',Q'\) coprime over \(K\), such that
\[
   aQ'=bP'+cT',\qquad Q'H=P'Q,\qquad Q'H^\dagger=T'Q.                 \tag{2}
\]
All three have logarithmic measure zero on the torus of \(\Gamma\) at each embedding.
For sufficiently late \(i\) all three specializations are polynomials, again of measure zero at each embedding, with
\[
            Q'_i(0)=T'_i(0)=1,\qquad P'_i=z^{r_i}+O(z^{r_i+1}).       \tag{3}
\]
These conclusions make no assertion about the number of terms after cancellation.

<a id="prefix"></a>
## Comparing at the next order

For all large \(i\) the first term of \(H_i\) has order \(O(N_i)\).
Indeed any fixed supported exponent gives an upper bound of that size once its coefficient is isolated by local finiteness and separation.
Therefore \(r_i=O(N_i)\), with \(H_i\) starting at \(z^{r_i}\) with coefficient one, and \(H_i^\dagger(0)=1\).
These facts hold at each embedding as all equalities of Taylor coefficients over \(K_i\) persist.

In the exact case removal of the common factor leaves each pair coprime since the three scalars are nonzero.
Any nonzero denominator root in the open disk would give a pole, and the two omissions exclude nonzero numerator roots there as well.
After normalization the first nonzero coefficient in each reduced polynomial is one.
Thus [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives the assertion.

In the finite case the hypotheses of [C972 v2, (1)](Yin_C_G0972_v2.md#statement) hold eventually for \(x=(A_i,B_i,C_i)\) and \(y=(1,H_i/Q_i,H_i^\dagger/Q_i)\).
Indeed \(J_i>2r_i\) eventually, the series are integral by division, and the analytic hypotheses at each embedding of \(K_i\) follow by restriction.
Put \(j_i=\lfloor J_i/2\rfloor\).
Both row heights are nonnegative individually by their unit constants in the first entry.
The comparison gives
\[
            h_{1/j_i}(A_i^\sigma,B_i^\sigma)\ll D
\]
for each embedding, with an absolute implied constant.
The order \(j_i\) is positive eventually and \(j_i/N_i\to\infty\).

Apply [C972 v3, (2)](Yin_C_G0972_v3.md#statement) at order \(j_i\).
The field generated by the coefficients of \(f_i\) through \(j_i\) lies in \(K\), by agreement with \(H_i/Q_i\).
Thus the [trace presentation](Yin_C_G0972_v3.md#trace) gives
\[
     M_i\in\mathcal O_K[z],\quad D_i\in\mathbb Z[z],\quad D_i(0)\ne0,
       \qquad D_iH_i-M_iQ_i\equiv0\bmod z^{j_i+1}.                   \tag{4}
\]
The term counts and the list of possible coefficients are bounded in terms of \(D\) alone.
In particular the bound does not involve the relation coefficients or the old denominator.

Use the [diagonal lifting of C345 v1033](Yin_C_G0345_v1033.md#lifting).
Fix both coefficient lists in order of increasing exponent on a subsequence.
For each exponent position \(l_i\) stabilize by diagonal selection whether \(l_i=e_i(v)\) for every fixed \(v\in\Gamma\).
This means eventual truth or eventual falsity for each individual test.
Retain the coefficient at \(X^v\) if such a \(v\) gives eventual equality, and discard it otherwise.
There is at most one such \(v\) by separation.
This gives \(P_*,Q_*\), retaining the denominator constant.
For fixed \(w\) the coefficient at \(e_i(w)\) in (4) vanishes eventually, counting coefficients at negative exponents as zero, since \(e_i(w)=O_w(N_i)\).
Only a fixed finite set of \(v\) in the supports of \(H,Q\) can contribute, since \(e_i(v)\le e_i(w)\) is necessary.
For each such \(v\) use the test \(l_i=e_i(w-v)\).
The stabilized coefficient identity is exactly (1).
Specializing it gives \((P_*)_i\ne0\) eventually by the first coefficient of \(H_i\) and separation on the denominator support.

<a id="grading"></a>
## Reduction in a direction separating the support

For rank zero the first terms give \(r_i=0\) eventually and \(H=H^\dagger=Q=1\), so take all three reduced entries equal to one.
Otherwise cancel common factors in the Laurent ring \(K[\Gamma]\), a unique factorization domain by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) and inversion of the variables.
Pass to a further subsequence fixing the exponent minimizing \(e_i\) on the denominator support.
Divide both entries by that monomial with its scalar coefficient, giving \(P',Q'\in K[\Gamma]\).
Set \(T'=(aQ'-bP')/c\).

For a sufficiently late \(i\), let \(d>0\) generate \(e_i(\Gamma)\), put \(e=e_i/d\), and choose \(u\in\Gamma\) with \(e(u)=1\).
Write
\[
             x=X^u,\quad R=\mathcal O_K[\ker e],\quad R_K=K[\ker e].
\]
In this grading \(H,H^\dagger\in R[[x]],\ Q\in 1+xR[x]\) and \(Q'\in 1+xR_K[x]\).
This uses nonnegative indices, finite fibers and separation on the fixed finite supports.
Put \(F=H/Q,\ G=H^\dagger/Q\) in \(R[[x]]\).
Cancellation in the Laurent series domain over \(R_K\) gives
\[
                     Q'F=P',\qquad Q'G=T'.                           \tag{5}
\]
Thus (2) holds coefficientwise and \(P',T'\in R_K[x]\).
Applying the trivial character on \(\ker e\) and replacing \(x\) by \(z^d\) gives (3) by (5) and the original first terms.
Every fiber on the fixed support of each reduced polynomial is eventually a singleton, so the first coefficients in \(x\) are Laurent monomials with scalar coefficient one.

Over the fraction field of \(R_K\) the polynomials \(P',Q'\) are coprime in \(x\), by Gauss's lemma.
Indeed a common factor of positive degree would give one over \(R_K\), surviving inversion of \(x\) since \(Q'(0)=1\) in this grading.
Clearing denominators in a [polynomial Bézout identity](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) gives
\[
       LQ'+MP'=D_0\in R\setminus\{0\},\qquad L,M\in R[x].
\]
It follows from (5) that \(Q'S=D_0\) for \(S=L+MF\in R[[x]]\).

<a id="norm"></a>
## Clearing primes in the product of the conjugate denominators

Let \(\mathcal N\) denote the product over all embeddings of \(K\), acting on coefficients only.
This is the [product over extending embeddings](Yin_C_G0944_v15.md#valuation) in characteristic zero.
Its coefficients are rational by invariance under the normal closure group and integral when the original coefficients are algebraic integers.
For power series each coefficient uses just finitely many terms.
With \(R_0=\mathbb Z[\ker e]\) we get
\[
  \mathcal N(Q')\in 1+x\mathbb Q[\ker e][x],\quad
  \mathcal N(S)\in R_0[[x]],\quad
  \mathcal N(Q')\mathcal N(S)=\mathcal N(D_0)\in R_0\setminus\{0\}.
\]
Take the smallest positive integer \(h\) such that \(U=h\mathcal N(Q')\in R_0[x]\).
If a prime \(p\mid h\), then \(U\) has nonzero reduction and positive order in \(x\) modulo \(p\).
Use the [prime descent of C345 v1033](Yin_C_G0345_v1033.md#reduction) in the domain \((R_0/pR_0)[[x]]\).
The identity \(U\mathcal N(S)=h\mathcal N(D_0)\) forces the right side, constant in \(x\), and then \(\mathcal N(S)\), to vanish modulo \(p\).
Divide these two by \(p\) and repeat.
This would make a nonzero integer coefficient of \(h\mathcal N(D_0)\) divisible by every power of \(p\).
Hence \(h=1\).

Specialize by \(e_i\).
The polynomial \(\mathcal N(Q')_i\in\mathbb Z[z]\) has constant one and is divisible by \(Q'_i\) over \(\mathbb C\).
The reciprocals of its roots are algebraic integers by reversing the polynomial.
Since \(Q'_i(0)=1\), every coefficient of \(Q'_i\) is an algebraic integer by the elementary symmetric expressions in a sublist of these reciprocals.
This includes the constant case.
The specialization separates every term of \(Q'\), so \(Q'\in R[x]\).
Now (5) gives \(P',T'\in R[x]\) as well.

<a id="measure"></a>
## Recovering the measures after cancellation

Fix any embedding and the same sufficiently late \(i\).
For almost every character \(\eta\) of \(\ker e\), the nonzero \(D_0\) in the Bézout identity stays nonzero under evaluation, by [logarithmic integrability on a torus](Yin_C_G0345_v1026.md#least).
This includes the trivial group when \(\Gamma\) has rank one.
Thus \(P'(x,\eta),Q'(x,\eta)\) have no common root.
Extend \(\eta\) to \(\omega\) by setting \(\omega(u)=1\).
Equation (5) gives analytic identities on the disk at \(x=z^d\), by the assumed holomorphy of the two twisted quotients.
Hence \(Q'(x,\eta)\) cannot have a root with \(0<|x|<1\), since a \(d\)-th root would give a common zero.
The omissions then give the same conclusion for \(P',T'\).

For this embedding each first coefficient in \(x\) has modulus one at all phases \(\eta\).
Jensen in \(x\) followed by integration in \(\eta\) therefore gives torus measure zero for all three.
The absence of nonzero interior zeros extends to every \(\eta\).
Otherwise a small closed disk around one of these zeros, away from zero and with boundary free of zeros, would retain a zero at all nearby phases by [Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk).
The first monomials ensure that no polynomial vanishes identically.
Taking the trivial phase, using (3) and applying Jensen proves the specialization assertions.
This proves the result with a uniform support bound in (1).

## Assessment history

### Decision reduction

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:36 |
| status | proved |
| reason | I accept the uniform support bound before cancellation and the integral reduced presentation. The norm calculation clears rational denominators without a factorization hypothesis on the coefficient ring, and the separated specialization recovers every coefficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All quantifiers, both orders, subselection, embeddings, (1)–(3) and the bound before cancellation. |
| argument | [Prefix](#prefix) | First terms, exact reduction, comparison, height, trace presentation, (4) and diagonal lifting. |
| argument | [Grading](#grading) | Rank zero, normalization, finite fibers, (5), first monomials and Bézout over the fraction field. |
| argument | [Norm](#norm) | Conjugate series product, denominator descent, reversal, separate coefficients and integrality. |
| argument | [Measure](#measure) | Every embedding, exceptional phases, analytic identities, Jensen, Rouché and specialization. |
| dependency | [Diagonal selection](Yin_C_G0345_v1033.md#lifting) | Stabilizing both coefficient lists and testing each lattice exponent after clearing the denominator. |
| dependency | [Prime descent](Yin_C_G0345_v1033.md#reduction) | Grading and repeated division of the series and the constant with the polynomial factor fixed. |
| dependency | [Row estimate](Yin_C_G0972_v2.md#statement) | All hypotheses and uniformity of (1) at depth \(1/j_i\) over \(K_i\). |
| dependency | [Sparse presentation](Yin_C_G0972_v3.md#statement) | Radius, height at every embedding, coefficient field, (2), support bound and finite coefficient lists. |
| dependency | [Trace reconstruction](Yin_C_G0972_v3.md#trace) | Ambient field, integral numerator in the segment field, integer denominator and inclusive truncation. |
| dependency | [Pair means](Yin_C_G0917_v20.md#determinant) | Radius, centered formula (4), first terms and nonnegative means. |
| dependency | [Conjugates](Yin_C_G0944_v15.md#valuation) | Characteristic-zero embedding extensions and multiplicities for the norm. |
| dependency | [Torus integration](Yin_C_G0345_v1026.md#least) | Integrability for nonzero Laurent polynomials, null zero sets and Haar coordinates. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered identity, monomial removal and boundary zeros. |
| dependency | [Gauss](../audits/literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, primitive products and descent over a factorial coefficient ring. |
| dependency | [Bézout](../audits/literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Polynomial example and III.3.9, III.3.11 over the fraction field. |
| dependency | [Rouché](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity. |
| review | [R2637](../audits/reviews/Yin_R_G2637_v1.md#finding) | Isolated independent review of both branches, diagonal lifting, integrality, torus means and all stated specializations. |

## Current assessment

[Selected decision](#decision-reduction)
