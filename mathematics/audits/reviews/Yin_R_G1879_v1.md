---
author: Yin
---

# Rational prime support and discriminants of the dyadic trace extensions

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T13:19 UTC I found the full [C933 v33 statement](../../claims/Yin_C_G0933_v33.md#statement) and argument supported, including (1)–(12) and the uniformity over finite sets and subspaces for each fixed polynomial.
The examples disprove the two proposed absolute lower bounds over admissible towers.
The full ideal weight criterion of v11 and both alternatives of the unrestricted Lehmer problem remain open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed locator, digest and requested checks and verified SHA-256 `9D66C4F3A2C5007D1ACF19A76193944B49FEC28BE8757C4FDE167CDE380165DB` before opening the working file.
The reviewed text comprises all 36,199 bytes, lines 1–554 before any assessment append.
I read the applicable rules and Task context, examined the statement, proof, necessary mathematical dependencies and source interfaces, and formed my first findings before consulting prior project verdicts.
I then compared the selected dependency decisions, findings and their bindings with the actual uses.
I found no local `mathematics/erratum.md`.
This review makes no Claim or Task decision.

### Field and discriminant

The half-conductor in C917 is \(N/2\).
The Eisenstein translate of \(Z^{N/2}+1\), the distinct valuation fractions in the translated basis and conjugation on \(c+d\zeta_N\) give the real degree \(D=N/4\), the integral trace basis and a unique dyadic place with \(v_2(t_N)=1/D\).
In odd characteristic the primitive roots stay distinct and their traces identify exactly inverse pairs.
For \(p\equiv\pm1\bmod N\) Frobenius fixes each pair and the \(D\) primes have norm \(p\) and a free transitive action.
The norm of \(u_{N,a}\) stays \(-1\) from conductor eight because every higher step contributes an even number of minus signs.
With \(3\) generating the odd classes modulo signs, the rows of \(S_N\) are cyclic translates of an odd-weight vector, a unit modulo \((1+T)^D\).

I checked v10 for every allowed ideal, including the unit ideal.
For \(p\equiv\pm1\bmod4N\) in the support, the norm of a generator of \(I^{h(K_N)}\) is one modulo \(16D\) up to sign.
Taking \(\log_2D\) successive square roots of the adjusted inverse in \(\mathbb Q_2\) leaves a scalar in \(1+16\mathbb Z_2\).
After this scalar adjustment the local norm is a sign, so circular unit approximation gives a generator congruent to one modulo eight.
The odd ordinary class number preserves the prescribed valuation parities.
The local norm test and product formula give exactly \(S_Ns=c_N\).
For equal parities the quotient generates a square fractional ideal whose square root is principal by odd class number.
The remaining totally positive unit is a square by the full unit signature rank.
Thus valuation parity is injective on the span, commutes with conjugation and adds on products.
Relative norms preserve local squares and count each upper label once by residue degree, even when several restrict to the same prime.
The required congruence persists on restriction.

For a subspace of dimension \(a\), Kummer theory applies with \(\mu_2\subset K_N\).
Its \(2^a\) classes give all characters by the action on the square roots.
Each nontrivial character cuts out the corresponding quadratic field.
After removing local squares at an odd prime, a unit gives discriminant exponent zero and a uniformizer times a unit gives exponent one by the two distinct valuation fractions in the quadratic basis.
All the radicands are local squares at two, so the dyadic prime splits completely.
The finite conductor of each character is therefore \(I(x)\) by the quadratic case of the conductor-discriminant formula and the kernel rule, irrespective of the infinite part.
The formula for the compositum gives (6) with denominator \(D2^a\).
Each nonzero valuation functional is one on \(2^{a-1}\) classes.
In the full conjugate span precisely the \(D\) primes over each represented \(p\) occur, giving \(\tfrac12\log p\) per rational prime.
For the trivial span the relative degree is one, the discriminant is the unit ideal and \(\Delta_N(A)=0\).
For one nontrivial quadratic extension alone the denominator is \(2D\).
Total reality is equivalent to positivity at every embedding of every generator, exactly the simultaneous zero-signature condition.

### The ideal construction

Every real character modulo \(8N\) factors through modulus eight, since each residue \(1\bmod8\) is a square of an odd residue.
For the three nonprincipal lists in v15, strict decrease or strict convexity gives positive blocks for real \(s>0\), and cancellation gives locally uniform convergence on \(\Re s>0\).
Thus the exceptional real zero is absent.
With interval length \(x/2\) and \(\varepsilon=1/12\), the main term \(x/(8N)\) exceeds \(x^{2/3}\) eventually at \(x=N^B\) for \(B>3\).
A sufficiently large absolute \(B\) makes the relative error less than one half, so division by \(\log x\) supplies more than \(r\) primes for each fixed \(h\).

The logarithm of the number of words is \(r(h\log m-\log(h!)+O_h(1/m))=(2+o(1))D\).
After division by \(2^D\) the exponent \(2-\log 2\) exceeds the ball exponent \(3/4\) coming from \(k\log(rm)+\log(k+1)\).
Two words in the same character fiber therefore have symmetric difference of size strictly above \(k\) and at most \(2hr\), with even count at each prime.
This works also for \(h=1\) on a sufficiently late tail.
The equality \(v_2(p+1)=\log_2(4N)\) distinguishes the levels, giving the global budget.
In the separation range the upper indices lie in an interval of length at most \(\sqrt{D\sqrt{\log N}}<D\) eventually, so restriction keeps them distinct before taking parity.
The v12 projection adds pairs of sign entries even after collisions, giving zero at every depth.
The lift has fourth trace \((X-2)^{2h}\), nonzero at \(t_N\), and the even recursion preserves \(f_j=0\).

Each label costs between \(B\log N-\log 2\) and \(B\log N\).
The counts \(k<\ell_N\le2hr\) give the constants \(B/2\) and \(8B\) after division by \(D\), while at most \(r\) rational primes give \(4B/h\).
A nonzero fiber polynomial has order \(1\le\nu<m\) at one, so its translates span dimension \(D-\nu\).
Even parity in every fiber makes the sum of all \(D\) translates vanish by injectivity.
These bounds and \(\log\mathrm N J_N\le2hR(J_N)\) give exactly the rank bounds and the constants \(B/(8h),2B/h\) in (2).
They also bound \(\Delta_N/\log\mathrm N J_N\) above and below by absolute multiples of \(1/g\) on the tail.
For (7) the projected fiber degrees remain below \(\lfloor\sqrt{2^jD}\rfloor\), and disjoint rational supports make their level spans independent.
Taking the supremum of the errors over upper levels gives the stated uniform bound.

### Simultaneous deletion and the weight input

The full powers give distinct inverse pairs by degree preservation.
The monic triangular trace change in v8 uses no size restriction on \(\mu\) here.
With \(D>g\), the exact value \(Q_1(t_N)\) retains all \(g\) free coefficients at the original degree, as in C910 v16 with no prefix and one primitive orbit.
The v11 hypotheses match throughout.
Its fixed unit equation gives eventual nonemptiness, and the discriminant charge in v6 at order \(4N\) for the original root and power parameter two leaves only finitely many exceptional orders.
This gives the splitting and label budget on one tail without the weight asymptotic.
The identity for the norm of the two opposite traces gives the projected supports at every depth.
Only the stipulated shorter range uses the v11 resultant and discriminant separation.

A zero of the reduced \(Q_4(t_M)\) at any odd prime, even at an early nonsplit level or at even positive valuation, yields \(w'\) of order \(4M\) because its fourth power has order \(M\).
Two distinct labels over the same \(p\) at level \(N\) have different traces, while two different levels give different orders.
Either deletion test therefore gives two residue roots unrelated by inversion or equality, both giving one upon raising to the power \(4N\) since \(M\mid N\).
Reduction of the full splitting at one prime of \(L\) contains both roots even with multiplicities.
The corresponding conjugates cannot be equal or inverse.
Their common positive height \(\mu/d\) forces any relation \(\beta^r=\gamma^s\) to have \(|r|=|s|\), and a nonzero such relation contradicts degree preservation, using reciprocity for the opposite signs.

For each fixed pair, CZ05 Proposition 2 applies to distinct pairs of ordinary units at powers \(4N\) in the fixed field \(L\), with just the archimedean places in \(S\).
Independence excludes every exceptional subgroup.
At each finite place the negative of the corresponding logarithmic term is the minimum of the two ideal orders times \(\log\mathrm N\mathfrak P/n_L\).
Discarding the nonnegative archimedean contributions gives (8) for every fixed positive tolerance eventually, hence \(o_P(N)\).
A deleted prime costs at most \(g\log p\) and contributes at least \(\log p/n_L\) to some pair.
Distinct rational primes charge distinct prime ideals.
Only the fixed ordered pairs are summed, including the empty sum when \(g=1\).
This proves (3) and its stronger form at once.
It excludes every constructed tower by its even fibers and positive lower weight, independently of higher \(abc\).

The proof first uses higher \(abc\) when invoking the individual weight in (4).
In v2 for \(\alpha^4\) the dyadic twist is eventually \(x=-(\alpha^4)^{N/2}\), a unit different from one.
The equal-field triple \((x,-1,1-x)\) has exceptional polynomial one, relative charge zero and radical counting each prime ideal dividing \(1-x\) once.
The fixed field cost is negligible compared with \(\varphi(N)4\mu/d\) for each fixed tolerance, before decreasing that tolerance.
C933 v2 gives the total norm asymptotic and the primitive weights used in v6.
In v6 take the powered input at order \(N\), with \(q=2,b=1,\kappa=1\).
The degrees at four and eight are \(d\), \(N\ge d^2\) eventually and \(2d=o(\varphi(N))\).
Away from the fixed derivative loss an inverse pair gives total residue degree two, whether split or quadratic.
Pairing the complex roots and counting distinct rational traces thus give \(L_{4,N}\sim W_{4,N}\sim4D\mu\) in v9.
The squeeze \(2W_{4,N}-L_{4,N}\le O_{4,N}\le W_{4,N}\) handles multiplicities and the dyadic contribution.
Subtracting (3) proves (4).
The earlier v14 higher \(abc\) gcd estimate and the four-term exceptional polynomial play no role.

### Independence, products and representatives

By (4) every sufficiently high level \(M\) has a prime in \(\mathcal F_M\).
For a finite nonempty relation choose its largest level.
A singleton there survives restriction even at arbitrary depth, has all \(D\) distinct translates and is absent from every earlier support above that rational prime.
The parity at a participating translate is odd, excluding the relation.
This proves independence of the infinite family in the stated finite-relation sense and rank \(D|A|\) simultaneously for every finite \(A\).
The existence used here comes from (4) in this proof.

For (9) the retained translated labels are pairwise disjoint.
The first deletion costs \(b_M\) per translate and reinstatement can cancel at most another \(b_M\), including cancellation of an earlier retained label.
The absolute coefficient error is bounded by
\[
 \sup_{M\ge N}\left(
   \left|D_M^{-1}\log\mathrm N J_M-4\mu\right|+2b_M/D_M
 \right)=o_P(1)
\]
over dyadic \(M\), because \(D_M=2^jD\) and all the weights in the sum are nonnegative.
This controls arbitrary finite choices with no restriction on the last index.
Each active coordinate is one on half the subspace, so averaging (9) in (6) gives (10).
For the full span every \(n_j=D\), yielding (5).
The empty product and zero subspace give zero exactly.
Composition of embeddings gives the index \(bc\) in the sign map.
Its kernel has codimension at most \(D\) and dimension at most the number of active coordinates, hence also at most their weighted count.
Its classes are totally positive and the corresponding field retains dyadic splitting.
For \(A=\{0,1\}\) the weighted active count lies between the kernel dimension and \(3D\), while that dimension is at least \(D\).
This gives (11), and for vanishing signatures the ratio of count to dimension is \(3/2\), giving the limit \(3\mu\).

The two coefficient gains and all later dyadic powers in v11 give congruence modulo eight, including for different lifts with repeated roots.
The distinct valuation fractions bound each trace valuation by \(g/D<1\), so the ratio differs from one at depth at least \(3-g/D>2\).
The strong Hensel test and uniqueness give the class of \(Y_j/Y_k\), also for \(j=k\).
For constant signatures infinitely often, v24 gives eventual zero, no unit-circle roots and square reduction of \(P\).
Each nonzero trace root yields two distinct inverse roots modulo two, so the part of \(q\) away from zero is a square.
The lift \(X^eR_0^2\) has nonzero value after the fourth-power trace operation by the degree bound, also for constant \(r=1\).
Removing its square factor leaves \((t_N-2)^e\), of absolute norm \(2^e\) since \(\Psi_N(2)=2\).
This proves (12) with the correct odd support and local class.
The real sign bits cancel since \(f_j=g\bmod2\) and \(e\equiv g\bmod2\).

### Polynomial examples and quantifiers

For \(3\mid h\), \(g=2h\) and positive \(C\equiv2\bmod4\), the translate \(P(z+1)\) and \(X^3+C\) are both monic Eisenstein at two.
The circle modulus is at least \(C\ge2\), so \(\mu\ge\log C\).
A nontrivial torsion quotient of roots gives \(u^{2g}=\zeta^g\) with \(\zeta\ne u\), placing \(\alpha\) and the displayed cube root of \(-C\) in a cyclotomic field.
All embeddings of the cubic field extend there, and commuting with conjugation makes reality invariant in its orbit.
The irreducible cubic has both real and nonreal roots, a contradiction.
This verifies every power degree.
There are no unit-circle roots, so a real fourth-power trace requires a real fourth power.
A nonreal original root with real fourth power would collide with its conjugate, so that power is positive and its trace exceeds two.
Their number has the parity of \(g\), so the real sign function vanishes.
The reduction is \(q=X^{2h}\), giving the same sign data.
Choosing \(C>\exp(2B)\) makes the v11 upper bound valid eventually for the constructed ideals, without realizing their factorizations.

For any proposed positive threshold, one sufficiently large multiple \(h\) of three works on a whole tail for both reduced costs.
The full ideal weight stays bounded below on this scale.
Failure of v11 (6) means that for every \(\varepsilon>0\) some fixed \(g,q,f_0\) and one admissible sequence satisfy \(\log\mathrm N J_N<\varepsilon D_N\) at every sufficiently large dyadic \(N\).
Using half the tolerance recovers a strict upper-limit inequality.
Even this failure would leave the polynomial realization problem.
For actual polynomials, (4) and (11) give the asserted conditional bounds \(\delta/4,\delta/6\) respectively, with \(P\) fixed before the limit.
The quantitative asymptotics used here inherit the triple input.
The upper bound from v11 alone also suffices for the implication involving \(R\).
Below the strict content and Smyth thresholds, removing zero roots and using additivity with multiplicity gives a positive-measure unit factor.
A power degree drop gives a unit norm of smaller degree whose total logarithmic measure is divided by the remaining embedding multiplicity.
Iteration terminates, and Smyth gives reciprocity at the endpoint.
Taking the minimum with \(\log 2\) and \(\log\theta_0\) covers the complementary range, including constants and nonprimitive inputs.
There is no uniform onset in \(P\) asserted here.

### Source and review limits

I found the source identifications sufficient for these uses.
I checked the cited passages in Mil96 v4.03, TZ24 arXiv v2, CZ05 arXiv v2 and the ideal norm formulas in Sut21c, accepting the statements at the hypotheses above.
The remaining classical inputs use the recorded inspections at the indicated scopes.
I accept the equal-field triple specialization of Ope26u relative Theorem B at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` on the recorded evidence in U001 and R1812.
I did not re-audit the external proofs, inspect Lean code or replay verification.
For v24 I reused R1870 for the bounded-variation and rational-cut results underlying its arithmetic equivalence and checked that application to the fixed polynomial.

The mathematical prefixes of C933 v2, v6, v8–v14 and v24 and the Ope26u unit match the digests in the reviews listed below.
Removing just the TeX thin space on v15 line 78 in memory reproduces the R1859 digest and leaves the prime estimate unchanged.
C910 v16 and C917 v49 match the prefixes in R1668 and R1573.
The C917 v42 prefix matches R1571, while R1565 concerns an earlier candidate.
Restoring the earlier opening of C917 v50 line 281 in memory reproduces the R1574 digest with the local unit argument unchanged.
The separate minimization qualification in R1853 does not affect the square classes.
R515 records self-review of the norm descent, which I checked directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v33 statement](../../claims/Yin_C_G0933_v33.md#statement) | All conventions, hypotheses, three admissibility requirements, stated conclusions and their quantifiers. |
| [Finding](#finding) | [v33 fields](../../claims/Yin_C_G0933_v33.md#fields) | Classes, finite index sets, ranks, relative discriminant, splitting and reality in (1). |
| [Finding](#finding) | [v33 towers](../../claims/Yin_C_G0933_v33.md#examples) | Fixed parameters, all signs, disjoint supports, bounds (2) and nonrealizability. |
| [Finding](#finding) | [v33 polynomial assertion](../../claims/Yin_C_G0933_v33.md#actual) | Full observation, (3) and its strengthening, (4), infinite independence and uniform (5). |
| [Finding](#finding) | [v33 discriminant proof](../../claims/Yin_C_G0933_v33.md#proof) | Norm of classes, local discriminants, characters, (6), empty support and both normalizations. |
| [Finding](#finding) | [v33 construction](../../claims/Yin_C_G0933_v33.md#construction) | Absolute prime supply, word counting, distance and cancellation. |
| [Finding](#finding) | [v33 compatibility](../../claims/Yin_C_G0933_v33.md#separation) | Global prime budget, simultaneous distinctness after restriction before parity reduction and zero signatures at all depths. |
| [Finding](#finding) | [v33 ranks](../../claims/Yin_C_G0933_v33.md#ranks) | Cyclic translates, both costs and the uniform block estimates (7). |
| [Finding](#finding) | [v33 deletion](../../claims/Yin_C_G0933_v33.md#deletion) | Common reduction, all earlier orders, multiplicative independence, (8) and total charge including the empty sum. |
| [Finding](#finding) | [v33 independence](../../claims/Yin_C_G0933_v33.md#independence) | Weight squeeze, precise external reliance, common tail and last participating level. |
| [Finding](#finding) | [v33 products](../../claims/Yin_C_G0933_v33.md#products) | All subsets, cancellations, uniform averaging, active coordinates, sign kernel and (9)–(11). |
| [Finding](#finding) | [v33 representatives](../../claims/Yin_C_G0933_v33.md#representatives) | Ratios, constant-signature implication, parity of the residue polynomial, dyadic correction and (12). |
| [Finding](#finding) | [v33 polynomial examples](../../claims/Yin_C_G0933_v33.md#matching) | Eisenstein tests, measure, all power degrees, equal data and upper estimate. |
| [Finding](#finding) | [v33 limits](../../claims/Yin_C_G0933_v33.md#limits) | Both failed lower bounds, fixed-polynomial implications, full-weight negation and unrestricted scope. |
| [Finding](#finding) | [v9 conventions](../../claims/Yin_C_G0933_v9.md#statement) | Trace field, group, units, labels, angular order and bit vectors. |
| [Finding](#finding) | [v9 fixed input](../../claims/Yin_C_G0933_v9.md#transfer) | Degree preservation and the individual powered values in the transfer. |
| [Finding](#finding) | [v9 field](../../claims/Yin_C_G0933_v9.md#proof) | Degree, trace polynomial, dyadic valuation, split primes, generator and signature matrix. |
| [Finding](#finding) | [v9 odd primes](../../claims/Yin_C_G0933_v9.md#support) | Original orders, reductions with multiplicity and eventual congruence. |
| [Finding](#finding) | [v9 individual weight](../../claims/Yin_C_G0933_v9.md#weights) | Total, distinct, simple and odd weights at exponent four and their factors of two. |
| [Finding](#finding) | [v9 square test](../../claims/Yin_C_G0933_v9.md#dyadic) | Valuation fractions and strong Hensel inequality. |
| [Finding](#finding) | [v9 symbols](../../claims/Yin_C_G0933_v9.md#symbols) | Odd unit norms, real sign convention and global product. |
| [Finding](#finding) | [v9 descent](../../claims/Yin_C_G0933_v9.md#gap) | Reduction of the unrestricted integer-polynomial question to the fixed inputs. |
| [Finding](#finding) | [v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Selected proof, external dependence and R1848 at the preceding interfaces. |
| [Finding](#finding) | [v10 classes](../../claims/Yin_C_G0933_v10.md#statement) | Precise congruence, unit ideal, existence, uniqueness and signs in (1). |
| [Finding](#finding) | [v10 units](../../claims/Yin_C_G0933_v10.md#units) | Odd class number, global signs and dyadic approximation (7). |
| [Finding](#finding) | [v10 representatives](../../claims/Yin_C_G0933_v10.md#square) | Adjustment, uniqueness, local calculation and both operations in (8). |
| [Finding](#finding) | [v10 selection](../../claims/Yin_C_G0933_v10.md#decision-joint-character-cancellation) | Selected class result and scope of the unrelated minimum qualification. |
| [Finding](#finding) | [v11 definitions](../../claims/Yin_C_G0933_v11.md#statement) | Squarefree odd support, degree-one characters and parity projection. |
| [Finding](#finding) | [v11 sign data](../../claims/Yin_C_G0933_v11.md#signs) | Fourth-power lifts, symbol vector and recursion (1)–(2). |
| [Finding](#finding) | [v11 conditions](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions and the actual transfer (3)–(5) on one tail. |
| [Finding](#finding) | [v11 unit equation](../../claims/Yin_C_G0933_v11.md#unit-equation) | Fixed square class, integral unit factors and finiteness. |
| [Finding](#finding) | [v11 nonemptiness](../../claims/Yin_C_G0933_v11.md#support) | Odd valuation, excluded primes, lift and restriction. |
| [Finding](#finding) | [v11 budget](../../claims/Yin_C_G0933_v11.md#prime-budget) | Order, congruence, inverse-pair count across levels and upper weight. |
| [Finding](#finding) | [v11 norm](../../claims/Yin_C_G0933_v11.md#norm) | Opposite arguments, sign, iteration and residue degree in projection. |
| [Finding](#finding) | [v11 separation](../../claims/Yin_C_G0933_v11.md#separation) | Two collision cases and the common cutoff in the short range. |
| [Finding](#finding) | [v11 dyadic comparison](../../claims/Yin_C_G0933_v11.md#dyadic) | Integral lifts, powers with multiplicities and local ratios for all indices. |
| [Finding](#finding) | [v11 real signs](../../claims/Yin_C_G0933_v11.md#reciprocity) | Local factors, the common vector and real sign recursion. |
| [Finding](#finding) | [v11 open estimate](../../claims/Yin_C_G0933_v11.md#criterion) | Full-weight limsup, absolute constant and conditional gap only. |
| [Finding](#finding) | [v11 quantifiers](../../claims/Yin_C_G0933_v11.md#implications) | Order of choices, upper estimate and strict eventual negation. |
| [Finding](#finding) | [v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Adopted transfer and its independence of the weight asymptotic. |
| [Finding](#finding) | [v12 projection statement](../../claims/Yin_C_G0933_v12.md#transform) | The actual ideal assertion (3), including the unit ideal. |
| [Finding](#finding) | [v12 projection proof](../../claims/Yin_C_G0933_v12.md#projection) | Cancellation of the minus sign, repeated restrictions and composition. |
| [Finding](#finding) | [v13 translation](../../claims/Yin_C_G0933_v13.md#descent) | Cyclic indexing and factorization in the binary group ring only. |
| [Finding](#finding) | [v14 simultaneous reduction](../../claims/Yin_C_G0933_v14.md#deletion) | One reduction for the entire splitting at a prime, without its quantitative gcd estimate. |
| [Finding](#finding) | [v15 comparison](../../claims/Yin_C_G0933_v15.md#statement) | Single prescribed label and size hypotheses for the pool. |
| [Finding](#finding) | [v15 supply](../../claims/Yin_C_G0933_v15.md#primes) | Exclusion of a real zero and uniform lower bound (5). |
| [Finding](#finding) | [v15 selection](../../claims/Yin_C_G0933_v15.md#decision-prescribed-zero-signature-cost) | Selected prime estimate and scope of the later spacing edit. |
| [Finding](#finding) | [v24 dichotomy](../../claims/Yin_C_G0933_v24.md#statement) | Bounded and diverging change counts for the dyadic term. |
| [Finding](#finding) | [v24 constant signs](../../claims/Yin_C_G0933_v24.md#actual) | The fixed-polynomial equivalence after (3). |
| [Finding](#finding) | [v24 orders](../../claims/Yin_C_G0933_v24.md#denominators) | Parity of the complete fiber and recovery of prime powers. |
| [Finding](#finding) | [v24 cuts](../../claims/Yin_C_G0933_v24.md#correspondence) | Use of the reviewed rational-cut results and empty-set case of (6). |
| [Finding](#finding) | [v24 arithmetic](../../claims/Yin_C_G0933_v24.md#arithmetic) | Irrational real cuts, square reduction, fourth-power signs and parity. |
| [Finding](#finding) | [v24 selection](../../claims/Yin_C_G0933_v24.md#decision-exact-odd-denominators) | Unchanged arithmetic equivalence and exact scope of R1870. |
| [Finding](#finding) | [v8 domain](../../claims/Yin_C_G0933_v8.md#statement) | Measure restriction in the earlier selection problem. |
| [Finding](#finding) | [v8 traces](../../claims/Yin_C_G0933_v8.md#powers) | Full powered list, degree and integral trace coordinates only. |
| [Finding](#finding) | [v6 exception bound](../../claims/Yin_C_G0933_v6.md#statement) | Equations (1)–(2) at original order four times the conductor. |
| [Finding](#finding) | [v6 local proof](../../claims/Yin_C_G0933_v6.md#collision) | Lift of Frobenius, divided difference and finite derivative charge. |
| [Finding](#finding) | [v6 labels](../../claims/Yin_C_G0933_v6.md#labels) | Conditions (3) and asymptotic (4) for the fourth power at order N. |
| [Finding](#finding) | [v6 counting](../../claims/Yin_C_G0933_v6.md#count) | Residue multiplicities, inverse-pair factor and fixed derivative loss. |
| [Finding](#finding) | [v6 selection](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Separation of the unconditional bound from the dependent weight estimate. |
| [Finding](#finding) | [v2 weights](../../claims/Yin_C_G0933_v2.md#statement) | Simple divisors, radical, norm and orbit product (1)–(2) for the fixed fourth power. |
| [Finding](#finding) | [v2 triple](../../claims/Yin_C_G0933_v2.md#inputs) | Degree cost and normalized unit specialization (3). |
| [Finding](#finding) | [v2 scale](../../claims/Yin_C_G0933_v2.md#size) | Upper norm estimate in the fixed dyadic case. |
| [Finding](#finding) | [v2 twist](../../claims/Yin_C_G0933_v2.md#twists) | Eventual auxiliary divisor two and the single negative twist. |
| [Finding](#finding) | [v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Fixed field cost and order of limits. |
| [Finding](#finding) | [v2 valuation squeeze](../../claims/Yin_C_G0933_v2.md#simple) | Discarded residue characteristics, exact order and norm product. |
| [Finding](#finding) | [v2 selection](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Adopted asymptotics and external premise. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank on the free coefficient space. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Equation (2) with one orbit and no prefix, including triangular reconstruction. |
| [Finding](#finding) | [C917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Half-conductor, power basis, ramification and embeddings. |
| [Finding](#finding) | [C917 v49 field](../../claims/Yin_C_G0917_v49.md#field) | Real integers, circular index, signature rank and parity. |
| [Finding](#finding) | [C917 v50 local group](../../claims/Yin_C_G0917_v50.md#local) | Local square classes and norm-sign approximation, independent of the later conditional construction. |
| [Finding](#finding) | [C904 v244 contraction](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient congruence gain at two with multiplicity. |
| [Finding](#finding) | [C911 v1 powers](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at dyadic exponents and the small-measure reduction. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Existence descent (17)–(19), degree decrease and total measure. |
| [Finding](#finding) | [Mil96 Kummer theory](../../literature/pdf/Mil96--v4.03.pdf#page=235) | Chapter VII, Appendix A, Theorem A.3, p. 226, subgroup correspondence and degree at exponent two. |
| [Finding](#finding) | [Mil96 discriminant](../../literature/pdf/Mil96--v4.03.pdf#page=174) | Chapter V, Theorem 3.27 and Remark 3.28, p. 165, finite conductor product and fixed field of a kernel. |
| [Finding](#finding) | [TZ24 prime estimate](../../literature/pdf/TZ24--arxiv-v2.pdf#page=1) | Theorem 1.1 and preceding region, real character alternative, weighted interval and relative error. |
| [Finding](#finding) | [CZ05 edition](../literature/CZ05/readme.md#arxiv-v2) | Preprint version and page numbering. |
| [Finding](#finding) | [CZ05 signs](../../literature/pdf/CZ05.pdf#page=2) | Equation (1.3) and negative logarithms on p. 2. |
| [Finding](#finding) | [CZ05 places](../../literature/pdf/CZ05.pdf#page=3) | Section 2, absolute height convention, finite set of places and units. |
| [Finding](#finding) | [CZ05 exceptional pairs](../../literature/pdf/CZ05.pdf#page=7) | Proposition 2 and (2.8), finite exceptions, subgroup equations and strict inequality. |
| [Finding](#finding) | [CZ05 specialization](../literature/CZ05/Yin_U001.md#s-unit-gcd) | Fixed-field minimum-valuation sum and sign of omitted archimedean terms. |
| [Finding](#finding) | [Con26d Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 at two for both monic polynomials. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle integral, absolute height and degree factor for algebraic units. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and distinction between specification and solution. |
| [Finding](#finding) | [Ope26u theorem](../literature/Ope26u/Yin_U001.md#equal-field) | Equal-field degree one, zero relative charge and no exceptional equation for triples. |
| [Finding](#finding) | [Ope26u conventions](../literature/Ope26u/Yin_U001.md#normalization) | Single degree normalization, unit triple and distinct prime ideals. |
| [Finding](#finding) | [Ope26u limits](../literature/Ope26u/Yin_U001.md#evidence) | Recorded comparison and external acceptance only. |
| [Finding](#finding) | [Sut21c factorization](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Monogenic trace field and residue degrees. |
| [Finding](#finding) | [Sut21c ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 for principal ideals and multiplication. |
| [Finding](#finding) | [Sut21c restriction](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 for the residue-degree exponent. |
| [Finding](#finding) | [Mil96 symbols](../literature/Mil96/Yin_U002.md#mil96-u002) | Local quadratic norm criterion and global product. |
| [Finding](#finding) | [Mil96 class group](../literature/Mil96/Yin_U003.md#mil96-u003) | Finite class group at modulus one in the v11 argument. |
| [Finding](#finding) | [Con26e Hensel](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 for simple roots and the strict square criterion. |
| [Finding](#finding) | [Con26 units](../literature/Con26/Yin_U002.md#con26-u002) | Finite rank of ordinary units for each fixed number field. |
| [Finding](#finding) | [ESS02 finiteness](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Two-variable nondegenerate equation in a fixed group of tuples. |
| [Finding](#finding) | [The26b decomposition](../literature/The26b/Yin_U001.md#the26b-u001) | Residue Frobenius lifts and ramification-degree formula in v6. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold and excluded roots at the descent endpoint. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Field, rank, support, individual weight, descent and external scope in v9. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Local unit argument, classes including empty support and finite quadratic discriminant in v10. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Fixed-field unit equation, actual transfer, upper bound, projections and exact negation in v11. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Ideal projection and cancellation in v12, independent of the finite searches. |
| [Finding](#finding) | [R1856](Yin_R_G1856_v1.md#finding) | Translation and the cyclic group ring in v13 only. |
| [Finding](#finding) | [R1857](Yin_R_G1857_v1.md#finding) | Common reduction in v14 and the distinction from its quantitative estimates. |
| [Finding](#finding) | [R1859](Yin_R_G1859_v1.md#finding) | V15 prime estimate, exceptional character exclusion and absolute choice of exponent. |
| [Finding](#finding) | [R1870](Yin_R_G1870_v1.md#finding) | V24 arithmetic equivalence and underlying rational-cut and denominator arguments. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | V8 powered traces at the degree-preserving interface. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | V6 finite exceptional bound and distinct trace weight with its dependence on v2. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | V2 primitive weights and external triple evidence at the recorded revision. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Exact observation rank and trace coordinates. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier v42 candidate and digest only, without transferring its verdict. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Matching v42 mathematical text and the field calculation at its recorded range. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Integral trace basis, smallest conductor and circular-unit source statements. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | Local approximation and scope of the separate limit qualification. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Coefficient contraction at arbitrary multiplicities. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Dyadic power congruence and independent check of descent in use. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed norm product and degree descent in C231. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected Task and scope of work only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted question and completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure with content and multiplicities and both alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common contract and participation context. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation and scope only. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Uniform full-weight estimate and simultaneous conditions for context. |
