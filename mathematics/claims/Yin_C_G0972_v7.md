---
author: Yin
---

# A gap for the sum of root heights on three lines over fields of bounded degree

<a id="statement"></a>
## Three polynomials up to algebraic scalars

On 29 December 2026 UTC I combined the two extractions and the reduction over number fields in [the rotation test](../strategies/Yin_S_G0057.md#rotations) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [rational gap](Yin_C_G0345_v1036.md#statement) concerns integer representatives.
We extend it to lines with algebraic coefficients, uniformly in the field of definition when its degree is bounded.

For a nonzero polynomial \(A\) with algebraic coefficients define
\[
                        w(A)=\sum_{A(\alpha)=0} h(\alpha)
\]
with multiplicity, using the [absolute logarithmic Weil height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and \(h(0)=0\).
The sum is unchanged on multiplying the polynomial by a nonzero scalar.
It is additive on products.
It vanishes exactly when all nonzero roots are roots of unity by the [zero case of Kronecker's theorem](../audits/literature/Smy08/Yin_U001.md#smy08-u001).

For each integer \(D\ge1\) there is \(\epsilon_D>0\) with the following property.
Let \(K\) be any number field of degree at most \(D\).
Take nonzero \(A,B,C\in K[z]\) with no common nonconstant factor.
If
\[
                  aA=bB+cC,\qquad a,b,c\in K^\times,
\]
then
\[
   \boxed{\quad w(A)+w(B)+w(C)=0\quad\text{or}\quad
                    w(A)+w(B)+w(C)\ge\epsilon_D .\quad}              \tag{1}
\]
There is no bound on the degrees, coefficients or multiplicities of the polynomials.
In a two-dimensional space over \(K\) of polynomials without a common nonconstant factor, three distinct lines of cost less than \(\epsilon_D/3\) therefore force every line below this threshold to have cost zero.
Indeed any two distinct lines span the space, and any three distinct lines give a relation with all coefficients nonzero.

<a id="inputs"></a>
## From the roots to a normalized triple

Let \(d=[K:\mathbb Q]\).
For \(A\in K[z]\setminus\{0\}\) let \(N_A\) be the primitive integer representative with positive leading coefficient of \(\prod_\sigma A^\sigma\) over all embeddings of \(K\).
The product is rational by invariance under the normal closure group.
Write \(m\) for [logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability Haar measure and natural logarithms.
For a primitive integer polynomial the root height sum is its logarithmic measure.
Indeed factor into primitive irreducibles by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) and use the height formula for each conjugate list, including multiplicities.
As heights are invariant under conjugation, this gives
\[
                            m(N_A)=d\,w(A).                           \tag{2}
\]
If \(d\,w(A)<\log2\), the absolute values of the leading and first nonzero coefficients of \(N_A\) are one by the root formula.
Thus all nonzero roots of \(A\) are algebraic units.
Normalize \(A\) to have first nonzero coefficient one.
It is then a monomial times a product of \(1-z/\alpha\) over its nonzero roots, so its coefficients are in \(\mathcal O_K\).
The normalized product over embeddings has first nonzero coefficient one and differs from \(N_A\) only by a sign.
In particular \(w(A)=\mathbb E_\sigma m(A^\sigma)\) for this normalization, with each summand nonnegative.

Suppose (1) fails for some \(D\) and choose triples over fields \(K_i\subset\mathbb C\) of degrees at most \(D\) with positive sums tending to zero.
The entries are pairwise nonproportional, since a proportional pair forces the third onto the same line and coprimality then gives three constants.
At least two constant terms are nonzero by the relation and the gcd condition.
Reorder and use the normalization above, omitting finitely many indices.
Thus
\[
  A_i(0)=C_i(0)=1,\quad B_i=z^{r_i}+O(z^{r_i+1}),\quad
 0<\mathbb E_\sigma\big(m(A_i^\sigma)+m(B_i^\sigma)+m(C_i^\sigma)\big)\to0 .
\]
By [C972 v2](Yin_C_G0972_v2.md#delay) there are only finitely many normalized projective relations.
After passing to a subsequence and dividing by the first coefficient of the relation, take
\[
          A_i=bB_i+cC_i,\qquad b,c\in K_i^\times
\]
with \(b,c\) fixed, and either all \(r_i>0\) or all \(r_i=0\).
Write \(f_i=B_i/A_i\).

<a id="rank"></a>
## Ranks at which a discrepancy is possible

We adapt the [rank argument of C345 v1036](Yin_C_G0345_v1036.md#rank).
Use \(B_D\ge2\) as in [C972 v4, (1)](Yin_C_G0972_v4.md#statement), enlarged if needed.
Call a rank attainable if on some subsequence there are the following data.

* A fixed number field \(K_0\) containing \(b,c\) and contained in every late \(K_i\), and a free abelian group \(\Lambda_0\) of that rank with homomorphisms \(e_i:\Lambda_0\to\mathbb Z\) separating each fixed nonzero element from zero eventually.
* Nonzero \(P,Q,T\in\mathcal O_{K_0}[\Lambda_0]\) with \(Q=bP+cT\), each of logarithmic measure zero on the torus at every embedding of \(K_0\).
  The specializations \(P_i,Q_i,T_i\) by \(X^v=z^{e_i(v)}\) are polynomials of measure zero at all embeddings, with \(Q_i(0)=T_i(0)=1\) and \(P_i=z^{r_i}+O(z^{r_i+1})\).
* The rational function \(P/Q\) has a Laurent presentation over \(K_0\) with at most \(B_D\) terms in its numerator and denominator combined, possibly before cancellation.
  It uses all directions in the sense of [C345 v1031](Yin_C_G0345_v1031.md#directions).
  Thus the derivation \(D_u X^v=u(v)X^v\), zero on scalars, annihilates this function for an additive \(u:\Lambda_0\to\mathbb Q\) only if \(u=0\).
* There is a finite order
  \[
               J_i=\operatorname{ord}_0(f_i-P_i/Q_i)<\infty,
                  \qquad \|e_i\|=o(J_i).                            \tag{3}
  \]
  The norm is taken on a fixed basis.

Every attainable rank is at most \(B_D-1\).
Otherwise a nonzero rational linear functional would be constant on the union of the two supports in the short presentation.
The resulting derivation kills the quotient, in contradiction to the definition.
This reasoning applies over any field of characteristic zero and uses no coefficient bound.

<a id="start"></a>
## Starting at a constant or at positive order

If \(r_i=0\), use \(K_0=\mathbb Q(b,c),\ \Lambda_0=0,\ P=Q=T=1\).
Here \(b+c=1\), and \(f_i\ne1\) by nonproportionality.
Thus (3) holds even if the first differences have bounded order.

For \(r_i>0\) one has \(c=1\) and \(b\) is a nonzero algebraic integer by the coefficient at \(r_i\) in \(A_i-C_i=bB_i\).
Apply the [first positive order result](Yin_C_G0972_v5.md#statement) with \(\kappa=b\).
This gives a field \(K_0\) containing \(b\), a finite rank lattice \(\Gamma\), homomorphisms \(d_i\), and a series \(H\) over \(\mathcal O_{K_0}\) whose support generates \(\Gamma\).
One has \(d_i/r_i\to\lambda\) with \(\lambda(v)\ge\max(1,\delta\|v\|)\) on that support for some \(\delta>0\).
Thus \(d_i(v)\ge r_i\lambda(v)/2\) there simultaneously for all late \(i\), giving nonnegative indices, finite fibers and only a fixed finite set through \(Lr_i\) for each fixed \(L\).

Apply [C972 v4](Yin_C_G0972_v4.md#statement) with \(H,\ H^\dagger=1-bH,\ Q=1,\ e_i=d_i,\ N_i=r_i\).
The separation and all the analytic conditions at every embedding and phase are (1) and (3) of C972 v5, and (2) there gives agreement to order divided by \(r_i\) tending to infinity.
An infinite subsequence of exact agreements is impossible by the exact case of C972 v4, since the actual triples are coprime and have positive sums.
The finite case gives both the short presentation and the normalized triple in the definition above.
It also gives \(Q_*H=P_*\), so the new quotient equals \(H\) in the fraction field of formal sums with finitely many terms below each weight bound.
These sums form a domain by taking least weight parts in a Laurent polynomial ring.
As differentiation by \(D_u\) acts coefficientwise and satisfies the product rule, \(D_u H=0\) forces \(u\) to vanish on the generating support.
Thus the quotient uses all directions.
Finally the new discrepancy has order divided by \(r_i\) tending to infinity and \(\|d_i\|=O(r_i)\), giving (3).
In both cases the set of attainable ranks is nonempty.

<a id="increase"></a>
## Preserving the old directions

Take data for a largest attainable rank.
Apply [C972 v6](Yin_C_G0972_v6.md#statement) with \(a=1\).
All three old polynomials meet its zero measure and normalization requirements by definition, and (3) is the required discrepancy condition.
On a subsequence we obtain a fixed field \(K_1\) containing \(K_0\) and contained eventually in every \(K_i\), a free abelian group \(\Gamma\supset\Lambda_0\) of strictly larger finite rank, homomorphisms \(d_i\) eventually extending \(e_i\), and \(\lambda=\lim d_i/J_i\) vanishing on \(\Lambda_0\).
The resulting series \(U,V\) over \(\mathcal O_{K_1}\) have constant one and all remaining weights at least one.
They have finite support below any fixed weight bound, and
\[
            Q=bPU+cTV,\qquad
                   \Gamma=\langle\Lambda_0,\operatorname{supp}U\rangle .
\]

Use [C972 v4](Yin_C_G0972_v4.md#statement) again with \(H=PU,\ H^\dagger=TV\), denominator \(Q\), maps \(d_i\) and scale \(J_i\).
The [full specializations](Yin_C_G0972_v6.md#phases) give precisely the needed support conditions, holomorphy, omissions and agreements, and the fixed denominator has the same specialization as on the old lattice.
Exact agreement on an infinite subsequence is again impossible.
The new rational quotient \(F\) therefore has both required presentations, with the same bound \(B_D\).
Its discrepancy has finite order \(J'_i\) with \(J'_i/J_i\to\infty\), so \(\|d_i\|=O(J_i)=o(J'_i)\).

By the coefficientwise identities (1)–(2) of C972 v4 we have \(F=(P/Q)U\) in the fraction field of the formal sums above, now for the weight \(\lambda\).
As in [the derivation identity of C345 v1031](Yin_C_G0345_v1031.md#directions), \(D_u F=0\) implies
\[
                 \big((D_u P)Q-P D_u Q\big)U+PQ D_u U=0 .
\]
The weight zero part forces \(D_{u|_{\Lambda_0}}(P/Q)=0\), hence \(u|_{\Lambda_0}=0\).
The remaining equality gives \(D_u U=0\), so \(u\) vanishes on the support of \(U\).
The generation assertion forces \(u=0\), without a saturation hypothesis on the old lattice.
This proves attainability of the strictly larger rank, a contradiction.
Thus (1) holds.

<a id="scope"></a>
## Dependence on the field degree

For a triple with a common polynomial factor, (1) applies to the quotients by that factor when it is a gcd.
In particular, below the threshold every nonzero root that is not a root of unity occurs with the same multiplicity in all three entries.
This follows by additivity and nonnegativity of the root height sums.

The degree restriction cannot be omitted from this formulation.
For \(\alpha=2^{1/n}\) take \(A=z,\ B=z-\alpha,\ C=1\) and \(A=B+\alpha C\).
The positive sum is \((\log 2)/n\) by the [height formula](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
The proof gives no explicit \(\epsilon_D\) and requires an actual relation of three lines.

## Assessment history

### Decision pencils

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:44 |
| status | proved |
| reason | I accept the gap for every bounded field degree. The norm polynomial fixes the normalization, both initial cases give an attainable rank and each further correction preserves the old directions under the same support bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Height sum, scalar invariance, zero case, every quantifier in (1) and the pencil consequence. |
| argument | [Normalization](#inputs) | Conjugates and multiplicities, (2), algebraic units, integral normalization, means and fixed relation. |
| argument | [Attainable ranks](#rank) | Fixed fields, lattices, normalized triple, short presentation, direction test, (3) and uniform rank bound. |
| argument | [Initial ranks](#start) | Zero and positive orders, cone, all phases, reduction alternatives, generation and order transfer. |
| argument | [Rank increase](#increase) | Extension, old denominator, second reduction, exact and finite orders, weight zero, generation and contradiction. |
| argument | [Field degree](#scope) | Gcd, equal multiplicities, unrestricted fields and limits of the gap. |
| dependency | [Projective choices](Yin_C_G0972_v2.md#statement) | Bounded mean, bounded degree and normalized nonproportional entries. |
| dependency | [Two orders](Yin_C_G0972_v2.md#delay) | Finiteness of the normalized scalars in both cases. |
| dependency | [Reduction](Yin_C_G0972_v4.md#statement) | Both scales, field inclusions, all twists, support and agreement, exact case and (1)–(3). |
| dependency | [Exact agreement and bound](Yin_C_G0972_v4.md#prefix) | Gcd normalization and dependence of the support bound on \(D\) alone. |
| dependency | [Reduced identities](Yin_C_G0972_v4.md#grading) | Coefficient identities, initial terms and persistence after specialization. |
| dependency | [First extraction](Yin_C_G0972_v5.md#statement) | Fixed nonzero integral scalar, support generation, field, separation, cone, agreement and twists in (1)–(3). |
| dependency | [First substitutions](Yin_C_G0972_v5.md#division) | Uniformity in the character and the tail for all embeddings. |
| dependency | [Later extraction](Yin_C_G0972_v6.md#statement) | Old triple, (1)–(5), fixed field, generation, strict increase and bounded discrepancy case. |
| dependency | [Correction identity](Yin_C_G0972_v6.md#transfer) | Integral coefficients, field containment, old shifts and generation by one support together with the old lattice. |
| dependency | [Larger group](Yin_C_G0972_v6.md#fiber) | Positive new weight, finite rank and eventual extension on the old basis. |
| dependency | [Full substitutions](Yin_C_G0972_v6.md#phases) | Old denominator, translates, finite fibers, cutoffs, holomorphy, omissions and agreements. |
| dependency | [Derivations](Yin_C_G0345_v1031.md#directions) | Formal domain, support differences, quotient rule and transfer in (2)–(4) over the enlarged field. |
| dependency | [Height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, division by degree, conjugate invariance, zero and \(2^{1/n}\). |
| dependency | [Kronecker](../audits/literature/Smy08/Yin_U001.md#smy08-u001) | Page 322 with the multiplicity qualification and the irreducible zero case. |
| dependency | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Section 1, Haar probability, natural logarithms, monomials and the one-variable root formula. |
| dependency | [Primitive products](../audits/literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over the integers for products of primitive irreducibles. |
| review | [R2641](../audits/reviews/Yin_R_G2641_v1.md#finding) | Isolated independent review of the root height sum, normalization, fixed relations, both extractions, reduction, rank contradiction, pencil consequence and example with growing field degree. |

## Current assessment

[Selected decision](#decision-pencils)
