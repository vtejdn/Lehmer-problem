---
author: Yin
---

# The gap for root heights on three lines over number fields

<a id="finding"></a>
## Independent review of C972 v7

At 2026-12-29T10:42 UTC I found the full statement and proof of [C972 v7](../../claims/Yin_C_G0972_v7.md#statement) valid at SHA-256 `2AE7E2EABFFC33163247AB4DD82D05B626CDEEE53510671F65BA49A5F3BAD95C`.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I read the unassessed claim and the necessary mathematical passages, then reported my initial judgment before consulting earlier decisions and findings.
I received no development discussion or author defense.

For each fixed \(D\) the gap is uniform over fields of degree at most \(D\) and over all triples in (1), including arbitrary nonzero relation coefficients.
The proof uses the field degree at normalization, in fixing the relation and in obtaining the same support bound after successive extensions of the fixed field.

### Normalization and fixed coefficients

The product over all \(d\) embeddings has rational coefficients and its roots are the \(d\) conjugate lists with all repetitions.
Passing to a primitive integer representative preserves those lists.
In each primitive irreducible factor the sum of the root heights equals its logarithmic measure, including the factor \(z\).
This proves (2) even for a nonmonic input or a polynomial defined over a proper subfield.
After removing zero roots the exponential of the measure bounds both extreme coefficient moduli by the root formula.
Below \(\log 2\) both nonzero integers thus have modulus one, so each nonzero root and its reciprocal are integral.
Normalizing the first nonzero coefficient to one gives coefficients in \(\mathcal O_K\) and a product over embeddings equal to \(\pm N_A\).
The same extreme coefficient bound gives nonnegativity at each embedding.

A positive sum rules out a proportional pair because the relation would make all three proportional and coprimality would make them constant.
At least one constant term is nonzero by coprimality, and the relation then requires a second.
After reordering, the bound \([K_i:\mathbb Q]\le D\) allows simultaneous normalization on a tail of any sequence of positive sums tending to zero.
The resulting bounded means and nonproportionality give the finite projective choices of C972 v2.
Dividing by the nonzero first coordinate therefore fixes \(b,c\) in every remaining field on one subsequence.

### Both initial orders and the repeated reduction

When \(r_i=0\), \(b+c=1\) and \(f_i(0)=1\) with \(f_i\ne1\).
The zero lattice gives (3) even for bounded positive discrepancy orders.
When \(r_i>0\), \(c=1\) and the coefficient at \(r_i\) gives \(b\in\mathcal O_{K_i}\).
Both \(H\) from C972 v5 and \(1-bH\) have coefficients in the ring of integers of the resulting fixed field.
The dual norm error in \(d_i/r_i-\lambda\) is eventually below \(\delta/2\), so exponents through \(Lr_i\) on the support of \(H\) have norm at most \(2L/\delta\).
This gives finite fibers and the fixed finite sets required in C972 v4, also for the second series after adjoining the origin.
The two omissions hold for all embeddings and characters, while agreement is needed only at the given embedding and trivial character.

At a later discrepancy the old normalized triple, all six zero measures at each embedding and (3) meet C972 v6 with \(a=1\).
The resulting field still lies in each sufficiently late \(K_i\).
The extended maps separate every fixed nonzero exponent eventually and have norm \(O(J_i)\).
The full substitutions for \(PU,TV\) give the same support and analytic hypotheses at scale \(J_i\), with cutoffs below \(J_i\) covered by the cutoff \(J_i\).
Separation on the old denominator support together with zero makes its nonnegative orders distinct eventually and preserves its unit constant term under every twist.

In either use of C972 v4, infinitely many exact agreements would force zero sums on a tail of those indices since the actual gcd is constant.
For finite discrepancies the short and reduced presentations represent the same quotient by (1)–(2) there.
In particular \(Q'H=P'Q\) specializes coefficientwise since the series has finite fibers and the other factors have finite support.
Both specialized denominators have constant one, so \(P'_i/Q'_i=H_i/Q_i\) preserves the actual discrepancy order.
The order divided by the input scale tends to infinity, giving (3) for the new maps at either scale.

### Rank and consequences

Least weight parts multiply in a Laurent domain, and finiteness below every weight bound justifies the product rule coefficientwise.
At the positive start \(D_uH=0\) forces \(u\) to vanish on the generating support of \(H\).
At the later step, after clearing \(Q^2\) in the derivative of \((P/Q)U\), the weight zero part is exactly \((D_uP)Q-PD_uQ\).
The old direction test therefore gives \(u|_{\Lambda_0}=0\), since extending scalars preserves the old Laurent identities.
Cancellation of \(PQ\) then gives \(D_uU=0\), and generation together with the old lattice forces \(u=0\) even for a nonsaturated inclusion.
The differences in the union of the two short supports must span the rational vector space, since a functional constant on the union kills the quotient.
Hence every attainable rank is at most \(B_D-1\), independently of cancellation or coefficient size.
The nonempty set of such ranks has a maximum, contradicted by the strict increase on a further subsequence.

Any specified line below \(\epsilon_D/3\) can be combined with two other such lines when there are at least three.
Two distinct lines span the pencil, so their representatives have no common nonconstant divisor and the relation has full support.
For a gcd \(G\) the sum drops by \(3w(G)\) on division, leaving no nonzero nontorsion root in the reduced triple below the gap.
For \(z,z-2^{1/n},1\) the sole positive contribution is \((\log 2)/n\), precluding a single gap over unrestricted fields.

### Sources and limits

I checked the six selected decisions and their independent findings at the scopes below.
The mathematical texts preceding assessment history with LF endings and one final LF match the reviewed digests.
I relied on the earlier findings for the underlying estimates and constructions and checked their application here.
The rational gap is a comparison, and the rank argument here counts terms over a field of characteristic zero.
The recorded source evidence supports the primitive product rule over \(\mathbb Z\), the root formula, the normalized absolute height and the zero case with multiplicities.
The degree divisor in the height comes from Smy08, avoiding the normalization issue recorded for Den09.
I found no unresolved source use in this proof.
I did not reopen the original publications, recheck all proofs underlying the earlier claims or assess Task completion.
The conclusion supplies neither an explicit gap nor an existence theorem for a suitable relation from an arbitrary input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0972_v7.md#statement) | Height sum, scalar invariance, zero case, every quantifier in (1) and the pencil consequence. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0972_v7.md#inputs) | Conjugates and multiplicities, (2), algebraic units, integral normalization, means and fixed relation. |
| [Finding](#finding) | [Attainable ranks](../../claims/Yin_C_G0972_v7.md#rank) | Fixed fields, lattices, normalized triple, short presentation, direction test, (3) and uniform rank bound. |
| [Finding](#finding) | [Initial ranks](../../claims/Yin_C_G0972_v7.md#start) | Zero and positive orders, cone, all phases, reduction alternatives, generation and order transfer. |
| [Finding](#finding) | [Rank increase](../../claims/Yin_C_G0972_v7.md#increase) | Extension, old denominator, second reduction, exact and finite orders, weight zero, generation and contradiction. |
| [Finding](#finding) | [Field degree](../../claims/Yin_C_G0972_v7.md#scope) | Gcd, equal multiplicities, unrestricted fields and limits of the gap. |
| [Finding](#finding) | [Projective choices](../../claims/Yin_C_G0972_v2.md#statement) | Bounded mean, bounded degree and normalized nonproportional entries. |
| [Finding](#finding) | [Two orders](../../claims/Yin_C_G0972_v2.md#delay) | Finiteness of the normalized scalars in both cases. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0972_v4.md#statement) | Both scales, field inclusions, all twists, support and agreement, exact case and (1)–(3). |
| [Finding](#finding) | [Exact agreement and bound](../../claims/Yin_C_G0972_v4.md#prefix) | Gcd normalization and dependence of the support bound on \(D\) alone. |
| [Finding](#finding) | [Reduced identities](../../claims/Yin_C_G0972_v4.md#grading) | Coefficient identities, initial terms and persistence after specialization. |
| [Finding](#finding) | [Integral coefficients](../../claims/Yin_C_G0972_v4.md#norm) | Descent to the chosen field's ring of integers. |
| [Finding](#finding) | [Zero measures](../../claims/Yin_C_G0972_v4.md#measure) | Torus and specialized measures at every embedding. |
| [Finding](#finding) | [First extraction](../../claims/Yin_C_G0972_v5.md#statement) | Fixed nonzero integral scalar, support generation, field, separation, cone, agreement and twists in (1)–(3). |
| [Finding](#finding) | [First substitutions](../../claims/Yin_C_G0972_v5.md#division) | Uniformity in the character and the tail for all embeddings. |
| [Finding](#finding) | [Later extraction](../../claims/Yin_C_G0972_v6.md#statement) | Old triple, (1)–(5), fixed field, generation, strict increase and bounded discrepancy case. |
| [Finding](#finding) | [Correction identity](../../claims/Yin_C_G0972_v6.md#transfer) | Integral coefficients, field containment, old shifts and generation by one support together with the old lattice. |
| [Finding](#finding) | [Larger group](../../claims/Yin_C_G0972_v6.md#fiber) | Positive new weight, finite rank and eventual extension on the old basis. |
| [Finding](#finding) | [Full substitutions](../../claims/Yin_C_G0972_v6.md#phases) | Old denominator, translates, finite fibers, cutoffs, holomorphy, omissions and agreements. |
| [Finding](#finding) | [Rational comparison](../../claims/Yin_C_G0345_v1036.md#statement) | Rational relation, integer representatives and primitive lines. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_G0345_v1036.md#rank) | Attainability and replacement of coefficient length by support size. |
| [Finding](#finding) | [Derivations](../../claims/Yin_C_G0345_v1031.md#directions) | Formal domain, support differences, quotient rule and transfer in (2)–(4) over the enlarged field. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, division by degree, conjugate invariance, zero and \(2^{1/n}\). |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Page 322 with the multiplicity qualification and the irreducible zero case. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, Haar probability, natural logarithms, monomials and the one-variable root formula. |
| [Finding](#finding) | [Primitive products](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over the integers for products of primitive irreducibles. |
| [Finding](#finding) | [Finiteness decision](../../claims/Yin_C_G0972_v2.md#decision-embeddings) | Selected projective finiteness in both cases. |
| [Finding](#finding) | [Reduction decision](../../claims/Yin_C_G0972_v4.md#decision-reduction) | Exact and finite alternatives and both presentations. |
| [Finding](#finding) | [First decision](../../claims/Yin_C_G0972_v5.md#decision-first) | Initial extraction and both omissions. |
| [Finding](#finding) | [Later decision](../../claims/Yin_C_G0972_v6.md#decision-later) | Correction with strict rank increase and full substitutions. |
| [Finding](#finding) | [Rational decision](../../claims/Yin_C_G0345_v1036.md#decision-pencil) | Rational comparison and attainable ranks. |
| [Finding](#finding) | [Directions decision](../../claims/Yin_C_G0345_v1031.md#decision-gap) | Selected derivation argument. |
| [Finding](#finding) | [R2634](Yin_R_G2634_v1.md#finding) | Independent coverage of the normalized scalars. |
| [Finding](#finding) | [R2637](Yin_R_G2637_v1.md#finding) | Independent coverage of both reduction outcomes. |
| [Finding](#finding) | [R2638](Yin_R_G2638_v1.md#finding) | Independent coverage of the positive start. |
| [Finding](#finding) | [R2639](Yin_R_G2639_v1.md#finding) | Independent coverage of the correction, cone and substitutions. |
| [Finding](#finding) | [R2619](Yin_R_G2619_v1.md#finding) | Independent coverage of the rational comparison. |
| [Finding](#finding) | [R2614](Yin_R_G2614_v1.md#finding) | Independent coverage of the direction argument. |
