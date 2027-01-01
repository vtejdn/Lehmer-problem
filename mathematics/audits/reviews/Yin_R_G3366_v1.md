---
author: Yin
---

# Integral radical characters at consecutive prime powers

## Finding

At 2027-01-01T16:00 UTC I found the full argument of [C1032 v2](../../claims/Yin_C_G1032_v2.md#statement) valid at its stated scope.
I checked the working file with SHA-256 `E6CEE4E01567B68F2A1C2C6FFC6CDF5E92700824CCEF2BCABA8D9322B5A94A0D`.
The character criterion and both identities in (2) hold for every allowed coefficient field.
The record application gives the asserted necessary divisibilities and the branch conclusion under the additional hypotheses below.
This finding concerns one intermediate proof and leaves the unrestricted Mahler measure question open.

Sheng Yin is the human author of this record.
I reviewed as a separately delegated agent in a fresh context with no role in proof development.
I first read the fixed argument and the relevant mathematical statements and derivations with assessment histories and prior review conclusions withheld.
I formed my findings before checking the selected input decisions, earlier findings and source inspection evidence.
I received no development discussion or author defense.
I checked the projection in full here and used the earlier projection only to trace its provenance and the source of the finite Galois statements.

### The two layers and the character field

With probability arclength the monomial removed at zero has log modulus zero on the circle.
The centered Jensen correction cancels the negative logarithms of the interior nonzero roots in the log modulus at zero.
This leaves the log absolute leading coefficient and the positive root contributions with multiplicity, including integrable boundary singularities with zero correction.
For a root of this monic irreducible unit polynomial the absolute height is \(\mu/d\).
Each \(y\) and its inverse are integral by the monic equations for \(N\)-th roots of units.
The heights on the two layers are \(p^{f+i}\mu/(Nd)\) for \(i=0,1\), which are distinct.
Within either layer equality forces equal \(N\)-th powers of the original points by the full degree hypothesis, then equal points since \(p\) acts invertibly on \(\boldsymbol\mu_N\).
Thus the \(2Nd\) simple linear factors have distinct finite zeros.

All fields in the intersection defining \(\mathcal F_N\) embed in \(K((X))\) by the chosen expansions, and \(\operatorname{Frac}(\mathcal O_K[[X]])\) contains \(K(X)\).
Write \(\Gamma=\operatorname{Gal}(\mathcal L_N/K(X))\).
The presence of \(\boldsymbol\mu_L\) in \(K\) ensures splitting and makes each scalar multiplier a character with values in the base field.
Their joint action is faithful and abelian.
Reduction of exponents modulo \(L\) gives a finite dimensional subalgebra without zero divisors, hence a field containing every generator.
Equal product characters would give a quotient in \(K(X)\), whose \(L\)-th power has order in \(L\mathbb Z\) at each separate zero.
The exponent difference there is strictly between \(-L\) and \(L\), hence zero.
Translation annihilates the sum of any nontrivial quotient character, and division by \(|\Gamma|\) is valid in characteristic zero.
The projections therefore give linear independence and isolate the rational multiples of the individual products.

The subgroup corresponding to \(\mathcal F_N\) is normal in \(\Gamma\), so the projections preserve this intermediate field.
This argument needs no action of \(\Gamma\) on the whole power series ring.
Dividing by a nonzero rational prefactor gives \(U\in\mathcal F_N\) for each occurring product.
Clearing denominators for its first \(L\) powers suffices for all powers since \(U^L\in\mathcal O_K[X]\).
If \(D\) is the common denominator and \(c\) its first nonzero coefficient, each \(cU(0)^j\) is integral even when \(D(0)=0\).
A negative finite valuation of \(U(0)\) would violate this for large \(j\).
The binomial expansion now makes \(D(U-U(0))^j\) integral and its order is at least \(j\).
After division by \(X^j\) the same denominator thus works for every power of the shifted series.
Induction proves coefficientwise integrality, including for products isolated from an integral sum with poles in its individual prefactors.

### Matching in the local rings

The derivative of \(\bar P(Z^N)\) at each root is nonzero since the root is a unit, \(p\nmid N\) and \(\bar P\) is squarefree.
Consequently all \(Nd\) points have distinct reductions at every prime above \(p\).
The same reasoning applies to \(Z^N-1\).
Over the discrete valuation ring \(\mathbb Z_{(p)}\) the extension \(K/\mathbb Q\) is finite Galois with finite separable residue extensions.
The decomposition group therefore surjects on the residue Galois group, also at ramified primes.
Every lift acts on \(\boldsymbol\mu_N\) by the \(p\)-th power by injectivity of reduction there.
Conjugation transports the preserved prime and its residue Frobenius together.
It follows that \(H\) is normal, fixes \(\boldsymbol\mu_N\) pointwise and identifies every lift with all its conjugates in \(G/H\).

At the selected prime, residue Frobenius to the power \(f\) is bijective, so the sole first layer match for the second point indexed by \(y\) has index \(\phi y\).
Reduction of an integral series raised to \(p^e\) has support in \(L\mathbb Z\).
Its polynomial value has root multiplicities divisible by \(L\) over the algebraic closure, giving (4) at every lift.
Comparing two lifts at \(\psi^{-1}y\) makes \(a\) invariant under \(\phi\psi^{-1}\) since the chosen representatives are unique.
Conversely \(\phi\phi_0^{-1}\in H\) gives all of (4) from (1).

For sufficiency normalize the valuation by \(v(p)=1\).
The product \(\prod_{z\in Y}(y^p-z)=P((y^N)^p)\) lies in \(p\mathcal O_K\) by the integer coefficient congruence with \(P(y^N)^p\).
All factors except \(y^p-\phi y\) have valuation zero, so the exceptional factor has valuation at least one regardless of the ramification index.
For a difference of valuation at least \(j\ge1\), the intermediate binomial terms in the difference of \(p\)-th powers have valuation at least \(1+j\) and the last has valuation at least \(pj\ge j+1\).
This includes \(p=2,j=1\).
After \(f\) iterations the valuation is at least \(f+1\ge e+1\).
The matched sum of exponents is zero or \(L\), and \(A(0)=1\) gives \(B/A=1+p^{e+1}V\) with \(V\) locally integral and \(V(0)=0\).
For binomial index \(k\) the denominator divides \(p^{ek}k!\) before cancellation, so the valuation after multiplication is at least \(k-\operatorname{ord}_p(k!)\ge0\).
Only finitely many terms enter each coefficient.
Away from \(p\) successive coefficients in the power equation require division only by \(L\), a unit there.
This proves integrality at every finite place and completes both basis assertions.

### Rotations and the substitution

The multiplier \(h y/y\) for \(h\in H_x\) is independent of the chosen point in the fiber because \(H\) fixes \(\boldsymbol\mu_N\).
It defines a homomorphism with image \(\boldsymbol\mu_r\).
Conjugacy of the stabilizers transports these images bijectively as \(x\) varies.
Above one \(H\)-orbit in \(\Omega\), every orbit upstairs meets a fixed fiber in exactly one such rotation orbit.
There are \(N/r=m\) choices there and \(mv\) orbits in all.
Normality makes \(\phi_0\) permute the orbits, so every one of the \(L^{mv}\) choices for \(a\) determines a unique orbit-constant \(b\).

Powering by \(p\) permutes \(\boldsymbol\mu_r\), and \(y\mapsto y^r\) maps the original fiber onto all the \(m\)-th roots of \(x\) with fibers of size \(r\).
The product over each rotation orbit is therefore the corresponding factor at level \(m\) evaluated at \(X^r\), also for radicals by uniqueness of the constant-one root.
This identifies the substituted generators in both directions needed in (2).
Multiplying the rational denominator by its other rotations gives a nonzero invariant denominator in \(K[X^r]\).
Separation of the numerator gives the \(r\) Laurent classes \(X^j g_j(X^r)\) with \(g_j\in\mathcal L_m\).
For \(0\le j<r\), a negative index in \(g_j\) still gives a negative index after substitution and shift.
No two classes share a coefficient, so integrality forces each \(g_j\in\mathcal I_m\) and the sum is direct.
The generator identity gives the reverse inclusion, also for \(r=1\) or \(m=1\).

### Descent at a strict record

For \(z=y^r\) one has \(z^m=x\) and \(H_x\) fixes \(z\).
For any integer \(t\ge1\) satisfying the orbit condition choose \(\tau\in H\phi_0^t\) taking \(x\) to \(x^\varepsilon\).
For \(g\) fixing \(x\), centrality modulo \(H\) puts \((\tau g)(g\tau)^{-1}\) in \(H\).
It fixes the common image \(x^\varepsilon\), hence belongs to \(H_x\) for either sign.
It fixes \(g\tau z\) since this lies in \(\boldsymbol\mu_m z^\varepsilon\).
Writing \(gz=\zeta_g z\) and \(\tau z=\omega z^\varepsilon\) therefore gives
\[
  \zeta_g^{p^t-\varepsilon}=g(\omega)/\omega .
\]
Thus \(z^{p^t-\varepsilon}/\omega\) is fixed by the full stabilizer of \(x\) and belongs to \(\mathbb Q(x)\).

If \(z^j/\omega'\in\mathbb Q(x)\) for \(j>0\) and torsion \(\omega'\), taking integer powers of this unit and of \(x\) by Bézout's identity gives a unit in the same field equal to \(z^{a_0}\) times torsion for \(a_0=\gcd(j,m)\).
Its height is \(a_0\mu/(md)>0\).
Its minimal polynomial has degree at most \(d\), so its total measure lies between the record minimum \(\mu\) and \(a_0\mu/m\).
This uses competitors of degree \(d\) as well.
Hence \(a_0=m\), proving (3) since both \(p^t-1\) and \(p^t+1\) are positive.
This step requires no large degree assumption.

### The block action and both signs

Full degree of all powers precludes distinct roots with torsion quotient.
Reciprocity then gives exactly two roots per multiplicative label, since a torsion product with \(x\) forces equality with \(x^{-1}\), and positive height excludes fixed points.
The compressed degree is \(d\).
For fixed \(M>0\) and \(0<\mu\le M\) the two C345 results hold simultaneously above a threshold depending only on \(M\).
The estimate \(u\ll_M\log^{212}(3d)\) permits \(b_0=d/(2u)\ge9\) by increasing that threshold.
Restriction from \(G\) onto the splitting group of \(P\) is surjective, so the label image contains each alternating factor separately.

If the image of \(H\) on labels were trivial, the image of \(\phi_0\) would commute with every supported three-cycle.
Preserving each triple support fixes each label by intersection.
All \(d\) distinct nonzero reductions would then satisfy \(Z^{p-1}=1\) or \(Z^{p+1}=1\), giving at most \(2p\) possibilities.
Here the separate hypothesis \(d>2p\) is decisive.
The nontrivial normal image therefore contains the unique minimal normal subgroup \((A_{b_0})^u\).
Every root orbit meets every pair in its block, so \(v\le2u\).
The block returns in some \(1\le t\le u\), giving one sign in (3) since inversion commutes with the action.
When \(x^{-1}\in Hx\) the two orbits agree and both signs apply, giving \(m\mid2\).

In the independent case take a three-cycle through the chosen label in the image of \(H\).
Commute a lift in \(H\) with a lift in \(G\) of the even flip at that label and a fourth label of the block.
The commutator lies in \(H\) by normality.
On the roots the fourth flip cancels and the first flip and its transported flip remain, independently of the signs in the cycle lift.
This gives inversion at every label and \(v\le u\).

In the oriented case squaring a lift in \(H\) of a supported three-cycle preserves both halves and induces the inverse three-cycle on the block.
The half \(B\) containing \(x\) therefore lies in \(Hx\).
Its product is a unit of degree at most \(2u<d\) and height at most \(b_0\mu/d\).
Its total measure is at most \(\mu\), so strict decrease from degree \(d-1\) forces measure zero and hence torsion.
The value \(z_{x'}=hz\) for \(hx=x'\) is well defined by \(H_x\)-invariance.
Each \(g\) fixing \(x\) preserves the canonical half and satisfies \(g z_{x'}=\zeta_g z_{g x'}\) since \(ghg^{-1}\in H\) fixes \(\zeta_g\).
Consequently \(z^{b_0}/\prod_{x'\in B}z_{x'}\) lies in \(\mathbb Q(x)\).
The denominator has torsion \(m\)-th power and hence is torsion, so the same divisibility test gives \(m\mid b_0\).

### Branch points at two

For \(p=2\) and \(u=1\), the return time is one and \(m\) divides one or three.
These are necessary possibilities.
Independent inversions give both signs and \(m=v=1\).
The unique orbit in \(Y\) forces the two constant exponents to be negatives modulo \(L\).
For positive first exponent \(a\) the product is \(V^a\) times the second layer polynomial, so the powers of \(V\) give the asserted basis.
At each indicated reciprocal point the radicand has order \(1\) or \(-1\) because the layers are simple and disjoint.
After embedding \(K\) in \(\mathbb C\), continuation around that point multiplies \(V\) by a primitive \(L\)-th root in \(K\).
Rational functions are single valued even at poles, and independence over \(K(X)\) forces the coefficients of every \(V^a\) with \(0<a<L\) to vanish in any invariant combination.
This proves the branch assertion, including \(f=e=1\), without assuming that two gives squarefree reduction on any proposed sequence.

### Evidence and limits

I found the source evidence adequate for these uses.
I accepted the recorded statement checks at the cited editions and checked the hypotheses and local deductions here.
Den09 supplies the integral convention, Hay59 supplies the centered formula with boundary zeros, and Smy08 supplies the degree divisor in the height.
This avoids the height issue recorded for Den09.
The BGH21 prime ideal exponent is divided by the ramification index when computing (5).
The Stacks record for Tag 09ED covers precisely the needed surjectivity.
For Mil22 I used the finite splitting field note and the checks of the Kea Books edition on printed pages 44–48 recorded in [R3357](Yin_R_G3357_v1.md#finding) and [R3360](Yin_R_G3360_v1.md#finding).
Theorem 3.17 applies to the abelian radical extension over \(K(X)\) and to the finite Galois extension \(K/\mathbb Q\) with the normal splitting subfield of \(P\).
The full stabilizer of \(x\) is \(\operatorname{Gal}(K/\mathbb Q(x))\) regardless of normality of the root field.
I used the recorded primary inspections without opening local originals or reauditing the source proofs.

I checked the selected proved decisions and the corresponding finding scopes for [the record convention](Yin_R_G1890_v1.md#finding), [compression](Yin_R_G0562_v264.md#finding), [the alternating factors](Yin_R_G0562_v270.md#finding) and [the two sign actions](Yin_R_G0562_v274.md#finding).
The partition proof uses the [primitive alternatives](Yin_R_G0562_v268.md#finding) and the [separately reviewed classical exclusion](Yin_R_G0562_v269.md#finding) at the same fixed measure bound and compressed degree.
I checked that match and the uniformity of those statements, relying on the existing reviews for their underlying group and height estimates.
I found no unresolved input affecting this application.
I make no finding on Task completion or on later revisions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1032_v2.md#origin) | I distinguished the earlier projection from the proof supplied in this version. |
| [Finding](#finding) | [Character criterion](../../claims/Yin_C_G1032_v2.md#statement) | I checked all hypotheses, both fields, both layers, the integral products and both formulas in (2). |
| [Finding](#finding) | [Record consequences](../../claims/Yin_C_G1032_v2.md#records) | I checked the quantifiers in (3), the extra degree conditions, both sign cases and the one-block specialization. |
| [Finding](#finding) | [Character projections](../../claims/Yin_C_G1032_v2.md#projection) | I checked splitting, character values, independence, stability and the common denominator induction. |
| [Finding](#finding) | [Local necessity](../../claims/Yin_C_G1032_v2.md#matching) | I checked the lift set, normality, centrality in the quotient and the equivalence between (4) and (1). |
| [Finding](#finding) | [Local sufficiency](../../claims/Yin_C_G1032_v2.md#sufficient) | I checked divisibility in the ramified local ring, (5), the binomial valuations and integrality away from the prime. |
| [Finding](#finding) | [Rotation counts](../../claims/Yin_C_G1032_v2.md#orbits) | I checked the stabilizer image, orbit count, field degree and direct sum in both directions. |
| [Finding](#finding) | [Root field](../../claims/Yin_C_G1032_v2.md#descent) | I checked the commutator on the chosen root, the torsion factor in (6) and the degree comparison. |
| [Finding](#finding) | [Block returns](../../claims/Yin_C_G1032_v2.md#blocks) | I checked the label image, both inversion alternatives, the norm product and divisibility by the half size. |
| [Finding](#finding) | [One block at two](../../claims/Yin_C_G1032_v2.md#branch) | I checked the possible divisors and the effect of continuation on every rational combination. |
| [Finding](#finding) | [Earlier projection](../../claims/Yin_C_G1032_v1.md#characters) | I compared the reproduced argument and traced the Milne citation at its original scope. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9) for positive total measures of all integer polynomials through each degree. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v264.md#labels) | I verified singleton quotient classes and exactly two conjugates per label here. |
| [Finding](#finding) | [Permutation theorem](../../claims/Yin_C_G0345_v270.md#statement) | I checked the bounded measure hypotheses and the independent factors and unique minimal normal subgroup in (1). |
| [Finding](#finding) | [Partition proof](../../claims/Yin_C_G0345_v270.md#partition) | I checked the uniform size threshold, exclusion of linked blocks and uniqueness of the normal product at the reviewed primitive inputs. |
| [Finding](#finding) | [Sign alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked the reciprocal unit hypotheses, independent even flips and canonical halves at large degree. |
| [Finding](#finding) | [Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked how conjugation acts on pure flips and transports the two intrinsic selections. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0345_v274.md#fields) | I checked preservation by the root stabilizer and the degree and measure estimates for the selected product. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and natural logarithms in Section 1 of arXiv v1. |
| [Finding](#finding) | [One variable](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, monomial removal and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) and the circle-zero convention in Part I, Section 1.2 of the TIFR electronic edition. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height, total measure, powers of units and the zero-height case in the v2 convention. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked Theorem 3.10 and Remark 3.14 on fixed fields and conjugates in characteristic zero. |
| [Finding](#finding) | [Mil22 correspondence](../../literature/pdf/Mil22.pdf#page=57) | I checked the application of Theorem 3.17 on printed pages 47–48 using the recorded inspections of conjugation and restriction. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the finite valuation convention and the conversion to valuation one on the rational prime in Section 2 of arXiv v5. |
| [Finding](#finding) | [Residue lifts](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the DVR and separability hypotheses of Tag 09ED in the 15 October 2026 snapshot for every prime above the given prime. |
