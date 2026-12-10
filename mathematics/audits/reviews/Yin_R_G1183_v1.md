---
author: Yin
---

# Review of the local obstructions for conjugates of rational models

At 2026-12-10T13:28 UTC an agent outside the development of \(G0921\), physical version 2, independently examined its four prepared sections and the three stated interfaces with physical version 1.
The reviewer worked on a separate rational power-orbit model using the earlier circle-root realization, and received no development dialogue, author explanation or previous finding about the present local argument.
At 2026-12-10T13:29 UTC the reviewer compared the registered physical version 2 with the examined input and confirmed byte-for-byte identity.

<a id="finding"></a>
## The prescribed places, monomial height and multiplicative groups

The additional congruences can be imposed at each index within the real construction.
The exact finite height, primitive leading coefficient, unit exclusion for rational maps and integer exclusion for maps preserving the circle follow under the stated hypotheses.

### Constructing the sample

Factor the finite list of rational functions over \(\mathbb Q\) and extract constants, powers of \(X\), and primitive nonconstant irreducible factors with nonzero endpoints.
Primitive factors are taken up to sign, so the resultant exclusions concern nonassociate factors, including their reversals.
For a nonconstant such \(A\), if all primes dividing its nonzero integer values belonged to a finite set of product \(D\), choose \(u\) with \(a=A(u)\ne0\).
The integer \(A(u+aDz)/a\) is \(1\bmod D\) and has unbounded modulus as \(z\) varies in \(\mathbb Z\).
A prime divisor of a value of modulus greater than one is outside that finite set and also divides \(A(u+aDz)\), giving the contradiction.
This supplies arbitrarily large, distinct permissible \(\ell_A\), each with a root \(t\) in its prime field.
Avoiding primes dividing endpoint coefficients gives \(t\ne0\).
The resultant exclusions separate \(t\) and its inverse from the other factors, and from each other as roots of \(A\) in the nonreciprocal case.
For reciprocal \(A\), equality \(t=t^{-1}\) can occur only at \(t=\pm1\), which the specified exclusions prevent except for the corresponding linear factors.

The roots reserved for \(w,w^{-1}\) can avoid all finitely many listed reductions, \(t,t^{-1}\) and \(\pm1\) once \(\ell_A\) is large enough.
The product in (5) is monic reciprocal of the desired even degree and has unit constant coefficient.
It contains exactly one root with residue \(t\) when \(t\ne t^{-1}\), and two with that residue when \(t=t^{-1}\), counted with multiplicities.
The even degree in the earlier construction may first be chosen larger than all the specified map degrees and at least four, by increasing the winding parameter with its required parity.
Irreducibility at this degree then excludes zeros and poles of any prescribed map at the sample.

At the finite set consisting of two and the \(\ell_A\), the common odd denominator prime \(q\) is a unit.
Multiplying each desired coefficient by \(q\) and applying the Chinese remainder theorem gives a numerator residue class modulo \(D_0=2\prod_A\ell_A\).
The specified reductions are reciprocal, so each free coefficient and its reflected copy have identical constraints.
At the first interior coefficient, two consecutive choices in that class differ by \(D_0\), allowing one to avoid divisibility by \(q\).
At every position the error is \(O(D_0/q)\), and primitivity follows from the leading coefficient \(q\) and this coprime numerator.
The modulus and degree can be fixed before increasing \(q\) beyond the threshold for the archimedean approximation at that index.
Thus the irreducible reduction at two, simple distinguished largest root, and the measure, boundary-log and power properties previously proved are preserved.
This quantifier allows an increasing exhaustion by finite lists chosen before their respective samples.

### Height and the leading coefficient

At \(q\), the integral polynomial \(qP\) has endpoint valuations one and adjacent coefficients of valuation zero.
All other coefficient valuations are nonnegative.
The lower Newton polygon has slopes \(-1,0,1\) with the two nonzero slopes occurring once.
Thus exactly one root has valuation \(-1\), its inverse has valuation \(+1\), and the remaining roots are units.
At any other prime monicity and unit constant coefficient locally make all roots units.

Let \(K\) be the splitting field.
Averaging its embeddings into \(\overline{\mathbb Q}_q\) assigns the negative-valuation role equally to every label by irreducibility and transitivity.
For role \(i\), the normalized log-plus contribution of the monomial is \((e_i-e_{i^*})_+\log q\).
The two choices in each reciprocal pair sum to its absolute exponent difference, giving exactly \(h_q(\beta)=\Delta\log q/d\).
For the archimedean upper bound, represent each reciprocal pair by \(|e_i-e_{i^*}|\) copies of the root corresponding to the positive difference.
The embedding average of the single-root log-plus is \(m(P)/d\), and subadditivity gives \(h_\infty(\beta)\le\Delta m(P)/d\).

