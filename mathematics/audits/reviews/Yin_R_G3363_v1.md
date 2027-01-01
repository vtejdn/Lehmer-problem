---
author: Yin
---

# Integral radical characters at consecutive prime powers

## Finding

At 2027-01-01T16:00 UTC I independently reviewed the entire mathematical argument of [C1032 v2](../../claims/Yin_C_G1032_v2.md#statement) for Sheng Yin.
The working file had SHA-256 `E6CEE4E01567B68F2A1C2C6FFC6CDF5E92700824CCEF2BCABA8D9322B5A94A0D`.
I found no mathematical gap in (1)–(6), the two group alternatives as applied here or the branch conclusion under their stated hypotheses.
The result gives a test for the specified integral germs.
It gives no assurance of squarefree reduction at two along a shrinking sequence or of a degree-independent bound on the number of blocks.
This intermediate review makes no Task determination.

I worked in a separate Codex context outside proof development and repair.
I received the fixed locator, digest, scope and review instructions.
I formed my initial findings from the candidate and the relevant mathematical bodies of C933 v35 and C345 v264, v270 and v274 with assessment histories withheld.
I then checked the applicable fixed decisions, their selected review findings and the cited source evidence.
I received no proof-development dialogue or author defense.
I checked the repeated projection argument entirely in v2.
The reference to v1 records its origin.

### The two fields and integral products

The total measure includes the logarithm of the absolute leading coefficient.
Removing zero roots preserves the integral, and the centered Jensen correction cancels the negative logarithms of interior root moduli with multiplicity.
Circle zeros have integrable logarithms and zero correction.
All roots here are units, as are their \(N\)-th roots.
Full degree makes each power map injective on \(\Omega\), since its image consists of all conjugates of the powered root.
Raising an equality in one layer to the \(N\)-th power therefore identifies the underlying root, and coprimality then identifies the two lifts in its fiber.
The heights \(p^{f+i}\mu/(Nd)\) distinguish the layers.
Thus the \(2Nd\) linear factors have distinct simple zeros in characteristic zero.

Inside \(K((X))\), clearing constant denominators embeds \(K(X)\) in the fraction field of the integral series ring.
The radical extension is finite Galois since the radicals generate the splitting field of the separable equations and \(K\) contains \(\boldsymbol\mu_L\).
Its automorphisms inject into the product of the multiplier groups.
Reducing exponents modulo \(L\) makes the span of the products a finite dimensional algebra.
Multiplication by any nonzero member is injective and hence surjective, so this algebra is the whole field.
Equal characters would make the quotient of two basis candidates rational.
At each reciprocal point the order of its \(L\)-th power is a multiple of \(L\) strictly between \(-L\) and \(L\), so all corresponding exponents agree.
Character averaging now isolates each summand and proves independence.
Abelianness makes the subgroup fixing the intersection normal, hence the intersection is stable under every projector.
Dividing by a nonzero prefactor puts the product itself in the intersection.

For such a product \(U\), one nonzero integral series \(D\) clears the powers through \(L-1\) and then all nonnegative powers because \(U^L\) is an integral polynomial.
More generally, if \(DW^j\) is integral for all \(j\ge0\) and \(W\in K[[X]]\), its coefficient at \(\operatorname{ord}_X D\) is the initial coefficient of \(D\) times \(W(0)^j\).
No negative finite valuation of \(W(0)\) can satisfy these bounds for all \(j\).
Binomial expansion gives integral \(D(W-W(0))^j\), divisible by \(X^j\), so the same test applies to the shifted series with the same \(D\).
This proves integrality coefficient by coefficient.
Conversely every integral product lies in the intersection.
The resulting basis describes the field and the possible support of integral elements.
Arbitrary rational prefactors can still introduce denominators.

### All places and both directions of the test

At each prime above \(p\), the reduction of \(P(Z^N)\) is separable since every root is nonzero, \(p\nmid N\) and \(\bar P\) is squarefree.
Both \(Y\) and \(\boldsymbol\mu_N\) thus reduce injectively.
Surjectivity from the decomposition group gives all required choices of lifts even in a ramified extension.
Every lift acts by \(p\)-th powering on \(\boldsymbol\mu_N\), and conjugation transports the prime and residue action together.
Consequently \(H\) is normal, fixes these rotations pointwise and identifies all lifts in one central coset of \(G/H\).

Residue Frobenius is bijective, so the second point indexed by \(y\) has exactly the first point indexed by \(\phi y\) as its match.
The reduction of the \(L\)-th power of an integral series lies in the series ring in \(X^L\).
Here it is a polynomial with all geometric multiplicities divisible by \(L\), including multiplicity zero at an unused position.
The matched multiplicity is \(b(y)+a(\phi y)\).
Comparing lifts for every \(y\) gives equality of the chosen representatives of \(a\) along every generator \(\phi\psi^{-1}\).
Conversely \(\phi\phi_0^{-1}\in H\) transports (1) to (4) for every lift.

For sufficiency, \(P((y^p)^N)\) belongs to \(p\mathcal O_K\) by the integer coefficient congruence.
In its monic factorization only \(y^p-\phi y\) reduces to zero at the chosen prime.
This factor takes the entire valuation, at least one with \(v(p)=1\).
For a difference of valuation at least \(j\ge1\), the mixed terms in the \(p\)-th power difference have valuation at least \(1+j\) and the last term has valuation at least \(pj\ge j+1\).
This includes \(p=2\) and gives (5) after \(f\) iterations.
The matched sum divided by \(L\) is zero or one.
Since \(A(0)=1\), the remaining ratio differs from one by \(p^{e+1}V\) with locally integral \(V\) of positive order.
Each binomial term of index \(k\) has valuation at least \(k-\operatorname{ord}_p(k!)\ge0\), and only finitely many terms enter each coefficient.
Away from \(p\) the coefficient recursion has invertible linear coefficient \(L\).
This proves sufficiency globally, including \(f=e\).

### Orbits, degree and substitution

For \(y^N=x\), the map \(h\mapsto hy/y\) on \(H_x\) is a homomorphism because \(H\) fixes \(\boldsymbol\mu_N\).
Its image is \(\boldsymbol\mu_r\), and transitivity of \(G\) and normality of \(H\) conjugate the fiber actions.
Each lifted orbit meets every fiber over its base orbit in exactly one such rotation orbit.
There are therefore \(mv\) orbits in \(Y\), giving \(L^{mv}\) distinct basis products because \(b\) is determined by \(a\).
Normality makes \(b\) constant on the same orbits.

Powering by either layer exponent permutes \(\boldsymbol\mu_r\), and \(y\mapsto y^r\) maps onto the entire set of \(m\)-th roots of \(\Omega\) with these fibers.
The product over a rotation orbit is \(1-\gamma^r X^r\) before taking the common fractional power.
Uniqueness of the root with constant term one gives the same identity for the normalized radicals.
It gives both the grouping of allowed products and the inclusion of the substituted smaller radical field in the larger one.
Multiplying a rational denominator by its other rotations makes it a polynomial in \(X^r\).
Separating numerator exponents then gives the stated \(r\) rational components.
In a sum of the resulting \(X^j g_j(X^r)\), a negative index \(n\) in \(g_j\) gives \(rn+j<0\), and no other component contributes at that exponent.
The same separation forces every coefficient to be integral and proves directness.
The reverse inclusion follows by substitution and multiplication by \(X^j\), also for \(r=1\) or \(m=1\).

### The full stabilizer and the two signs

The rotation image gives \(h z=z\) for \(h\in H_x\) and \(z=y^r\).
For either sign in (3), correcting \(\phi_0^t\) on the left by an element of \(H\) gives \(\tau x=x^\varepsilon\) without changing its action on \(\boldsymbol\mu_N\).
For every \(g\in G_x\), the element \((\tau g)(g\tau)^{-1}\) belongs to \(H\) by centrality modulo \(H\) and fixes \(x^\varepsilon\), hence \(x\).
It fixes \(g\tau z=g(\omega)\zeta_g^\varepsilon z^\varepsilon\) as well.
Comparing \(\tau g z\) with \(g\tau z\) yields \(g(\omega)/\omega=\zeta_g^{p^t-\varepsilon}\).
Thus the quotient in (6) is fixed by the full \(G_x\), with fixed field \(\mathbb Q(x)\).

If \(z^j/\omega'\) belongs to this field for any torsion \(\omega'\) and \(j>0\), combine it with \(x=z^m\) using Bézout coefficients.
Negative powers preserve units, and the resulting unit has height \(\gcd(j,m)\mu/(md)>0\).
Its degree is at most \(d\), so its total measure is at most \(\gcd(j,m)\mu/m\).
Minimality including degree \(d\) forces \(m\mid j\).
Both \(p^t-1\) and \(p^t+1\) are positive for \(t\ge1\), so this checks (3) for either available sign.

### The two actions on inverse pairs

Full power degree excludes torsion quotients of distinct conjugates.
Reciprocity then gives precisely the inverse pairs as labels, since a torsion product would be a torsion quotient with the inverse.
Positive height excludes fixed points of inversion.
For fixed \(M\), the cited partition result applies with compressed degree \(d\) and \(d/2\) labels.
It gives \(u\ll_M(\log(3d))^{212}\), hence \(b_0\ge9\) for sufficiently large \(d\).
Restriction from \(G\) onto the splitting group of \(P\) is surjective, so the permutation and sign inputs apply to the full group used here.

If the image of \(H\) on labels were trivial, the image of \(\phi_0\) would commute with every supported three-cycle.
Preserving every triple support fixes each label by intersection.
Reducing \(\phi_0 x=x^{\pm1}\) at its prime would place all \(d\) distinct nonzero reductions in the union of two root sets of combined size at most \((p-1)+(p+1)=2p\).
Thus the normal image is nontrivial and contains the unique minimal normal subgroup, the product of the alternating factors.
Above each block every orbit meeting it meets all its pairs, so at most two orbits meet that block.
This gives \(v\le2u\), and return after \(1\le t\le u\) gives at least one sign because inversion commutes with the action.
When \(x^{-1}\in Hx\), both signs work and \(m\) divides \(\gcd(p^t-1,p^t+1)\), which divides two.

For independent even inversions, commute a lift in \(H\) of a supported three-cycle with a lift in \(G\) of a flip on one moved and one fixed label of the block.
Normality puts the commutator in \(H\).
Its action on roots flips precisely the chosen moved label and its image, since conjugation permutes the flip positions and the fourth label cancels.
Every pair can be treated this way, giving \(v\le u\).

In the oriented case squaring a lift in \(H\) of a three-cycle preserves each half and induces the inverse three-cycle.
Such cycles act transitively on the half \(B\) containing \(x\), which has one representative per pair.
Its product is a unit of degree at most \(2u<d\) and height at most \(b_0\mu/d\), hence of measure at most \(\mu\).
The strict decrease at degree \(d\) forces torsion.
For \(x'\in B\) two transports from \(x\) differ on the right by an element of \(H_x\), so \(z_{x'}\) is well defined.
Each \(g\in G_x\) preserves the canonical half and satisfies \(g z_{x'}=\zeta_g z_{gx'}\), since \(g h g^{-1}\in H\) fixes \(\zeta_g\).
The \(b_0\) factors therefore cancel the multiplier of \(z^{b_0}\).
Their product is torsion by taking its \(m\)-th power, and the same degree test gives \(m\mid b_0\).

