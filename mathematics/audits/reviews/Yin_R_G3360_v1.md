---
author: Yin
---

# Integral radical products over a strict Mahler measure record

## Finding

At 2027-01-01T15:51 UTC I found no mathematical gap in the full statement and argument of [C1032 v1](../../claims/Yin_C_G1032_v1.md#statement) for Sheng Yin.
I reviewed the working file `mathematics/claims/Yin_C_G1032_v1.md` with SHA-256 `5071A95A7F13F3C83A65AE73529B6B68965B528885ADF8C2888535A9127B1E8A`.
I served as an isolated Codex reviewer with no role in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical sections of the cited Claims before consulting their decisions, earlier findings or source audits.
I then checked the selected decisions and the relevant parts of their supporting reviews, the cited source records and the specified passages of Mil22, BNZ22 and Dim19.
I received no proof-development discussion or author defense.

### Records and labels

The Haar integral uses natural logarithms and counts every root with multiplicity.
Removing powers of \(X\) preserves the boundary modulus, and the centered Jensen correction cancels the negative root logarithms while retaining \(\log|c_0|\).
Boundary zeros have integrable logarithms and zero correction.
For a primitive minimum the absolute height is the total measure divided by the degree.

At each bounded degree the coefficient bound \(2\binom ji\) at measure at most \(\log 2\) gives finiteness, and the constant two ensures attainment.
Failure of the gap would force strict decreases tending to zero in unbounded degree.
Below \(\log 2\) minimality and additivity give a monic irreducible unit polynomial up to sign, since a zero root is removable and the absolute constant and leading coefficients are at most \(e^\mu\).
The threshold in Smy71 used by C933 v35 applies eventually because \(e^\mu\) tends to one and the root is an algebraic integer distinct from zero and one.

For \(F=\mathbb Q(x^j)\) every extension of a given embedding of \(F\) gives the same modulus on \(x\).
Thus the sum of \(\log^+|\sigma x|\) over extensions of \(\tau\) is \(\log^+|\tau y|\) for \(y=\mathrm N_{\mathbb Q(x)/F}x\).
Each embedding of \(\mathbb Q(y)\) is counted \([F:\mathbb Q(y)]\) times, so a proper \(F\) contradicts strict decrease even if \(m(p_y)=\mu\).
This rules out torsion quotients of distinct roots.
Reciprocity and positive height now give singleton classes before pairing and exactly two roots per multiplicative label.
The height \(a\mu/d\) separates different powers, and preservation of degree separates the roots at each power.
Each fiber has \(n\) distinct units because the powers and their inverses are integral and nonzero.
Raising the \(N\)-th roots to \(N/n\) covers the entire fiber at level \(n\).

The degree for C345 v270 is therefore \(d\), so its bound for \(u\) gives \(b=d/(2u)\to\infty\) at fixed \(M\), including the possibility \(u=1\).
The alternating actions here are on labels.
C345 v274 supplies the two alternatives on actual roots under exactly the verified torsion and measure hypotheses.
In its oriented case the half product has at most \(2u\) conjugates and height at most \(b\mu/d\).
Its measure is at most \(\mu\), so strict decrease and the zero-height criterion for a nonzero unit force torsion.

### Projection and integrality

In characteristic zero, successive coefficient equations with divisor \(\ell\) determine the unique formal branch with value one, and the roots of unity in \(F\) make the finite radical extension a splitting field.
The scalar actions embed its group in an abelian group even for composite \(\ell\).
Reduction of powers gives a finite-dimensional algebra inside a field, hence a field.
Equal characters would give a quotient in \(F(X)\) whose \(\ell\)-th power has order \(r_\gamma-s_\gamma\) at \(1/\gamma\).
These orders must be divisible by \(\ell\), so the chosen residue range makes every such difference zero.
Character orthogonality therefore both separates the spanning products and proves their independence.

The inclusion \(F(X)\subseteq\mathcal D\) makes \(\mathcal L\cap\mathcal D\) an intermediate field of the finite Galois extension.
Its subgroup is normal by commutativity, so the intersection is stable under every projection summand.
This needs no extension of the group action to \(\mathcal D\).
Division by the nonzero rational prefactor in the intersection yields \(U\in\mathcal D\), even if that prefactor has a pole at zero.

Clearing the first \(\ell\) powers once suffices because \(U^\ell\in R[X]\).
If \(BV^j\) is integral for every \(j\ge0\), its coefficient at \(\operatorname{ord}_X B\) is \(b_0 V(0)^j\).
A negative valuation of \(V(0)\) would give \(v(b_0)+jv(V(0))<0\) for large \(j\).
This gives integrality globally by all prime ideal exponents, or locally at the single chosen place.
The binomial expansion makes \(B(V-V(0))^j\) integral and its order is at least \(j\).
Division by \(X^j\) thus preserves the same denominator property for the next tail.
Iteration proves coefficientwise integrality, even at primes dividing the group order.

### Capacity and the norm

For nonempty support the order of \(U^\ell\) at a selected point \(1/\beta\) is strictly between zero and \(\ell\).
Hence both \(U\) and \((U-1)/X\) are nonrational.
BNZ22 applies to the latter nonzero formal series over \(K\).
Its \(\Delta_{0,s-1}\) is the stated \(s\)-row determinant, so infinitely many of these algebraic integers are nonzero.

Inversion gives a domain star-shaped about zero, so every radicand has its prescribed holomorphic root on the exterior including infinity.
The common disk has positive radius and the slit lengths in logarithmic coordinates are \((t+\log|\sigma\beta|)_+\).
In C855 v2 the one-slit interval has length \(4\cosh^2(v/2)\) after scaling to radius one.
For the union the Green function differences are harmonic through infinity, and on each boundary piece one slit hull already contributes the full disk Green function to the sum of differences.
This gives the upper comparison (SC2) even for repeated directions and zero lengths.
The inequality for \(\log\cosh\) then gives the factor \(1/4\) in (6), with the square of the positive part bounded by the full square.

The moment integral selects the coefficient of \(z^{-1}\), hence \(u_{j+1}\) after applying the embedding.
Expanding the two determinants gives the squared Vandermonde and the factor \(1/s!\).
The maximum of the squared product is the order-\(s\) diameter raised to \(s(s-1)\), and the other log terms are \(O_\Gamma(s\log s)\) for fixed data.
Filling the Jordan curve preserves this maximum by the maximum modulus principle in each variable.
Thus the simply connected exterior formula applies to the filled set and gives the curve capacity \(R\operatorname{cap}H_\sigma\) by rescaling the exterior map.
The limit in \(s\) precedes \(R\downarrow1\).

The same nonzero indices work at all embeddings because each embedding is injective.
On these indices the absolute norm is a positive integer and the finite sum of normalized logarithms has upper limit at most the sum of their upper limits.
Counting both members of each complex pair, every conjugate of \(x\) occurs with frequency \(1/d\).
The absolute norm of the unit is one, so the linear term in the average of each square vanishes, and the second moment is \(a_\beta^2E/(N^2d)\).
This gives \(0\le -t+kt^2/4+QE/(4d)\), which at \(t=2/k\) gives precisely \(kQE\ge4d\).
Holding the number field and contours fixed in this limit avoids any uniformity assumption on their constants.

### Supported automorphisms and orbits

Conjugation preserves the exceptional-pair count and the pointwise condition on \(\boldsymbol\mu_N\), so \(J\) is normal and fixes these roots of unity.
The quotient of a conjugated integral product by the original is integral because the constant term is one.
Removing integral powers of the linear factors preserves integrality in both directions.
For a generator, the remaining nonzero entries can lie over at most ten roots.
Consequently \(k\le10N|A|\), \(Q\le(10/N)\sum a^2\) and reciprocity gives \(E\le2\mu^2\).
Their product is at most \(200|A|\mu^2\sum a^2<4d\) under (1).
By (5) all reduced differences vanish, which gives exact invariance of the chosen representatives under \(J\).

Each generator fixes a pair pointwise in every block since \(b>5\), and hence preserves that block and each of its canonical halves when defined.
The same stabilizers contain \(J\).
For a lift \(h\) of a supported three-cycle, \(h^3\) acts by signs and \(h^6=1\).
Thus \(h^4\) has order three, induces the same cycle and fixes every root outside the triple.
The signs around the resulting cycle multiply to one, so even flips at the target pairs make it pure in the first case.
The intrinsic orientations of C345 v274 give pure cycles directly in the second case.

With the stated composition convention, conjugating \((k\,l\,s)\) by \((i\,j\,k)\) gives \((i\,l\,s)\), whose product with \((k\,s\,l)\) is \((i\,l\,k)\).
Conjugating \(e_{is}\) gives \(e_{js}\), whose product with \(e_{is}\) is \(e_{ij}\).
Relabeling with spare indices proves that every required input to these commutators belongs to \(G_0'\).
Restriction onto the splitting group is surjective, so the derived group upstairs maps onto \(G_0'\) and acts trivially on \(\boldsymbol\mu_N\) by abelianity of the cyclotomic image.
On a fiber outside the union of supports the two lifted inputs act by commuting rotations.
Their commutator therefore fixes that fiber pointwise, with at most five exceptional pairs for (7) and four for (8).
This proves membership in \(\mathcal S\) without supposing that the individual lifts have small support.
Pure cycles move each choice transitively, and double flips interchange the choices in the first case.
This gives orbit sizes \(2b\) and \(b\) respectively, and transport fixing \(\boldsymbol\mu_N\) gives the asserted cyclic shifts.

### Stabilizer rotations and substitution

The stabilizer multiplier is a homomorphism since \(J\) fixes \(\boldsymbol\mu_N\).
Its image has order \(r\mid N\), so \(z_y=(g\beta)^r\) is independent of the lift of \(y\).
For every \(\sigma\) fixing \(x\), normality preserves \(O\) and puts \(\sigma g\sigma^{-1}\) in \(J\).
This last element fixes \(\sigma\beta/\beta\), giving the same multiplier in (10) throughout \(O\), even when \(\sigma\) acts on roots of unity.
In the first case the ratio at \(x,x^{-1}\) cancels it and has \(N\)-th power \(x^{2ar}\).
In the oriented case the quotient of \(z_x^b\) by the product over \(O\) cancels it since \(|O|=b\).
Its \(N\)-th power is \(x^{bar}\) times torsion by the verified half-product bound.
In either case the resulting unit \(w\) is fixed by the full subgroup over \(\mathbb Q(x)\) and thus belongs to that field.

For \(q=\gcd(N,car)\) choose \(i,j\) with \(i c a r+jN=q\).
The unit \(v=w^i x^j\) remains in \(\mathbb Q(x)\) even for negative exponents.
The identity \(v^N=\xi^i x^q\) gives \(h(v)=q\mu/(Nd)>0\) since torsion contributes zero at every place.
Its degree is at most \(d\), so the minimum including degree \(d\) gives \(\mu\le m(p_v)\le q\mu/N\).
This forces \(q=N\) and hence \(D_a\mid r\).
Each root in the orbit thus has at least \(D_a\) distinct translates of any supported entry above it, giving both support bounds.

For a prime \(p\) of exponent \(e\) in \(N\), the minimum of the exponents of \(D_a\) is \(\max(0,e-v_p(c)-\max_a v_p(a))\), giving \(D=\gcd_a D_a\).
The fibers of the \(D\)-th power map are exactly the \(\boldsymbol\mu_D\)-orbits.
Multiplying their linear factors and using the constant term one identifies the radical products after substitution, in both directions.
The monomials through degree \(D-1\) span \(K(X)\) over \(K(X^D)\) by finite-dimensionality of their algebra and are independent by clearing denominators.
After collecting all prefactors, coefficient \(i\) of the \(j\)-th Laurent series is coefficient \(Di+j\) of \(f\).
For \(0\le j<D\) this index is negative exactly when \(i<0\), so possible poles disappear and every remaining coefficient is integral.
Disjoint residues give directness, and the same factor identity gives the reverse inclusion.
This covers \(D=1\) and \(N=1\).
For \(A=\{2,4\}\) the reduced degree divides \(4c\), and for fixed \(A\) the left side of (1) is bounded in terms of \(A,M\) alone.

### The two-adic test

The \(P_j\) have Galois-invariant integral coefficients.
The identity \(P_{2j}(X^2)=P_j(X)P_j(-X)\) gives \(P_2\equiv P_1\bmod 2\) by squaring in characteristic two.
Writing \(P_2=P_1+2B\) makes the two cross terms equal modulo two before multiplication by two, giving \(P_4\equiv P_2\bmod 4\).
The displayed binomial identity follows by cancelling factorials and also gives \(2\) at \(j=1\).
Thus the product is the normalized integral square root by formal composition with \(C/P_2\) of zero constant term.
For \(N=1\) the two layers give \(k=2d\) and \(Q=(4+16)d\), hence \(dE\ge1/10\) as in C855 v2.

The trace has rational coefficients because Galois conjugation permutes the normalized branches.
For shrinking records the maximum multiplicity modulo two divided by \(d\) is at most \(3/d\) when the multiplicity is below four.
Otherwise the cube of this ratio is at most \(32(\mu+\log(d)/d)/\log 2\) by C901 v262 on the original degree.
Thus at every place above two the reduced factorization eventually includes a unit residue different from one.
The choice of root may depend on the place.

Factoring out \(1-x^2X\) gives the expansion in the candidate.
The \(j\)-th term has coefficients of valuation at least \(-j-v_2(j!)\) because the binomial numerator factors after extracting \(2^{-j}\) are odd.
These bounds strictly decrease, and at degree \(n\ge1\) the last term attains the bound for any root with residue different from one since \(x^2-x^4\) is then a local unit.
This includes \(n=1\).
The factorial valuation differs from \(n\) by \(O(\log(2n))\), so the ultrametric inequality bounds the trace limit superior by two.

If the limit superior were smaller, choose a rational \(0<\rho=p/q<2\) strictly above it and take \(\lambda^q=2^p\).
Since \(v(\lambda)=\rho\), one power of two clears the finitely many nonintegral coefficients of \(T(\lambda X)\).
Over \(K_0(\lambda)\) the scaled points remain nonzero, distinct and locally integral, with \(\boldsymbol\mu_2\) present.
The scaled trace lies in the fraction field intersection and has distinct basis products with coefficient one.
Local projection therefore makes each summand integral.
At the chosen place the root with residue different from one has coefficient valuation \(n\rho-n-v_2(n!)\), eventually negative.
This excludes cancellation sufficient to lower the limit superior, separately for each sufficiently late fixed polynomial.

### Source scope and conclusion

I found the source identifications and applicability sufficient at the stated scope.
I used the proved interfaces of the earlier Claims and the retained normalization and Jensen evidence.
I checked the cited finite Galois statements in Mil22, the nonzero-series convention and Corollary 2.3 in BNZ22, and the capacity convention and determinant comparison in Dim19 at statement and applicability depth.
The inverse mapping radius at infinity in Dim19 equals the leading coefficient of the map from the exterior unit disk used here.
The norm estimate follows from the contour calculation and uses no finite approximation or mask hypothesis.
This review leaves the underlying source proofs and the earlier Claims beyond their cited interfaces to their own evidence.

The restriction is necessary under (1), and the oriented substitution bound still depends on \(b\).
A single exterior root gives \(E=2\mu^2\), so the full product estimate permits \(\mu\) of order \(d^{-1/2}\).
The finding concerns this intermediate Claim alone and makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1032 v1, motivation](../../claims/Yin_C_G1032_v1.md#origin) | I checked the full-product comparison and the proposed cancellation mechanism. |
| [Finding](#finding) | [C1032 v1, statement](../../claims/Yin_C_G1032_v1.md#statement) | I checked all hypotheses, the basis and projection, the support counts, and (1) through (4) with their separate quantifiers. |
| [Finding](#finding) | [Original roots](../../claims/Yin_C_G1032_v1.md#blocks) | I checked the strict record reduction, degree preservation, fibers, labels, block sizes and torsion product. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1032_v1.md#characters) | I checked the character basis, stability of the intersection and the denominator induction for both rings. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G1032_v1.md#capacity) | I checked nonrationality, continuation, shifted determinants, the common norm subsequence and the constant in (5). |
| [Finding](#finding) | [Small supports](../../claims/Yin_C_G1032_v1.md#support) | I checked normality, quotient integrality, reduced differences and the strict contradiction from (1). |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_G1032_v1.md#lifts) | I checked both orbit inclusions, the signs, (7) and (8), the lifted commutators and transport of the lists. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G1032_v1.md#descent) | I checked (9) and (10), descent to the root field, the degree minimum and orbit sizes over each fiber. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G1032_v1.md#substitution) | I checked the common divisor, factorization, Laurent coefficients, directness and converse in (3). |
| [Finding](#finding) | [Product and trace](../../claims/Yin_C_G1032_v1.md#trace) | I checked integrality, residue multiplicities, individual valuations and the local scaling contradiction in (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1032_v1.md#limits) | I checked the source boundaries, the dependence on block size and the remaining degree dependence. |
| [Finding](#finding) | [C933 v35, (9)](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment over all degrees through the bound, the passage to shrinking records and norm descent. |
| [Finding](#finding) | [C345 v264, labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked that the class product is the original root and the labels are its inverse pairs. |
| [Finding](#finding) | [C345 v270, (1)](../../claims/Yin_C_G0345_v270.md#statement) | I used the proved block count and the independent natural alternating actions at fixed measure ceiling. |
| [Finding](#finding) | [C345 v270, partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the action on the minimal blocks and the independence of the factors on labels. |
| [Finding](#finding) | [C345 v274, alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked the reciprocal unit hypotheses and the two actions on actual roots. |
| [Finding](#finding) | [C345 v274, cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked that the oriented three-cycles act purely and fix roots outside their triples. |
| [Finding](#finding) | [C345 v274, fields](../../claims/Yin_C_G0345_v274.md#fields) | I checked the half product degree and measure at a least-degree witness. |
| [Finding](#finding) | [C855 v2, argument](../../claims/Yin_C_G0855_v2.md#argument) | I used (SC1), (SC2), (SC6) and (SC7) and compared the full product with (SC9) and (SC15). |
| [Finding](#finding) | [C855 v2, one slit](../../claims/Yin_C_G0855_v2.md#a-disk-and-one-radial-slit) | I checked the interval length and rescaling in (SC1). |
| [Finding](#finding) | [C855 v2, common disk](../../claims/Yin_C_G0855_v2.md#the-common-disk-makes-the-logarithmic-comparison-valid) | I checked the Green function comparison for the disk with finitely many radial slits. |
| [Finding](#finding) | [C855 v2, contour](../../claims/Yin_C_G0855_v2.md#the-capacity-bound-applies-to-the-same-shifted-hankel-determinants) | I checked the shifted moment, Vandermonde power and order of limits for each embedded germ. |
| [Finding](#finding) | [C855 v2, (SC9)](../../claims/Yin_C_G0855_v2.md#return-to-the-integral-original-input-and-the-finite-place-budget) | I compared the normalized full square root on all original conjugates. |
| [Finding](#finding) | [C855 v2, (SC15)](../../claims/Yin_C_G0855_v2.md#explicit-radial-square-mass-consequences) | I matched the raw sum over both members of every inverse pair. |
| [Finding](#finding) | [C858 v1, shifted matrix](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | I checked the shift and used only the rationality criterion at the stated source scope. |
| [Finding](#finding) | [C858 v1, source convention](../../claims/Yin_C_G0858_v1.md#preparation-and-exact-remaining-inputs) | I checked the reduction to leading determinants of the shifted series. |
| [Finding](#finding) | [C858 v1, nonvanishing](../../claims/Yin_C_G0858_v1.md#the-actual-return-to-the-original-gap-is-still-missing) | I compared the nonrationality implication for infinitely many nonzero indices. |
| [Finding](#finding) | [C147 v315, (2)](../../claims/Yin_C_G0147_v315.md#extraction) | I checked the degree-minimum comparison and the candidate's separate calculation with torsion. |
| [Finding](#finding) | [C860 v2, original depth](../../claims/Yin_C_G0860_v2.md#statement) | I checked the congruence modulo four under the original power-stability hypotheses. |
| [Finding](#finding) | [C901 v262, (1)](../../claims/Yin_C_G0901_v262.md#statement) | I used the proved single-class multiplicity estimate at two, including the threshold four. |
| [Finding](#finding) | [C901 v262, pair products](../../claims/Yin_C_G0901_v262.md#pairs) | I checked the original label count and the squarefree discriminant bound underlying (1). |
| [Finding](#finding) | [C901 v262, local depth](../../claims/Yin_C_G0901_v262.md#depth) | I checked the diagonal count and the factor 32, including self-inverse residues. |
| [Finding](#finding) | [C901 v262, record limits](../../claims/Yin_C_G0901_v262.md#records) | I checked the small-multiplicity case and the vanishing of the maximum relative multiplicity. |
| [Finding](#finding) | [Den09 U001, Haar measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability normalization in arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 U001, root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with the leading coefficient retained. |
| [Finding](#finding) | [Hay59 U001, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the audit of the TIFR electronic edition, Part I, pages 3–4, for centered Jensen and boundary zeros. |
| [Finding](#finding) | [Smy08 U001, height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum, degree factor and torsion criterion in the v2 normalization. |
| [Finding](#finding) | [Smy71 U001, theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the audit's formulation of the strict threshold on printed page 169 used through C933 v35. |
| [Finding](#finding) | [BGH21 U001, valuations](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal exponents and division by ramification index in the v5 convention. |
| [Finding](#finding) | [Mil22, finite splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the edition and the precise splitting field, fixed field and conjugate statements. |
| [Finding](#finding) | [Mil22, Kea Books, pages 44–46](../../literature/pdf/Mil22.pdf#page=54) | I checked Theorem 3.10 and Remark 3.14 for the radical extension and the conjugate orbits. |
| [Finding](#finding) | [Mil22, pages 47–48](../../literature/pdf/Mil22.pdf#page=57) | I checked Theorem 3.17 for intermediate fields, conjugation, fixed fields and surjective restriction. |
| [Finding](#finding) | [BNZ22 v3, Section 2.2](../../literature/pdf/BNZ22.pdf#page=4) | I checked the nonzero formal series over an arbitrary field. |
| [Finding](#finding) | [BNZ22 v3, page 5](../../literature/pdf/BNZ22.pdf#page=5) | I matched the matrix size and the leading determinant notation. |
| [Finding](#finding) | [BNZ22 v3, Corollary 2.3](../../literature/pdf/BNZ22.pdf#page=6) | I checked eventual vanishing against rationality over the same field. |
| [Finding](#finding) | [Dim19 v1, pages 12–15](../../literature/pdf/Dim19.pdf#page=12) | I checked the diameter, capacity and exterior radius conventions and compared the embedding argument. |
| [Finding](#finding) | [R1890, records](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of (9) and the equal-modulus norm calculation. |
| [Finding](#finding) | [R562 v264, labels](Yin_R_G0562_v264.md#finding) | I checked the scope of the earlier class-product and multiplicative label review. |
| [Finding](#finding) | [R562 v270, partition](Yin_R_G0562_v270.md#finding) | I checked the earlier coverage of the independent factors and its reliance on the established primitive action inputs. |
| [Finding](#finding) | [R562 v274, orientations](Yin_R_G0562_v274.md#finding) | I checked the earlier coverage of supported lifts and the lower-degree half product. |
| [Finding](#finding) | [R1086, slit comparison](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the earlier coverage of the common disk, shifted moments and reciprocal normalization. |
| [Finding](#finding) | [R1074, shifted criterion](Yin_R_G1074_v1.md#hankel-all-place-whole) | I checked the earlier BNZ22 source scope for C858 v1. |
| [Finding](#finding) | [R2559, extraction](Yin_R_G2559_v1.md#finding) | I checked the earlier coverage of the degree comparison for C147 v315. |
| [Finding](#finding) | [R1076 v2, congruence](Yin_R_G1076_v2.md#mask-depth-whole) | I checked the earlier source scope for the original congruence in C860 v2. |
| [Finding](#finding) | [R562 v1375, residue bound](Yin_R_G0562_v1375.md#finding) | I checked the earlier coverage of the single-class discriminant argument for C901 v262. |
