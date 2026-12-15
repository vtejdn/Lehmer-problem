---
author: Yin
---

# Odd prime pushforwards of dyadic signatures and equality of prime supports

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T12:23 UTC I found the [pushforward theorem of C933 v22](../../claims/Yin_C_G0933_v22.md#pushforward) supported in full.
The tail identity (1) implies (2) for every odd prime, including three and every prime dividing either or both of \(d,H\).
The proof supports finite iteration, recovery of each indexing set and \(\operatorname{rad}(H)=\operatorname{rad}(d)\).
I found no blocking mathematical defect.
The polynomial application uses the stated fixed angular conclusion of v19.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or author defense.
I received the fixed locator, digest and requested checks and verified SHA-256 **E243D5130854891B014A0FAC17ADBD32314DEA94A356EE3FA3042446D10174C7** before inspecting the claim.
This review covers all 26,959 working bytes, lines 1–460 before any assessment append.
I read the applicable rules and Task context, examined the statement and argument, followed the mathematical inputs and checked the source interfaces.
I formed my first findings before reading the dependency verdicts.
I then compared the decisions, findings and bindings with the versions used and checked the further source comparisons below.
I found no local `mathematics/erratum.md`.
This is a mathematical review by an agent, without proof-assistant verification or a Claim or Task decision.

### Input sets and the pairing

The roots lie in a finite extension of \(\mathbb F_2\), so their orders are odd and powering by a dyadic \(N\) never takes a nonidentity root to one.
Frobenius permutes the terms and fixes the sum.
Inverting \(\delta\) replaces its exponent \(b\) by \(N-b\) after clearing the denominator.
Thus the root array can be evaluated on either representative of a sign pair.
The cut array uses the angular half before extension by reflection.
Each symmetry acts bijectively on the fibers over corresponding images, since it permutes the finite domain and commutes with the image map.
Folding preserves odd denominators for nonzero images and excludes the half-integer case.
Parity of fiber sizes composes, and the deleted identity and zero cannot return to nontrivial images.

I checked the normalization of \(W_N\) through v12 and v17.
The logarithmic derivative followed by \(Z\,d/dZ\) retains the odd powers, with multiplicities counted modulo two.
The excluded residue in the coefficients of \(B\) is \(-N\bmod3\).
The augmentation is one, and at \([3b]\) the coefficient for angular \(b\) is one exactly when \(3b<N\).
Consequently \([3^{-1}]B(x/B)^*\) reads the complemented sign row at the products of indices as required by v12 (A).
The multiplier of \(x^*\) times its involute is one, and the identity coefficient of \(xy^*\) counts each pair once.
This proves the isometry in the specified coordinates.

For the cumulative trace product the reciprocal polynomial reduces to the geometric sum with all nonidentity \(t\)-th roots simple.
The fixed lift is a unit at the dyadic trace and the sine quotient gives the floor sign.
The fixed-unit calculation in v12 extends to arbitrary degree without the comparison of general lifts.
Thus v19 gives \(W_N(Y_{t,N})=G_{t,N}\) with the degree bit \(\delta_t\) for **every** positive odd \(t\), including the two zero arrays at \(t=1\).
The restricted floor formula in v17 (4) alone would not suffice.
Reflection preserves the floor bit since opposite floors sum to \(t-1\).
Equation (1) therefore gives \(P_R=Q_E\) for all test indices on the same conductor tail.

### Lifts, fibers and poles

For odd \(p\) and depth \(s\ge1\), the linear term in the binomial expansion of \((1+p^s c)^p-1\) with \(p\nmid c\) has valuation \(s+1\).
The other nonconstant terms have valuation at least \(\min(1+2s,ps)>s+1\).
An exponent prime to \(p\) leaves the depth unchanged.
Since \(e_p\mid p-1\), the order modulo \(p^{b_p}\) is \(e_p p^{b_p-h_p}\) in the chosen range.
For \(p\ne3\), \(2\cdot3^{m-1}\) adds no \(p\)-factor to \(L\).
For \(p=3\) the entire index is \(3^{n+m}\), with \(e_3=2,\ h_3=1\) and \(b_3=n+m\).
The strict choice of \(n\) gives \(v_p(L)=b_p-h_p\) in both cases, even with the \(L_0\) constraint.
Hence \(2^L=1+ca\) with \(p\nmid c\).
Modulo \(pa\) the quadratic and higher terms vanish since \(p\mid a\).
The congruence \(jKc\equiv4i\bmod p\) permits arbitrarily large \(j\) for each lift, with the congruence modulo \(M\) preserved and the factor four automatic.
The choices of upper conductors may depend on \(K,m,i\).

In (4) the representatives congruent to one modulo four meet each sign pair once.
The geometric sum has ratio \(X^4\), and at \(X=1\) the original sum is \(N/4=0\) in the field.
This justifies the omission before any division by \(1+X\).
The root filter retains multiples of \(t\) with coefficient one.
For \(F\) their quotients are \(1\) or \(3\bmod4\) according to \(t\bmod4\), giving the two exponents in (5).
The common roots in \(\mu_a\) have identical omissions and coefficients at all lifts by (3), so odd \(p\) leaves one copy cancelled by the lower pairing.

For each remaining \(\nu\), \(\nu^{4a}\) generates \(\mu_p\), and the sum of the \(s\)-terms is \(s(\lambda^K)\) for \(\lambda=\nu^p\).
The full fiber is a coset of \(\mu_p\) because \(\lambda^{a/p}=\nu^a\ne1\).
The \(p\)-adic valuations of the orders of \(\nu,\lambda\) are \(b_p+1,b_p\), both above \(v_p(d)\).
This excludes both possible product poles in (6) and \(\lambda^K=1\) is impossible.
The second filter acts on the whole fiber.

For \(\alpha\in\mu_d\), its order divides \(a\) exactly when it divides \(a/p\) in this range.
The difference of the two filtered rational functions is regular at \(Z=1\) by its finite sum over \(\Lambda\).
Thus the constant Laurent coefficients can be added even in the simultaneous pole case, including \(\alpha=1\).
At a pole, extracting degree four after removing \(u^{-4}\) uses only \((1+u)^k\bmod u^6\), since \(D_k(0)=1\).
The identity \((1+u)^8=1+u^8\) in characteristic two makes this depend only on \(k\bmod8\) for either sign of \(k\).
The regular cases use just the sign and the exponent modulo the order of \(\alpha\).

For \(\epsilon_p=-1\) simultaneous inversion preserves both sets in the remaining double sum and changes \(s(\lambda^K)\) by one.
That extra sum and all terms independent of \(s(\lambda^K)\) are covered by the same \(C_\alpha\) calculation.
Roots mapping to one cancel in distinct inverse pairs before any \(s(1)\) could occur.
Other images reduce with their exact parities.
The two lower pairings have identical exclusions on \(\mu_{a/p}\), leaving precisely the regular difference over \(\Lambda\) in (7).

### Prefix endpoints and the common period

Neither \(N\theta\) nor \(jN/t\) can be an odd integer.
The last difference in the count for (8) vanishes when \(j=t\theta\), so keeping that index handles the integral case exactly.
The first term uses only \(t\bmod4H\) and \(R_0(K\theta)\bmod2\), since \(4H\mid N_i-K\).
In the other terms, \(p\mid j\) gives one copy of \(R_0((j/p)K/a)\) after summation.
The range ends at \(\lfloor a\theta\rfloor\) in the divided index, so these terms cancel the lower prefix.
For \(p\nmid j\) the shifts permute \(4i/p\bmod4\).
The doubled cosine product equals \(2\cos(\pi py/2)\) because squaring permutes the complex \(p\)-th roots and their product is one.
Here \(py=jK/a\) cannot be odd, excluding zeros in every factor.
Taking signs gives (9).
Restoring all indices and removing the multiples of \(p\) now gives the two different denominators \(a,a/p\) in (10).

The sequence \(R_0(jK/t)\bmod2\) is even in \(j\), has period \(t\) and vanishes on the zero class.
Since \(t\) is odd, opposite nonzero classes cancel over each full period.
For fractional part \(u>1/2\) and \(v=1-u\) the reflected range ends at \(\lceil tv\rceil-1\).
The difference from the folded prefix is exactly the endpoint bit \(R_0(Kv)\) when \(tv\) is integral.
A zero image contributes zero and a half image is impossible.
The tie indicator depends only on \(t\bmod H\), even if multiplying by \(p\) shortened the denominator.
Thus repeated folded images cancel after accounting for periodic terms, giving (11).

In both calculations one may take \(T\) to be the order of three modulo \(8M/3^{v_3(M)}\).
Indeed the three indices \(pa,a,a/p\) are fixed multiples of \(3^m\) and are zero modulo \(3^{v_3(M)}\) once \(m\ge v_3(M)\).
Their residues modulo \(8M\) then repeat with this common period.
All remaining factors in the errors are fixed at the chosen \(K\).
In particular no choice of the lifts and no value of \(K\) enlarges the required period.

### Recovery and prime supports

The odd product rule for the floors and \(\delta_{pv}=\delta_p+\delta_v\) give the translate by \([v]^{-1}\), with \(v=a/p\).
For each fixed \(K\) the tail of \([p]^{1-n}[3]^{-m}\) runs through every group element because \(3\) generates the quotient by signs.
This remains true for \(p=3\).
Subtracting at distance \(T\) tests every translate of (12), so every coefficient of \(\Delta_K V_K^*\) vanishes.

Under projection the two upper root contributions add with numerator \(\delta^b(1+\delta^K)\) and denominator \((1+\delta^K)^2\).
Reflection gives precisely the two upper group representatives.
The projection commutes with the involution and the unit multiplier, so the \(G_{p,K}\) are coherent.
For fixed \(p\) the two open intervals in the proof have positive length, including the second interval \((1/3,1/2)\) at three.
The floor bits differ there, giving a nonzero vector at a fixed level.
Truncation preserves its least nonzero degree \(c_p\) at all higher levels.
With \(\pi=1+[3]\), the involution sends \(\pi\) to a unit times itself.
The other factor has order \(2^{v_2(T)}\) when it survives truncation, by the nonzero linear term for the odd part of \(T\) and Frobenius.
Hence \(C=c_p+2^{v_2(T)}\) is independent of \(K\) for the fixed prime.
Once \(D_K>C\), the annihilator of \(V_K^*\) is exactly \(\pi^{D_K-C}R_K\).
This does not require \(G_{p,K}\) to be a unit.

For the projected angular bits the second test is void below \(1/4\), and above \(1/4\) the first bit is one and complements the second.
The odd denominators exclude all sample ties and \(1/4\).
Folded doubling permutes \(pE\), so the whole difference is coherent.
For any fixed level on the tail, (13) at a level \(K'\) with \(D_{K'}-C\ge D_K\) projects to zero.
This proves (2) exactly and permits each subsequent finite pushforward.