For a primitive integral minimal polynomial of degree \(D\) and positive leading coefficient \(c\), its Gauss norm is one at each rational prime.
Multiplicativity under factorization gives \(v_\ell(c)\log\ell=D h_\ell(\beta)\), since each conjugate occurs equally often in the splitting-field average.
All valuations except possibly that at \(q\) are zero, yielding \(c=q^{D\Delta/d}\).
When \(\Delta>0\), the exponent is necessarily a positive integer.
When \(\Delta=0\) the monomial is exactly one by reciprocal pairing.

### Detecting signed exponents of the prescribed functions

The reversal relation converts the evaluation of the unused member of a reciprocal pair of primitive factors into a power of \(\alpha_i\), a sign if needed, and the evaluation of the chosen factor at \(\alpha_{i^*}\).
This gives the displayed representation of every member of \(\Gamma\), without requiring those factor evaluations to be independent generators.
At \(\ell_A\) all root labels are units, every other representative has unit values, and all rational constant factors are units.
Reducing the monic product of linear factors in a local algebraic closure recovers exactly the multiplicities in (5).
The evaluations of \(A\) at relevant roots have finite strictly positive valuation, since the exact algebraic evaluations are nonzero.

For nonreciprocal \(A\), its value has positive valuation on just the label reducing to \(t\).
Unit valuation of the product forces its exponent to vanish, then transitivity forces the same for every label as the embedding varies.
For reciprocal \(A\), the two exceptional labels form an inverse pair.
This also holds when both residues equal \(1\) or \(-1\), since inversion preserves the two labels and neither algebraic root is itself \(\pm1\).
Their positive valuations agree by \(A^*=\pm A\) and local unit modulus of the roots.
Thus the two exponents sum to zero, and transitivity carries this equality to every inverse pair.
The surviving ratios \(A(\alpha_i)/A(\alpha_{i^*})\) reduce to signed powers \(\pm\alpha_i^{\deg A}\).
After treating all \(A\), an algebraic unit in \(\Gamma\) is a rational constant times a root monomial.
That constant is a unit at \(q\) by construction, so vanishing of all the \(q\)-adic contributions forces \(\Delta=0\) for the monomial.
The remaining rational algebraic unit is \(1\) or \(-1\), proving (1).

For a circle-preserving rational map with real coefficients, the identity \(R(X)R(1/X)=1\) follows from its validity at infinitely many circle points away from zeros and poles.
Its values on the complete root list have product one by inversion, as do the \(\alpha_i\) themselves.
The absolute rational norm of each generator in \(K\) is therefore one by transitivity, and hence so is the norm of every group element.
For an algebraic integer this makes the inverse an algebraic integer, giving (2).
Galois invariance includes the products of conjugates arising from relative norms within the splitting field.
In the divisible closure a qualifying power lies in \(\{1,-1\}\), which implies the element is a root of unity.
The results concern prescribed multiplicative operations; arbitrary additions and a map chosen after inspecting the sample are outside the statements.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Group exclusions](../../claims/Yin_C_G0921_v2.md#group) | Finite families, circle assumption, integer and unit conclusions, relative norms and divisible closure. |
| [Finding](#finding) | [Local and archimedean heights](../../claims/Yin_C_G0921_v2.md#height) | Newton slopes, inverse pairing, embedding normalizations, Gauss norm and exact leading coefficient. |
| [Finding](#finding) | [Prescribed reductions](../../claims/Yin_C_G0921_v2.md#places) | Prime availability, exceptional endpoints, avoidance of unintended factor zeros, reciprocal CRT and real approximation. |
| [Finding](#finding) | [Unit conditions](../../claims/Yin_C_G0921_v2.md#units) | Nonreciprocal and reciprocal factors, the two coincident residues, conjugate transitivity, constants and absolute norm. |
| [Finding](#finding) | [Rational models](../../claims/Yin_C_G0921_v1.md#models) | Analytic properties retained by the modification at the coefficient approximation step. |
| [Finding](#finding) | [Circle-root realization](../../claims/Yin_C_G0921_v1.md#realization) | Available degree, free coefficients, irreducible mod-two reduction, reciprocal perturbations and preservation of power degree. |
| [Finding](#finding) | [Signed tail properties](../../claims/Yin_C_G0921_v1.md#defects) | Input tolerances responsible for the inherited weak, one-sided and fixed-power conclusions. |
