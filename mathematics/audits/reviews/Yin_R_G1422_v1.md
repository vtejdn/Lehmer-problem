---
author: Yin
---

# Independent review of the rank bound for a moving joint return measure

<a id="finding"></a>
## Singular components, circle factors and loss of a Fourier direction

At 2026-12-11T09:40 an agent for Yin independently reviewed the four sections of G0147 v168.
The reviewer received the fixed candidate and assignment without taking part in its development or receiving development discussion, author explanations or an earlier finding about v168.
The joint law has a nonzero full-torus density, the singular groups each contribute at least one to the stated geometric-mean budget, and the iterated projection bound holds at the claimed rational rank.

For each fixed \((a,b)\) the Fourier moment of the joint measure is the limit of moments of \(\lambda_i\) at the integer \(a+b\cdot h_i\).
These indices are in a fixed multiple of the v164 window because the number of coordinates is finite.
The moments converge to integers, and the positive first marginal is \(D\,dm\).
Sanders's Section 12, equation (12.2) and Corollary 12.4 apply on the discrete lattice of rank \(1+k\).
The transform belongs to its Fourier–Stieltjes algebra because the representing measure is finite, and each integer family of coset coefficients of finite \(\ell^1\) norm has finite support.
The inverse transform of a coset is a character times normalized Haar measure of the subgroup's annihilator.
The finitely many connected components of each annihilator translate the connected subtorus determined by its rational frequency span.
For distinct spans, the intersection of a pair of these translates has lower dimension in at least one member, even when one is contained in the other.
The corresponding Haar measures are mutually singular, and this holds for the total variations of the finite grouped sums for distinct spans.
Positivity of the whole measure consequently gives positivity of each grouped sum separately and of the integral Laurent density from the singleton cosets.
The external representation theorem was checked at statement and application depth in the retained preprint.

If the full-torus density vanished, the surviving terms would be carried by a finite union of annihilators of nonzero subgroups.
One nonzero character from each subgroup supplies a product of binomials vanishing on this union.
The eventual nonrelation hypothesis makes every specialized exponent nonzero simultaneously for large inputs.
After replacing negative exponents by positive ones up to monomial factors, the product has positive degree \(O(n_i)\), unit end coefficients, bounded integral coefficient length and only circle roots.
Repeated or opposite specialized exponents preserve these properties.
Joint weak convergence makes its squared modulus integral tend to zero, and multiplication by the reversal preserves this limit because the coefficient length is bounded.
The exact bilateral recurrence from v164 applies to the resulting reciprocal polynomial because the integer moment windows cover its degree on every requisite fixed multiple of \(n_i\) and it is nonzero at the positive interior point \(1/\tau_i\).
The comparison obtained by reinstating the torsion transform is regular there, whereas \(K_i^0\) has a genuine pole there.
This excludes a wholly singular joint law.

In a group whose rational span contains the first coordinate axis, every constituent subgroup contains a nonzero integer multiple of the axial basis vector.
Its first-coordinate marginal is therefore supported on a finite torsion set.
Positivity and the diffuse full marginal force the entire group to vanish.
For every other nonzero span, each coset meets the axis at most once, so its positive grouped marginal is a nonzero integer Laurent polynomial density.
These marginal densities and the marginal \(T_0\) of the full-torus term sum to \(D\).

A primitive irreducible factor with a circle root also has the inverse root by conjugation and is an associate of its reversal.
Its multiplicity in \(D\) is even because \(D\) is nonnegative and the factor is separable.
The full product of these factors has even degree and positive reversal sign, including the even power of any factor at \(1\) or \(-1\).
After centering, it is real on the circle and has no sign change across its zeros, so one global sign makes \(G\) nonnegative.
For each coefficient \(C(v)\) of \(T\) in \(y\), pointwise positivity bounds \(|C(v)|\) by \(T_0(v)\le D(v)\).
The same domination holds for each projected singular density \(D_j\).
It forces the full vanishing order at a circle conjugate, and separability followed by Gauss's lemma gives divisibility by the full primitive product in the integer Laurent ring.
The quotients \(T/G\), \(T_0/G\) and \(D_j/G\) are nonnegative on the complement of the zeros of \(G\), hence everywhere by continuity.
Successive one-variable Jensen bounds on outer coefficients give multiplicative measure at least one for each nonzero integer Laurent polynomial in any number of variables.
Logarithmic concavity with weights proportional to the geometric means of the summands therefore gives \(A\ge M(T_0/G)+s\), including \(s=0\).