The largest differing cut detects unequal angular sets on every sufficiently fine grid.
For roots, the nonzero traces distinguish inverse pairs and Frobenius permutes them.
The resulting trace polynomial is squarefree over \(\mathbb F_2\) with constant term one.
Taking \(D_K\) greater than both individual degrees suffices for v12 (2).
For a nonsquare product the least odd exponent \(j\) gives order \(2j\le K-4\) at \(Z+1\), excluding zero and the nonzero constant array of order \(K-2\).
Thus equality of transformed vectors forces equality of the two squarefree polynomials, including the empty product.
No degree condition on their product is imposed.

If \(p\nmid d\), a power congruent to one modulo \(d\) fixes \(R\) and therefore fixes \(E\) by angular uniqueness.
After sufficiently many iterations the composite map removes the \(p\)-part of every denominator, and parity cancellation can only remove images.
The converse uses a power congruent to one modulo \(H\) and root uniqueness, eliminating the \(p\)-part of every order.
This covers empty least common multiples and proves (14).
The repetition argument does not identify valuations at primes already present or establish completeness of cyclotomic parity classes.

### Dependency and source checks

I compared the mathematical prefixes of C933 v9, v11, v12, v17 and v19 with the digests in R1848, R1855, R1858, R1863 and R1865 respectively.
All five matched, as did C910 v16 against R1668 and C917 v42 and v49 against R1571 and R1573.
For C917 v50 I reproduced the 17,629-byte R1574 digest by restoring the opening of line 281 through the comma in memory as in R1853.
That change concerns a different limiting assertion and leaves the unit count unchanged.
I checked the coefficient and valuation calculations in C904 v244 and C345 v876 directly alongside the two R562 findings.

