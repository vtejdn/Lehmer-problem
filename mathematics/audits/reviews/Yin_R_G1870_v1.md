---
author: Yin
---

# Exact denominators and constant signatures in the dyadic tower

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T12:23 UTC I found the full [C933 v24 dichotomy](../../claims/Yin_C_G0933_v24.md#statement) and [arithmetic equivalence](../../claims/Yin_C_G0933_v24.md#actual) supported, including the two divergence tests, the individual order-seventeen factors and the fixed odd-power extension.
I found no blocking mathematical defect or unresolved source premise at this scope.
The result gives neither a uniform positive lower bound for \(\limsup_N(\log\mathrm N J_N)/D_N\) nor a resolution of Lehmer's problem.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, defense or coordination with the simultaneous reviewer of v22.
I received the fixed locators, digests and requested checks and verified both working files before inspecting either.
The inputs below precede any later decision append.

| C933 input | Lines | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| v24 | 1–259 | 15225 | 8AE6699A8B30D64F3A87451D7AC2E8A7D60CC4FEAED916BF963F15B52F2A7CED |
| v22 | 1–460 | 26959 | E243D5130854891B014A0FAC17ADBD32314DEA94A356EE3FA3042446D10174C7 |

After reading the rules and Task context I examined v24, then the mathematical arguments in v22, v17, v19, v12 and v11, the necessary earlier inputs, source units and J209.
I formed my first findings, including the finite recalculation, before consulting the earlier assessment tables or review findings.
I then compared the selected decisions, prior findings and bindings with the actual uses and checked the source comparisons below.
I assessed the required v22 argument directly before seeing any verdict on that file.
At 2026-12-15T12:29 UTC, after recording my finding, I checked the newly appended [v22 decision](../../claims/Yin_C_G0933_v22.md#decision-odd-prime-pushforward) and its selection of [R1869](Yin_R_G1869_v1.md#finding).
The original 26959 bytes still match both reviews, and the selection covers the pushforward and recovery arguments examined below.
I found no local `mathematics/erratum.md`.
This is an agent review of the specified mathematics, without proof-assistant verification or a Claim or Task decision.

### Orders after folding

On both sides every nontrivial class contains two elements because all orders are odd.
If a class maps to a nontrivial class, exactly one of its two orientations maps to a prescribed orientation of the image.
Thus the parity at an oriented root equals the parity of the number of source classes over the image class.
Adding the counts at the two opposite image roots would count every class twice.
Classes sent to the identity disappear, and equal images which cancel remain equal under every later multiplier.
This verifies composition and identifies the operation on inverse pairs with the root operation in v22.

For each pair in the collection, closure under positive odd multipliers and uniqueness of the second member imply (4).
If \(p\nmid d_A\), arbitrarily high powers of the odd prime \(p\) fix \(A\) and therefore \(B\).
Taking the exponent at least \(v_p(d_B)\) removes the entire \(p\)-part of every image order.
This proves the prime exclusion and settles the induction base \(d_A=1\), including empty sets.

Suppose \(v=v_p(d_B)>u=v_p(d_A)\ge1\).
Then \(v\ge2\), and a class represented by \(x\) of order \(p^vt\) with \(p\nmid t\) has nontrivial image \(px\) of order \(p^{v-1}t\).
Every preimage of that orientation has order \(p^vt\).
With \(U\) as in v24, \(t\mid U\) and \(p\nmid2U\).
The \(p\) multipliers \(1+2jp^{v-1}U\) give the same image after multiplication by \(p\), and their values on \(x\) are distinct since no nonzero difference of indices has a factor \(p\).
They exhaust the oriented fiber by the degree bound for the root equation and the kernel size on the angle side.
None are identified by folding since that would make \(px=-px\).

Each multiplier is odd and fixes \(A\) pointwise since \(v-1\ge u\) and \(U\) contains the prime-to-\(p\) part of \(d_A\).
It is a unit modulo \(d_B\) since it is one modulo \(p\) and modulo every other prime divisor of \(d_B\).
Its action on \(B\) therefore has no collisions, and (4) makes it a permutation.
The fiber in \(B\) has exactly \(p\) classes, so the image contributes to \(pB\) with odd multiplicity.
Every order in \(pA\) divides \(d_A/p\), even after deletion and cancellation.
Strong induction on the first least common multiple gives \(d_{pB}\mid d_{pA}\), impossible since their \(p\)-exponents are respectively at least \(v-1\ge u\) and at most \(u-1\).
For the opposite divisibility the reversed collection is closed and has the required uniqueness in its new first coordinate.
The same induction now decreases \(d_B\), with the oriented fiber argument valid in the root group as well.
Neither induction assumes equality of orders from equality of repetition times.

### The two recoveries and the bounded case

Squaring and inversion preserve the residue multiplicities, and \(r(0)=1\) excludes the root one.
Inverting the roots in v12 (1) gives exactly \(x_{R,N}\) after parity reduction.
The coefficient of \([3b]\) in \(B\) is \(1+S_N(1,b)\), so (A) gives \(W_N(x_{R,N})=w_N\) with the involution and the degree term as stated.
The multiplier times its involute is one.
With one coordinate per sign pair, the coefficient dot product is therefore preserved by \(W_N\).

Two unequal finite cut sets differ in their prefix sums just below the largest differing cut, on an interval eventually sampled at every level.
For roots the polynomial formed from one trace per inverse pair has nonzero constant term and is squarefree, since a trace determines the two roots of its quadratic and a nonidentity root in characteristic two differs from its inverse.
Squaring permutes its factors.
On a common tail \(D_N\) exceeds both trace degrees, including degree zero.
Equality of the transformed arrays gives equality of the signatures up to a constant.
In v12 (2) a nonsquare product would have a least odd exponent \(m\) and order \(2m\le N-4\) in the parameter \(Z+1\), incompatible with either constant array.
Thus the product is a square and the two squarefree polynomials coincide.
This proves both uniqueness hypotheses without assuming the desired denominator equality.

The gap equation of v12 pairs upper gaps at \(k,N-k\), with the central gap left over.
Consequently \(J\) is nondecreasing, and a bounded count stabilizes with exactly one changed lift per changed gap and no central change.
The labels are even, nonzero and distinct modulo sign.
I checked the following two steps from these labels to a fixed angular set.

* In v17 the isometric pairing gives a period in the level exponent independent of the test modulus \(k=2^t\).
  The condition \(4k^2\mid N\) makes the endpoint displacements even multiples of the summand period \(2kd\) when the levels agree in phase.
  The reflected prefixes and the cutoff rounded up to an even integer include the carry at \(k-1\).
  For irrational labels the periodic or minimal shift argument produces equal futures with unequal real pasts in some coordinate.
  Opposite constant tails representing the same binary value eventually round to the same endpoint.
  Rational tails cancel at the common phase, and integral offsets within each irrational group no longer carry across the chosen digit.
  Fixing \(s\) and then each \(k\) permits separate late windows for \(k,2k\), whose two lifts kill the constant in (10).
  Clearing all denominators before comparing exponents uses injectivity on each finite support by reduction modulo a sufficiently large power of two.
  The ordered expansions are locally finite below each weight bound.
  There is at most one rational slope per ordered pair of irrational groups, so one late position gives (12) simultaneously for every possible denominator.
  Shifting that common residue by one excludes every denominator greater than one, with maximal slope or maximal numerator leaving only the original occurrence at denominator one.
  Irrational ratios remove at most one intersection per competing progression in the odd case or one choice per numerator in the even case.
  The available interval grows in the latter case.
  This proves rationality for the very labels needed in v19.
* In v19 the auxiliary integer \(p\equiv3\bmod8\) need not be prime.
  The exponent congruences are compatible even when their moduli have common divisor two, and the upper conductor can be chosen separately for every lower \(K\) and power \(p^n\).
  The carries in (7) include the full and empty sums, and reflection of the zero-sum primitive cancels the total excess in (8).
  At \(K\) the replacement cutoff is even and differs by less than one from the scaled fraction, so the count in (9) holds for arbitrarily large auxiliary indices at that same \(K\).
  Differences of (10) test all translates of a unit, and projection kills the resulting constant.
  Equality of the finite gap sets then precludes dropped or coincident labels.
  The even representatives of absolute value below \(H\) give distinct interior fractions up to sign, permuted by folded doubling.
  The strict error below one at each even midpoint puts every odd sample on the correct side.
  The first bit is the parity of the upper jump count, fixing the prefix constant also for empty sets.

Thus v19 supplies (5) on a tail, with no assumption that the limits in v17 were already distinct or interior.

### Closure at every odd prime

I checked v22 (1)–(2) for the full collection in v24, including empty sets and \(p\mid dH\).
Inversion, squaring and folded doubling transport fibers bijectively and preserve their parities.
For the auxiliary \(Y_{t,N}\), the complete trace product gives the bit \(\delta_t+\lfloor tb/N\rfloor\) under \(W_N\).
The fixed unit lift calculation in v12 works at arbitrary odd \(t\), even above the degree cutoff for defining \(\eta_N\).
This permits every auxiliary pairing at the same lower conductor.

For \(a=p^n3^m\) the choice of \(n\) gives \(v_p(L)=v_p(a)-h_p\).
For \(p=3\) one uses \(v_p(a)=n+m\), and otherwise the order modulo \(3^m\) contributes no \(p\)-part.
Thus \(2^L=1+ca\) with \(p\nmid c\), and \(a^2\) is divisible by \(pa\).
The free exponent \(j\) in \(K2^{jL}\) realizes each required lift since \(Kc\) is a unit modulo \(p\).
The exponent can be taken arbitrarily large, so the pair's own tail suffices.

In (4) the representatives congruent to one modulo four count each pair once, and the term with product one sums to zero because \(N/4\) is even.
In (5) filtering exponents \(4j+1\) gives the inverse argument for \(p\equiv3\bmod4\).
The common roots cancel with identical exclusions.
On the remaining fibers the orders have \(p\)-parts \(p^{v_p(a)+1}\) and \(p^{v_p(a)}\), both larger than the \(p\)-part of \(d\).
Thus the filtered terms have no poles.
For the two sums defining \(C_\alpha(a)\) the difference is regular even when both individual terms have poles.
The constant Laurent coefficient at a pole uses \((1+u)^k\bmod u^6\), determined by \(k\bmod8\) also for negative \(k\).
This justifies periodicity of the discarded part of (6).
Inverting both variables adds only another such sum, and roots mapping to one cancel in inverse pairs before any singular value is introduced.

In the angular calculation an integral \(t\theta\) contributes zero at the last threshold in (8).
For \(p\nmid j\) the shifts run through all \(4i/p\bmod4\), and the doubled cosine product gives (9) with no zero factor.
The multiples of \(p\) give the canceled prefix exactly.
Reflecting an incomplete period after (10) retains the endpoint correction when \(tv\) is integral.
It is periodic in the same residue data, and an integral \(p\theta\) contributes zero.
The three residues of \(pa,a,a/p\bmod8M\) evolve by multiplication by three on a fixed finite set.
Hence one eventual period \(T\) suffices independently of \(K\), even if thresholds for the pairings depend on \(K\).

At each fixed \(K\) the large powers of three still give all translates.
Differencing at distance \(T\) gives the annihilation in v22 (12)–(13).
The coherent \(G_{p,K}\) is nonzero at some finite level by the two open intervals of different floors.
Its order in \(1+[3]\) then stays fixed under truncation.
The other factor has order \(2^{v_2(T)}\) at sufficiently large levels.
The resulting loss \(C\) is independent of \(K\).
Both the root sum and the folded prefixes project coherently, so projection from \(D_{K'}-C\ge D_K\) makes the discrepancy zero at \(K\).
This verifies closure without a coprimality restriction or an interchange of limits.
The radical argument alone would only identify the prime support.

### All levels and the order-seventeen tests

The two uniqueness properties and closure now give \(\operatorname{lcm}_{\theta\in E}\operatorname{den}(\theta)=d_R\) by the two inductions.
On projection from \(2N\) the tests for one cut at \(y=b/N\) are \(y<2\theta\) and \(y>1-2\theta\).
For \(\theta<1/4\) only the first can hold, and for \(\theta>1/4\) it always holds.
Odd denominators exclude ties.
The sum of the two test bits gives exactly the folded cut, and invariance gives (1) down to every level in range.
With \(d=d_R\), distinct cuts have spacing at least \(1/d\) and distances from the left and right ends at least \(1/d\) and \(1/(2d)\), respectively.
At levels in range with \(N\ge4d\) the mesh \(2/N\) and endpoint omissions \(1/N\) leave a sample in every intervening and exterior interval.
For \(d=1\) there are no cuts.
This proves (2), and monotonicity rules out any earlier excess in the bounded alternative.
A strict increase between two levels at or above the stated threshold also excludes that alternative.
Unbounded monotone counts tend to infinity.

I checked the reciprocal lifts of the two quartics by binomial expansion.
Their degree-eight coefficient masks are `0x139` and `0x1D7`, whose product over \(\mathbb F_2\) is \(\sum_{j=0}^{16} Z^j\).
The order of two modulo seventeen is eight, with fourth power minus one.
Thus each mask gives one orbit with four inverse pairs and \(d_R=17\).
At \(N=128\), independently of the verifier's cyclic inverses, I solved the binary linear system \(r(t)L=t r'(t)\) in the 128 coefficient positions by elimination.
I retained the odd entries, solved the \(32\times32\) system for \(E_N\) using the matrix with entries \(B(ba^{-1})\) in angular order, and evaluated (A) directly at each odd representative.
Each computed string agrees in every position with its corresponding string in v24.
Each has 16 changes in the 31 consecutive comparisons, exceeding eight.
I also inspected J209's indexing and orbit routines and ran `check_orbits` and the two relevant `transform` evaluations in memory.
The verifier matches R1858 byte for byte.
Restoring just the two former README headings on lines 21 and 30 in memory reproduces its reviewed digest.
I use only the factorization, orbit and \(128\) evidence here, without relying on the ideal searches or extrapolating finite counts.

The complete product has eight simple cuts eventually by v12.
If a fixed odd power gives either single orbit, bounded variation of the original array would give (5) for its image by finitely many pushforwards, hence bounded variation there too.
This contradicts the preceding test.
Inversion preserves the root set, so a change of sign of the exponent has no effect.

### Actual ideals and the arithmetic equivalence

The v11 hypotheses apply to one fixed monic irreducible reciprocal \(P\) of degree \(2g\) with positive total log measure and all power degrees preserved.
There are no torsion roots.
The powered lists give integral monic trace polynomials, with distinct fourth powers and distinct traces of different inverse pairs.
At any prime ideal of odd residue characteristic dividing \(Q_4(t_N)\), the corresponding root of the reduced \(P\) has order \(4N\) because its fourth power has order \(N\).
The resultant transfers that order to a prime in the original field.
The v6 discriminant charge applies with prime parameter two, \(b=1\) and preserved degree at two.
Outside the two sign classes a lifted Frobenius power gives distinct conjugates after possible inversion with coincident squares modulo the prime.
The divided difference is a unit since the order is prime to the residue characteristic.
The fixed nonzero discriminant of \(F_2\) therefore leaves only finitely many exceptional orders.
On a tail \(p\equiv\pm1\bmod4N\), so the trace primes have degree one and the ideal signature is defined.

In the dyadic field \(v_2(t_N)=1/D_N\), and distinct nonzero terms of a monic trace polynomial of degree \(g<D_N\) have distinct valuation fractions.
Two coefficient gains under squaring give congruence modulo eight for the fourth powers of lifts of the same residue polynomial, allowing multiplicities.
The ratio differs from one at depth at least \(3-g/D_N>2\), sufficient for the strong square test.
The odd-place symbol of a unit is its residue character to the valuation of the second argument.
For nonsquare residue every norm has even valuation and every unit lifts as a norm by the intersecting residue square sets and a unit partial derivative.
The product formula with the real signs thus gives \(S_Nr+v+c_N(J_N)=0\), where \(r\) here is the real sign vector.
The product of the units in the orbit is \(-1\), and the translates of the odd-sum row form a basis, so inversion yields the stated zeroth equation of v11.
No uniformity in \(P\) is needed.

For the v12 transform the same sign calculation on global representatives yields \(D_N\) independent local unit classes of norm a sign.
Modulo eight the kernel of squaring consists of the two classes \(\pm1\bmod4\), each with \(2^{D_N}\) lifts.
The norm quotient by signed squares removes at least one dimension by the minimal positive depth among nonidentity norms congruent to one modulo four.
This gives precisely the needed generation.
The fixed lift has norm a sign by the recurrence to \(t_4=0\).
Reduction one level higher and norm descent combine each pair of exponents once and give the sign exponent \(\deg r+\sum_a e_a\).
The factor at zero adds \(e\), giving the degree term \(g\) in (A).

The real contribution has at most \(g\) changes, so subtracting that many from a diverging count still gives divergence.
A trace in \((-2,2)\) has exactly a unit-circle inverse pair above it, and every such original pair gives one simple zero of \(Q_4\) there.
A rational angle or an endpoint would force torsion.
Thus the \(b(P)\) real changes are fixed, irrational and disjoint from the rational cuts.
Fine grids eventually separate their union, giving the exact sum in (3).

Infinitely many constant signatures force \(b(P)=0\) and \(E=\varnothing\).
By (6) the latter forces \(R=\varnothing\), and the reciprocal reduction has the additional factor \((z+1)^{2e}\) of even multiplicity.
Even multiplicity at every root is equivalent to being a square over \(\mathbb F_2\), since halving the multiplicities preserves Frobenius invariance.
Conversely a square gives \(w_N=0\) directly.
When \(b(P)=0\), a real trace must lie outside \([-2,2]\) and its inverse roots are real.
A nonreal original root with real fourth power would collide with its conjugate, so each such power is positive and different from one.
All real traces therefore exceed two.
Their number has parity \(g\) and the remaining factors pair positively on the interval.
Hence \(f_0=g\bmod2\), canceling \(\eta_N(q)\) and giving eventual zero, which implies constancy infinitely often.

### Evidence and limits

The pre-assessment mathematical texts of v17, v19, v12 and v11 match the digests in R1863, R1865, R1858 and R1855.
I checked the selected older passages and used earlier findings only for the scopes bound below.
For C917 v42 I used R1565 for its source comparison and matched the 12017-byte text against R1571.
For C917 v50 restoring the earlier opening of line 281 through the comma in memory reproduced R1574's 17629-byte input.
The local unit count is unchanged.

I accepted the recorded source statements at their checked hypotheses, without a new audit of the underlying external proofs.
The dyadic fields contain the second roots of unity and the Hensel tests take place in the indicated complete fields.
I checked the attribution for the unit method in DDK19, the lifting comparisons in PM26b and the binomial convention on the rendered page of Vat06.
The display following Lemma 2.3.1 omits division by \(n!\), as recorded in the v17 decision.
No literal agreement with that display is required for the finite-support argument.
For v22 I checked Conrad's Theorem B.1 on p. 8 of Con26c with \(b=2^{e_p}\in1+p\mathbb Z_p\) and positive exponent \(u\), giving the valuation in the conductor calculation.
I also checked [DLMF 4.21.35](https://dlmf.nist.gov/4.21.E35) with \(n=p\) and argument \(\pi(y+1)/2\).
Doubling the shifts introduces \((p-1)/2\) sign reversals, canceling the sign on the multiple angle.
The proof in v22 also derives the required identities directly.

For \(D_N>g\) the full value \(Q_1(t_N)\) retains all \(g\) free coefficients by the trace basis and the degree of \(t_N\).
The sign tests make no such recovery assertion and give no inference from a zero signature to the unit ideal.
Negating v11 (6) requires for every \(\varepsilon>0\) one choice of \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) throughout a tail, using \(\varepsilon/2\) for the converse to a strict upper-limit inequality.
No implication from such a violation to a sequence of positive total log Mahler measures tending to zero is established here.
The unrestricted alternative remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Dichotomy](../../claims/Yin_C_G0933_v24.md#statement) | All hypotheses, normalization, unique set, (1)–(2), both finite tests and both order-seventeen assertions. |
| [Finding](#finding) | [Actual signatures](../../claims/Yin_C_G0933_v24.md#actual) | Fixed polynomial, full power degrees, ideal, (3) and all three equivalent conditions. |
| [Finding](#finding) | [Multiplication on classes](../../claims/Yin_C_G0933_v24.md#denominators) | Composition, oriented fiber size, identity, prime exclusion, strong induction and reversal. |
| [Finding](#finding) | [Transform application](../../claims/Yin_C_G0933_v24.md#correspondence) | Closure, mutual uniqueness, (5)–(6), bounded and unbounded cases, descent and spacing at all allowed levels. |
| [Finding](#finding) | [Split orbits](../../claims/Yin_C_G0933_v24.md#seventeen) | Exact factors and vectors, consecutive changes, complete product and fixed odd-power descent. |
| [Finding](#finding) | [Real and dyadic signs](../../claims/Yin_C_G0933_v24.md#arithmetic) | Actual equation, simple irrational cuts, eventual separation, square condition and both parity cancellations. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v24.md#scope) | Provenance, prime powers versus radical, full observation, norm and Task limits. |
| [Finding](#finding) | [v22 arrays](../../claims/Yin_C_G0933_v22.md#statement) | Root and angular hypotheses, reflection, stability, parity and composition. |
| [Finding](#finding) | [v22 (1)–(2)](../../claims/Yin_C_G0933_v22.md#pushforward) | Conditional tail equality, arbitrary odd primes including common factors, and fixed finite iteration. |
| [Finding](#finding) | [v22 pairing](../../claims/Yin_C_G0933_v22.md#proof) | Counting once per sign pair, all odd indices, isometry and equality on the tail. |
| [Finding](#finding) | [v22 conductors](../../claims/Yin_C_G0933_v22.md#lifts) | Exact order lifting, the case three, simultaneous congruences, individual thresholds and common period. |
| [Finding](#finding) | [v22 root sums](../../claims/Yin_C_G0933_v22.md#residues) | Geometric sum, filtering, omitted terms, subtraction and full fibers in (4)–(6). |
| [Finding](#finding) | [v22 Laurent coefficients](../../claims/Yin_C_G0933_v22.md#poles) | Regular difference, negative exponents, periodic part, inversion and deletion of one in (7). |
| [Finding](#finding) | [v22 angular averages](../../claims/Yin_C_G0933_v22.md#angles) | Threshold ties, cosine signs, multiples of the prime, reflection and periodic errors in (8)–(11). |
| [Finding](#finding) | [v22 vector recovery](../../claims/Yin_C_G0933_v22.md#translates) | Translated tests, bounded loss, coherent truncation, projection to a fixed level and (2). |
| [Finding](#finding) | [v22 recoveries](../../claims/Yin_C_G0933_v22.md#radical) | Each uniqueness direction, squarefree trace polynomials, empty cases and the scope of (14). |
| [Finding](#finding) | [v22 source and logical limits](../../claims/Yin_C_G0933_v22.md#limits) | Use of v19, scope of the radical and distinction from the norm assertion. |
| [Finding](#finding) | [v22 selection](../../claims/Yin_C_G0933_v22.md#decision-odd-prime-pushforward) | Subsequent selection of the unchanged argument at all odd primes and both recoveries, checked after the direct finding. |
| [Finding](#finding) | [v17 theorem](../../claims/Yin_C_G0933_v17.md#statement) | Bounded variation implies rational nonzero coherent labels up to sign, including the empty set. |
| [Finding](#finding) | [v17 gap reduction](../../claims/Yin_C_G0933_v17.md#proof) | Reflected coefficients and the stabilized gap labels in (2). |
| [Finding](#finding) | [v17 (3)–(5)](../../claims/Yin_C_G0933_v17.md#pairing) | Involution, dot product, root sums, restricted auxiliary floor formula and projection. |
| [Finding](#finding) | [v17 common period](../../claims/Yin_C_G0933_v17.md#periodic) | Moving index, residue calculation, period independent of test modulus and moving endpoints. |
| [Finding](#finding) | [v17 prefixes](../../claims/Yin_C_G0933_v17.md#prefixes) | Vanishing half sum, orientation, full reflected prefix and (8). |
| [Finding](#finding) | [v17 carries](../../claims/Yin_C_G0933_v17.md#tails) | Odd cutoff, wrap at the last residue, compatible series and constant term. |
| [Finding](#finding) | [v17 limiting sequences](../../claims/Yin_C_G0933_v17.md#digits) | Phases, integral offsets, common future, periodic and minimal cases and binary ambiguity. |
| [Finding](#finding) | [v17 two windows](../../claims/Yin_C_G0933_v17.md#limits-of-windows) | Interval sizes, fixed truncations, two lifts and the passage to (10). |
| [Finding](#finding) | [v17 independence](../../claims/Yin_C_G0933_v17.md#independence) | Finite injection, clearing repeated denominators and locally finite ordered expansions. |
| [Finding](#finding) | [v17 (11)–(12)](../../claims/Yin_C_G0933_v17.md#congruences) | Finite rational slopes and simultaneous congruence with an odd modulus independent of the window. |
| [Finding](#finding) | [v17 odd groups](../../claims/Yin_C_G0933_v17.md#odd-groups) | Progressions, maximal slope, forbidden residues and isolated intersections. |
| [Finding](#finding) | [v17 even groups](../../claims/Yin_C_G0933_v17.md#even-groups) | Distinct numerators, maximal multiplier and the surviving choice of denominator. |
| [Finding](#finding) | [v17 limiting locations](../../claims/Yin_C_G0933_v17.md#real-signs) | The error by residue class alone allows endpoints and coincidences. |
| [Finding](#finding) | [v17 limits](../../claims/Yin_C_G0933_v17.md#scope) | Rationality alone supplies no location separation or ideal norm bound. |
| [Finding](#finding) | [v17 selection](../../claims/Yin_C_G0933_v17.md#decision-rational-jump-labels) | Exact proof and R1863, with the corrected binomial convention. |
| [Finding](#finding) | [v19 conditional theorem](../../claims/Yin_C_G0933_v19.md#statement) | The same labels, common odd denominator, (1)–(2), doubling and exact tail samples. |
| [Finding](#finding) | [v19 all-index pairing](../../claims/Yin_C_G0933_v19.md#proof) | Involution, degree correction, cumulative sign, no auxiliary degree restriction and (3)–(4). |
| [Finding](#finding) | [v19 conductors](../../claims/Yin_C_G0933_v19.md#indices) | Composite auxiliary powers, simultaneous congruences and order of choices. |
| [Finding](#finding) | [v19 residue comparison](../../claims/Yin_C_G0933_v19.md#carries) | Negative residue, full and empty thresholds, periodic primitive and (6)–(8). |
| [Finding](#finding) | [v19 folded gaps](../../claims/Yin_C_G0933_v19.md#prefixes) | Replacement labels, coherence, initial bit and full reflection. |
| [Finding](#finding) | [v19 comparison](../../claims/Yin_C_G0933_v19.md#comparison) | Integral case, both cutoffs, no lower bound depending on the auxiliary index and (9)–(10). |
| [Finding](#finding) | [v19 recovery](../../claims/Yin_C_G0933_v19.md#translates) | Product rule, generator and unit, constant removal, equality of labels and doubling. |
| [Finding](#finding) | [v19 cuts](../../claims/Yin_C_G0933_v19.md#cuts) | Strict odd sampling, distinct interior fractions, exact orientation and uniqueness. |
| [Finding](#finding) | [v19 limits](../../claims/Yin_C_G0933_v19.md#limits) | Rationality premise, attribution, observation and the open classification. |
| [Finding](#finding) | [v19 selection](../../claims/Yin_C_G0933_v19.md#decision-frobenius-stable-angular-cuts) | Conditional statement and proof selected with R1865, excluding the need for its separate orbit criterion. |
| [Finding](#finding) | [v12 conventions](../../claims/Yin_C_G0933_v12.md#statement) | Fields, angular order, sign matrix, degree range and degree zero. |
| [Finding](#finding) | [v12 transform](../../claims/Yin_C_G0933_v12.md#transform) | Arrays and multiplication, coefficient counted once, (A), (B), (1) and (2). |
| [Finding](#finding) | [v12 root coefficients](../../claims/Yin_C_G0933_v12.md#coefficients) | Odd parts, multiplicities, special denominator, generator and unit test. |
| [Finding](#finding) | [v12 local square classes](../../claims/Yin_C_G0933_v12.md#local) | Global representatives, real signs, independence and signed norm count. |
| [Finding](#finding) | [v12 fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Two digit gains, factor at zero, depth, fixed identity and norm to conductor four. |
| [Finding](#finding) | [v12 exponent recovery](../../claims/Yin_C_G0933_v12.md#proof) | Reduction one level higher, sign pairs, norm descent and reversal in (A). |
| [Finding](#finding) | [v12 (2)](../../claims/Yin_C_G0933_v12.md#injectivity) | Individual degree bounds, product order and both constant arrays. |
| [Finding](#finding) | [v12 complete orders](../../claims/Yin_C_G0933_v12.md#complete) | Cyclotomic factors, trace pairs, cumulative unit and sign at arbitrary degree, complete product cuts. |
| [Finding](#finding) | [v12 projection](../../claims/Yin_C_G0933_v12.md#projection) | Reduction of group elements, symmetric arrays and the constant term in (B). |
| [Finding](#finding) | [v12 gap counts](../../claims/Yin_C_G0933_v12.md#variation) | Disjoint pairs, central gap, monotonicity and coherent nonzero labels. |
| [Finding](#finding) | [v12 order seventeen](../../claims/Yin_C_G0933_v12.md#finite) | Trace factorization, Frobenius orbits and complete product spacing. |
| [Finding](#finding) | [v12 scope](../../claims/Yin_C_G0933_v12.md#limits) | Separation of the transform from the arithmetic transfer, finite scope and observation. |
| [Finding](#finding) | [v12 selection](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | Adopted transform and R1858, including the two later heading edits. |
| [Finding](#finding) | [v11 conventions](../../claims/Yin_C_G0933_v11.md#statement) | Degree-one primes, odd valuation ideal, character and signature including the unit ideal. |
| [Finding](#finding) | [v11 dyadic input](../../claims/Yin_C_G0933_v11.md#signs) | Trace powers with multiplicity, fourth-power lift, Hilbert vector and fixed initial function. |
| [Finding](#finding) | [v11 arithmetic data](../../claims/Yin_C_G0933_v11.md#chains) | Fixed polynomial hypotheses, actual ideals, admissible tail and (4) at index zero. |
| [Finding](#finding) | [v11 estimate](../../claims/Yin_C_G0933_v11.md#criterion) | Uniform quantifier in the proposed lower bound (6) only. |
| [Finding](#finding) | [v11 degree-one support](../../claims/Yin_C_G0933_v11.md#prime-budget) | Eventual congruence and splitting for divisors of the fourth trace value. |
| [Finding](#finding) | [v11 projection convention](../../claims/Yin_C_G0933_v11.md#norm) | Zeroth projection and distinction from the higher projected equations. |
| [Finding](#finding) | [v11 local comparison](../../claims/Yin_C_G0933_v11.md#dyadic) | Two digit gains at the fourth power, valuation fractions and strict square test. |
| [Finding](#finding) | [v11 sign identity](../../claims/Yin_C_G0933_v11.md#reciprocity) | All places and the real function at index zero, including exclusion of dyadic zeros. |
| [Finding](#finding) | [v11 negation](../../claims/Yin_C_G0933_v11.md#implications) | Tail inequality versus strict upper limit and the scope of a violation. |
| [Finding](#finding) | [v11 observation](../../claims/Yin_C_G0933_v11.md#scope) | Retention of the original trace value and fixed-polynomial threshold. |
| [Finding](#finding) | [v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Selected actual tower and R1855 at the sign and support interfaces. |
| [Finding](#finding) | [v9 notation](../../claims/Yin_C_G0933_v9.md#statement) | Dyadic conductors, embedding indices, signature matrix of the units and ideal characters. |
| [Finding](#finding) | [v9 field and units](../../claims/Yin_C_G0933_v9.md#proof) | Trace degree, integral basis, splitting, norm sign, generator and invertibility for every conductor. |
| [Finding](#finding) | [v9 original order](../../claims/Yin_C_G0933_v9.md#support) | Trace pairing, resultant at exponent four, exceptional orders and full observation. |
| [Finding](#finding) | [v9 square test](../../claims/Yin_C_G0933_v9.md#dyadic) | Valuation convention and Hensel inequality only. |
| [Finding](#finding) | [v9 local symbols](../../claims/Yin_C_G0933_v9.md#symbols) | Odd-place norm test, real signs and global product with the unit in the first slot. |
| [Finding](#finding) | [v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Field, support and symbol arguments with R1848, excluding the weight asymptotic. |
| [Finding](#finding) | [v8 powered traces](../../claims/Yin_C_G0933_v8.md#powers) | Inverse pairing, full degree, distinct traces and integral triangular conversion without a measure ceiling. |
| [Finding](#finding) | [v8 selection](../../claims/Yin_C_G0933_v8.md#decision-selection-on-trace-labels) | Power argument and R1822 at its first paragraph. |
| [Finding](#finding) | [v6 exceptional orders](../../claims/Yin_C_G0933_v6.md#statement) | Finite discriminant inequality in (2) for dyadic orders and power two. |
| [Finding](#finding) | [v6 lifting attribution](../../claims/Yin_C_G0933_v6.md#inputs) | Full valuation method and separation of the asymptotic inputs. |
| [Finding](#finding) | [v6 exceptional collision](../../claims/Yin_C_G0933_v6.md#collision) | Frobenius outside the two sign classes, derivative, descent and disjointness by order. |
| [Finding](#finding) | [v6 selection](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Collision proof and R1817 only for the finite bound. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original degree and power preservation. |
| [Finding](#finding) | [C910 v16 data](../../claims/Yin_C_G0910_v16.md#observations) | Free reciprocal perturbations and all rational coordinates of a field value. |
| [Finding](#finding) | [C910 v16 (2)](../../claims/Yin_C_G0910_v16.md#rank) | No prefix and one primitive orbit, rank \(g\) when \(D_N>g\). |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rank argument and R1668 at these data. |
| [Finding](#finding) | [C917 v42 notation](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor and valuation normalization apart from the grid-size restrictions. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Full degree and integral basis, total ramification, valuation and conjugation. |
| [Finding](#finding) | [C917 v42 selection](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Selected field calculation and limits of the earlier R1565 input. |
| [Finding](#finding) | [C917 v49 notation](../../claims/Yin_C_G0917_v49.md#statement) | Order twice the index, starting at index four. |
| [Finding](#finding) | [C917 v49 real integers](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and trace basis without class-number assertions. |
| [Finding](#finding) | [C917 v49 selection](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Real basis calculation and R1573. |
| [Finding](#finding) | [C917 v50 notation](../../claims/Yin_C_G0917_v50.md#statement) | Half-conductor degree convention only. |
| [Finding](#finding) | [C917 v50 unit count](../../claims/Yin_C_G0917_v50.md#local) | Kernel modulo eight and quotient of norms by signed squares. |
| [Finding](#finding) | [C917 v50 selection](../../claims/Yin_C_G0917_v50.md#decision-conditional-split-support) | Local count and R1574 independently of the conditional construction. |
| [Finding](#finding) | [C904 v244 powers](../../claims/Yin_C_G0904_v244.md#statement) | Full powered multiset, symmetric coefficients and unit endpoints. |
| [Finding](#finding) | [C904 v244 gain](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient contraction at two, repeated roots and fixed lift. |
| [Finding](#finding) | [C904 v244 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Adopted contraction and R562 v1967. |
| [Finding](#finding) | [C345 v876 odd valuation](../../claims/Yin_C_G0345_v876.md#primary) | Base two and the order modulo an odd prime only. |
| [Finding](#finding) | [C345 v876 selection](../../claims/Yin_C_G0345_v876.md#decision-mixed-prime-cofactor-reviewed) | Primary valuation calculation and R562 v1024. |
| [Finding](#finding) | [J209 record](../../computations/programs/Yin_J_G0209/readme.md) | Byte comparison with the R1858 input after restoring only the two earlier headings in memory. |
| [Finding](#finding) | [J209 question](../../computations/programs/Yin_J_G0209/readme.md#statement) | The two polynomials and consecutive angular comparisons only. |
| [Finding](#finding) | [J209 inputs](../../computations/programs/Yin_J_G0209/readme.md#files) | Self-contained program with embedded finite inputs. |
| [Finding](#finding) | [J209 reproduction](../../computations/programs/Yin_J_G0209/readme.md#reproduction) | In-memory calculation, exact arithmetic and distinction from the complete run. |
| [Finding](#finding) | [J209 indexing](../../computations/programs/Yin_J_G0209/readme.md#indexing) | Polynomial masks, multiplicative ordering, reversal, angular strings and change mask. |
| [Finding](#finding) | [J209 orbits](../../computations/programs/Yin_J_G0209/readme.md#orbits) | Two root sets, factorization and the first two vectors and counts at 128. |
| [Finding](#finding) | [J209 native program](../../computations/programs/Yin_J_G0209/verify.py) | Lines 1–222 for the transform and orbit routines, targeted executions and independent linear solves. |
| [Finding](#finding) | [R1869](Yin_R_G1869_v1.md#finding) | Later comparison of the v22 digest, independent relationship, bindings, pushforward, uniqueness and limits of the radical argument. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | v17 labels, proof, order of limits, source qualification and exact bindings. |
| [Finding](#finding) | [R1865](Yin_R_G1865_v1.md#finding) | v19 conditional proof through fixed cuts, tail uniformity and input bindings. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | v12 transform, local derivation, parity recovery, projections and J209 orbit evidence at its reviewed bytes. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | v11 eventual degree-one support, actual sign equation and limits of (6). |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | v9 field, units, order transfer and local norm criterion only. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | v8 full orbit and integral trace coordinates only. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | v6 Frobenius lift, full valuation and finite discriminant bound. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | C910 v16 rational rank and primitive trace observations. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | C917 v42 earlier candidate, Milne field comparison only. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Digest and binding of the C917 v42 field input. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | C917 v49 and v42 integral basis and smallest half-conductor. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | C917 v50 square classes and norm quotient at the unchanged local passage. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Identification of the line 281 change in C917 v50 for comparison with R1574. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Integral coefficient gain with arbitrary residue multiplicities. |
| [Finding](#finding) | [R562 v1024](Yin_R_G0562_v1024.md#finding) | Odd-prime factor of the order in C345 v876. |
| [Finding](#finding) | [Mil96 U002](../literature/Mil96/Yin_U002.md#mil96-u002) | Version 4.03, III Theorem 4.4 and Remark 4.8, V Example 5.4, local square classes, norm criterion and quadratic product. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 on p. 18 in the actual completions, strict dyadic and simple odd cases. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on pp. 3–4 for the monic translated polynomial at two. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Divisor factorization and monic division on pp. 3, 6, with the cyclotomic basis convention on p. 7. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, §5, pp. 279–281, finite fields and arithmetic Frobenius. |
| [Finding](#finding) | [Sut21c U001](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14, p. 9, degree-one factors for the full monogenic trace ring. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC, 09ED and 09E8, decomposition group, residue lift and ramification conventions. |
| [Finding](#finding) | [PM26b edition](../literature/PM26b/readme.md#edition) | Pineda Montoya, Hexagon 2612.01833v1, pagination for the lifting comparison. |
| [Finding](#finding) | [PM26b Lemma 2.4](../../literature/pdf/PM26b.pdf#page=10) | Equal residues and the unit divided difference at residue order prime to the characteristic. |
| [Finding](#finding) | [PM26b Lemma 3.1](../../literature/pdf/PM26b.pdf#page=12) | Pages 12–13, lift in the decomposition group with ramification allowed, method comparison. |
| [Finding](#finding) | [DDK19 Proposition 3](../../literature/pdf/DDK19.pdf#page=8) | Printed p. 291 and following paragraph, signature-rank method and the exponent-five example only. |
| [Finding](#finding) | [Vat06 author version](../../literature/pdf/Vat06--author.pdf#page=5) | Lemma 2.3.1, coefficient display and Remark 2.4 on p. 5, attribution with the stated discrepancy. |
| [Finding](#finding) | [Con26c Theorem B.1](../../literature/pdf/Con26c.pdf#page=8) | Scalar odd-prime statement and binomial calculation on p. 8 for \(2^{e_p}\) and all positive exponents. |
| [Finding](#finding) | [Nat26 comparison](../../literature/references.bib) | Nat26 identification and [DLMF 4.21.35](https://dlmf.nist.gov/4.21.E35), positive integral multiplier and the two signs for doubled shifts, attribution only. |
| [Finding](#finding) | [Individual Task decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Identity of the active unrestricted question only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, primitive reduction and scope of completion. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials and the limits of an ideal test. |
