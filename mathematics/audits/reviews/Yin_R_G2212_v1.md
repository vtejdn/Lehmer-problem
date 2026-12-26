---
author: Yin
---

# Independent review of scalar primes in translated denominator layers

## Finding

At 2026-12-26T18:40 UTC I found no mathematical gap in the full proof of [C904 v278](../../claims/Yin_C_G0904_v278.md#statement) for the stated sequences, pairs and windows.
In both measures the mass with both scalar primes in any set of \(O(L)\) such primes tends to zero.
The conclusions on ramification, rational prime sets and residue orders follow, including at \(L=d\).
The only outstanding attribution I found concerns the source locator for Eisenstein's criterion.
This intermediate review makes no Task decision and establishes neither alternative for unrestricted total logarithmic Mahler measure.

Sheng Yin is the human author of this record.
I worked as a Codex reviewer in a separate isolated context and took no part in developing or repairing the argument.
I checked the entire 282-line, 19,913-byte working candidate with SHA-256 `41F8F20525D35EC1B867CCC227848ED0E8329D39D89E9C79E66558E321C11A3C`.
The assignment identified the fixed input, the questions to test, the human requirements, the main agent's startup checks and the selection of v276 with two independent reviews.
I formed my initial findings from v278 and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant input selections, review findings, bindings and source evidence.
I used no development dialogue, author defense, drafts or v277.

### Ordered edges and completions

In v275 the embeddings of \(K\) enumerate precisely the ordered pairs in a common set from different labels.
Each first root has \(n-e\) choices for the second, giving \(D=d(n-e)\).
Simultaneous inversion permutes these ordered pairs, also when it interchanges two oriented sets.
Exchanging the exponents permutes the unequal pairs.
Thus each ordered edge with unequal exponents occurs once for each factor family, with weight \((\log p)\,dt/W\) per copy.
The scalar prime at either end uses the image of \(x\) equal to the actual underlying root, including the inverse in the first family.

A local automorphism restricts to the rational splitting field since it permutes the roots.
If it fixes \(z\), it preserves the set containing \(z\), the label restriction and the valuation.
It must preserve the unique neighbor of \(z^a\) at the given depth in the full graph.
Fixing \(w^b\) fixes \(w\) because \(\mathbb Q(w^b)=\mathbb Q(w)\) by the power degree hypothesis.
Exchanging the ends proves equality of the stabilizers and hence equality of the embedded fields, even for nonnormal completions.

For any such ordered pair the image field \(M=\mathbb Q(z,w)\) has degree \(D\) and its completion is \(\mathbb Q_p(z,w)=F\).
At its induced prime \(\mathfrak q\) write \(r,f\) for the ramification index and residue degree.
There are \(m_F=rf\) embeddings inducing \(\mathfrak q\), all giving \(v_p=\operatorname{ord}_{\mathfrak q}/r\).
For nonzero integral \(U,V\) at depth \(t\), the contribution to the log norm of \((U)+(V)\) is
\[
 f\min(\operatorname{ord}_{\mathfrak q}U,\operatorname{ord}_{\mathfrak q}V)\log p
 \ \ge\ f\lceil rt\rceil\log p\ \ge\ m_F t\log p.
\]
Every other contribution is nonnegative.
For the single nonzero trinomial, the sum of its positive archimedean logarithms is at most \(D(\log 3+2\eta)\) since \(h(z^a),h(w^b)\le L\mu/d=\eta\).
These facts give (2) and (3) with the same local degree and no extra division by a quotient degree.

### High valuations and elimination

The whole-block restriction applies eventually because power stability removes torsion quotients of distinct conjugates, reciprocity gives the inverse pairs, and the block sizes tend to infinity.
Two different labels leave an omission in every block.
One can also check this two-root consequence by heights.
A nontrivial relation modulo torsion would force equal absolute exponents by the common positive height, hence equality of positive powers after possibly inverting a root and killing torsion.
Power stability would then identify the labels.

For fixed \(\tau>0\), two valuations at the same prime satisfying the high-depth test still give \(m_Ft\log p\ge\tau D\) at the smaller depth \(t\).
For two distinct trinomials the list has at most six terms in total and all monomial heights are at most \(\eta\).
Over \(\mathbb C[X]\) the content lemma allows monic factors in \(Y\) to be taken over the polynomial ring.
At a simple root of \(1+X^a\) a nontrivial monic factorization reduces to two positive powers of \(Y\).
Both constant terms would vanish there, giving a double zero.
This also covers the degree argument for \(T^i=1+X^a\) with the changed sign.
The distinct trinomial supports have coordinate minima zero, their coefficients are primitive and neither variable divides them.
Thus a distinct pair is coprime in the integral Laurent ring, including when a pair of exponents is equal.
For integral values v276 gives \(D B^+=\log\mathrm N((U)+(V))=o(D)\), contradicting the lower bound \(\tau D\).
The estimate is uniform by applying it to any sequence of violations.

For (4) work modulo the ideal of elements of \(F\) of valuation at least \(t\) in its integer ring.
The two odd powers in the congruences give the same term \(-w^{ijl}\), proving (5) without dividing by any residue characteristic.
The argument includes \(p=2\), \(p=i\) and \(p=j\).
To check irreducibility, take the degree \(i\) extension defined by \(T\) above.
At a primitive \(j\)-th root \(\xi\), \(\xi^i-1\ne0\), so the series for \(X\) at \(T=\xi+s\) has nonzero constant term and nonzero linear term.
It is transcendental over \(\mathbb C\), and the irreducible equation for \(T\) gives the claimed field embedding.
The order of \(T^j-1\) is one.
The powers \(1,Y,\ldots,Y^{a'-1}\) of its \(a'\)-th root have distinct orders modulo \(\mathbb Z\), so a nonzero combination over \(\mathbb C((s))\) has a unique term of least order.
The degree over \(\mathbb C(X,T)\) is therefore \(a'\), including \(a'=1\).
Integers \(u,v\) with \(iu+jv=1\) give \(T=(1+X^a)^u(1+Y^{a'})^v\) in the function field.
Consequently \(Y\) has degree \(ia'\) over \(\mathbb C(X)\), exhausting the degree of \(H\), whose leading coefficient is \(-1\).

The constant terms cancel.
The remaining pure powers have minima zero in both coordinates, so a Laurent translation between supports must be zero.
Their two counts give \(j,i\) and their least positive exponents give \(a,a'\).
The coefficients of \(X^{aj}\) and \(Y^{a'i}\) are \(1\) and \(-1\), excluding any common integer prime and giving coprimality for distinct quadruples in the integral Laurent ring.
For a fixed nonempty prime set with maximum \(q_0\), two such polynomials have at most \(4q_0\) terms in total, coefficients bounded by \(2^{q_0}\) and monomial heights at most \(q_0\eta\).
Eventual nonvanishing for an individual \(H\) also follows by taking the list \((H,1)\) in v276.
The outer roots \(z,z'\) have different labels in one set, so their joint degree is again \(D\), and both generate the same embedded \(F\) by isolation.
Applying the common ideal estimate to two different quadruples at these roots gives the same contradiction as for the trinomials.
For the surviving quadruple, the two outer vertices have unique neighbors at this \(p,t\).
Their root and exponent data recover \(w\) and \(l\), giving at most one configuration for each ordered outer pair.

### Counting and integration

The odd-prime Euler products dominate the odd harmonic sums and their logarithms differ from the prime reciprocal sums by a bounded amount.
Thus one can choose a finite set with \(\lambda\) as large as required, before taking the limit in \(L\).
For a uniform integer up to \(L\), divisibility by distinct selected primes has limiting joint frequencies \(1/(ij)\).
The second moment of the divisor count about \(\lambda\) tends to \(\sum_i(1/i)(1-1/i)\le\lambda\), so the fraction below \(\lambda/2\) is at most \(5/\lambda\) eventually.
For density \(\delta\) choose \(5/\lambda\le\delta/2\).
Counting each divisor of each occupied exponent by the complementary factor gives \(\sum_l c_l\ge\delta L\lambda/4\).
The bound \(\binom{c_l}2\ge c_l-1\) now gives any prescribed \(JL\) by choosing \(\delta\lambda/4-1\ge J\).

If at least \(\epsilon AL\) ordered edges occur with \(A>0\), the bound \(L\) per first root forces at least \(\epsilon A/2\) roots to occupy at least \(\epsilon L/2\) exponents each.
For each such root the second roots are distinct by high-depth uniqueness.
At most two occur per label.
Since \(l=\gcd(il,jl)\), each pair of exponents arises from at most one triple, so discarding at most \(L\) triples per first root removes all repeated outer labels.
Use \(\delta=\epsilon/2\) and \(J>1+2/\epsilon\).
The remaining configurations number at least \((\epsilon A/2)(J-1)L>AL\ge A^2\), contradicting uniqueness for ordered outer pairs.
The two edges share a root and hence a set.
Once a violating subsequence fixes \(\epsilon\), the choice of \(J\) and the finite prime set is independent of its terms, which gives (7) uniformly for fixed \(\tau\) and arbitrary subsets of roots.
The empty subset has count zero.

Each scalar prime supplies \(m\) embeddings of its degree \(m\) completion.
Their images may differ, but each contributes \(1/m\) in (8).
For isolated edges with both scalar primes in \(\mathcal S\), field equality places both roots in the same counted subset.
Integrating the bound \(A_{p,F}L\) below \(\tau D/(m_F\log p)\) with the two copies gives \(2\tau|\mathcal S|/(L-1)\).
Above that depth use (7) up to \(C_0D/(m_F\log p)\), giving \(2C_0 o_\tau(1)|\mathcal S|/(L-1)\).
The global nonisolated error in v275 (20) tends to zero.
For \(|\mathcal S|=O(L)\) the upper limit followed by \(\tau\downarrow0\) proves the claim without requiring uniformity as \(\tau\) varies.

Every represented quotient layer satisfying the test is charged to a qualifying factor at the same depth.
With reduced length \(r_0=(u_1+u_2-b_F)_+\), the missing length is \((r_0-\max(u_1,u_2))_+\) and the twice represented length is \(\min(r_0,u_1,u_2)\).
Both are at most \(\min(u_1,u_2)\), negligible after summation by v275 (18).
This handles actual quotient depths even when \(r_0\) exceeds both factor depths.
Taking all scalar primes over a rational prime set counts exactly \(\sum g_p\).
Since \(g_p\le d\) and the total masses tend to \(2c>0\), a bounded ratio of the set size to \(L/d\) on any subsequence contradicts a fixed positive proportion.

### Scalar ramification and residue orders

In a local Galois closure with inertia \(I_0\) and stabilizer \(H\) of the chosen embedding, the index \([I_0:I_0\cap H]\) is \(r\) by multiplicativity of ramification indices.
The residue extensions are separable and the inertia orders for the two Galois extensions equal their ramification indices.
Thus the \(j=0\) term of v965 (6) is \((1-1/r)\log p\), with all later terms nonnegative.
By the trace index in v965 (1), summing the \(rf\) embedding contributions gives at least \((r-1)f\log p\) per prime of \(E\).
This also agrees with Con26g (4.12) in wild ramification.
The change of integral basis from the maximal order to the power order multiplies the discriminant by the square of the index.
The Vandermonde row bound therefore gives
\[
 \log|\operatorname{disc}E|\le d\log d+2(d-1)\mu.
\]
At \(r\ge2\) and \(rf\log p\ge(\log d)/8\) each prime costs at least \((\log d)/16\), allowing \(O(d)\) of them.

For the rest \(p\le d^{1/8}\) and \(rf\le h_0=\lfloor\log d/(2\log p)\rfloor\).
The \(T_0\) roots of degree at most \(h_0\) have at most \(2\sqrt d\) possible residues.
At least \(T_0^2/(2\sqrt d)-T_0\) ordered distinct pairs collide and each costs at least \((\log p)/h_0^2\) in the polynomial discriminant by the compositum degree bound.
For \(T_0\ge4\sqrt d\) the count is at least \(T_0^2/(4\sqrt d)\).
Including the smaller case gives \(T_0\ll d^{3/4}(\log d)^{3/2}\) uniformly.
Summing over these characteristics costs \(O(d^{7/8}(\log d)^{3/2})=o(d)\), and each prime uses at least one root.
The complete set of ramified scalar primes thus has size \(O(d)\).
At an isolated edge either both ends belong to it or neither does, so the two-end estimate suffices even for \(L=d\).
No assertion about ramification elsewhere over \(p\) follows.

For \(J=\lfloor C J_*\rfloor\) the primes with order at most \(J\) divide some nonzero \(x^j-1\) with \(1\le j\le J\).
In v275 (22) each such \(j\) has weight \(2J+1-j\ge J+1\), and the other log norms are nonnegative.
The powers of conjugate moduli in the determinant cancel by the unit norm.
After division the bound is \(O(d\log(2J)+\mu J^2)\).
The unit \(x\) and \(2\) are independent by a valuation above \(2\) and nontorsion.
AV12 Corollary 1.6 with two numbers in degree \(d\) yields
\[
 (\mu/d)\log 2\ \ge\ d^{-1}(1050\cdot 2^5\log(3d))^{-36}.
\]
Thus \(L\le d/\mu\) eventually implies \(\log J=O_C(\log d)\), while \(\mu J^2\le C^2 L\log(3d)\).
There are \(O_C(L)\) primes of norm at least \(d^{1/8}\) in this set.
The smaller ramified ones are covered by the preceding count, and for smaller unramified ones \(m=f\) puts them in the same low-degree estimate.
The two-end bound applies.
If the common residue field had size at most \(C J_*\), both orders would be at most that cutoff.
When both embeddings induce one scalar prime, they preserve the order of the same residue of \(x\).
For distinct scalar primes the argument only requires one of the two residue orders to exceed the cutoff outside negligible mass.
It supplies no upper bound forcing a short order at the depth charged to the quotient.

### Input evidence and source limits

I checked the selected proved decisions and the corresponding findings at the interfaces used here.
The v275 body through its final prose newline matches the digest in R2203.
For v276, omitting only present lines 337–338 in the separate threshold section from the body digest calculation reproduces the digest in both R2209 and R2210.
The support, nonvanishing and common ideal arguments used here are covered by those findings.
The specialization attribution discussed in R2210 concerns a different conclusion.

The present v965 body through its final prose newline has SHA-256 `28C5217CB01FF68AD4CE9E8EDA370EB7502B3EEE0D5AF1893CF0B6C81166C420`, different from the working file identified in R2186.
I checked the current local argument directly and used R2186 only for the matching formulas.
The finite lattice has rank equal to the local degree by the trace pairing, and filtering modulo a base uniformizer gives \(ef\).
For residue field size \(R\), iteration of \(u\mapsto u^R\) contracts differences of lifts with the same residue.
Thus the closed ring generated by the sum of the limiting lift and a uniformizer contains both and gives every integral element by successive residue expansion.
For this generator the reversed trace pairing with the powers divided by the derivative is triangular with unit diagonal by interpolation.
Trace transitivity gives the tower product of differents.
Counting the lower groups on the generator counts each nonidentity automorphism with multiplicity equal to the integer valuation of its difference on the generator.
Subtracting the stabilizer formula and multiplying by \((\log p)/|I_0|\) gives (6) for the possibly nonnormal scalar field.
No conditional height assertion of v965 enters the proof.

I accept the external statements and conventions at the recorded inspection depths in the source passages below.
I did not reopen source originals, audit their full proofs or repeat the upstream classification of permutation actions.
I found no unsupported mathematical premise.
For attribution, the cited Hun74 passage verifies Gauss's content lemma over a unique factorization domain.
I found no exact source locator for the named Eisenstein criterion in the specified passages, including the analogous trinomial use cited by v275.
An exact reference for the criterion would complete that attribution.
The reduction at a simple zero proves the required case within v278 itself for both applications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v278 statement](../../claims/Yin_C_G0904_v278.md#statement) | All four conclusions, the two measures, both ends, the window quantifiers and the restrictions on interpretation. |
| [Finding](#finding) | [C904 v278 field](../../claims/Yin_C_G0904_v278.md#field) | Stabilizers, equality inside the splitting field, joint degree and the two norm bounds (2)–(3). |
| [Finding](#finding) | [C904 v278 pairs](../../claims/Yin_C_G0904_v278.md#pairs) | Trinomial coprimality, independent inputs and the common high threshold, allowing equal exponents. |
| [Finding](#finding) | [C904 v278 elimination](../../claims/Yin_C_G0904_v278.md#elimination) | Congruences (4)–(5), both degrees, Laurent associates, sparse inputs and recovery of the center. |
| [Finding](#finding) | [C904 v278 density](../../claims/Yin_C_G0904_v278.md#density) | Choice of fixed odd primes, limiting second moment and number of triples in (6). |
| [Finding](#finding) | [C904 v278 sparse](../../claims/Yin_C_G0904_v278.md#sparse) | Uniformity of (7), removal of repeated labels and comparison with ordered outer pairs. |
| [Finding](#finding) | [C904 v278 mass](../../claims/Yin_C_G0904_v278.md#mass) | Reciprocal weights (8), two depth ranges, actual quotient representation and rational prime sets. |
| [Finding](#finding) | [C904 v278 ramification](../../claims/Yin_C_G0904_v278.md#ramification) | Inertia contribution, discriminant budget, small local degrees and the original window. |
| [Finding](#finding) | [C904 v278 residue](../../claims/Yin_C_G0904_v278.md#residue) | Cyclic norms, height scale, norm split, residue field size and the same-prime case. |
| [Finding](#finding) | [C904 v275 statement](../../claims/Yin_C_G0904_v275.md#statement) | Power stability, ordered orbit, heights, (1)–(4), graph, weights and mass limits. |
| [Finding](#finding) | [C904 v275 window](../../claims/Yin_C_G0904_v275.md#window) | Uniform nonvanishing and the height limits for longer windows in (7). |
| [Finding](#finding) | [C904 v275 pools](../../claims/Yin_C_G0904_v275.md#pools) | Distinct vertices, the block discriminant, the log norm cap (13) and both factor means. |
| [Finding](#finding) | [C904 v275 layers](../../claims/Yin_C_G0904_v275.md#layers) | Embedding count, integer orders, real depths, (16) and the mass difference (17). |
| [Finding](#finding) | [C904 v275 overlap](../../claims/Yin_C_G0904_v275.md#overlap) | Common ideal term (18) and the missing and double lengths at quotient depth. |
| [Finding](#finding) | [C904 v275 isolation](../../claims/Yin_C_G0904_v275.md#isolation) | Inversion, exchanged powers, equal-exponent neighbors and global error (20). |
| [Finding](#finding) | [C904 v275 orders](../../claims/Yin_C_G0904_v275.md#orders) | Scalar cyclic norms and the weighted determinant inequality (22). |
| [Finding](#finding) | [C904 v275 primes](../../claims/Yin_C_G0904_v275.md#primes) | Reciprocal completion degrees (23), joint bound (24) and one-prime comparison (25). |
| [Finding](#finding) | [C904 v275 small-primes](../../claims/Yin_C_G0904_v275.md#small-primes) | Polynomial discriminant and the uniform low-degree root count inside (26). |
| [Finding](#finding) | [C904 v276 statement](../../claims/Yin_C_G0904_v276.md#statement) | Integral Laurent gcd, bounded support and coefficients, small monomial heights, nonvanishing and (2)–(3). |
| [Finding](#finding) | [C904 v276 sublevel](../../claims/Yin_C_G0904_v276.md#sublevel) | Tail estimate (5) used in the fixed and moving support argument. |
| [Finding](#finding) | [C904 v276 calibration](../../claims/Yin_C_G0904_v276.md#calibration) | Coprime specialization and fixed-list calibration (7) behind the accepted estimate. |
| [Finding](#finding) | [C904 v276 fixed](../../claims/Yin_C_G0904_v276.md#fixed) | Passage from the fixed global height limit to the positive finite term. |
| [Finding](#finding) | [C904 v276 moving](../../claims/Yin_C_G0904_v276.md#moving) | Preservation of coprimality and the subsequence argument for moving exponents. |
| [Finding](#finding) | [C904 v276 coefficients](../../claims/Yin_C_G0904_v276.md#coefficients) | Initial nonvanishing argument for finitely many distinct monomials. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | Bounded measure, compressed degree, growing blocks and omissions. |
| [Finding](#finding) | [C345 v270 rank](../../claims/Yin_C_G0345_v270.md#rank) | Whole-block restriction and independence of the two labels in each application. |
| [Finding](#finding) | [C345 v965 normalization](../../claims/Yin_C_G0345_v965.md#normalization) | Trace index, completion weights and log discriminant identity (1). |
| [Finding](#finding) | [C345 v965 local](../../claims/Yin_C_G0345_v965.md#local) | Lattice rank, local degree and ramification. |
| [Finding](#finding) | [C345 v965 generator](../../claims/Yin_C_G0345_v965.md#generator) | Integral generator used to compute the lower ramification groups. |
| [Finding](#finding) | [C345 v965 dual](../../claims/Yin_C_G0345_v965.md#dual) | Local trace dual, derivative and tower identity (3). |
| [Finding](#finding) | [C345 v965 hilbert](../../claims/Yin_C_G0345_v965.md#hilbert) | Decomposition group, stabilizer, inertia orbit and the term of index zero in (6). |
| [Finding](#finding) | [C904 v274 torsion](../../claims/Yin_C_G0904_v274.md#torsion) | Only the simple-root Eisenstein passage cited by v275 in its overlap argument, for the attribution check. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for primitive products over an arbitrary unique factorization domain, applied over \(\mathbb C[X]\). |
| [Finding](#finding) | [AV12 U002](../literature/AV12/Yin_U002.md#product) | Published Corollary 1.6, p. 359, product of absolute heights for \(x,2\) in degree \(d\). |
| [Finding](#finding) | [AV12 inspection](../literature/AV12/Yin_U002.md#argument) | Statement, conventions and recorded limits of the source proof inspection. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Natural log total measure and absolute height in v275 and v276. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Prime-ideal exponent, absolute norm and division by ramification in the two finite-place formulas. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | Trace dual and discriminant in Theorem 4.8 and the lower bound in (4.12) for the local check. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC and 09ED for inertia and surjectivity on the separable residue extension. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | v275 ordered orbit, total masses, actual depths, isolation, scalar norms and prime estimates. |
| [Finding](#finding) | [R2209](Yin_R_G2209_v1.md#finding) | v276 integral values, separate finite terms, moving exponents and nonvanishing. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | Independent v276 coverage of (2)–(3), nonvanishing and scope of its attribution observation. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | v270 rank argument at the bounded-measure hypotheses, with its upstream limits. |
| [Finding](#finding) | [R2186](Yin_R_G2186_v1.md#finding) | Matching local weights, trace determinant and different formulas of v965 only. |
