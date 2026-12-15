---
author: Yin
---

# Simultaneous multipliers for dyadic signatures and the prime quotient criterion

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T13:11 UTC I found the [theorem](../../claims/Yin_C_G0933_v31.md#statement) and [consequence](../../claims/Yin_C_G0933_v31.md#alternative) of C933 v31 supported in full.
One compatible family works for all pairs at all odd denominators.
For each fixed odd \(d>1\), an incomplete pair exists exactly when some \(f\mid d\) admits the indicated primitive group quotient and a single shift giving all the coset identities at every dyadic level from eight.
I read the surjection in this quotient statement as a surjective group homomorphism, as in v30.
I found no blocking mathematical defect or unresolved source premise.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue or a proposer defense.
I received the fixed locator, digest and review requirements, including the notification that the whole of v29 was under separate review.
Before inspecting v31 I verified SHA-256 `B52ABA0AF4A3312EF2438E28F9528657C88EC2765F5CE58C65F3A795F9E6B5A4` for its 16,215 working bytes, lines 1–283 before any decision append.
I read the current rules and Task context, the candidate, the necessary mathematical arguments and source passages, and checked the finite computation before consulting earlier project verdicts.
After forming first findings I checked the relevant selections, prior findings, bindings and additional source records at the scopes below.
The mathematical prefixes of the assessed inputs matched the digests of the cited reviews, and both J211 files matched R1871.
I checked the required part of v29 directly at SHA-256 `8D0D872707029CEF093D4165937CC879DA5B0B42215504A943458972F471C1E2`, without assuming any verdict on that version.
I then compared the restriction with R1876 and the subsequent v29 decision, which retain that same input.
There was no local `mathematics/erratum.md`.

### Projection and spanning at unequal exponents

The odd grids exclude zero and half ties at each nonzero index multiplied by a unit.
Inversion complements both first-factor bits or both rational terms, so their sums descend modulo signs.
Doubling gives (4) because \(s(z^2)=s(z)^2\) and \([2^{-1}]\) evaluates a function at twice its argument.
All nonidentity roots avoid the dyadic poles.
Stability gives permutations on the finite sets, including the empty sets.

Write \(n_p=n v_p(b)\), so \(n_p\ge2\) and \(D/p>2\).
A kernel class has exactly one sign congruent to one modulo \(D/p\), giving the \(p\) elements \(1+iD/p\) in the corresponding prime component.
The kernels form a direct product even after passage modulo signs.
Each sum \(N_p=\sum_{h\in H_p}[h]\) is self-adjoint and satisfies \(N_p^2=pN_p=N_p\).
Consequently \(P\) is a self-adjoint idempotent and its two complementary images are orthogonal.
The full coefficient pairing is nondegenerate, hence so is the restriction to \(PV\).
A product of nonidentity elements from all the kernels has coefficient one in \(P\), so the projected regular representation is nonzero.

I checked the extension of v28 before extending scalars from \(\mathbb F_2\).
Inverting the translation convention preserves the kernel sums and the span of all differences.
In this check of v28 only, write \(K_a=\mathbb Q(\zeta_a)\) with \(\zeta_a=\exp(2\pi i/a)\), and let \(F=K_D^+\).
The compositum \(K_rK_D=K_{\operatorname{lcm}(r,D)}\) gives \(K_r\cap K_D=K_{\gcd(r,D)}\) by degrees, also for even \(r\).
Thus an auxiliary norm with a root of exact order \(r\) reduces through \(F\cap K_r=K_{\gcd(r,D)}^+\).
In v28 (3) the prime step keeps every lift when the prime divides the lower modulus and removes the unique lower-order root otherwise, also at two.
Rational prime factors outside \(S\) cancel in a unit.
Thus the positive group \(C_0\) is described by the same products of \(\beta_{d,2a}=-z_{d,a}^2\) at divisors \(d>1\) of \(D\).
The sine ratios are units by the two geometric quotients and their squares belong to \(C\).
Their signs give the angular differences.
Conversely \(\prod_p(p-N_p)\) kills each proper-divisor contribution to a square in \(C_0\), since that divisor divides some \(D/p\).
Its augmentation is zero, so the surviving exponents sum to zero.
Taking the square root gives a product of top sine ratios up to a global sign, which already occurs for opposite multipliers.
Idempotence therefore identifies the two projected signature spaces.

In the one-prime case the lifted top factors all have norm \(p\), forcing total exponent zero and \(C_0=C_1^2\).
For several primes an even total exponent gives a real square root, while an odd one would require \(i\in\mathbb Q(\zeta_D)\), impossible since adjoining it doubles the degree.
The top factor with exponent one is a unit since \(\Phi_D(1)=1\).
Thus the square index is two in this case.
The prime-to-\(p\) roots reduce distinctly and the shifted \(\Phi_{p^{n_p}}\) has constant term \(p\) and all lower coefficients divisible by \(p\).
The root \(\zeta_{p^{n_p}}-1\) has valuation \(1/\varphi(p^{n_p})\) when \(v(p)=1\), so inertia fills the local component in the full cyclotomic field.
There is no other finite ramification.
Every \(H_p\) survives in \(F\), giving all \(s=|S|\) ramified primes and excluding any proper conductor divisor.

In Sin80 the real corollary uses the ordinary class number of \(F\), the square index and the exact prime parts of the conductor.
The ratio of degrees is \(2^{1-s}\).
Theorem 5.4 applies with \(K_D\) as ambient field and \(F\) as subfield.
Complex conjugation has a nontrivial component at every prime of \(S\), so the subgroup it generates meets every proper product of inertia groups trivially.
The primed lattice index is one for \(s=1\) and \(2^{2^{s-2}-1}\) otherwise.
This gives v28 (7) with \(c_1=0\) and \(c_s=2^{s-2}+1-s\) for \(s\ge2\), including \(c_2=0\).

Over the fixed abelian base \(\mathbb Q(\zeta_{\prod_{p\in S}p})\), the local principal units generated compatibly by \(1+p\) give degrees \(p^{n_p-1}\).
These are coprime across primes, so the full field is exactly the layer with indices \((n_p-1)_{p\in S}\).
Fri82 (A) bounds the valuation at two of its class number for **all** such tuples, since two lies outside \(S\).
With \(E_F\) the units of \(F\), the missing real signs account for \(h^{\rm nar}(F)/h(F)=2^{\delta(E_F)}\), since rational combinations of an embedding basis meet every orthant.
The narrow class field remains abelian and unramified at finite places after extension to the totally imaginary full field.
The intersection degree over \(F\) divides two, giving \(h^{\rm nar}(F)\mid 2h(\mathbb Q(\zeta_D))\).
Only the 2-primary part of the strict class number is controlled by this argument on DDK19 p. 294.
The signature quotient is an image of \(E_F/C_1\), and projection gives the bound \(1+B_S+c_s\) for the binary codimension in v28 (9).

The principal units form a cyclic group of odd order \(M=\prod_p p^{n_p-1}\) modulo signs.
On the binary quotient by the projected differences every \(N_p\) vanishes.
A nonfaithful eigencharacter of this cyclic group would kill some \(H_p\), on which the sum would act as one.
The generator is diagonalizable since \(X^M-1\) is separable, and a primitive eigenvalue brings its full squaring orbit into the characteristic polynomial.
A nonzero quotient would therefore have dimension at least \(\operatorname{ord}_M(2)\ge\log_2(M+1)\), contradicting the fixed bound eventually.
Scalar extension proves the required span without diagonalizing the whole group.

For \(p\in S\), put \(r=\operatorname{ord}_p(2)\) and \(t=v_p(2^r-1)\).
The binomial expansion increases positive depth by one at each \(p\)-th power and leaves it unchanged at exponents prime to \(p\), including for \(p=3\).
The \(p\)-valuation of the order at \(p^{n_p}\) is eventually \(n_p-t\).
For every other prime \(q\in S\) the corresponding valuation is bounded by \(v_p(q-1)\).
Hence the order at \(D\) is eventually \(p\) times that at \(D/p\).
Raising two to the latter order gives a generator of \(H_p\), still nontrivial modulo signs.
A vector killed by \(L\) is fixed by that generator, so \(I+N_p\) kills it.
It cannot be a nonzero vector of \(PV\), proving invertibility in (5) for each fixed base.

### Projected identities and the common isometry

I now use the compatible roots of odd order in \(\overline{\mathbb F}_2\) of v31.
They exist because a prescribed primitive root at a divisor specifies a unit exponent there, which lifts by avoiding each extra prime along a cofinal divisibility chain.
For the auxiliary dyadic transform the unit \(B\) has odd augmentation, and the multiplier of \(x^*\) has product one with its involute.
Thus \(W_N\) is involutive, reverses translations and preserves the coefficient pairing.
The cyclic basis uses the order \(N/4\) of three modulo signs, by successive squaring of nine and exclusion of \(-1\) modulo eight.
The full grid at denominator \(D\) includes all proper orders other than one.
The cumulative unit of v12 is fixed under trace squaring by permutation of the odd-order roots.
Its sine quotient gives the floor sign and the norm descent contributes the degree bit, with the two upper exponents over each lower class counted once.
The formal computation of v19 (3) works for every odd index, even above the dyadic degree cutoff.
In particular \((D-1)/2-\lfloor Dj/N\rfloor\) counts the cuts above the sample and has the asserted parity.
The more restricted formula v17 (4) alone would not suffice.

I checked v26 with all four units free.
The geometric and strict prefix differences at matching moduli remove the terms involving the auxiliary roots and inner floors respectively.
In the separation argument the period \(\operatorname{ord}_{4d}(p)\) works at \(L\) and \(2L\), and the chosen multiple of that period exchanges the two lifts of every odd sign pair.
The pairing of the projected arrays expands into the two upper pairings at these exponents, which cancel by periodicity.
This permits the two prescribed residues of the even moduli separately.
The two floor shifts differ by an even multiple of \(d\theta\), and the reindexings by squaring and fourth powers permute inverse pairs.
For any odd lift index the full inverse images translate the root array by that index and the angular array by its inverse, preserving the equation even for shared prime factors.

With \(d\mid b\), the lift index \(D/d\) gives the two selectors in v31 since \(\zeta_D^{D/d}=\zeta_d\).
The independent substitutions of the first and last two multipliers project each factor, with no ambiguity from simultaneous changes of sign.
For \(p\mid j\), every representative \(1+iD/p\) fixes \(j\) modulo \(D\), so the corresponding complementary factor kills that coordinate.
Only unit indices remain.
Since \(d\mid D/p\) for each \(p\), both coordinate multiplications commute with all the kernel sums and preserve \(V'\).
Equation (4) gives exactly (6).
Applying v26 directly to the complete grid at \(D\) gives the unrestricted pairing, without requiring \(D\mid b\) or identifying that grid with an inverse image omitting the fiber over zero.

In the basis chosen from the \(PA_{a,t}\), the matrix of \(\langle X,LY\rangle\) is nonsingular by (5) and nondegeneracy on \(V'\).
Equality for the complete grid makes the corresponding \(PB_{a,t}\) independent.
Testing each remaining column against the second basis after application of \(L\) forces its prescribed image under \(T\).
This gives existence and uniqueness irrespective of symmetry of the matrix.
Translations permute both indexed families in the same way, so \(T\) commutes with them and with \(L\).
Surjectivity of \(L\) now gives the original isometry.
For the selected pair, replace the second variable by its preimage under \(L\) in (6).
Nondegeneracy on \(V'\) and preservation of this space by both multiplications give (8).

### Restriction and compatibility at every order

I checked v29 (3) and its use for binary labels independently of the rest of that candidate.
On the full residue space the Fourier transform squares to reflection since \(d\) is odd.
On the label subspace it preserves both symmetries and vanishes at zero by inverse pairing.
For an unfolded cut \(a/d\) the even representative \(A\equiv-aN\bmod d\) in \((-d,d)\) gives the unique even midpoint within one unit of \(aN/d\).
For large \(N\) these gaps are separated and reflection contributes the other orientation, with cancellation at zero and the center.
Multiplying the gap indices by \(d\) gives \(A\bmod N\), with coefficient \(E(A)=E(a)\) by sign and doubling invariance.
The two lifted prefix tests project to the folded cut, so these are coherent arrays.
The odd exponents selected by a term \(Z^A\) in v19 (12) begin at \(A+d>0\) and continue in steps of \(2d\).
The root filter gives the weights \(\mathcal F_d E\), with no pole at one since \(\mathcal F_d E(0)=0\).
Inversion permutes the terms and converts the negative root exponents to those of the array in (1).
The cancellation of \(Z^d+Z^{-d}\) takes place in the power series domain at one.
This proves \([d]w_{E,N}=x_{\mathcal F_d E,N}\), including the constant of the prefix.
It also agrees with the finite inversion in v25 (4).

Using \(W_N^2=I\) and the inverse translation rule gives the pair \((\mathcal F_d E,\mathcal F_d R)\).
The v22 pushforward applies to every prime of \(a=d/e\), including primes of the original orders.
Its high auxiliary \(p\)-part avoids new poles, and the remaining Laurent constants and reflected endpoint corrections have a period independent of the dyadic level.
The translated test loses only a fixed number of powers of \(1+[3]\), so projection from higher levels kills the discrepancy at each fixed level on the tail.
Iteration for the fixed \(a\) is legitimate.
In the fiber sum \(P_a\) each inverse pair over a given nonzero sign class contributes once in the chosen orientation, and the zero fiber cancels in opposite pairs.
For \(e>1\) and \(\zeta_e=\zeta_d^a\), one has \(\mathcal F_e P_a f(j)=\mathcal F_d f(aj)\).
Consequently \(\mathcal F_e P_a\mathcal F_d f(j)=f(aj)\) on these even functions.
The two partner swaps restore the coordinate order, giving \(R(aj),E(aj)\) and keeping exactly the labels of orders dividing \(e\).
At \(e=1\) the restriction is empty.
No assumption about the later character alternatives of v29 enters this step.

On all of \(V\), (8) extends to \(TP M_{u_d}=M_{v_d}TP\) by commutation with \(P\).
Every column \(TP\delta_j\) is \([j]\kappa\), so \(\kappa\ne0\) since \(PV\ne0\) and \(T\) is invertible there.
At \(zj\) the common coefficient is \(\kappa(z)\).
Each \(z\) in its support gives \(v_d(zj)=u_d(j)\) on reduction, because this coefficient can be cancelled in \(k\) and reduction is onto.
One lifts the unit exponent by avoiding the additional primes.
The same \(T\) and every such \(z\) work for every pair at every divisor \(d>1\) of \(b\), since the complete-grid construction is independent of the pair and only its own tail is needed for each use of v26.

Along a cofinal divisibility chain of odd bases, each fixed odd modulus divides every sufficiently late base.
Finiteness of each \(G_m\) permits successive infinite constant subsequences of the reductions.
Every finite list of resulting classes occurs together at a stage, so the reductions agree for every divisibility relation.
Restriction just checked allows any pair on a larger denominator to be tested at order \(m\), even if the larger denominator does not divide the chosen base.
This verifies the simultaneous quantifiers in (2).
For literal compatibility, on the chain one can choose the sign of each next exponent to reduce to the preceding exponent itself.
Reducing these representatives to every divisor is then independent of stage.
Raising the original compatible roots to them preserves primitivity and gives exact power compatibility, with no change to any inverse pair.

### Descent for every fixed base

By (2), if all angular indicators are constant then their root indicators are the same constants.
An incomplete pair thus gives an order \(m\) with nonconstant \(u_m\).
Its stabilizer \(K_0\) is proper by transitivity and contains the class of two by folded doubling invariance.
For **any** odd multiple \(b\) of \(m\) and every sufficiently large \(n\), the pair restricted to \(m\) gives
\[
 v_m(zj)=u_m(j)=v_m(c_mj)
\]
for every support element \(z\), with arguments reduced modulo \(m\).
Thus \(c_m^{-1}z\) acts trivially on \(u_m\).
This comparison with the already fixed \(c_m\) works even at bases and exponents never used in choosing the subsequences.
Column \(j\) is supported over \(c_mjK_0\).
For a coset \(A\), the entire column therefore lies over \(c_m A\) if \(j\bmod m\in A\), and its support misses that fiber otherwise.
This proves the intertwining identity for each coset separately.
These multiplications commute with \(P\).
Using \(g_a=A_{a,2a}\), \(k_a=B_{a,2a}\) and the isometry gives v30 (11) for every \(h=2^i\), \(i\ge2\), with a single threshold for the fixed \(b\).
The subgroup, matching class and roots are fixed throughout.

I checked the descent in v30 from this precise hypothesis.
Summing disjoint cosets above one quotient label introduces no division.
A maximal proper subgroup containing \(K_0\) has prime index \(\ell\) by commutativity.
The least exponents for the component maps give the least conductor \(f\mid m\), since the product map still kills the diagonal sign.
Away from \(\ell\) a contributing component factors through the units modulo \(p\), requiring \(\ell\mid p-1\).
At \(p=\ell\) exponent one is impossible and every last kernel at depth \(a\ge3\) consists of \(p\)-th powers by the displayed binomial congruence, including \(p=a=3\).
Thus that component has exponent two when present.
For \(\ell=2\) it cannot be present.

For \(N=4h\), the signed angular fibers carry the changes at the odd \(j/N\) in the middle half, since \(4\mid h\).
The odd root filter on the corresponding fibers keeps precisely exponents divisible by the lift index.
Pairing \(j,N-j\) accounts for both orientations of the original root and gives the involution in v30 (5).
The complete order-three pair has \(x=B\) and \(c_0=0\), so cancellation of \(B^*\) gives \(W_N(\gamma_N)=\gamma_N\) independently of the desired quotient identities.
This verifies the unconditional mixed-product formula (8) used in (13).

Moving one projection across the restricted pairings leaves one copy of the idempotent.
For \(s\mid\operatorname{rad}(b)\) each fiber over \(D/s\) has \(s\) unit lifts modulo signs.
The two single-factor sums return their lower functions by the odd fiber identities and root compatibility.
All primes of \(b\) still divide \(D/s\).
The first occurrence of a prime \(p\) outside \(f\) removes the multiples \(pj\) with lower label \(\chi_f(p)^{-1}C\), with the same shift of the root label.
Later occurrences give just the inverse dyadic translation.
This gives both products in v30 (17) with no dependence on \(n\) in \(A_N\).

One may now fix \(b\equiv3\bmod8\) divisible by \(m\).
It generates every dyadic group modulo signs, so its powers on the allowed tail cover every coefficient for each fixed \(N\).
The order of \(\gamma_N^*\) in \(\pi=1+[3]\) is \(h/2-1\), since exactly one lift of each lower index is in the middle half.
Its annihilator \((\pi^{h/2+1})\) projects to zero one level down.
Coherence gives v30 (18) at every level from eight without an exchange of limits.
In the inverse limit each \(1+[p]^k\) for \(k>0\) is nonzero by taking \(N>p^k+1\).
The geometric sum for the order of the coordinate permutation therefore gives injectivity of each auxiliary factor even at order two.
This proves all labels in (12), with common shift \(\chi(c_f)\) by reduction of \(c_m\).

### Numerical threshold and converse

At \(N=16384\) every odd \(d\le4095\) has \(4d\le N\).
Strict sampling detects all cuts, and the odd Fourier calculation of v25 identifies the root space with \([d]V_{d,N}\) injectively.
The matched divisor columns have dimension \(\tau(d)-1\), so rank \(2r_d-\tau(d)+1\) leaves only complete pairs in the intersection.
I inspected J211 and ran `python -B mathematics/computations/programs/Yin_J_G0211/verify.py` from the repository root.
Multiplication by \(B^*\) preserves rank, and reflection of the first column followed by the common shift \([(3d)^{-1}]\) gives the second.
The bit reversal with one rotation negates indices, the strict prefix inequalities count odd samples, and the reduced denominators include all nonunit labels.
Distinct leading pivots preserve the span in both orders of binary elimination.
All 2048 tests passed with rank sum 37332, maximum 335 at 4095 and the row digest recorded in J211.
Only the lower cutoff on \(f\) uses this computation.

Every quotient fiber is nonempty and proper, and triviality on the class of two gives stability of the labeled sets under both required permutations.
Thus (12) gives an incomplete pair at \(f\), forcing \(f>4095\).
Conversely, any one pair from (3) has nonconstant angular indicator and satisfies (1) on the required tail.
Keeping the same sets at \(d\) preserves the equation and that nonconstant indicator at \(f\).
For such a quotient (2) also forces the given common shift by evaluating at any member of a fiber.
The equivalence neither produces an example nor excludes all unbounded conductors.

### Source completeness and limits for the original problem

I checked the cited published pages of Sin80, Fri82 and DDK19 on rendered originals, including the interpretation of \(g''\), the two fields in Theorem 5.4, the layer indices and the narrow class number argument.
I accept those inputs with the 2-primary qualification above.
For the remaining established inputs I used the cited source inspections at their recorded depths.
The inertia order uses the residue surjection and degree sum in the Galois number field with finite residue fields.
The two class fields use trivial finite modulus with respectively all real places marked and no real places present.
The coprime unit coordinates follow by the explicit residue idempotents of v30, and squaring is arithmetic Frobenius on the finite binary splitting fields.
In the earlier dyadic argument the translated cyclotomic polynomial is monic Eisenstein.
The norm-\(-1\) orbit has odd signature sum, hence its translates form a basis.
The odd local norm tests lift at a nonzero coordinate, and the dyadic square test at one has depth at least three against derivative valuation one.
The quadratic product formula recovers the real signs for global units at the unique dyadic place.
The two classes \(\pm1\bmod4\) in the squaring kernel modulo eight give \(2^{D_N+1}\) unit square classes.
The least positive depth of a nonidentity norm in \(1+4\mathbb Z_2\) is attained since \(5^{D_N}\) is a norm.
Such a norm survives modulo signed squares, leaving at most \(2^{D_N}\) classes of norm a sign, attained by the orbit.
This is the local input for the cumulative sign calculation.
The separate binomial coefficient issue recorded in R1863 does not enter the isometry.
I found no missing source support for these uses.
I did not audit the complete proofs of the external theorems or perform proof-assistant verification.

For the reciprocal application of degree \(2g\), keeping all rational coordinates of \(Q_1(t_N)\) with \(D_N=N/4>g\) retains rank \(g\) by the degree of \(t_N\) and the triangular trace substitution.
The classification in v31 gives neither recovery from the signatures alone nor a uniform lower bound for the cost of the ideals.
The exact negation of v11 (6) requires for every \(\varepsilon>0\) fixed \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) throughout a dyadic tail.
These data may depend on \(\varepsilon\) and must retain the support, joint prime budget, all projected signs and separation.
A smaller upper limit gives the tail condition, and using the tail condition at \(\varepsilon/2\) gives the strict upper-limit inequality at \(\varepsilon\).
Even this failure of the sufficient estimate would supply no integer polynomial realization by itself.
This finding decides no Claim or Task and establishes neither alternative of the unrestricted total logarithmic Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v31 working file](../../claims/Yin_C_G0933_v31.md) | Whole fixed revision identified above, including the introductory assertions and excluding any later decision. |
| [Finding](#finding) | [C933 v31 theorem](../../claims/Yin_C_G0933_v31.md#statement) | Both indicators, arbitrary nonminimal odd grids, the tail hypothesis (1), completeness, the simultaneous quantifiers in (2) and literal compatible roots. |
| [Finding](#finding) | [C933 v31 consequence](../../claims/Yin_C_G0933_v31.md#alternative) | Both directions at the specified denominator, the common quotient shift, all classes and levels in (3), least conductor, prime conditions and cutoff. |
| [Finding](#finding) | [C933 v31 projections](../../claims/Yin_C_G0933_v31.md#space) | Kernels, nonzero image, restricted form, translations, sign invariance and every identity in (4). |
| [Finding](#finding) | [C933 v31 spanning and invertibility](../../claims/Yin_C_G0933_v31.md#span) | Extension of v28 to unequal prime exponents, scalar extension, fixed-base threshold, order growth and both conclusions of (5). |
| [Finding](#finding) | [C933 v31 bilinear projection](../../claims/Yin_C_G0933_v31.md#project) | Full inverse images, independent translations, nonunit removal, commuting multiplications, (6) and the separate complete grid. |
| [Finding](#finding) | [C933 v31 linear map](../../claims/Yin_C_G0933_v31.md#isometry) | Two bases, all remaining images, uniqueness, equivariance, removal of the second factor operator and (7)–(8). |
| [Finding](#finding) | [C933 v31 common multipliers](../../claims/Yin_C_G0933_v31.md#support) | Nonzero column, cancellation at every support entry, all pairs, divisor restriction, diagonal choices and compatible lifts of signs. |
| [Finding](#finding) | [C933 v31 prime quotient](../../claims/Yin_C_G0933_v31.md#cosets) | Proper stabilizer, every fixed base and its entire exponent tail, all cosets and powers, v30 descent, reduction of the shift and converse. |
| [Finding](#finding) | [C933 v31 limitations](../../claims/Yin_C_G0933_v31.md#scope) | Actual inputs and attribution, role of the finite computation, remaining existence question and arithmetic limits. |
| [Finding](#finding) | [C933 v28 projected signatures](../../claims/Yin_C_G0933_v28.md#statement) | Binary sine differences, inverse action convention and the scope of the equal-exponent lemma. |
| [Finding](#finding) | [C933 v28 kernel calculation](../../claims/Yin_C_G0933_v28.md#proof) | Kernel representatives, direct product modulo signs and nonzero projected rank. |
| [Finding](#finding) | [C933 v28 circular groups](../../claims/Yin_C_G0933_v28.md#circular) | All norm generators, exact orders, intersections, prime steps and positive units at arbitrary odd conductor. |
| [Finding](#finding) | [C933 v28 signature calculation](../../claims/Yin_C_G0933_v28.md#comparison) | Unit ratios, proper divisors, integral augmentation, both inclusions and the single-prime case. |
| [Finding](#finding) | [C933 v28 real index](../../claims/Yin_C_G0933_v28.md#index) | Parity, inertia, conductor, degrees and both lattice cases in (6)–(7) with individual prime exponents. |
| [Finding](#finding) | [C933 v28 class numbers](../../claims/Yin_C_G0933_v28.md#deficiency) | All tuples of layer indices, narrow versus ordinary classes, the 2-primary qualification and the projected bound (9). |
| [Finding](#finding) | [C933 v28 binary quotient](../../claims/Yin_C_G0933_v28.md#growth) | Odd cyclic subgroup, kernel sums, faithful eigencharacters and the growing Frobenius orbit. |
| [Finding](#finding) | [C933 v28 external scope](../../claims/Yin_C_G0933_v28.md#inputs) | Exact source passages and boundaries for the extension, with fixed prime set. |
| [Finding](#finding) | [C933 v28 selection](../../claims/Yin_C_G0933_v28.md#decision-projected-sine-span) | Prior assessment and R1874 for the original statement only. |
| [Finding](#finding) | [C933 v29 pairs](../../claims/Yin_C_G0933_v29.md#statement) | Binary invariant labels, sign representatives, transform and the restriction clause of part 1 only. |
| [Finding](#finding) | [C933 v29 linear operations](../../claims/Yin_C_G0933_v29.md#linear) | Common tails, embedding at a multiple and simultaneous odd pushforward for binary pairs. |
| [Finding](#finding) | [C933 v29 restriction argument](../../claims/Yin_C_G0933_v29.md#restriction) | Direct check of (3), both orientations, projection and series cancellation, Fourier partners, zero fiber and restriction to every divisor. |
| [Finding](#finding) | [C933 v29 selection](../../claims/Yin_C_G0933_v29.md#decision-primitive-character-alternatives) | Subsequent selection of the same restriction argument and R1876, checked after the direct review. |
| [Finding](#finding) | [C933 v30 definitions](../../claims/Yin_C_G0933_v30.md#statement) | Transform, discrepancies, odd lifts and the dyadic parameters used in the descent. |
| [Finding](#finding) | [C933 v30 angular fibers](../../claims/Yin_C_G0933_v30.md#proof) | Odd lifts of complete pairs and both angular counts in (3). |
| [Finding](#finding) | [C933 v30 root fibers](../../claims/Yin_C_G0933_v30.md#roots) | Odd exponent filter, inverse orientation, square term and mixed coefficient in (4)–(6). |
| [Finding](#finding) | [C933 v30 fixed vector](../../claims/Yin_C_G0933_v30.md#fixed) | Order three, cancellation of the unit, unconditional (8), cyclic truncation and the order in (10). |
| [Finding](#finding) | [C933 v30 odd projections](../../claims/Yin_C_G0933_v30.md#descent) | Literal compatible roots, bases, kernel operators, translations and coset preimages. |
| [Finding](#finding) | [C933 v30 hypothesis](../../claims/Yin_C_G0933_v30.md#projected) | Equation (11) for each odd multiple, every sufficiently large exponent, every coset and every allowed dyadic multiplier with fixed data. |
| [Finding](#finding) | [C933 v30 Theorem 2](../../claims/Yin_C_G0933_v30.md#quotient) | Maximal subgroup, least conductor, all labels and levels of (12), restrictions and numerical bound. |
| [Finding](#finding) | [C933 v30 local factors](../../claims/Yin_C_G0933_v30.md#conductor) | Chinese remaindering, primitivity, action of signs and two, and both prime-exponent cases. |
| [Finding](#finding) | [C933 v30 projection expansion](../../claims/Yin_C_G0933_v30.md#fibers) | Union of cosets, kernel products, restricted adjoints, fiber sums and (13)–(14). |
| [Finding](#finding) | [C933 v30 primitive correction](../../claims/Yin_C_G0933_v30.md#auxiliary) | First and repeated prime factors, inverse label shift and the two products in (15)–(17). |
| [Finding](#finding) | [C933 v30 inverse limit](../../claims/Yin_C_G0933_v30.md#cancellation) | Fixed generating base, all coefficients, lower-level vanishing, injectivity in (18), incompleteness and finite exclusion. |
| [Finding](#finding) | [C933 v30 input scope](../../claims/Yin_C_G0933_v30.md#scope) | Source and computation boundaries and the conditional nature of the descent. |
| [Finding](#finding) | [C933 v30 selection](../../claims/Yin_C_G0933_v30.md#decision-recover-from-lifts) | Selected descent and scope of R1875 before supplying the hypothesis. |
| [Finding](#finding) | [C933 v26 four multipliers](../../claims/Yin_C_G0933_v26.md#statement) | Identity (1), individual unit choices in (2), test functions and one summand per inverse pair. |
| [Finding](#finding) | [C933 v26 lifts](../../claims/Yin_C_G0933_v26.md#extensions) | Full preimages for every odd index and the enlarged unit domain. |
| [Finding](#finding) | [C933 v26 auxiliary arrays](../../claims/Yin_C_G0933_v26.md#arrays) | All odd residues modulo signs, including nonunits, and unrestricted auxiliary indices. |
| [Finding](#finding) | [C933 v26 products](../../claims/Yin_C_G0933_v26.md#products) | Translation directions, regular rational filters and projection of the two kinds of arrays. |
| [Finding](#finding) | [C933 v26 periodic error](../../claims/Yin_C_G0933_v26.md#periodic) | Geometric comparison and strict floor counts at congruent levels. |
| [Finding](#finding) | [C933 v26 separate residues](../../claims/Yin_C_G0933_v26.md#separation) | Matching dyadic levels, period, exchange of the two lifts and free residues in (8). |
| [Finding](#finding) | [C933 v26 comparison](../../claims/Yin_C_G0933_v26.md#bilinear) | Two residual choices, independent floor shifts and both Frobenius changes in (10). |
| [Finding](#finding) | [C933 v26 pullback proof](../../claims/Yin_C_G0933_v26.md#preimages) | Odd root fibers, angular endpoint value, stability and opposite translations before transformation. |
| [Finding](#finding) | [C933 v26 scope](../../claims/Yin_C_G0933_v26.md#scope) | Use of the forward implication and distinction from the cost question. |
| [Finding](#finding) | [C933 v26 selection](../../claims/Yin_C_G0933_v26.md#decision-four-independent-multipliers) | Selected identity, extensions and independent review R1872. |
| [Finding](#finding) | [C933 v25 dyadic algebra](../../claims/Yin_C_G0933_v25.md#statement) | Representatives, coefficient convention, unit and transform. |
| [Finding](#finding) | [C933 v25 grids](../../claims/Yin_C_G0933_v25.md#spaces) | Both stable sets, exact orders, nonunits and completeness. |
| [Finding](#finding) | [C933 v25 rank test](../../claims/Yin_C_G0933_v25.md#test) | Intersection and target rank at an adequately sampled level. |
| [Finding](#finding) | [C933 v25 finite range](../../claims/Yin_C_G0933_v25.md#range) | Every odd denominator through 4095 at 16384 and the implication for tails. |
| [Finding](#finding) | [C933 v25 sampling](../../claims/Yin_C_G0933_v25.md#proof) | Sample spacing and endpoints for recovery of orbit columns. |
| [Finding](#finding) | [C933 v25 Fourier formula](../../claims/Yin_C_G0933_v25.md#fourier) | Both inversions, the constant term and identification of the root space in (4). |
| [Finding](#finding) | [C933 v25 complete pairs](../../claims/Yin_C_G0933_v25.md#complete) | Cumulative floor signs and subtraction over divisors. |
| [Finding](#finding) | [C933 v25 coherence](../../claims/Yin_C_G0933_v25.md#projection) | Reduction of group coefficients, both arrays and the unit multiplier. |
| [Finding](#finding) | [C933 v25 intersection](../../claims/Yin_C_G0933_v25.md#criterion) | Dimension and uniqueness of both sets at maximal rank. |
| [Finding](#finding) | [C933 v25 rank computation](../../claims/Yin_C_G0933_v25.md#matrix) | Unit change of basis, reflection, common shift and ranges in J211. |
| [Finding](#finding) | [C933 v25 selection](../../claims/Yin_C_G0933_v25.md#decision-odd-grid-rank-test) | Use of the criterion, J211 and R1871 for the cutoff. |
| [Finding](#finding) | [C933 v24 prefixes](../../claims/Yin_C_G0933_v24.md#correspondence) | Projection by the two upper tests for one cut, with folded doubling and no ties. |
| [Finding](#finding) | [C933 v24 selection](../../claims/Yin_C_G0933_v24.md#decision-exact-odd-denominators) | R1870 at the prefix projection only. |
| [Finding](#finding) | [C933 v22 arrays](../../claims/Yin_C_G0933_v22.md#statement) | Sign pairs and root and angular actions with multiplicities taken modulo two. |
| [Finding](#finding) | [C933 v22 odd primes](../../claims/Yin_C_G0933_v22.md#pushforward) | Preservation of a tail, including noncoprime primes and finite iteration. |
| [Finding](#finding) | [C933 v22 pairing](../../claims/Yin_C_G0933_v22.md#proof) | All positive odd test indices and the degree bit. |
| [Finding](#finding) | [C933 v22 order calculation](../../claims/Yin_C_G0933_v22.md#lifts) | Valuation of odd prime powers, all required congruences and order at three. |
| [Finding](#finding) | [C933 v22 geometric filter](../../claims/Yin_C_G0933_v22.md#residues) | Omitted products, root fibers and the subtraction at two indices. |
| [Finding](#finding) | [C933 v22 Laurent calculation](../../claims/Yin_C_G0933_v22.md#poles) | Regular difference, constant terms modulo the fixed period and zero images. |
| [Finding](#finding) | [C933 v22 prefix averages](../../claims/Yin_C_G0933_v22.md#angles) | Strict counts, cosine product, reflected endpoints and the common period. |
| [Finding](#finding) | [C933 v22 recovery](../../claims/Yin_C_G0933_v22.md#translates) | Bounded loss in the cyclic algebra, coherent projections and vanishing at each fixed level. |
| [Finding](#finding) | [C933 v22 selection](../../claims/Yin_C_G0933_v22.md#decision-odd-prime-pushforward) | R1869 for arbitrary odd prime pushforward and the valuation formula. |
| [Finding](#finding) | [C933 v19 complete grid](../../claims/Yin_C_G0933_v19.md#proof) | Degree correction and cumulative formula for every odd index, even beyond the degree cutoff. |
| [Finding](#finding) | [C933 v19 floor products](../../claims/Yin_C_G0933_v19.md#translates) | Remainder formula for positive odd factors and the direction of translation. |
| [Finding](#finding) | [C933 v19 gap transform](../../claims/Yin_C_G0933_v19.md#orbits) | Reflection, substitution, root filter in (12), regularity and cancellation at one. |
| [Finding](#finding) | [C933 v19 selection](../../claims/Yin_C_G0933_v19.md#decision-frobenius-stable-angular-cuts) | R1865 for the cumulative pairing and gap identity. |
| [Finding](#finding) | [C933 v17 isometry](../../claims/Yin_C_G0933_v17.md#pairing) | Coefficient orientation, starred unit in (3), scope of (4) and odd root sums. |
| [Finding](#finding) | [C933 v17 selection](../../claims/Yin_C_G0933_v17.md#decision-rational-jump-labels) | Isometry in R1863 and limits of its separate source qualification. |
| [Finding](#finding) | [C933 v12 conventions](../../claims/Yin_C_G0933_v12.md#statement) | Fields, basis, degree and sign conventions. |
| [Finding](#finding) | [C933 v12 algebras](../../claims/Yin_C_G0933_v12.md#transform) | Two coefficient rings, transform (A), root array (1) and projection conventions. |
| [Finding](#finding) | [C933 v12 unit](../../claims/Yin_C_G0933_v12.md#coefficients) | Odd derivative, reflection, excluded residue modulo three and augmentation. |
| [Finding](#finding) | [C933 v12 local units](../../claims/Yin_C_G0933_v12.md#local) | Product formula, signed norm classes and finite count used for cumulative units. |
| [Finding](#finding) | [C933 v12 fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Fixed-root identity and signed norm recursion (9) for the cumulative polynomial. |
| [Finding](#finding) | [C933 v12 coefficient recovery](../../claims/Yin_C_G0933_v12.md#proof) | Exponent pairing one level up, relative norm sign and orientation in (A). |
| [Finding](#finding) | [C933 v12 cumulative signs](../../claims/Yin_C_G0933_v12.md#complete) | Integral cyclotomic products, unit property and formal extension to arbitrary odd indices. |
| [Finding](#finding) | [C933 v12 projections](../../claims/Yin_C_G0933_v12.md#projection) | Reduction of additive and group arrays and their unit quotients. |
| [Finding](#finding) | [C933 v12 selection](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | R1858 for the transform and cumulative calculation only. |
| [Finding](#finding) | [C933 v9 dyadic setting](../../claims/Yin_C_G0933_v9.md#statement) | Field degree, embeddings and signature matrix. |
| [Finding](#finding) | [C933 v9 generator](../../claims/Yin_C_G0933_v9.md#proof) | Trace degree, relative and absolute unit norms, powers of three and the truncated ring. |
| [Finding](#finding) | [C933 v9 odd norms](../../claims/Yin_C_G0933_v9.md#symbols) | Unit norm test and local symbol convention for the sign recovery. |
| [Finding](#finding) | [C933 v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | R1848 on the field, generator and norm arguments. |
| [Finding](#finding) | [C933 v11 normalization](../../claims/Yin_C_G0933_v11.md#statement) | Trace degree, ideal norms and parity projections. |
| [Finding](#finding) | [C933 v11 fixed data](../../claims/Yin_C_G0933_v11.md#signs) | Common residue polynomial and initial step function with its recursion. |
| [Finding](#finding) | [C933 v11 admissible sequences](../../claims/Yin_C_G0933_v11.md#chains) | Support, prime budget, all projected signs, separation and the fixed-polynomial direction. |
| [Finding](#finding) | [C933 v11 conditional estimate](../../claims/Yin_C_G0933_v11.md#criterion) | Uniform limsup quantifiers of (6) and its role as a sufficient condition. |
| [Finding](#finding) | [C933 v11 negation](../../claims/Yin_C_G0933_v11.md#implications) | One dyadic tail per threshold with fixed data and the half-threshold converse. |
| [Finding](#finding) | [C933 v11 original value](../../claims/Yin_C_G0933_v11.md#scope) | Recovery from the full trace observation when the dyadic degree exceeds the trace degree. |
| [Finding](#finding) | [C933 v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Scope of R1855 and distinction between the transfer and the open estimate. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original degree and reciprocal hypotheses of the observation requirement. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Free coefficient space and all coordinates of a field value. |
| [Finding](#finding) | [C910 v16 rank calculation](../../claims/Yin_C_G0910_v16.md#rank) | Triangular trace substitution and saturation by one full primitive orbit. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | R1668 on the observation and rank calculation. |
| [Finding](#finding) | [J211](../../computations/programs/Yin_J_G0211/readme.md) | Whole README matched to R1871 and compared with the current verifier. |
| [Finding](#finding) | [J211 question](../../computations/programs/Yin_J_G0211/readme.md#statement) | Binary ranks on the full odd range including nonunit labels. |
| [Finding](#finding) | [J211 inputs](../../computations/programs/Yin_J_G0211/readme.md#program) | Self-contained integer parameters and native code. |
| [Finding](#finding) | [J211 execution](../../computations/programs/Yin_J_G0211/readme.md#run) | Repository-root command using only standard output. |
| [Finding](#finding) | [J211 columns](../../computations/programs/Yin_J_G0211/readme.md#columns) | Cyclic coordinates, prefix lengths, reflection and common shift. |
| [Finding](#finding) | [J211 coverage](../../computations/programs/Yin_J_G0211/readme.md#checks) | Orbit traversal, basis and both exact elimination orders. |
| [Finding](#finding) | [J211 result](../../computations/programs/Yin_J_G0211/readme.md#outcome) | All 2048 equalities, totals, maximum and row digest at the specified level. |
| [Finding](#finding) | [J211 verifier](../../computations/programs/Yin_J_G0211/verify.py) | Inspected and executed the complete 149-line program at the digest in R1871. |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | Published editions of Sin80, Fri82 and DDK19 and keys of the supporting source records. |
| [Finding](#finding) | [Sin80](../../literature/pdf/Sin80.pdf) | Published article identity on PDF p. 2 and selected pages below. |
| [Finding](#finding) | [Sin80 notation](../../literature/pdf/Sin80.pdf#page=4) | Printed pp. 183–187, inertia, intersections (1.5), conjugation, ordinary class number and lattice index convention. |
| [Finding](#finding) | [Sin80 circular numbers](../../literature/pdf/Sin80.pdf#page=22) | Section 4, pp. 201–202, unrestricted norm generators and units. |
| [Finding](#finding) | [Sin80 conductor factors](../../literature/pdf/Sin80.pdf#page=25) | Page 204, highest power of each prime separately. |
| [Finding](#finding) | [Sin80 Theorem 4.1](../../literature/pdf/Sin80.pdf#page=28) | Pages 207–208, real case and the index before taking square roots. |
| [Finding](#finding) | [Sin80 corollary](../../literature/pdf/Sin80.pdf#page=30) | Page 209, real square-root subgroup, positive group, exponent and index formula. |
| [Finding](#finding) | [Sin80 lattice](../../literature/pdf/Sin80.pdf#page=31) | Section 5, pp. 209–210, radical of conductor and inertia products. |
| [Finding](#finding) | [Sin80 Theorem 5.4](../../literature/pdf/Sin80.pdf#page=43) | Pages 222–225, full and primed fields, proper products and the two cases for the primed index. |
| [Finding](#finding) | [Fri82](../../literature/pdf/Fri82.pdf) | Published article identity on PDF p. 2. |
| [Finding](#finding) | [Fri82 Theorem (A)](../../literature/pdf/Fri82.pdf#page=2) | Section I, pp. 425–426, basic towers, all nonnegative tuples and a prime outside the fixed set. |
| [Finding](#finding) | [DDK19 edition](../literature/DDK19/readme.md) | Issue identity and correspondence of file and print pages. |
| [Finding](#finding) | [DDK19 convention](../literature/DDK19/Yin_U001.md#sine-signatures) | Bit convention and the odd prime-power sine comparison only. |
| [Finding](#finding) | [DDK19 signatures](../../literature/pdf/DDK19.pdf#page=3) | Printed pp. 285–288, published identity, deficiency and odd prime-power formulas (2)–(3). |
| [Finding](#finding) | [DDK19 Theorem 8](../../literature/pdf/DDK19.pdf#page=10) | Section 6, p. 293, full units and independent exponents in part (b) with base parameter one. |
| [Finding](#finding) | [DDK19 strict classes](../../literature/pdf/DDK19.pdf#page=11) | Page 294, divisibility and sign deficiency, using the boundedness argument only for the 2-primary part. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8 on inertia, residue automorphisms, local degrees and normalized valuations. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1, pp. 3–4, monic Eisenstein hypotheses for the translated polynomials. |
| [Finding](#finding) | [Mil96 ordinary class field](../literature/Mil96/Yin_U001.md#mil96-u001) | Version 4.03, V §3, class field of modulus one over the totally imaginary field. |
| [Finding](#finding) | [Mil96 narrow class field](../literature/Mil96/Yin_U003.md#mil96-u003) | Version 4.03, V §§1 and 3, degree for trivial finite modulus and every real place marked. |
| [Finding](#finding) | [Mil96 symbols](../literature/Mil96/Yin_U002.md#mil96-u002) | Version 4.03, III Theorem 4.4 and Remark 4.8 and V Example 5.4 for quadratic norms and reciprocity. |
| [Finding](#finding) | [Con26e](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1, p. 18, strict Hensel condition at two and simple roots at odd places. |
| [Finding](#finding) | [Hun74 decomposition](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.11, p. 224, coprime module decomposition with the unit coordinates verified in v30. |
| [Finding](#finding) | [Hun74 Frobenius](../literature/Hun74/Yin_U006.md#hun74-u006) | V §5, pp. 279–281, squaring in finite extensions over the binary field. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–8, cyclotomic factorization, integrality, degrees, power basis and value at one. |
| [Finding](#finding) | [PM26 edition](../literature/PM26/readme.md#edition) | Identification of the comparison in R1869 only. |
| [Finding](#finding) | [PM26 local depth](../../literature/pdf/PM26.pdf#page=11) | Attribution through R1869, proof of Lemma 2.4 at depth strictly greater than \(1/(p-1)\). |
| [Finding](#finding) | [PM26 exponent split](../../literature/pdf/PM26.pdf#page=41) | Attribution through R1869 for the split into a power of \(p\) and a factor prime to \(p\) only. |
| [Finding](#finding) | [R1876](Yin_R_G1876_v1.md#finding) | Consulted after the direct v29 check, only for the same binary restriction, Fourier formula and partner operations. |
| [Finding](#finding) | [R1875](Yin_R_G1875_v1.md#finding) | Conditional descent of v30, its mixed pairing, all-base hypothesis, inverse limit and prime restrictions. |
| [Finding](#finding) | [R1874](Yin_R_G1874_v1.md#finding) | Original v28 proof and source conditions, with the unequal exponents checked here. |
| [Finding](#finding) | [R1872](Yin_R_G1872_v1.md#finding) | Four independent unit choices and all full inverse images in v26. |
| [Finding](#finding) | [R1871](Yin_R_G1871_v1.md#finding) | Fixed-grid equivalence, both J211 inputs and the prior separate calculation in angular order. |
| [Finding](#finding) | [R1870](Yin_R_G1870_v1.md#finding) | Single-cut projection and folded doubling in v24. |
| [Finding](#finding) | [R1869](Yin_R_G1869_v1.md#finding) | Unrestricted odd prime pushforward in v22, including common factors with the grid and the local valuation formula. |
| [Finding](#finding) | [R1865](Yin_R_G1865_v1.md#finding) | Cumulative signs at unrestricted odd indices, product translation and gap identity (12) in v19. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | Isometry in v17 and limits of the separate source issue. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Unit and norm calculation, coefficient orientation, cumulative formula and reduction in v12. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Admissibility, conditional transfer and logical negation of the estimate in v11. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Trace degree, sign basis, odd local units and cyclic generator in v9. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Full rational observation and exact trace rank in C910 v16. |
| [Finding](#finding) | [R1869 source comparisons](Yin_R_G1869_v1.md#dependency-and-source-checks) | PM26 pp. 11 and 41 and Nat26 DLMF (4.21.35) for attribution of calculations proved directly in v22. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, original polynomial scope and completion boundary. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the common contract. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, without a completion finding. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 observation requirement and general-order classification as context. |
| [Finding](#finding) | [Multiplier question](../../strategies/Yin_S_G0020.md#multipliers) | Context for the coset criterion and the separate arithmetic cost. |
