---
author: Yin
---

# Independent review of the weight-zero denominator criterion

<a id="finding"></a>
## Finding on C0917 v38

At 2026-12-12T23:15 UTC I found **no mathematical gap** in the [fixed candidate](../../claims/Yin_C_G0917_v38.md#statement), SHA-256 `2E6F9B87B18D43EFD5D03AA36CABF3D52AB82F4EDE1C34CC23ADC6481263458F`.
The whole proof supports (1), the equivalence (2) and the initial scalar conclusion when either equivalent condition holds.
There is a source attribution issue at line 52, detailed below.
This finding supports mathematical adoption at that scope and makes no assessment decision.

I reviewed for Yin as a separate Codex agent with no part in development and no proposer discussion, defense or earlier verdict on v38.
I checked the statement, proof and required algebra directly, including the normalization in C0147 v201 and the cited source passage, before comparing the relevant part of [R1477](Yin_R_G1477_v1.md#finding).
I used that comparison only for the earlier integer normalization.
No earlier finding supplies any part of the proof for the ordered group here.

### Order, expansion and the easy implication

In a product of two nonzero group ring elements, only the least exponent from each support can contribute to the sum of those two minima.
Increasing either summand strictly increases the sum.
Their nonzero integer coefficients multiply without cancellation.
The map \(\lambda\) preserves weak inequalities, so all weights in the two supports are nonnegative.
The fiber at weight zero contains the term of \(Q\) at exponent zero, and every other term there has strictly larger exponent.
Thus \(Q_0\ne0\) and it has the same initial exponent and scalar as \(Q\).

The kernel is a subgroup of a finite free abelian group, and the image is finitely generated and torsion-free inside \(\mathbb R\).
Both are finite free, so lifting an integral basis of the image gives an additive section \(s\) and the unique decomposition \(\gamma=(\gamma-s(\lambda\gamma))+s(\lambda\gamma)\).
Replacing \(s\) by \(s+d\) with \(d\) valued in \(\Lambda\) changes \(C_v\) to \(X^{-d(v)}C_v\), preserving the localization condition.

If the least positive weight of \(Q\) is \(\eta\), each contribution of power \(h\) in (1) at weight at most \(B\ge0\) has \(h\le\lfloor B/\eta\rfloor\).
Each power is finite, and in the absence of positive weights only power zero occurs.
Every resulting weight is a weight of \(P\) plus a sum of \(h\) positive weights of \(Q\).
This proves the support inclusion and local finiteness even for dense \(\Delta\), so the geometric cancellation against \(Q\) holds coefficientwise.
If \(Q_0D=s_0\in\mathcal S\), then \(1/Q_0=D/s_0\), which suffices for every finite coefficient calculation without any coprimality assumption.

### Primes, integer grading and Gauss valuation

Both group rings are Laurent polynomial rings over \(\mathbb Z\).
Localization of a unique factorization domain retains the prime factorizations after deleting inverted primes, since each prime ideal disjoint from the denominators stays prime and contracts to itself.
For each irreducible \(\pi\) avoiding \(\mathcal S\), cancellation of powers of \(\pi\) gives \(\mathcal O=R_{(\pi)}\) and \(\pi\mathcal O\cap R=\pi R\).
Here \(v_\pi(\pi)=1\) and \(v_\pi(0)=+\infty\).
All \(C_v\) lie in \(\mathcal O\) by the left side of (2).
If every \(Q_u\) belonged to \(\pi R\), every coefficient \(\sum_u Q_u C_{v-u}\) of \(P\), with missing terms zero, would lie in \(\pi\mathcal O\cap R\).
This gives a common nonunit because \(A/(\pi)=(R/(\pi))[\Delta]\) is a nonzero domain.
Consequently some \(Q_u\) has valuation zero, for integer primes as well as nonconstant primes.

Write \(b=(v_1,\ldots,v_r)\).
For the finite set \(E\) of vectors representing positive weights of either polynomial, if \(E\ne\varnothing\) choose a rational vector \(q\) with
\[
  \|q-b\|_\infty<\min_{a\in E}\frac{b\cdot a}{2\|a\|_1}.
\]
Then \(q\cdot a>(b\cdot a)/2>0\) on \(E\), and clearing a positive common denominator gives \(w\).
For the empty set take \(w=0\), including the empty vector at rank zero.
Each positive generator then contributes degree at least one.
At degree \(n\), at most \(n\) such generators occur in any contribution, with only finitely many starting terms from \(P\).
Thus (3) respects the relevant convolution, gives \(Q^*(0)=Q_0\) and gives \(Q^*S^*=P^*\) over the indicated Laurent coefficient ring.
Only separation from degree zero is needed on the positive supports.
The grading need neither distinguish all positive weights nor preserve order on all of \(\Delta\).

For Laurent polynomials the minimum coefficient valuation satisfies the sum inequality coefficientwise.
Dividing each nonzero polynomial by \(\pi\) to the power of its minimum gives a nonzero reduction over the residue field, and their product stays nonzero in the Laurent domain.
Hence minima add on products, so differences on fractions are well defined and give a valuation on \(F=K(t_1,\ldots,t_r)\) restricting to \(v_\pi\), still with value group \(\mathbb Z\) and uniformizer \(\pi\).
At each occupied degree \(n\), the coefficient of \(z^n\) in \(Q^*\) has valuation exactly the minimum among the \(Q_v\) at that degree because the \(t^a\) are distinct.
Thus \(Q^*\) has nonzero reduction and \(S^*\) has coefficients in \(\mathcal O^*\), even with degree collisions and in positive residue characteristic.

### Coprimality and descent

Localizing \(A\) at \(R\setminus\{0\}\) preserves the absence of common prime factors.
After identification with \(K[t_1^{\pm1},\ldots,t_r^{\pm1}]\), each prime factor stays prime on adjoining \(z^{\pm1}\) by the domain quotient test.
The substitution \(t_j\mapsto t_jz^{w_j}\) is an automorphism there with inverse given by \(-w\).
Only **after** this step are the nonzero Laurent polynomials in the \(t_j\) inverted to reach \(F[z,z^{-1}]\).
Any common irreducible in \(F[z]\) would therefore be associated to \(z\), excluded by \(Q^*(0)\ne0\).
This works even if \(P^*(0)=0\) or either polynomial is constant in \(z\).

The polynomial Bézout identity is now valid over the field \(F\).
For an identity with right side one let \(D\) be the finite set of nonzero coefficients of its two multipliers.
Take \(h=\max(\{0\}\cup\{-v_\pi(c)\mid c\in D\})\) using the extended valuation.
Scaling by \(\pi^h\) gives the displayed \(U,V\) and \(Q^*(S^*U+V)=\pi^h\).
Reduction of series has kernel \(\pi\mathcal O^*[[z]]\) by coefficientwise division.
The first nonzero coefficients show the residue series ring is a domain.
While the right side is divisible by \(\pi\), the nonzero reduction of \(Q^*\) therefore forces divisibility of the other factor.
Exactly \(h\) divisions, none for \(h=0\), give an integral inverse series without a completeness assumption.
Its constant coefficient is \(1/Q_0\), forcing \(v_\pi(Q_0)=0\) since \(Q_0\in R\).

For \(Q_0=u\prod_i\pi_i^{e_i}\) with \(u\) a unit, choose \(s_i\in\mathcal S\) divisible by \(\pi_i\).
Then \(\prod_i s_i^{e_i}\) suffices, including the empty product for a unit.
Every such product has initial scalar one, so the two integral initial scalars of \(Q_0\) and its complementary factor multiply to one.
This gives the asserted sign.
An integer \(m\) invertible in \(\mathcal S^{-1}R\) would satisfy \(mD'=s'\) in \(R\) for some \(s'\in\mathcal S\), so the same argument gives \(m=\pm1\).

### Scope and source completeness

For \(\lambda=0\) the sole coefficient is \(P/Q\), and for \(\Lambda=0\) the multiplicative set is \(\{1\}\) and \(Q_0\) is an integer.
These cases include the trivial group.
With \(\Gamma=\mathbb Z\), \(\lambda=\mathrm{id}\), \(P=X\), \(Q=2+X\), one has \(C_0=0\) but \(C_1=1/2\).
Thus line 48 requires the equivalent conditions to hold, and coprimality or testing weight zero alone would be insufficient.
Taking \(P=Q=2\) in the same setting shows why common integer content must be excluded.
There is no uniform size bound on the auxiliary choices claimed here, no conclusion classifying positive-weight factors, and no resolution of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination).

I accept the following elementary algebra inputs after checking the relevant statements and hypotheses in the retained Springer printing of Hun74.
The [PID module results](../literature/Hun74/Yin_U005.md#hun74-u005) IV.6.1 and IV.6.5, pp. 218 and 221, apply over \(\mathbb Z\).
[Gauss's lemma and polynomial factorization](../../literature/pdf/Hun74.pdf#page=188), III.6.11 and III.6.14, pp. 162–164, apply over \(\mathbb Z\) and fields before localization.
[III.6.4](../../literature/pdf/Hun74.pdf#page=185), p. 159, and [III.3.11(i)–(ii)](../literature/Hun74/Yin_U007.md#hun74-principal-ideals), p. 140, justify the principal ideal and coefficient representation only needed over \(F[z]\).
These locators supply the textbook references implicit in v38, including the named Gauss step at line 62.
I inspected the statements and relevant proof passages without a full audit of their proofs or antecedents.

Line 52 should distinguish the attribution of the **result** from that of the **proof**.
In the April 9, 2010 manuscript [BR10, Chapter 7, Corollary 1.2](../../literature/pdf/BR10.pdf#page=134), printed p. 122, lines 2502–2510, Berstel and Reutenauer state Fatou's lemma for a reduced rational function over \(\mathbb Q\) with denominator constant term one and integral series.
They prove integrality of both polynomials using linear representations.
I checked that passage directly.
[C0147 v201, lines 70–75](../../claims/Yin_C_G0147_v201.md#poles) credits the normalization and gives its own direct proof by clearing a rational Bézout identity and removing prime powers using a primitive denominator.
The cited passage in BR10 does not supply that proof.
The attribution should identify C0147 as the source of the argument adapted here and BR10 as the reference for the classical conclusion.
Neither the analytic estimates of C0147 nor an extension of the external corollary is used as a premise of (2).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement and expansion](../../claims/Yin_C_G0917_v38.md#statement) | All hypotheses, ordered products, splitting, coefficientwise identity (1), both sides of (2), sign, integer units and attribution limit. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0917_v38.md#specialization) | Sufficiency, all primes outside the multiplicative set, contraction, primitivity, finite grading (3), collisions and extension of the valuation. |
| [Finding](#finding) | [Coprimality and denominator](../../claims/Yin_C_G0917_v38.md#coprime) | All changes of rings, Bézout scaling, series reduction and division, return to the original valuation, multiplicities and initial scalar. |
| [Finding](#finding) | [Integer normalization](../../claims/Yin_C_G0147_v201.md#poles) | Lines 70–75 only, as the source of the adapted proof. |
| [Finding](#finding) | [Fatou's lemma](../../literature/pdf/BR10.pdf#page=134) | Chapter 7, Corollary 1.2, statement and proof method for attribution only. |
| [Finding](#finding) | [Free modules](../literature/Hun74/Yin_U005.md#hun74-u005) | IV.6.1 and IV.6.5 for kernel and image over the integers. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6.11 and III.6.14 on contents and unique factorization before Laurent localization. |
| [Finding](#finding) | [Polynomial division over a field](../../literature/pdf/Hun74.pdf#page=185) | III.6.4 for the polynomial ring in the grading variable. |
| [Finding](#finding) | [Bézout coefficients](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.11(i)–(ii) for the coprime pair in the univariate principal ideal domain. |
