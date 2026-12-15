---
author: Yin
---

# Recovery from odd inverse images and descent of projected coset pairings

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T12:56 UTC I found both theorems of [C933 v30](../../claims/Yin_C_G0933_v30.md#statement) supported at their stated scopes.
The tests on all odd inverse images are equivalent to the dyadic signature equation, and either specified finite list of lift indices suffices for recovery one level down.
Under the [projected hypothesis (11)](../../claims/Yin_C_G0933_v30.md#projected), every indicated maximal subgroup yields (12) in every quotient class at the least conductor \(f\), with the asserted prime exponents and \(f>4095\).
I found no blocking mathematical defect.
This finding makes no Claim or Task decision.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development notes or an author defense.
I received the fixed input, digest and requested scope, and verified SHA-256 `85532F98C6F9E8E9CF2E3CB56A846D11773421393F8348A05ABEE0735AF9E3A4` before inspecting v30.
The review covers all 27,679 working bytes, lines 1–494, before any assessment append.
After the rules and Task context I read the candidate, including its own dependency references, then the mathematical inputs, J211 and the relevant source records.
I formed my first findings before consulting the earlier assessment decisions and review texts.
I then compared the applicable decisions, findings, bindings and source checks with the uses below.
There was no local `mathematics/erratum.md`.
This is an agent's mathematical review without proof-assistant verification.

### From the dyadic equation to the lifted tests

Squaring and folded doubling are permutations on the respective odd grids, so stability gives invariance, including for nonminimal \(d\) and empty sets.
Every nonidentity root avoids the dyadic poles and no cut ties a dyadic sample.
For odd \(m\), all the lifts have orders or denominators dividing \(md\).
The full inverse images in v26 preserve the equation on its tail because the root array translates by \([m]\), the angular array by \([m]^{-1}\), and \(W_N\) reverses translations.
The four integers \(1,2,h,1\) are units modulo \(md\) even if \(m\) shares factors with \(d\).
In v26 (2) the first factors become \(e(y)+e(2y)=\gamma(y)\) and \(s(\eta)+s(\eta^2)=H(\eta)\).
This proves (2) in v30, and squaring permutes the inverse pairs in the lifted sum.
For \(d=1\) both initial sets and all their lifts are empty.

### Recovering the dyadic equation

Fix \(N=4h\) with \(h=2^k\) and \(k\ge2\).
A target \(\theta\) differs from its negative and a nonidentity \(\delta\) from its inverse.
Thus each signed fiber in (3) and (4) counts one representative per lifted pair.
On the circle the changes of \(\gamma(hy)\) are the odd multiples of \(1/N\).
The first factor keeps precisely those in \((1/4,3/4)\), and \(4\mid h\) makes the second factor zero near both endpoints.
Multiplication by odd \(m\) maps the surviving changes to distinct points, reducing on the half circle to the distances \(\|mj/N\|\) once per sign pair.
The fiber at zero has only the fixed point zero under negation, and its contribution vanishes.
The remaining terms cancel in pairs.
This gives the first count in (3) with the strict inequality.
The two quarter points for \(\gamma\) alone are permuted, giving the second count with the same initial value.

The finite numerator for \(H(Z)H(Z^h)\) runs from \(h+1\) through \(3h-1\) in steps of two.
Translating by \(iN\) for \(0\le i<m\) gives disjoint blocks and denominator \(1+\delta^N\) on the fiber.
The odd root sum retains exactly \(r'=mj\), with coefficient \(\delta^j\) and \(j\) odd.
For the square term, the v26 identity \(\sum_{\xi^m=1}H(\xi Z)=H(Z^m)\) can be evaluated at any lift of \(\delta\), since none of the arguments is one.
Squaring the sum gives the other equality of (4).
The two square terms therefore give the same \(c_0\) for every \(m,h\), a bit by Frobenius.

In (4) the terms for \(j,N-j\) have equal \(\gamma\) factors and supply exactly the two terms for \(\delta,\delta^{-1}\) at \(j\).
Consequently the mixed sum is the coefficient at \([m]\) of \(w\gamma_N^*+\gamma_N x^*\), with the involution on \(x\) in the second product.
For the complete order-three pair, the reciprocal polynomial is \(Z^2+Z+1\), so \(x=B\).
Both \(\gamma(1/3)\) and \(H(\delta)\) equal one, giving \(c_0=0\).
The complete-pair formula of v25 and the forward implication give vanishing for all classes of \(m\) independently of the converse.
Cancelling the unit \(B^*\) gives \(U_N\gamma_N^*=\gamma_N\).
Thus the mixed sum for any pair is \(\operatorname{coeff}_{[m]}(\Delta_N\gamma_N^*)\) as in (8), with no agreement hypothesis.

Each of the two proposed lists of \(m\) covers \(G_N\) once.
The angular representatives give the first list, and \(3\) generates the cyclic group of order \(h\) for the second.
Hence either list of tests yields (9).
In \(\mathbb F_2[\pi]/(\pi^h)\) the constant array of ones is \(\pi^{h-1}\), and \(\pi^*=[3]^{-1}\pi\).
Exactly one of \(j,N/2-j\) above a lower angular index has \(\gamma_N=1\).
The projection of \(\gamma_N\) is the array of ones of order \(h/2-1\), so this is also the exact order of \(\gamma_N^*\) upstairs.
If \(\Delta_N\) had order below \(h/2\), the product would have order at most \(h-2\), incompatible with either possible right side of (9).
Reduction modulo \(\pi^{h/2}\) therefore kills \(\Delta_N\).
Projection folds the cuts by doubling, combines the reflected root terms and preserves the unit and involution in \(W\), giving precisely \(\Delta_{N/2}=0\).
This includes \(h=4\), and varying \(h\) gives all dyadic levels from eight.
The single-\(h\) conclusion concerns the lower level only.

### What the projected hypothesis gives

The compatible primitive roots exist because a primitive root at a dividing order specifies a unit exponent there, which lifts to a unit at the higher order by avoiding each extra prime.
Successive choices on a divisibility chain give the same choices at all shared divisors.
A maximal proper subgroup above \(K_0\) gives a nontrivial simple abelian quotient, hence a cyclic group of prime order \(\ell\).
On the full product of local unit groups the minimum exponents of the restrictions are necessary separately and sufficient together.
The induced product map still kills the common sign and sends \(2\) to the identity.
This gives a least \(f>1\), surjectivity at \(f\) and stability of each label set at every multiple of \(f\).

For \(p\ne\ell\) the kernel over the units modulo \(p\) has \(p\)-power order, so a contributing factor has exponent one and \(\ell\mid p-1\).
For \(p=\ell\) exponent one gives trivial image.
At depth \(a\ge3\) the linear term in the indicated \(p\)-th power is \(i p^{a-1}\), and the other nonconstant terms vanish modulo \(p^a\) since \(1+2(a-2)\ge a\) and \(p(a-2)\ge a\).
This includes \(p=a=3\).
Every element of the kernel of reduction from \(p^a\) to \(p^{a-1}\) is therefore a \(p\)-th power and maps to the identity in \(Q\).
Only exponent two can occur here, and odd \(f\) is squarefree when \(\ell=2\).

Summing (11) over the disjoint \(K_0\)-cosets above \(C\) sends the root side to the class \(c_Q C\).
There is no division by the number of cosets, including in characteristic two.
For \(s\mid\operatorname{rad}(b)\), the inequality \(n\ge2\) ensures \(d\mid D/s\) and keeps all primes of \(b\) in \(D/s\).
A fixed signed unit downstairs has \(s\) unit lifts, distinct even modulo signs since \(D/s>1\) is odd.
The order-\(p\) kernels for \(p\mid s\) thus have product \(K_s\) by coprimality and the order count.
The kernel sums are self-adjoint idempotents since inversion preserves each kernel and \(s\) is odd.
Their translations preserve the restrictions on both sides.
Moving one \(P_D\) across the restricted pairing leaves one \(P_D=\sum_s J_s\), giving one product of fiber sums per lower class for each \(s\).

For \(a=1,h\), multiplication by \(a\) permutes the lift indices modulo \(s\).
The second formula of (3) and the unsquared root sum used in (4) return \(g_{D/s,a}\) and \(k_{D/s,a}\) respectively by evenness, inversion and compatibility of the roots.
Thus the summed identities give (14), with (13) following from the unconditional formula (8).
This step only uses the two projected pairings in (11).
Summation over cosets does not justify recovering individual summands from an identity for their sum.

### Primes outside the conductor and the inverse limit

For the primitive labels the full \(p\)-fold lift translates both output arrays by \([p]^{-1}\).
If \(p\mid M\), a unit modulo \(M\) has only unit lifts modulo \(pM\).
Otherwise there is exactly one excluded multiple \(pj\) per signed residue, and its angle and root reduce to \(j/M\) and \(\zeta_M^j\).
Its lower label is \(\chi_f(p)^{-1}C\) on the angular side and \(c_Q\chi_f(p)^{-1}C\) on the root side.
This verifies the direction of \(\tau_p\) and the plus sign in (15).
The extra term occurs exactly once per prime outside \(f\), including primes in \(d\) lost from \(f\) and primes introduced by the multiplier of \(d\).

All \(D/s\) in (14) have the same set of primes.
Consequently the primitive-label factors in (16) are common, while the translations differ by \([s]\).
Summing these translations gives the separate product \(\prod_{p\mid b}(1+[p])\).
This yields exactly \(A_N\) in (17), independent of \(n\) for fixed \(b,N\).

The universal quantifier on \(b\) permits fixing one multiple of \(d\) congruent to three modulo eight.
Its class is an odd power of the generator at every dyadic level by reduction to \(G_8\).
For each fixed \(N=4h\), the entire allowed tail of \(n\) therefore runs through every class of \([b]^n[f]^{-1}\).
The coefficient rule in (8) makes (17) the vanishing of every coefficient of \(\gamma_N^* A_N\boldsymbol\Delta_{f,N}\).
The annihilator of \(\gamma_N^*\) is \((\pi^{h/2+1})\) by (10), so the projection of \(A_N\boldsymbol\Delta_{f,N}\) to \(N/2\) vanishes.
The labels, coordinate permutations and \(b\) remain fixed, and the translations and discrepancy vectors project coherently.
Every lower level occurs, giving (18) without an exchange of limits or a uniform bound on the visiting exponents.

For every fixed odd prime \(p\) and \(k>0\), taking \(N>p^k+1\) separates \(p^k\) from both signs of one.
Thus \(1+[p]^k\) survives in the inverse limit, where nonzero series act injectively by their lowest terms.
For \(k\) the order of \(\tau_p\), multiplication of \(I+[p]\tau_p\) by the geometric sum gives precisely \((1+[p]^k)I\).
This proves injectivity even for \(k=1,2\), without diagonalizing the permutation or cancelling a zero divisor at a finite level.
It follows that every coordinate of \(\boldsymbol\Delta_f\) vanishes, as required in (12).

### Finite exclusion

Surjectivity and \(\ell>1\) make each of the two label sets a nonempty proper subset of the corresponding exact order at \(f\).
Thus the pair is incomplete in the sense of v25, even if the two classes differ.
At \(N\ge4f\) sampling detects each cut and the finite Fourier inversion identifies the root space with \([f]V_{f,N}\) injectively.
The matched divisor vectors span a subspace of dimension \(\tau(f)-1\) in the intersection.
Rank \(2r_f-\tau(f)+1\) leaves exactly this subspace, and uniqueness on both sides forces completeness.

I checked the J211 program and reran `python -X utf8 -B mathematics/computations/programs/Yin_J_G0211/verify.py` from the repository root.
Multiplying the two column families by \(B^*\) gives \(z_O\) and \([(3d)^{-1}]z_O^*\), with the same \(d\) for all reduced divisors.
The byte and bit reversal followed by one rotation implements \(i\mapsto-i\) modulo \(4096\).
The strict prefix inequalities count odd samples, and the divisor partition includes nonunits on the original grid.
The separate orbit traversal covers both signs, and cancellation at distinct pivots preserves the span in both elimination orders.
All \(2048\) odd grids through \(4095\) passed at \(N=16384\), including rank zero at one and maximum rank \(335\) at \(4095\).
The sums of orbit counts, divisor counts and ranks were \(22696,10108,37332\), and the row digest matched J211.
R1871 supplies a separate computation in angular order.
Since \(4f\le16384\) throughout that range, (12) forces \(f>4095\).
Only this numerical exclusion uses the computation.

### Dependency and source findings

The mathematical prefixes of C933 v9, v11, v12, v17, v19, v22, v25 and v26 and C910 v16 matched the respective digests in R1848, R1855, R1858, R1863, R1865, R1869, R1871, R1872 and R1668.
Both J211 files matched R1871.
I used these independent findings at the unchanged passages bound below.
In v26 the two auxiliary moduli can be chosen separately for the same odd test index, with the required unit residues modulo the odd grid.
The exponent chosen to exchange the two lifts is divisible by the common period at the level and its double.
The two Frobenius permutations preserve the inverse pairs in the final comparison.
The resulting four-unit statement and full inverse images apply without a rational-label premise.
The uses of v25 concern complete orders, coherent projection and the fixed-grid rank criterion.
Neither invocation depends on the converse under review.

In particular \(B\) has odd augmentation by the excluded residue modulo three and \(B_{[3j]}=\mathbf1_{3j<N}\) for angular \(j\).
The multiplier of \(W_N\) times its involute is one.
The cumulative signs in v19 retain the degree bit \((t-1)/2\) for every positive odd \(t\), including zero arrays at \(t=1\).
The fixed unit in v12 has norm a sign, and reduction one level higher pairs the exponents at \(a,N-a\) once.
Taking the norm contributes the degree and the sum of those paired exponents.
This gives the orientation in (3) of v17 and the formal cumulative formula at arbitrary degree.
The separate source qualification in R1863 about binomial coefficients concerns a different argument.

I found the recorded source evidence sufficient for these uses.
Hungerford IV.6.11 supplies the coprime module decomposition over \(\mathbb Z\).
The coordinate idempotents in v30 check the ring map and hence the unit groups directly.
Hungerford V, §5 supplies squaring on finite splitting fields over \(\mathbb F_2\), and Bell supplies cyclotomic factorization and monic integrality.
Odd order gives separability on reduction by the derivative.
The comparison with Pineda Montoya in R1869 is for attribution only, at depth \(a-2\ge1>1/(p-1)\) for odd \(p\).
The binomial congruence is checked in v30 itself.

For the earlier transform I checked the stated source hypotheses against the project calculations.
The translated dyadic polynomial is monic Eisenstein at two.
The local square test at one for \(1+8O\) has depth at least three with derivative of valuation one, and the odd residue lifts have unit derivative in a nonzero coordinate.
The fields contain the second roots of unity, so the quadratic norm and product formulas apply.
The symbols at odd places for two global units vanish in bit notation, leaving the real signs at the unique dyadic place.
The norm \(-1\) gives an odd number of negative embeddings, so the cyclic translates of the sign row form a basis.
The upper bound on the number of square classes represented by units of norm \(\pm1\) uses the two classes \(\pm1\bmod4O\) in the squaring kernel modulo eight and the nontrivial norm image modulo signed squares.
I reused the indicated primary-source inspections at their recorded scope and did not re-audit the external proofs.

### Arithmetic and logical limits

Theorem 1 uses the family of odd inverse images.
Theorem 2 assumes (11) for every permitted \(b\), with one fixed matching class and compatible roots and a tail depending on \(b\).
It neither derives (11) from a support condition nor establishes spanning or excludes (12) at unbounded \(f\).
No signature-rank theorem at odd prime powers is needed.

For a reciprocal input of degree \(2g\), the full value \(Q_1(t_N)\) with \(D_N=N/4>g\) determines the trace polynomial by the degree of \(t_N\).
The triangular trace substitution recovers \(P\), giving rank \(g\) on the free monic coefficients when all rational coordinates are retained.
The binary equations give no lower bound for ideal norms.
The exact negation of v11 (6) requires for every \(\varepsilon>0\) fixed \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) throughout a dyadic tail.
An upper limit strictly below the threshold gives this tail, and the tail bound at \(\varepsilon/2\) gives the strict upper-limit inequality at \(\varepsilon\).
The data may depend on \(\varepsilon\), with all support, prime budget, projected sign and separation conditions retained.
Failure of that sufficient estimate would supply no realization by integer polynomials on its own.
Neither alternative of the unrestricted Lehmer contract is resolved here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v30](../../claims/Yin_C_G0933_v30.md) | All working bytes identified above, including the opening scope and provenance. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0933_v30.md#statement) | Sets, arrays, sign convention, the equivalence (1)–(2), both finite lists and all dyadic levels. |
| [Finding](#finding) | [Forward implication and angles](../../claims/Yin_C_G0933_v30.md#proof) | Four unit substitutions, complete pairs, signed fibers, all jumps and the two counts in (3). |
| [Finding](#finding) | [Root fibers](../../claims/Yin_C_G0933_v30.md#roots) | Rational expansion, odd exponents, square term, inverse pairing and coefficient orientation in (4)–(6). |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0933_v30.md#fixed) | Order three, cancellation of the unit, (7)–(10), truncation and the converse down to eight. |
| [Finding](#finding) | [Odd moduli](../../claims/Yin_C_G0933_v30.md#descent) | Compatible primitive roots, sign classes, translations, cosets and definition of the projections. |
| [Finding](#finding) | [Hypothesis (11)](../../claims/Yin_C_G0933_v30.md#projected) | Fixed data, all odd multiples, the tail in the exponent, all cosets and all permitted powers of two. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0933_v30.md#quotient) | Every maximal subgroup, least conductor, all labels, (12), prime restrictions and numerical bound. |
| [Finding](#finding) | [Least conductor](../../claims/Yin_C_G0933_v30.md#conductor) | Local restrictions, factorization through signs, stability and the prime exponents including the case of index two. |
| [Finding](#finding) | [Projected pairings](../../claims/Yin_C_G0933_v30.md#fibers) | Coset summation, kernel products, restricted adjoints, fiber identities and (13)–(14). |
| [Finding](#finding) | [Auxiliary primes](../../claims/Yin_C_G0933_v30.md#auxiliary) | Both cases of (15), inverse shift of the labels, primitive corrections and both products in (16)–(17). |
| [Finding](#finding) | [Inverse limit](../../claims/Yin_C_G0933_v30.md#cancellation) | Fixed choice of base, coverage by powers, annihilator, coherence, injectivity in (18), incompleteness and finite exclusion. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v30.md#scope) | Dependencies, source uses, limits of both theorems, full arithmetic observation and exact negation of the proposed estimate. |
| [Finding](#finding) | [C933 v26](../../claims/Yin_C_G0933_v26.md#statement) | Odd common grid, tail equation, inverse pairs and arbitrary individual unit choices in (2). |
| [Finding](#finding) | [Lifted tests](../../claims/Yin_C_G0933_v26.md#extensions) | Both conclusions for the full inverse images at every positive odd multiplier. |
| [Finding](#finding) | [Even levels](../../claims/Yin_C_G0933_v26.md#arrays) | Odd nonunit indices, sign pairing and the unrestricted auxiliary signs. |
| [Finding](#finding) | [Root identity](../../claims/Yin_C_G0933_v26.md#products) | Rational root filter, regularity, translations and projections, including the unsquared identity used in v30. |
| [Finding](#finding) | [Residue comparison](../../claims/Yin_C_G0933_v26.md#periodic) | Geometric and strict prefix counts and the congruence needed for cancellation. |
| [Finding](#finding) | [Choice of residues](../../claims/Yin_C_G0933_v26.md#separation) | Matching powers, common period, exchange of lifts and independent choices of the two moduli. |
| [Finding](#finding) | [Four multipliers](../../claims/Yin_C_G0933_v26.md#bilinear) | Cancellation, floor shifts, inverse pairing and Frobenius permutations in the derivation of (2). |
| [Finding](#finding) | [Inverse images](../../claims/Yin_C_G0933_v26.md#preimages) | Stability, signs of the two translations, full fibers and endpoint normalization with no coprimality between grid and lift. |
| [Finding](#finding) | [v26 decision](../../claims/Yin_C_G0933_v26.md#decision-four-independent-multipliers) | Selected forward result, inverse images and R1872. |
| [Finding](#finding) | [C933 v25](../../claims/Yin_C_G0933_v25.md#statement) | Dyadic indexing, sign convention and the same transform. |
| [Finding](#finding) | [Fixed grid](../../claims/Yin_C_G0933_v25.md#spaces) | Stability and completeness by matched exact orders, including nonprimitive grid labels. |
| [Finding](#finding) | [Rank theorem](../../claims/Yin_C_G0933_v25.md#test) | Dimension bound and equivalence to completeness at an adequate level. |
| [Finding](#finding) | [Finite result](../../claims/Yin_C_G0933_v25.md#range) | All odd grids through 4095 at 16384 and persistence. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v25.md#proof) | End intervals, injectivity and orbit basis. |
| [Finding](#finding) | [Odd Fourier inversion](../../claims/Yin_C_G0933_v25.md#fourier) | Odd root sum, reflection, constant and identification of the root space. |
| [Finding](#finding) | [Complete orders](../../claims/Yin_C_G0933_v25.md#complete) | Cumulative signs including the degree bit, projection to small levels and subtraction over divisors. |
| [Finding](#finding) | [Coherence](../../claims/Yin_C_G0933_v25.md#projection) | Reduction of both arrays, folded doubling and compatibility of the transform with the quotient. |
| [Finding](#finding) | [Fixed-grid criterion](../../claims/Yin_C_G0933_v25.md#criterion) | Uniqueness for both spaces and the single-level and tail conclusions. |
| [Finding](#finding) | [Finite matrices](../../claims/Yin_C_G0933_v25.md#matrix) | Multiplication by the unit, reflection, common inverse shift and coverage of the odd range. |
| [Finding](#finding) | [v25 decision](../../claims/Yin_C_G0933_v25.md#decision-odd-grid-rank-test) | Selection of the complete-order formulas, rank criterion, J211 and R1871. |
| [Finding](#finding) | [C933 v22](../../claims/Yin_C_G0933_v22.md#statement) | Conventions for arrays, reflection, poles and stability. |
| [Finding](#finding) | [Odd prime calculation](../../claims/Yin_C_G0933_v22.md#lifts) | Local depth in the binomial calculation for comparison with the conductor argument. |
| [Finding](#finding) | [Cyclic algebra](../../claims/Yin_C_G0933_v22.md#translates) | Truncation, orders under inversion and the two projections. |
| [Finding](#finding) | [v22 decision](../../claims/Yin_C_G0933_v22.md#decision-odd-prime-pushforward) | Selection of these passages and R1869 only. |
| [Finding](#finding) | [C933 v19](../../claims/Yin_C_G0933_v19.md#proof) | Isometry and formal cumulative formula with the degree term at all positive odd indices. |
| [Finding](#finding) | [Floor products](../../claims/Yin_C_G0933_v19.md#translates) | Translation direction in the product formula used by v26. |
| [Finding](#finding) | [v19 decision](../../claims/Yin_C_G0933_v19.md#decision-frobenius-stable-angular-cuts) | R1865 for the cumulative pairing and product rule only. |
| [Finding](#finding) | [C933 v17](../../claims/Yin_C_G0933_v17.md#pairing) | Coefficient at the triple, transform (3) and isometry, with the narrower scope of (4). |
| [Finding](#finding) | [v17 decision](../../claims/Yin_C_G0933_v17.md#decision-rational-jump-labels) | R1863 and the unrelated qualification on a binomial coefficient display. |
| [Finding](#finding) | [C933 v12](../../claims/Yin_C_G0933_v12.md#statement) | Dyadic fields, degree convention, angular order and real sign bits. |
| [Finding](#finding) | [Two algebras](../../claims/Yin_C_G0933_v12.md#transform) | Coefficient conventions, normalization in (A) and the root formula (1). |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0933_v12.md#coefficients) | Odd coefficients, inversion of the root list, excluded residue modulo three and unit criterion. |
| [Finding](#finding) | [Unit classes](../../claims/Yin_C_G0933_v12.md#local) | Real sign formula, local independence and the count for the signed norm subgroup. |
| [Finding](#finding) | [Fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Fixed polynomial identity and norm sign in (9) for cumulative units. |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0933_v12.md#proof) | Norm descent, paired exponents and orientation of the sign transform. |
| [Finding](#finding) | [Cumulative products](../../claims/Yin_C_G0933_v12.md#complete) | Exact orders, integral trace products, sine quotient and formal extension to arbitrary degree. |
| [Finding](#finding) | [Group reduction](../../claims/Yin_C_G0933_v12.md#projection) | Two upper representatives and preservation of the coefficients and unit quotient. |
| [Finding](#finding) | [v12 decision](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | R1858 for the transform and cumulative units, excluding the separate searches. |
| [Finding](#finding) | [C933 v9](../../claims/Yin_C_G0933_v9.md#statement) | Field degree, embeddings and signature matrix. |
| [Finding](#finding) | [Generator and field](../../claims/Yin_C_G0933_v9.md#proof) | Dyadic trace degree, norm sign, order of three and the cyclic group algebra. |
| [Finding](#finding) | [Quadratic symbols](../../claims/Yin_C_G0933_v9.md#symbols) | Local unit norm test and product orientation only. |
| [Finding](#finding) | [v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | R1848 for field, generator and local arguments only. |
| [Finding](#finding) | [C933 v11](../../claims/Yin_C_G0933_v11.md#statement) | Normalization of the trace field, degree and parity projections. |
| [Finding](#finding) | [Sign data](../../claims/Yin_C_G0933_v11.md#signs) | One polynomial and one initial step function with the prescribed recursion. |
| [Finding](#finding) | [Admissibility](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions on the entire sequence, including separation and all projections. |
| [Finding](#finding) | [Ideal cost](../../claims/Yin_C_G0933_v11.md#criterion) | Uniform constant and upper-limit quantifiers in the sufficient assertion (6). |
| [Finding](#finding) | [Exact negation](../../claims/Yin_C_G0933_v11.md#implications) | Both directions of the strict tail formulation and the limitation of the implication. |
| [Finding](#finding) | [Original input](../../claims/Yin_C_G0933_v11.md#scope) | Recovery from the full trace value and limits of the sign data. |
| [Finding](#finding) | [v11 decision](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Conditional status of the transfer and scope of R1855. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Original monic reciprocal degree and scope of the perturbation result. |
| [Finding](#finding) | [Rational observations](../../claims/Yin_C_G0910_v16.md#observations) | Free dimension and all coordinates of a field value. |
| [Finding](#finding) | [Trace rank](../../claims/Yin_C_G0910_v16.md#rank) | Triangular substitution and full rank at one primitive dyadic orbit. |
| [Finding](#finding) | [C910 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected rank calculation with R1668. |
| [Finding](#finding) | [J211](../../computations/programs/Yin_J_G0211/readme.md) | Complete working README as identified by R1871 and compared with the verifier. |
| [Finding](#finding) | [Rank question](../../computations/programs/Yin_J_G0211/readme.md#statement) | Fixed level, all odd grids through 4095 and orbit counts including nonunits. |
| [Finding](#finding) | [Program inputs](../../computations/programs/Yin_J_G0211/readme.md#program) | Two integer parameters and self-contained generation. |
| [Finding](#finding) | [Reproduction](../../computations/programs/Yin_J_G0211/readme.md#run) | Repository-root execution in exact arithmetic. |
| [Finding](#finding) | [Columns](../../computations/programs/Yin_J_G0211/readme.md#columns) | Bit order, reflection, rotations, strict cuts and reuse by reduced denominator. |
| [Finding](#finding) | [Verification](../../computations/programs/Yin_J_G0211/readme.md#checks) | Orbit coverage, basis, cumulative identity and two pivot orders. |
| [Finding](#finding) | [Finite evidence](../../computations/programs/Yin_J_G0211/readme.md#outcome) | All 2048 rank tests, sums, maximum and row digest at the given level. |
| [Finding](#finding) | [Native verifier](../../computations/programs/Yin_J_G0211/verify.py) | All 149 lines, matching R1871, including a fresh run of the column, orbit and rank checks. |
| [Finding](#finding) | [Hungerford IV](../literature/Hun74/Yin_U005.md#main-proof-chain) | IV.6.11, p. 224, coprime decomposition over the integers and the scope of the module isomorphism. |
| [Finding](#finding) | [Hungerford V](../literature/Hun74/Yin_U006.md#hun74-u006) | Section 5, pp. 279–281, arithmetic Frobenius by squaring in finite extensions of the binary field. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Page 3 and Theorem 7 on p. 6 for cyclotomic factorization and monic integrality. |
| [Finding](#finding) | [Pineda Montoya](../literature/PM26/readme.md#edition) | Hexagon 2612.02055v1 and page convention for the local comparison recorded in R1869. |
| [Finding](#finding) | [Local depth](../../literature/pdf/PM26.pdf#page=11) | Proof of Lemma 2.4, threshold for the local calculation by reuse of R1869 only. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on pp. 3–4, monic translate at two. |
| [Finding](#finding) | [Hensel lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 on p. 18, strict inequality at a dyadic unit and simple residue roots at odd places. |
| [Finding](#finding) | [Milne](../literature/Mil96/Yin_U002.md#mil96-u002) | Version 4.03, III Theorem 4.4 and Remark 4.8 and V Example 5.4, local norm criterion and quadratic product. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Edition identities for Hun74, Bel17, PM26, Con26d, Con26e and Mil96. |
| [Finding](#finding) | [R1872](Yin_R_G1872_v1.md#finding) | Independent review of v26, including the paired moduli, four independent units and both full inverse images. |
| [Finding](#finding) | [R1871](Yin_R_G1871_v1.md#finding) | Independent review of v25 and both J211 files, including its separate angular computation for all 2048 rows. |
| [Finding](#finding) | [R1869](Yin_R_G1869_v1.md#finding) | Independent review of v22 for the arrays, lifting calculation and truncated group algebra. |
| [Finding](#finding) | [R1869 source comparison](Yin_R_G1869_v1.md#dependency-and-source-checks) | Recorded inspection of PM26 p. 11 for the strict local threshold only. |
| [Finding](#finding) | [R1865](Yin_R_G1865_v1.md#finding) | Independent v19 review of the unrestricted cumulative signs and floor products. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | Independent v17 pairing review and scope of the separate source qualification. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Independent v12 review of the unit, fixed lift, orientation, cumulative signs and projection. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 review of common data, admissible sequences and both directions of the negation. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, generator, norm sign and local symbol checks. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent C910 v16 observation and exact trace rank checks. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected scope of G0001 only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question, normalization and completion boundary. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common question only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain and both alternatives for positive total logarithmic measure, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 observation requirement and scope of the classification question as context. |
| [Finding](#finding) | [Classification](../../strategies/Yin_S_G0020.md#classification) | Context for the difference between signed identities and classification in unbounded orders. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Context for the missing uniform estimate under common sign data. |