### Local continuation at every indicated point

At two with one block, \(t=1\) gives \(m\in\{1,3\}\) as a necessary restriction.
Independent even inversions give both signs and \(m=v=1\).
Then \(H\) is transitive on \(Y\).
For first exponent \(0<a<L\) the corresponding product is \(V^a\) times the complete second-layer polynomial, and exponent zero gives one.
At each indicated reciprocal point, disjointness and simplicity give order \(+1\) or \(-1\) for \(V^L\).
After embedding \(K\) in \(\mathbb C\), continuation around a small circuit multiplies \(V\) by a primitive \(L\)-th root in \(K\).
Rational coefficients are single-valued on the punctured neighborhood even if they have poles at its center.
Independence of the powers over \(K(X)\) forces every coefficient with \(0<a<L\) to vanish in an invariant germ.
This rules out cancellation at any one of these points for every nonrational integral germ, including the square root case \(f=e=1\).

### Source evidence and limits

I found the source identifications and applicability sufficient at the uses below.
Den09 supplies the integral convention and the local deduction uses the centered formula in Hay59 with the documented boundary treatment.
I accepted the height and finite place conventions in Smy08 and BGH21, dividing the ideal exponent by the ramification index when normalizing \(v(p)=1\).
I checked the cited statements in the local Mil22 book on printed pages 44–48, including Theorem 3.17(c)–(d) for conjugation and restriction.
I accepted the retained The26b statement for the integral closure of \(\mathbb Z_{(p)}\) in the finite Galois field \(K\), whose residue fields are finite and separable over \(\mathbb F_p\).
I used the cited source inspections at statement and convention level and did not independently audit the original source proofs.

