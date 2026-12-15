---
author: Yin
---

# Odd valuations, compatible signs and the conditional Lehmer gap in C933 v11

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T10:59 UTC I found the full [C933 v11 statement and argument](../../claims/Yin_C_G0933_v11.md#statement) supported at the stated scope.
Every fixed eligible polynomial supplies the asserted sequence on a tail.
The proof of (5), the implication from (6) to (7) and the deduction of (6) from v9 (1) are independent of the higher \(abc\) estimate.
The uniform lower bound (6) remains open.
This finding makes no Claim or Task decision.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue, development discussions or an author defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `E552D2F3C90AA6AD01E54AA6F59B3D1C043BE0C44767EF4298441E226A5CCA26` before reading the claim.
The reviewed working file comprises 22,966 bytes, lines 1–385 before any assessment append.
I read the applicable rules and Task context, examined the candidate and the necessary proofs and source interfaces, and formed my first findings before consulting prior project verdicts.
I then compared the selected dependency decisions, findings and bindings with the uses below.
There was no local `mathematics/erratum.md`.

### Fields, full observations and signs of the units

The half-conductor in C917 v42 and v49 is \(N/2\).
Translating \(X^{N/2}+1\) by one gives an Eisenstein polynomial at two.
Thus the full field has degree \(2D_N\), with total ramification at two and \(v_2(1-\zeta_N)=1/(2D_N)\) for \(v_2(2)=1\).
The power basis discriminant has absolute value \((2D_N)^{2D_N}\), ruling out odd index factors.
The different valuation fractions of the powers of \(1-\zeta_N\) rule out a dyadic index factor.
Conjugation fixes precisely the first summand in \(c+d'\zeta_N\) with \(c,d'\in\mathbb Z[t_N]\).
This gives the real integral basis and degree \(D_N\), including at \(N=8\).
Also \(v_2(2-t_N)=1/D_N<1\), hence \(v_2(t_N)=1/D_N\).
In odd characteristic the primitive roots stay distinct, with one trace per inverse pair.
Frobenius fixes such a trace exactly for \(p\equiv\pm1\bmod N\), in which case every trace gives a different degree-one prime in the monogenic ring.

The norm of \(u_{N,a}\) to the preceding real field is \(-u_{N/2,a}\) for \(N\ge16\).
The lower degree is even and the two conjugates at eight have product \(-1\), so the field norm to \(\mathbb Q\) stays \(-1\) at every level.
Each of these units therefore has an odd number of negative embeddings.
The class of \(3\) generates the odd classes modulo signs since \(v_2(3^{2^h}-1)=h+2\) for \(h\ge1\) and its powers avoid \(-1\bmod8\).
In this ordering the rows are all translates of a vector of odd sum, a unit modulo \((T+1)^{D_N}\) over \(\mathbb F_2\).
This gives invertibility also in angular order.

The full powered lists contain distinct conjugates by degree preservation and no torsion by irreducibility and positive measure.
Inversion pairs them without fixed points, giving the monic integral \(Q_e=Q_1^{(e)}\) and \(m(F_e)=e\mu\) without the measure ceiling in v8.
The trace recurrence gives an integral triangular change of coefficients with diagonal one.
For \(D_N>g\) evaluation at \(t_N\) retains every coefficient of \(Q_1\) and hence all of \(P\).
The rank on the free coefficients is \(g\) as in C910 v16.
No such recovery is inferred from the bits or from \(q\).

### Nonempty odd support on one tail

Fix \(K,\gamma,S\) as in the unit-equation argument.
After fixing the parities at \(S\), ratios of candidates with even orders elsewhere generate squares of fractional ideals.
There are finitely many possible classes of their ideal square roots by the ordinary class group case of Mil96.
For a fixed class, taking ratios again leaves squares times units.
Dirichlet's theorem makes the units modulo squares finite.
Nontorsion excludes \(1+\gamma^n=0\), so infinitely many exceptional \(n\) would give one square class and one fixed extension \(E/K\) of degree at most two.

Each \(z_n\) is integral and \((z_n+1)(z_n-1)=\gamma^n\) is a unit.
Thus both factors are units, and the tuple group has twice the finite rank of \(\mathcal O_E^\times\).
The coefficients \(1/2,-1/2\) are fixed and nonzero.
Neither singleton vanishes and the full sum is one.
Passing to an algebraic closure keeps this group unchanged, so ESS02 excludes infinitely many distinct pairs, distinguished by their products.
This gives a finite exceptional set of exponents for the fixed input.

Here \(\gamma=\alpha^4\) is a nontorsion unit and the primes above two or dividing \(F_4'(\gamma)\ne0\) form a fixed finite set.
At \(n=N/2\) the odd valuation of \(1+\gamma^n\) supplied outside this set is positive by integrality.
The residue has order \(N\), since its \(N/2\)-th power is \(-1\) in odd characteristic.
Hensel lifting gives \(z\) of order \(N\) in the completion.
The divided differences of \(X^{N/2}+1\) and \(F_4\) at \(z,\gamma\) reduce to nonzero derivatives.
The valuation of \(1+\gamma^{N/2}\) therefore equals that of \(z-\gamma\), of \(F_4(z)\) and of \(Q_4(z+z^{-1})\), since \(z^g\) is a unit.
Restriction to the embedded \(K_N\) multiplies the integer valuation there by a positive integer.
Oddness of the product forces oddness downstairs without an unramifiedness assumption or a valuation-one estimate.

### Congruences, total weight and projection

Every odd prime ideal dividing \(Q_4(t_N)\) yields a root \(w\) of \(P\bmod p\) with \(w^4\) of order \(N\).
Thus \(w\) has order \(4N\).
The common root with \(\Phi_{4N}\) makes \(p\) divide the nonzero norm of \(\Phi_{4N}(\alpha)\), so some prime in the original field gives that order.
In v6 take the original \(\alpha\), order \(4N\), prime parameter two, \(b=1\) and fixed power two.
If \(p\) is outside the two required classes, the Frobenius power in v6 agrees with a sign modulo \(2N\) but with neither sign modulo \(4N\).
It lifts even with ramification.
After inversion if needed it gives two distinct conjugates whose squares agree in the residue field and are distinct in characteristic zero.
The divided difference for the order \(4N\) is a unit at the collision.
This charges the full valuation of \(1-\alpha^{4N}\) at the exceptional prime ideal to \(F_2'(\alpha^2)\) after cancelling the ramification factor.
Each exceptional prime ideal of the original field has just one residue order for \(\alpha\) and contributes at least \(\log 2\) to the sum.
Thus the bound \(\log\lvert\operatorname{disc}F_2\rvert\) excludes all such exceptions on a tail.
The label asymptotic of v6 plays no part.

For each fixed \(p\), a root pair \(w,w^{-1}\) determines both \(N\) and the upper trace \(w^4+w^{-4}\), hence at most one prime in the entire sequence.
Each prime ideal in the sequence has at least one such pair, and at most \(g\) distinct pairs occur even with repeated reductions.
This proves (3) across conductors.
Inverse pairing also gives the square of the absolute trace norm as the product of \(\lvert F_4(z)\rvert\) over primitive roots.
The product over each original conjugate contributes \(\lvert1+\beta^{2N}\rvert\).
Keeping one copy of each selected prime and taking half the logarithm gives at most \(N\mu+(d/2)\log 2\), with \(N=4D_N\).
Nonemptiness makes the lower inequality strict.

Since \(d\) is even, multiplication at \(z,-z\) gives \(F_{2e}(z^2)\).
The two trace monomials contribute \((-1)^g z^{2g}\), giving exactly (9).
The conjugate traces upstairs are opposite, so iteration gives the stated relative norm up to a sign.
All odd prime divisors upstairs have absolute and relative residue degree one on the same tail.
In the norm their orders therefore add at restriction, and taking parity commutes with this addition, including repeated projections and the empty product.
This proves (5) for every \(j\ge0\), including the identity at \(j=0\).

For equality of two projected primes the characteristic is common and the traces coincide.
Applying \(C_{2^j}\) to the upper trace gives \(w^e+w^{-e}\) for \(e=4\cdot 2^j\).
The inverse-pair quadratic permits replacing one residue root by its inverse, yielding \(w^e=(w')^{e'}\) for the corresponding \(e,e'\).
Different exponents give a common root modulo \(p\) of two distinct irreducibles, distinguished by their measures.
At a common exponent distinct upper primes have different fourth-power traces, so the two residue roots remain distinct after the choice of inverse and give a repeated powered root.
Thus \(p\) divides the respective nonzero resultant or discriminant.
Multiplying the two-root estimate over all cross pairs charges each root \(d\) times, and over distinct ordered pairs at one exponent charges it \(2(d-1)\) times.
Both log bounds are \(O_P(1+\sqrt{\log N})\) when \(e,e'\le4\sqrt{\log N}\), strictly below \(\log(4N-1)\) eventually.
A single cutoff depending on \(P\) suffices for all pairs in that range.
Only there is the absence of collisions needed for the squarefree products, coprimality and equality of norms.

### Local characters and angular recursion

For arbitrary lifts the quadratics \(z^2-xz+1\) preserve the trace identity with multiplicities, even at \(x=\pm2\).
The full squaring map on coefficients has components \(c_i^2+2H_i(c)\) with \(H_i\) integral by the symmetric polynomial identity.
At precision \(2^s\), \(s\ge1\), both differences gain a digit.
Two applications to lifts congruent modulo two give congruence modulo eight, which passes through the triangular trace change.
Consecutive powers starting at four agree modulo eight by C911 v1 (3).
Thus the same lift works for every \(j\).
The nonzero terms of a monic trace polynomial of degree \(g<D_N\) have distinct valuation fractions \(i/D_N\).
Their minimum is at most \(g/D_N\), so the ratio of two such congruent values differs from one by an element of valuation at least \(3-g/D_N>2\).
The Hensel test at one for its square root has derivative two.
This proves equality of the dyadic square classes, allowing a nonzero common bit \(v_a\).

For an odd place the unit \(u=u_{N,a}\) with square residue lifts to a square.
With nonsquare residue, removing the common uniformizer power in \(A^2-uB^2\) leaves a unit, so every nonzero norm has even order.
Every local unit \(b\) is a norm because the residue squares and their image under \(t\mapsto\bar b+\bar u t\) each occupy more than half the field.
A nonzero coordinate of the solution lifts with unit derivative and uniformizer norms supply all even orders.
Thus \((u,y)_{\mathfrak q}=\chi_\kappa(\bar u)^{v_{\mathfrak q}(y)}\), where \(\kappa\) is the residue field.
For \(y=Q_{4\cdot2^j}(t_N)\) the odd valuations away from two occur at precisely the primes of \(J_{N,j}\), with \(\kappa=\mathbb F_p\).
At a real place the sign is negative exactly when both entries are negative, by the norm from \(\mathbb C\) to \(\mathbb R\).
Write \(r_b=\mathbf1_{\sigma_b(y)<0}\).
The product formula in row \(a\) therefore gives \(S_Nr+v+c_N(J_{N,j})=0\), hence \(s_N(J_{N,j})=\eta_N(q)+r\).

No trace sample at a dyadic point vanishes, since that would give a torsion root.
Strict monotonicity on the open half interval bounds the initial jumps by \(g\).
The two arguments \(x/2,(1-x)/2\) cover disjoint open halves separated by the dyadic point \(1/4\).
Each earlier jump contributes at most one nondyadic jump, and coincident changes cancel modulo two.
The two traces at these arguments are opposite and (9) contributes \(g\bmod2\).
Thus the signs are the samples of the same recursively defined \(f_j\) for every conductor and level.
Equation (4) survives even when the projected ideal is trivial.

### Thresholds and logical scope

For a fixed \(P\) the finitely many cutoff requirements may be imposed together.
All upper conductors remain in the tail, and \((d/2)\log 2\,/D_N\) tends to zero with \(P\) fixed.
Thus (6) gives \(\delta\le\limsup a_N\le4\mu\) for \(a_N=\log\mathrm N J_N/D_N\).
If \(0<m(F)<\min(\log 2,\log\theta_0)\), remove zero roots and factor over the integers.
Additivity of the total logarithm with content and multiplicities supplies a positive-measure unit factor of no greater measure.
Indeed a scalar, leading or nonzero constant coefficient of magnitude at least two already costs \(\log 2\).
For a degree drop of a unit \(\beta\) at power \(n\), set \(L=\mathbb Q(\beta^n)\) and \(\gamma=\mathrm N_{\mathbb Q(\beta)/L}\beta\).
Equal moduli over each embedding of \(L\) give \(m(\gamma)=m(\beta)/[L:\mathbb Q(\gamma)]>0\).
The norm stays a unit and degree decreases, so descent terminates with all powers preserving degree.
Smyth's strict threshold gives reciprocity at the endpoint, where inversion has no fixed root.
This yields (7), with constants, nonprimitive inputs and equality at the thresholds covered by the complementary range.

For any admissible sequence, eventually both \(j=0,1\) lie in the separation range.
Consequently \(I_N=J_{N,0}J_{N,1}\) is squarefree and nontrivial.
Each upper prime has degree one after projection, and the stronger upper modulus \(8N\) implies the required modulus \(4N\).
The bound across all conductors in (3) gives \(w_p\le g\) for the product.
The two character vectors add, cancelling the same \(\eta_N(q)\) and leaving at most \(2g\) changes in angular order without wraparound.
Hence a single \(k=2g\) works on the tail.
No norm is lost and \(D_{2N}=2D_N\), so v9 (1) gives \(a_N+2a_{2N}\ge\delta_0\) at infinitely many conductors for this \(k\).
An upper limit below \(\delta_0/3\) would place both \(a_N\) and \(a_{2N}\) strictly below \(\delta_0/3\) eventually.
Thus (6) follows with an absolute constant \(\delta_0/3\), giving the v9 gap term \(\delta_0/12\).
Neither the good conductors nor the polynomial cutoffs must be uniform in \(g\).

Failure of (6) gives, for each positive threshold, fixed data and one admissible sequence with upper limit strictly below that threshold, hence the strict tail bound.
Conversely a strict tail bound at half the requested threshold gives an upper limit strictly below the requested one.
The data may change with the threshold, never with the conductor in that tail.
Such a failure alone supplies no realization by integer polynomials and does not resolve G0001.

### Source and review scope

I found the source identifications sufficient for these uses.
I checked the cited Mil96 v4.03 passages on the modulus-one class group and the quadratic local and global symbols, and Sut21c pp. 4–5 on principal ideals, multiplicativity and the residue-degree exponent.
The norm formulas apply to the rings of integers of the finite separable extensions here.
I used the recorded source inspections for the other established inputs at statement and applicability depth.
DDK19 describes the signature method with a different unit.
The computation for this orbit is internal.
I did not re-audit the external proofs or perform proof-assistant verification.

The mathematical prefixes of C933 v9, v8, v6, C147 v215, C910 v16 and C917 v49 match the digests in R1848, R1822, R1817, R1816, R1668 and R1573 respectively.
For C917 v42 the 12,017-byte mathematical prefix matches R1571.
R1565 inspected an earlier candidate, so I used its source comparison and checked the current field passage directly with the scope in R1573.
R515 is self-review of C231, and R1126 independently checks the descent in use.
I checked the descent and the invoked coefficient arguments directly.
The v9 weight asymptotic, v6 asymptotic label counts and conditional recovery in C147 v215 are outside the supporting chain.
No density of simple valuations or threshold uniform in a varying polynomial follows here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v11](../../claims/Yin_C_G0933_v11.md) | The complete working revision through line 385 identified by the digest above. |
| [Finding](#finding) | [Fixed-polynomial transfer](../../claims/Yin_C_G0933_v11.md#statement) | Full setup, dyadic fields, ordered characters, parity projection and unit ideal. |
| [Finding](#finding) | [Sign data](../../claims/Yin_C_G0933_v11.md#signs) | Integral trace powers, arbitrary lifts, (1), (2) and the permitted jumps. |
| [Finding](#finding) | [Admissibility and theorem](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions, the fixed input, (3)–(5) and the common tail. |
| [Finding](#finding) | [Conditional conclusions](../../claims/Yin_C_G0933_v11.md#criterion) | Absolute constant, sequence quantifiers, (6), (7) and the v9 implication. |
| [Finding](#finding) | [Unit equation](../../claims/Yin_C_G0933_v11.md#unit-equation) | Square classes, fixed extension, integral units, nondegeneracy and finiteness. |
| [Finding](#finding) | [Transfer of odd order](../../claims/Yin_C_G0933_v11.md#support) | Fixed exclusions, simple lift, divided differences, embedding and valuation restriction. |
| [Finding](#finding) | [Prime counts and cost](../../claims/Yin_C_G0933_v11.md#prime-budget) | Original order, congruences, degree, count across all layers, (8) and the strict lower bound. |
| [Finding](#finding) | [Relative norms](../../claims/Yin_C_G0933_v11.md#norm) | Sign in (9), iteration, residue degrees and projection modulo two for all levels. |
| [Finding](#finding) | [Distinct projections](../../claims/Yin_C_G0933_v11.md#separation) | Both collision cases, multiplicities and uniform bounds throughout the growing range. |
| [Finding](#finding) | [Dyadic square classes](../../claims/Yin_C_G0933_v11.md#dyadic) | Repeated roots, integral triangular conversion, two digit gains and strict Hensel test. |
| [Finding](#finding) | [Sign recovery](../../claims/Yin_C_G0933_v11.md#reciprocity) | All place contributions, matrix orientation, angular sampling and recursion at every level. |
| [Finding](#finding) | [Implications and negation](../../claims/Yin_C_G0933_v11.md#implications) | Two constants, full polynomial reduction, common \(k\), limsup and both directions of the tail formulation. |
| [Finding](#finding) | [Scope and provenance](../../claims/Yin_C_G0933_v11.md#scope) | Full arithmetic observation, separation from the earlier asymptotic and remaining limitations. |
| [Finding](#finding) | [Single-conductor test](../../claims/Yin_C_G0933_v9.md#statement) | Ordered indices, ideal family \(\mathcal I_N(k)\), changes, quantifiers in (1) and gap (2). |
| [Finding](#finding) | [Earlier transfer](../../claims/Yin_C_G0933_v9.md#transfer) | Full observation, fixed input, quotient and scope of (3) for comparison. |
| [Finding](#finding) | [Field and matrix](../../claims/Yin_C_G0933_v9.md#proof) | Integral basis, trace splitting, unit norms, cyclic action and invertibility for every dyadic \(N\ge8\). |
| [Finding](#finding) | [Original residue order](../../claims/Yin_C_G0933_v9.md#support) | Exponent four, recovery, order \(4N\), original-field resultant and eventual congruence. |
| [Finding](#finding) | [Earlier weights](../../claims/Yin_C_G0933_v9.md#weights) | Identification of the asymptotic inputs excluded from v11 only. |
| [Finding](#finding) | [Square test](../../claims/Yin_C_G0933_v9.md#dyadic) | Valuation fractions and strong Hensel test for the ratio. |
| [Finding](#finding) | [Local product](../../claims/Yin_C_G0933_v9.md#symbols) | Norm criterion, odd characters, real signs and matrix orientation. |
| [Finding](#finding) | [Factor descent](../../claims/Yin_C_G0933_v9.md#gap) | Unrestricted reduction and order of choices, excluding the weight limit. |
| [Finding](#finding) | [v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Selection of the earlier proofs, distinct weight dependencies and R1848. |
| [Finding](#finding) | [Trace conventions](../../claims/Yin_C_G0933_v8.md#statement) | Full lists and the earlier measure ceiling. |
| [Finding](#finding) | [Power traces](../../claims/Yin_C_G0933_v8.md#powers) | First paragraph on paired conjugates, integrality, distinct powers and total measure. |
| [Finding](#finding) | [v8 decision](../../claims/Yin_C_G0933_v8.md#decision-selection-on-trace-labels) | Identification of the power argument and R1822. |
| [Finding](#finding) | [Exceptional orders](../../claims/Yin_C_G0933_v6.md#statement) | Equations (1)–(2) at prime two and \(b=1\), using only the finite discriminant bound. |
| [Finding](#finding) | [v6 dependencies](../../claims/Yin_C_G0933_v6.md#inputs) | Attribution for the lifting argument and separation from the later weight estimates. |
| [Finding](#finding) | [Discriminant charge](../../claims/Yin_C_G0933_v6.md#collision) | Dyadic Frobenius, inversion, derivative valuation, restriction and sum over orders. |
| [Finding](#finding) | [v6 decision](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Selection of the collision argument and R1817. |
| [Finding](#finding) | [Full-power product](../../claims/Yin_C_G0147_v215.md#statement) | Original reciprocal list with two preimages, independent of the recovery assumption. |
| [Finding](#finding) | [C147 decision](../../claims/Yin_C_G0147_v215.md#decision-compatible-cyclic-units) | Scope of the original product identity and R1816. |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient polynomials and gain under squaring with arbitrary multiplicities. |
| [Finding](#finding) | [C904 decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selected contraction and independent finding. |
| [Finding](#finding) | [Iteration and reduction](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at prime two and exponents \(4\cdot2^j\), and the primitive factor reduction. |
| [Finding](#finding) | [C911 decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of the digit argument and R1126. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree decrease, unit and positive measure preservation at existence scope. |
| [Finding](#finding) | [C231 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selected retained argument and self-review for the norm step. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the \(g\) free coefficients with all field coordinates retained. |
| [Finding](#finding) | [Rank calculation](../../claims/Yin_C_G0910_v16.md#rank) | One primitive orbit, no prefix, triangularity and injectivity. |
| [Finding](#finding) | [C910 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected rank argument and R1668. |
| [Finding](#finding) | [Half-conductor notation](../../claims/Yin_C_G0917_v42.md#statement) | Order \(2n\) and local normalization apart from the grid-size restrictions. |
| [Finding](#finding) | [Cyclotomic field](../../claims/Yin_C_G0917_v42.md#field) | Degree, integral basis, conjugation, ramification and valuation at two. |
| [Finding](#finding) | [C917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Identification of the selected field argument and earlier review. |
| [Finding](#finding) | [Real field notation](../../claims/Yin_C_G0917_v49.md#statement) | Order \(2m\) starting at \(m=4\). |
| [Finding](#finding) | [Real integral basis](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and trace generator only. |
| [Finding](#finding) | [C917 v49 decision](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Identification of the field argument and R1573. |
| [Finding](#finding) | [Resultant convention](../../claims/Yin_C_G0919_v1.md#finite-quotient) | Cross-check of the monic multiplication determinant and common-root test. |
| [Finding](#finding) | [C919 decision](../../claims/Yin_C_G0919_v1.md#decision-common-ideal-loss) | Identity of the preceding convention and R1150. |
| [Finding](#finding) | [ESS02 edition](../literature/ESS02/Yin_U001.md#ess02-u001) | Journal pagination and retained arXiv version, including tuple rank on p. 810. |
| [Finding](#finding) | [ESS02 Theorem 1.1](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Pages 807–808, two nonzero coefficients, characteristic zero and a fixed finite-rank tuple group. |
| [Finding](#finding) | [Con26 units](../literature/Con26/Yin_U002.md#con26-u002) | Theorem 1.1 and §3 for maximal orders in both number fields, finite kernel and finite rank in every signature. |
| [Finding](#finding) | [Mil96 edition](../literature/Mil96/readme.md) | Class Field Theory v4.03 and source unit locations. |
| [Finding](#finding) | [Ray classes](../literature/Mil96/Yin_U003.md#mil96-u003) | Ordinary class group at modulus one, without marked real places. |
| [Finding](#finding) | [Mil96 existence](../../literature/pdf/Mil96--v4.03.pdf#page=167) | Chapter V, Theorem 3.6 and following identification, p. 158, finite abelian extension. |
| [Finding](#finding) | [Mil96 modulus one](../../literature/pdf/Mil96--v4.03.pdf#page=168) | Chapter V, Example 3.9, p. 159, identification with the ideal class group. |
| [Finding](#finding) | [Con26e lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1, p. 18, simple roots and strict derivative test in the actual completions. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | Sutherland, MIT 18.785, Fall 2021, Lecture 6. |
| [Finding](#finding) | [Sut21c principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7, p. 4, norm compatibility and multiplicativity. |
| [Finding](#finding) | [Sut21c prime ideals](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10, p. 5, absolute and relative residue-degree exponents. |
| [Finding](#finding) | [Trace factorization](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14, p. 9, full monogenic ring and linear residue factors. |
| [Finding](#finding) | [Quadratic Hilbert symbol](../literature/Mil96/Yin_U002.md#mil96-u002) | Local norms, square classes, real signs and global product with \(n=2\). |
| [Finding](#finding) | [Mil96 local norm](../../literature/pdf/Mil96--v4.03.pdf#page=122) | Chapter III, Theorem 4.4(a), (b), (d), pp. 113–114, order of arguments and multiplicativity. |
| [Finding](#finding) | [Mil96 real symbol](../../literature/pdf/Mil96--v4.03.pdf#page=124) | Chapter III, Remark 4.8, p. 115, real quadratic case. |
| [Finding](#finding) | [Mil96 product](../../literature/pdf/Mil96--v4.03.pdf#page=188) | Chapter V, Example 5.4, p. 179, Kummer hypothesis and all places. |
| [Finding](#finding) | [Smy71 source](../literature/Smy71/Yin_U001.md#smy71-u001) | Edition, checked proof scope and coefficient endpoint qualification. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Page 169, strict multiplicative inequality and reciprocal equality for the endpoint. |
| [Finding](#finding) | [Measure conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, content, leading coefficient and multiplicities. |
| [Finding](#finding) | [Powered multiplicities](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Distinction between the full list and a smaller minimal polynomial. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic criterion, Theorem 4.1 at two. |
| [Finding](#finding) | [Primitive roots](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization, degree and integral basis conventions. |
| [Finding](#finding) | [Residue lift](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8 for the decomposition group and local degrees. |
| [Finding](#finding) | [Finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, §5, arithmetic Frobenius, its fixed field and separability. |
| [Finding](#finding) | [Signature attribution](../../literature/pdf/DDK19.pdf#page=8) | Proposition 3 and following paragraph, p. 291, Weber's theorem and Hasse's exponent-five example. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source identities and existing registration including Mil20b. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, support, symbol and reduction checks, with the asymptotic kept separate. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | Independent v6 finite discriminant estimate and lifting attribution. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Independent v8 powered-root and trace identities within the stated scope. |
| [Finding](#finding) | [R1816](Yin_R_G1816_v1.md#finding) | Independent C147 v215 product convention and scope of the conditional part. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent contraction check including repeated residues. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent iteration and application of the existence descent. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of C231 including the embedding-fiber norm calculation. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank and trace coordinates at fixed degree. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier C917 v42 candidate and field attribution only. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Matching C917 v42 prefix and field binding. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent C917 v49 real basis and v42 field checks including half-conductor four. |
| [Finding](#finding) | [R1150](Yin_R_G1150_v1.md#finding) | Independent multiplication determinant convention. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected Task and objective for context. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure on every nonzero integer polynomial and completion boundary. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selected common contract for scope only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 observation requirement for context. |
| [Finding](#finding) | [S20 transfer](../../strategies/Yin_S_G0020.md#transfer) | Full input and distinction from the earlier asymptotic. |
| [Finding](#finding) | [S20 test](../../strategies/Yin_S_G0020.md#test) | Scope of the proposed uniform bound and the realization limitation. |
