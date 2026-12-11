---
author: Yin
---

# Independent review of sparse quotients for power comparisons and returns

<a id="finding"></a>
## Specialization and the two quotient criteria

At 2026-12-11 07:51 UTC an agent for Yin independently reviewed the complete proposed G0147 v154, including the clarified requirement that the primitive integral representative be monic.
The reviewer received the candidate and assignment without its proof-development discussion, author explanations or a prior finding on the candidate, and took no part in developing its proof.
The descent gives a uniform bound on a cyclotomic multiple of each eligible reduced member, and both quotient equivalences and the shrinking-sequence consequences follow.

For fixed \(L\), the coefficient vectors of the two linear forms on their joint monomial support take only finitely many values, including the choice of their constant terms.
At a node the nonzero univariate specializations of both original forms force their multivariate gcd and both quotients to specialize nontrivially.
A common geometric hypersurface of the quotients would, by taking the distinct Galois conjugates of a normalized defining irreducible polynomial, give a nonconstant rational common factor.
Every component of their intersection therefore meets the codimension hypothesis of Bombieri, Masser and Zannier, Theorem 4.1, published pp. 20–21.
With torsion twists equal to one, the bounded character through the selected point gives \(\alpha^{b\cdot u}=1\), hence \(b\cdot u=0\) for this nontorsion \(\alpha\).
Taking a primitive vector preserves the relation, and the exponent homomorphism factors through its free quotient lattice.
Restricting both original forms keeps both univariate polynomials, including their common multiplicities.
Each node has finitely many components and bounded relation vectors, one basis can be fixed for each quotient, and the rank falls strictly.
In rank one a Laurent Bézout identity for the residuals survives every power substitution, including exponent zero.
Rank zero gives constants.
These facts make the list of multivariate residual pairs finite, while their univariate specializations and degrees may vary without bound.

At a terminal specialization write the residuals, up to Laurent units, as \(gS_1,gS_2\), where \(S_1,S_2\) are reduced and \(g\) is the monic univariate gcd.
The only nonzero roots of \(g\) are roots of unity, with the minimum of the two residual multiplicities at each common root.
Thus \(g\) is a product of rational cyclotomic polynomials after removing a monomial.
On a side where \(S_i\) has a primitive monic integral representative, the primitive specialization on that side is exactly \(gS_i\) up to sign and monomial.
Collecting terms under specialization and dividing by integer content can only decrease coefficient length.
The maximum length of a residual over the finite list consequently bounds this multiple, even when \(S_i=1\).
The integrality qualification matters because the monic normalization of \(2z-1\) over \(\mathbb Q\) is \(z-\tfrac12\).
The review checked Amoroso, Leroux and Sombra, Theorem 3.1 on p. 11 and Algorithm 4.2 and Theorem 4.3 on pp. 15–16 of the author edition.
Their theorem extracts a bounded-height, bounded-support part of the common divisor with torsion remainder.
The candidate's bound for the specialized quotients uses the fixed integral residuals at the nodes.

Height invariance under conjugacy and positive height for a nonzero nontorsion algebraic integer give disjoint root sets for \(P\) and \(P_{[p]}\), for every integer \(p\ge2\).
Repeated values in the powered multiset preserve this disjointness.
The denominator is therefore exactly \(P\), so a bound on the lengths of the presentation gives a bound for a cyclotomic multiple independent of \(p\).
For the converse, \(C\) is the full torsion divisor of \(H=CP\).
The signed rotated-binomial bound counts all its multiplicities.
The Galois average of each torsion coset has a complete-group expansion of coefficient length at most two, and divisor inversion of the collected coefficients gives integers because the multiplicity at each primitive order is integral.
This argument also covers repeated roots and \(C=1\).
An unrotated group \(\mu_a\) pushes forward under powering with multiplicity \(d=\gcd(a,p)\) on \(\mu_{a/d}\).
A signed expression with sum of absolute multiplicities \(J\) consequently gives one for \(C/C_{[p]}\) of length at most \((1+p)J\), where monic normalization determines its scalar.
Each binomial has coefficient length two, and the product of \(H(\xi z)\) over all \(p\)-th roots of unity has coefficient length at most \(\|H\|_1^p\).
Its identity with \(\pm H_{[p]}(z^p)\) retains repeated powers and uses no primality assumption.
Clearing the binomial denominators now bounds the joint presentation for fixed \(p\).