In v12 the half-conductor is \(N/2\), with real degree \(D_N\) down to \(N=8\).
The translated full cyclotomic polynomial is Eisenstein at two and the distinct valuation fractions give the completed power basis.
Conjugation fixes the integral trace subring.
The unit norm starts at \(-1\) at eight and stays there by the relative norm and even lower degree.
Thus the sign rows are translates of odd weight and form a basis.
The local norm criterion for a unit and the global product formula recover the real signs for global representatives of even valuation at every odd place.
The two classes \(\pm1\bmod4O\) each lift \(2^{D_N}\) times modulo eight.
Among nonidentity norms in \(1+4\mathbb Z_2\) a minimizer of \(v_2(v-1)\) exists since \(5^{D_N}\) belongs to this set.
It survives modulo signed squares since squaring increases the depth after a sign adjustment and a negative square is three modulo four.
Thus the \(D_N\) independent orbit classes span all \(2^{D_N}\) classes represented by units of norm \(\pm1\), without a class-number premise.

Squaring the roots gains one digit from any positive congruence depth, also for repeated roots, and the integral triangular trace conversion preserves the gain.
Two steps give depth at least \(3-e/D_N>2\) for the quotient relative to one.
The fixed lift has signed norm by v12 (9) down to \(t_4=0\).
Reduction one level higher pairs the exponents at \(a,N-a\) once, and the norm before reduction contributes \(\deg r+\sum_a e_a\).
The factor \(X^e\) contributes \(e\), giving the degree correction in (A).
The odd-multiplicity set for \(r\) is stable under inversion and squaring and gives exactly the array in v12 (1) by inversion, also when \(r=1\).