For the one-variable projection of a nonzero nonnegative \(V\), the marginal \(B\) is a nonzero Laurent polynomial positive almost everywhere.
At each such base point, minimization of \(\int |1-cy^j|^2 V\,dm(y)\) gives \(B-|C|^2/B\).
The minimizing scalar has modulus \(|C|/B\le1\).
The geometric mean of the squared binomial is one even at modulus one and for either sign of \(j\), by Jensen and invariance of circle Haar measure under nonzero integer powers.
The arithmetic-geometric mean inequality for the product gives \(B\ge M_y(V)+|C|^2/B\).
Fubini applies to the integrable logarithm of a nonzero Laurent polynomial, giving \(M(M_y(V))=M(V)\).
Both summands in the bound for \(B\) are positive almost everywhere with integrable logarithms.
Their sum is bounded by \(B\), so geometric-mean superadditivity applies and yields \(M(B)^2-M(V)M(B)\ge M(C)^2\ge1\).
The positive root is the displayed \(\Phi(M(V))\).

Dividing by \(G(v)\) leaves all projected support vectors that occurred in \(T\).
Intersecting the rational flag of independent support vectors with \(\mathbb Z^k\) gives primitive lattices, and a basis of each extends successively because the quotients are free abelian.
The resulting torus automorphism preserves Haar measure and integrality.
Averaging over the later variables discards exactly the exponents outside the current flag lattice.
The newly selected vector at each step has nonzero coordinate in the last retained direction and keeps its original nonzero coefficient in \(v\).
Distinct exponents in the earlier variables cannot cancel this coefficient in the Laurent polynomial for that direction.
Each step thus satisfies the projection lemma, giving \(M(T_0/G)\ge\Phi^{\circ r}(M(T/G))\), with the identity for \(r=0\).
The iterates at one diverge since \(\Phi(t)^2-t^2=1+t/\Phi(t)\ge1\) for \(t\ge1\).
This controls the rational rank of the continuous density without assuming an upper bound on the dimension of a singular component.

With \(D=4\) the primitive product is one and \(A=4\).
At norm one and with no torsion component, this density gives \(K=2\) and the inverse denominator \(1-3z\), hence seed parameter three.
For the numerical cutoff the inverse \(\psi(t)=t-1/t\) is increasing on the positive reals.
Starting from four gives \(3.75\) exactly, and applying \(\psi\) to each stated decimal upper bound gives a value strictly below the next bound, through \(1.16\).
Finally \(1.16-1/1.16<1\), so nine iterations of \(\Phi\) starting at one exceed four.
Thus every such continuous rank is at most eight.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Residual geometric mean and rational rank](../../claims/Yin_C_G0147_v168.md#rank) | All fixed finite lists satisfying eventual nonrelation, nonzero full-torus density, additive singular-group count, iterated bound and the parameter-three example. |
| [Finding](#finding) | [Projected singular components](../../claims/Yin_C_G0147_v168.md#components) | Integer transforms, mutual singularity including nested subtori, binomial annihilator, axial projections, positivity, full factor multiplicities and geometric superadditivity. |
| [Finding](#finding) | [Loss of one Fourier direction](../../claims/Yin_C_G0147_v168.md#projection) | Pointwise minimization, either sign of the exponent, Jensen, integrability, Fubini and the positive quadratic root. |
| [Finding](#finding) | [Rational flag and iteration](../../claims/Yin_C_G0147_v168.md#flag) | Primitive lattice extensions, surviving coefficients, Haar-preserving basis change, rank zero and the strict ninth-iterate cutoff. |
| [Finding](#finding) | [First-discrepancy windows](../../claims/Yin_C_G0147_v164.md#window) | Positive restrictions of the true measures, weak diffuse first marginal, signed integer approximation throughout every fixed multiple. |
| [Finding](#finding) | [Recurrence and pole comparison](../../claims/Yin_C_G0147_v164.md#harmonic) | Nonconstant reciprocal annihilator with bounded length and degree, actual interior return pole and restoration of the fixed torsion transform. |
| [Finding](#finding) | [Primitive circle factors](../../claims/Yin_C_G0147_v164.md#circle-factors) | Primitive irreducibles with a circle conjugate, all multiplicities, Laurent shifts, Gauss's lemma and retention of integer content. |
| [Finding](#finding) | [Geometric-mean superadditivity](../../claims/Yin_C_G0147_v165.md#two-pieces) | Weighted logarithmic concavity for positive components and the measurable-function version used in the projection. |
| [Finding](#finding) | [Fixed-norm pole parametrization](../../claims/Yin_C_G0147_v160.md#parametrization) | Pure mass-four Haar density, half-normalized Herglotz transform and inverse pole at one third. |
| [Finding](#finding) | [Integer Fourier–Stieltjes theorem](../literature/San20/Yin_U001.md#fourier-stieltjes) | Section 12, equation (12.2) and Corollary 12.4 on the discrete lattice of arbitrary fixed finite rank, including singleton cosets. |