Each return is monic of degree \(\deg f+h\), and cross multiplication yields the stated formula for \(f/f^*\).
If one of its entries vanished, both would vanish and \(A/B\) would equal both \(\epsilon/\delta\) and \(z^{h-k}\), which forces the same delay and sign.
This checks distinct signs at equal delay as well as distinct delays.
Since \(f,f^*\) are coprime in the rational Laurent ring, the reduced numerator has primitive monic representative \(f\).
The converse uses \((Df)^*=D^*f^*\) and \(D^*=\pm D\), giving length at most \(2\|Df\|_1\) for each multiplied return.
Dobrowolski and Smyth's Theorem 2 on p. 2 applies to these entire integer polynomials and to \(CP\), whose measures equal those of the respective returns and \(P\).
Its fixed-support gap implies divergence of the minimum joint presentation length even with varying powers.

For the bounded positive nonreciprocal Pisot seeds, the plus return takes value \(2f(1)<0\) at one and has positive leading coefficient, so a pure cyclotomic return has the minus sign.
The one-return bound is uniform since \(1-(z^{h-1}f)(0)\le1+\Theta\) when the seed is at most \(\Theta\).
In the remaining case, each noncyclotomic part \(P_i\) has one exterior root of modulus less than \(2\Theta+2\), and its multiplicative Mahler measure equals that modulus.
Summing Akhtari and Vaaler's Theorem 1.1, p. 2, over at most \(s\) ordered terms gives \(\|P_i\|_1\le 2^{s-1}(2\Theta+2)\).
The two cyclotomic parts have uniformly bounded signed binomial counts, so clearing their ratio gives uniformly bounded integer presentations of \(F_1/F_2\) without a degree bound.
Two such delay and sign pairs along an infinite subsequence would give a fixed positive gap for every positive return measure on that subsequence, contradicting the assumed convergence to one from above in multiplicative measure.
This establishes the stated eventual bound of one pair for each fixed term count.
The review inspected the cited primary theorem statements and the project inputs at the scopes below, without re-auditing the external proofs or performing formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform quotient criteria](../../claims/Yin_C_G0147_v154.md#ratios) | Both directions for fixed powering, the uniform implication for variable powers, all three return conditions and the measure gaps. |
| [Finding](#finding) | [Common-factor descent](../../claims/Yin_C_G0147_v154.md#descent) | Geometric coprimality, bounded character, preservation of the original pair, termination, multiplicities, monic integrality and uniform lengths. |
| [Finding](#finding) | [Powered root multisets](../../claims/Yin_C_G0147_v154.md#power) | Height, possible degree drop, full torsion divisor, integral signed binomials, multiplicities under powering and clearing the representation. |
| [Finding](#finding) | [Two returns](../../claims/Yin_C_G0147_v154.md#two) | Recovery of the coprime seed quotient, degeneracies, common multiple for every delay and sign, and the bounded-Pisot specialization with two sparse return parts. |
| [Finding](#finding) | [Bounded relation](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1, pp. 20–21, for algebraic components and trivial torsion twists, and the common-divisor construction in ALS15, Theorem 3.1, Algorithm 4.2 and Theorem 4.3. |
| [Finding](#finding) | [Lattice restriction](../../claims/Yin_C_G0345_v236.md#descent) | Primitive lattice quotient and finite branching, here applied to the original pair at each node. |
| [Finding](#finding) | [Full torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Rotated binomial count depending only on support and controlling the full multiplicities of \(C\). |
| [Finding](#finding) | [Galois averaging](../../claims/Yin_C_G0147_v149.md#support) | Average of each rotated root group, uniform coefficient length and integral inversion on primitive orders for a rational divisor. |
| [Finding](#finding) | [All-circle return](../../claims/Yin_C_G0147_v142.md#return) | One pure minus return controls a cyclotomic multiple for a bounded-norm positive nonreciprocal Pisot seed. |
| [Finding](#finding) | [Sparse return factor](../../claims/Yin_C_G0147_v149.md#boundary) | Uniform signed unrotated binomial count for the full cyclotomic part when the noncyclotomic part is nonconstant and has bounded support. |
| [Finding](#finding) | [Exterior-root estimate](../../claims/Yin_C_G0147_v147.md#weights) | Exactly one exterior root, its uniform radius bound for either sign and exclusion of a pure plus return. |
| [Finding](#finding) | [Ordered coefficients](../literature/AV19/Yin_U001.md#av19-u001) | Theorem 1.1 in the retained preprint, p. 2, summed over the ordered support with multiplicative measure. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 in the retained preprint, p. 2, applied to complete integer polynomials with uniformly bounded support and unchanged measure. |