For the stated application I checked v19 through its fixed cuts.
After stabilization each changed gap has one changed lift and each unchanged gap has none.
The prefix normalization follows by projecting the first and last upper bits.
The auxiliary congruences in v19 allow the upper conductor to vary separately for each lower level and test power.
The zero-sum primitive cancels the carry excess after summation over reflected representatives.
The translated basis there uses its special generator, and projection kills the resulting constant.
The recovered even numerators have absolute value below \(H\), so the folded positions differ from the even midpoints by less than one grid unit and classify every odd sample correctly.
Only this application uses the rational-label premise.
R1863 records the omitted factorial in the Vat06 comparison, which affects neither the pairing nor the direct finite reductions.
I did not re-audit the separate digit argument or the order-seventeen computations.

I accepted the inspected source statements in Hun74 for squaring over finite extensions of \(\mathbb F_2\), Bel17 for divisor factorization and monic integrality, Mil96 for the quadratic norm and product formulas, and Con26d and Con26e for monic Eisenstein and strict Hensel lifting.
Odd \(t\) ensures separability here, the real fields contain the second roots of unity and the Hensel test is in complete fields with derivative two at one for the dyadic squares.
DDK19, Proposition 3 and the next paragraph, identify the signature method with exponent five, while v9 computes its exponent-three orbit directly.
For the standard lifting calculation I checked Pineda Montoya, PM26, Hexagon 2612.02055v1, the proof of Lemma 2.4 on p. 11 and the exponent decomposition on p. 41.
The local threshold is \(s>1/(p-1)\), met at integer depth one even at three.
The prime-to-\(p\) geometric quotient reduces to the exponent.
Only those local calculations are compared, independently of the larger prime restriction in the application on p. 41.
I also checked [NIST DLMF (4.21.35)](https://dlmf.nist.gov/4.21.E35) for odd prime \(p\) at \(\pi(y+1)/2\).
Doubling the shifts modulo \(p\) introduces \((p-1)/2\) sign reversals, cancelling the sign from the multiple angle.
Both comparisons are for attribution, with direct proofs in v22.
I found no unresolved source premise and made no new whole-source proof audit.

### Arithmetic limits

With \(D_N>g\), the full value \(Q_1(t_N)\) retains rank \(g\) on the free coefficients by the trace degree and triangular change of coordinates.
The binary signature alone supplies no such reconstruction or ideal norm bound.
Failure of v11 (6) requires for every \(\varepsilon>0\) fixed \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) throughout a dyadic tail.
An upper limit strictly below the threshold gives the tail, and using the tail at half the threshold gives the converse.
The data may depend on \(\varepsilon\), with all support, projection, multiplicity and separation conditions retained.
Failure of this sufficient estimate alone would give no sequence of integer polynomials with positive total logarithmic measures tending to zero.
Neither alternative of the unrestricted Lehmer contract is established here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v22](../../claims/Yin_C_G0933_v22.md) | Whole fixed working revision identified above, including the opening scope. |
| [Finding](#finding) | [Arrays and operations](../../claims/Yin_C_G0933_v22.md#statement) | Both domains, normalization, symmetry, stability, parity, empty sets and composition. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0933_v22.md#pushforward) | Tail quantifiers in (1)–(2), all odd primes, iteration, (14) and the conditional polynomial application. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_G0933_v22.md#proof) | All odd indices, degree bit, isometry and equality on the common tail. |
| [Finding](#finding) | [Dyadic lifts](../../claims/Yin_C_G0933_v22.md#lifts) | Exact order at three and other odd primes, shared divisors, (3), arbitrary height and periodicity. |
| [Finding](#finding) | [Residue sums](../../claims/Yin_C_G0933_v22.md#residues) | Single representatives, omissions, filters, full fibers and (4)–(6). |
| [Finding](#finding) | [Pole terms](../../claims/Yin_C_G0933_v22.md#poles) | Laurent coefficients, signs, identity cancellation and the common exclusions in (7). |
| [Finding](#finding) | [Angular terms](../../claims/Yin_C_G0933_v22.md#angles) | Strict samples, both integral endpoints, cosine product, zero images and (8)–(11). |
| [Finding](#finding) | [Vector recovery](../../claims/Yin_C_G0933_v22.md#translates) | Period independent of the level, translates, orders, annihilator, both projections and (12)–(13). |
| [Finding](#finding) | [Prime supports](../../claims/Yin_C_G0933_v22.md#radical) | Both uniqueness arguments, iteration in both directions, empty products and (14). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v22.md#limits) | Dependency roles, limitations of repetition, arithmetic data and exact negation of the tower estimate. |
| [Finding](#finding) | [C933 v19 fixed cuts](../../claims/Yin_C_G0933_v19.md#statement) | Bounded variation, rational labels, doubling, odd denominators and exact sampling in (1)–(2). |
| [Finding](#finding) | [v19 pairing](../../claims/Yin_C_G0933_v19.md#proof) | All odd indices, inversion, normalization and (3)–(4) including unrestricted test degree. |
| [Finding](#finding) | [v19 conductors](../../claims/Yin_C_G0933_v19.md#indices) | Auxiliary powers and common lower tail for the conditional application. |
| [Finding](#finding) | [v19 carry sum](../../claims/Yin_C_G0933_v19.md#carries) | Common period, extremes of the carry range, primitive and total excess in (6)–(8). |
| [Finding](#finding) | [v19 normalization](../../claims/Yin_C_G0933_v19.md#prefixes) | Folded gaps, first bit, empty case and reflection on a full interval. |
| [Finding](#finding) | [v19 count](../../claims/Yin_C_G0933_v19.md#comparison) | Cutoff comparisons and the scope of (9) before the integral endpoint calculation in v22. |
| [Finding](#finding) | [v19 product rule](../../claims/Yin_C_G0933_v19.md#translates) | Odd indices, action by inverse translation and the unit property proved for the special generator in v19. |
| [Finding](#finding) | [v19 sampling](../../claims/Yin_C_G0933_v19.md#cuts) | Exact grid positions, doubling and uniqueness from the largest differing cut. |
| [Finding](#finding) | [v19 scope](../../claims/Yin_C_G0933_v19.md#limits) | Conditional label premise, input roles and arithmetic limits only. |
| [Finding](#finding) | [v19 selection](../../claims/Yin_C_G0933_v19.md#decision-frobenius-stable-angular-cuts) | Conditional theorem and R1865. |
| [Finding](#finding) | [C933 v17 labels](../../claims/Yin_C_G0933_v17.md#statement) | Bounded variation, rational coherent labels up to sign and the degree-zero convention. |
| [Finding](#finding) | [v17 reduction](../../claims/Yin_C_G0933_v17.md#proof) | Reflected gaps and coherent exponents, excluding the later proof of rationality. |
| [Finding](#finding) | [v17 isometry](../../claims/Yin_C_G0933_v17.md#pairing) | Formula (3), the index restriction in (4) and the root filter in (5). |
| [Finding](#finding) | [v17 finite reductions](../../claims/Yin_C_G0933_v17.md#independence) | Lines 458–469 on binomial convention and independence by separation only. |
| [Finding](#finding) | [v17 selection](../../claims/Yin_C_G0933_v17.md#decision-rational-jump-labels) | Scope of R1863 and the recorded source qualification. |
| [Finding](#finding) | [C933 v12 conventions](../../claims/Yin_C_G0933_v12.md#statement) | Angular half, sign bit, degree range and constant input. |
| [Finding](#finding) | [v12 transform](../../claims/Yin_C_G0933_v12.md#transform) | Rings, coefficient arrays, projection, (A), (B), (1) and (2). |
| [Finding](#finding) | [v12 odd coefficients](../../claims/Yin_C_G0933_v12.md#coefficients) | Root formula, reflected coefficients, augmentation and cyclic algebra. |
| [Finding](#finding) | [v12 square classes](../../claims/Yin_C_G0933_v12.md#local) | Even valuations at odd places, global signs and the count for norm \(\pm1\). |
| [Finding](#finding) | [v12 fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Two digit gains, repeated roots, \(X^e\), strict depth and norm descent in (8)–(9). |
| [Finding](#finding) | [v12 exponent recovery](../../claims/Yin_C_G0933_v12.md#proof) | Reduction at twice the conductor, norm sign, degree and convolution orientation in (A). |
| [Finding](#finding) | [v12 parity detection](../../claims/Yin_C_G0933_v12.md#injectivity) | Constant differences and product order bound for two individual degree constraints. |
| [Finding](#finding) | [v12 cumulative product](../../claims/Yin_C_G0933_v12.md#complete) | Trace factorization, multiplicities, complete classes and the formal sign formula for all odd indices. |
| [Finding](#finding) | [v12 quotient](../../claims/Yin_C_G0933_v12.md#projection) | Symmetric arrays, group projection and the fold of the normalized signature. |
| [Finding](#finding) | [v12 gaps](../../claims/Yin_C_G0933_v12.md#variation) | Stabilization, the central gap, lifts modulo signs and empty sets. |
| [Finding](#finding) | [v12 selection](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | Selected transform and R1858, independently of the finite searches. |
| [Finding](#finding) | [C933 v11 notation](../../claims/Yin_C_G0933_v11.md#statement) | Fields, character vectors and parity projections. |
| [Finding](#finding) | [v11 sign data](../../claims/Yin_C_G0933_v11.md#signs) | Fourth powers, dyadic symbol and the single real function. |
| [Finding](#finding) | [v11 admissibility](../../claims/Yin_C_G0933_v11.md#chains) | All three sequence conditions, common data and projected signs. |
| [Finding](#finding) | [v11 estimate](../../claims/Yin_C_G0933_v11.md#criterion) | Uniform quantifiers and upper limit in (6). |
| [Finding](#finding) | [v11 negation](../../claims/Yin_C_G0933_v11.md#implications) | Strict eventual bounds and the half-threshold converse. |
| [Finding](#finding) | [v11 full value](../../claims/Yin_C_G0933_v11.md#scope) | Original trace and the limitation of the binary data. |
| [Finding](#finding) | [v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Status of the conditional implication and scope of R1855. |
| [Finding](#finding) | [C933 v9 definitions](../../claims/Yin_C_G0933_v9.md#statement) | Real embeddings, sign matrix and dyadic degree. |
| [Finding](#finding) | [v9 field and signs](../../claims/Yin_C_G0933_v9.md#proof) | Real valuation, norm and sign basis, class of three and the cyclic group algebra. |
| [Finding](#finding) | [v9 local symbols](../../claims/Yin_C_G0933_v9.md#symbols) | Odd place criterion on units, real signs and norm argument order only. |
| [Finding](#finding) | [v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Field and place checks in R1848, excluding the prime weight asymptotic. |
| [Finding](#finding) | [C345 v876 valuation](../../claims/Yin_C_G0345_v876.md#primary) | Odd-prime binomial calculation for base two only. |
| [Finding](#finding) | [C345 submitted scope](../../claims/Yin_C_G0345_v876.md#decision-mixed-prime-cofactor-submitted) | Primary period argument identified in R562 v1024. |
| [Finding](#finding) | [C345 selection](../../claims/Yin_C_G0345_v876.md#decision-mixed-prime-cofactor-reviewed) | Same valuation passage and selected independent review. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original monic reciprocal degree and observation domain. |
| [Finding](#finding) | [C910 observation rank](../../claims/Yin_C_G0910_v16.md#observations) | All rational coordinates and limits of lower-rank postprocessing. |
| [Finding](#finding) | [C910 trace coordinates](../../claims/Yin_C_G0910_v16.md#rank) | Triangular change and full rank at a primitive dyadic orbit of trace degree greater than \(g\). |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rank argument and R1668. |
| [Finding](#finding) | [C917 v42 conventions](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor, normalized valuation and distinction from the large-grid conditions. |
| [Finding](#finding) | [C917 v42 basis](../../claims/Yin_C_G0917_v42.md#field) | Full cyclotomic degree, ramification, integral basis and real subfield. |
| [Finding](#finding) | [C917 v42 selection](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field argument distinguished from the earlier candidate. |
| [Finding](#finding) | [C917 v49 conventions](../../claims/Yin_C_G0917_v49.md#statement) | Dyadic half-conductors starting at four. |
| [Finding](#finding) | [C917 v49 basis](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and the integral trace basis only. |
| [Finding](#finding) | [C917 v49 selection](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Field argument and R1573. |
| [Finding](#finding) | [C917 v50 conventions](../../claims/Yin_C_G0917_v50.md#statement) | Degree and separation of the local calculation from the class-number hypothesis. |
| [Finding](#finding) | [C917 v50 count](../../claims/Yin_C_G0917_v50.md#local) | Unit classes modulo eight and the norm quotient by signed squares. |
| [Finding](#finding) | [C917 v50 selection](../../claims/Yin_C_G0917_v50.md#decision-conditional-split-support) | Unchanged local argument and separate qualification of the limiting assertion. |
| [Finding](#finding) | [C904 v244 conventions](../../claims/Yin_C_G0904_v244.md#statement) | Monic reciprocal polynomials, unit endpoints and powers with multiplicity. |
| [Finding](#finding) | [C904 contraction](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient gain at two and fixed lift with repeated roots. |
| [Finding](#finding) | [C904 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Coefficient argument and R562 v1967. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, §5, pp. 279–281, finite extensions and arithmetic Frobenius. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Page 3 and Theorem 7 on p. 6, cyclotomic factorization and monic integrality. |
| [Finding](#finding) | [Mil96 U002](../literature/Mil96/Yin_U002.md#mil96-u002) | Version 4.03, III Theorem 4.4 and Remark 4.8, V Example 5.4, quadratic norm and product formulas. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1, monic Eisenstein criterion at two. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 for the complete fields, including strict dyadic lifting and simple odd roots. |
| [Finding](#finding) | [DDK19](../../literature/pdf/DDK19.pdf#page=8) | Printed p. 291, Proposition 3 and the next paragraph on signatures and the exponent-five method. |
| [Finding](#finding) | [Nat26](../../literature/references.bib) | Bibliographic identity and direct comparison with [DLMF (4.21.35)](https://dlmf.nist.gov/4.21.E35) for the cosine product only. |
| [Finding](#finding) | [PM26 edition](../literature/PM26/readme.md#edition) | Identity of the local Hexagon 2612.02055v1 and page convention. |
| [Finding](#finding) | [PM26 local depth](../../literature/pdf/PM26.pdf#page=11) | Proof of Lemma 2.4, strict threshold in the binomial calculation only. |
| [Finding](#finding) | [PM26 exponent split](../../literature/pdf/PM26.pdf#page=41) | Prime-to-\(p\) quotient and iterated \(p\)-th powers in the proof preceding §9.5, for attribution only. |
| [Finding](#finding) | [R1865](Yin_R_G1865_v1.md#finding) | Independent review of the all-odd test identity, conditional fixed cuts and uniqueness. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | Independent pairing and rational-label review with the Vat06 qualification at its actual scope. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Independent v12 checks of the transform, local units, parity, cumulative signs and projection. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 checks of the sequence definition, full data and negation. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, generator, sign and local norm checks. |
| [Finding](#finding) | [R562 v1024](Yin_R_G0562_v1024.md#finding) | Odd-prime valuation in the primary period argument. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation rank and complete trace coordinates. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Identification of the current v42 mathematical text and its field conventions. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent check of both dyadic field arguments down to half-conductor four. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | Local count only, unaffected by the later limiting qualification. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Reconciliation of the v50 digest and unchanged local passage. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent verification of the gain in coefficient depth for arbitrary multiplicities. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected decision and scope of this review only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, without degree normalization. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC scope and full observation requirement only. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Fixed sign data and admissibility as context for the limits. |