I checked the selected decisions and matching independent findings for the four fixed Claim inputs at the uses below.
The permutation theorem enters at its reviewed bounded-measure scope, including the exclusion of other primitive actions on which that theorem relies.
I did not undertake a fresh review of its earlier classification inputs or of unrelated conclusions in those Claims.
No earlier review supplies any of the new deductions in v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1032_v2.md#origin) | I checked the claimed role of the repeated projection and the restrictions on reduction and substitution. |
| [Finding](#finding) | [Exact test](../../claims/Yin_C_G1032_v2.md#statement) | I checked all parameters, the two layers, the intersection, the equivalence in (1), the degree and the integral decomposition in (2). |
| [Finding](#finding) | [Record assertions](../../claims/Yin_C_G1032_v2.md#records) | I checked (3), the additional large-degree hypotheses, both alternatives and the one-block specialization. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1032_v2.md#projection) | I checked spanning, separation of characters, stability of the intersection and the denominator induction. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_G1032_v2.md#matching) | I checked the full set of lifts, normality, centrality in the quotient and the equivalence of (4) and (1). |
| [Finding](#finding) | [Sufficiency](../../claims/Yin_C_G1032_v2.md#sufficient) | I checked the full local valuation in (5), the binomial estimate at every prime above the chosen prime and the remaining places. |
| [Finding](#finding) | [Orbit count](../../claims/Yin_C_G1032_v2.md#orbits) | I checked the stabilizer image, both exponent lists, the degree and both inclusions with unique Laurent components. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G1032_v2.md#descent) | I checked (6) for the full stabilizer, both signs and the degree test for arbitrary torsion twists. |
| [Finding](#finding) | [Block return](../../claims/Yin_C_G1032_v2.md#blocks) | I checked the image on labels, the orbit bounds, the double flips and the torsion denominator in the oriented case. |
| [Finding](#finding) | [Branch points](../../claims/Yin_C_G1032_v2.md#branch) | I checked the one-block divisors and the invariant subspace for each individual local circuit. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I used (9) with all positive integer-polynomial measures through degree \(d\) and strict decrease from the preceding degree. |
| [Finding](#finding) | [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) | I checked that compression is trivial and the multiplicative labels are the ordinary inverse pairs. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I used (1), the block count at fixed measure bound and the unique minimal normal subgroup on labels. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the size threshold and how the independent alternating factors act on their supports. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | I checked the alternative of all even flips on a block and the equivariant partition into inverse selections. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the supported flips and the intrinsic nature of the two halves under conjugation. |
| [Finding](#finding) | [C345 v274 norms](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and height of the product of a selection and the strict record implication. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used Haar probability and natural logarithms from arXiv 0905.0604v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient, multiplicities and removal of monomials. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and circle zeros in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I used absolute height from arXiv math/0701397v2, Section 1, for units, positive powers, torsion twists and total measure. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked ideal exponents and the conversion to valuations normalized on the rational prime in arXiv 2108.09857v5, Section 2, page 4. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the statement recorded from the 15 October 2026 snapshot of Lemma 15.114.4, Tag 09ED, for residue surjectivity without an unramified hypothesis. |
| [Finding](#finding) | [Mil22 source note](../literature/Mil22/readme.md#finite-splitting-field) | I checked the book edition, finite separable splitting fields, fixed fields and conjugate orbits on printed pages 44–46. |
| [Finding](#finding) | [Mil22 Theorem 3.17](../../literature/pdf/Mil22.pdf#page=57) | I checked the Galois correspondence and restriction onto the normal subextension on printed pages 47–48 of the 2022 book. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the selected review coverage of the strict minimum in C933 v35. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | I checked the selected review coverage of the compression and label conventions. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the selected review coverage of the partition, the independent factors and the scope of its primitive action inputs. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked the selected review coverage of the signs, canonical halves and product descent. |
