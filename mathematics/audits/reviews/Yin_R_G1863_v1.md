---
author: Yin
---

# Rationality of coherent jumps in dyadic Hilbert symbol signatures

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T11:54 UTC I found the [theorem and real-sign consequence of C933 v17](../../claims/Yin_C_G0933_v17.md#statement) mathematically supported, including the equivalence, the simultaneous rationality of the labels and the error bound.
I found one source discrepancy in the comparison on lines 457–464.
The literal coefficient formula in the cited author PDF disagrees with the one used here.
The proof of the theorem is independent of that comparison.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, development account or defense.
I received the fixed input, digest and requested checks and verified SHA-256 `87413E75556E307555B8151819FA09BA383802F493753FB38FBF20010930AFF7` before inspecting the claim.
The review covers all 39,542 working bytes, lines 1–673 before any assessment append.
I read the applicable rules and Task context, examined the assertion, proof, necessary mathematical passages and cited author PDF, and formed my first findings before consulting prior verdicts.
I then compared the selected dependency decisions, earlier findings and bindings with the actual inputs.
I found no local `mathematics/erratum.md`.
This is a mathematical review by an agent, with no proof-assistant verification or Claim or Task decision.

### Projection, coefficients and the pairing

The degree correction in v12 (B) gives \(P_N w_{2N}=w_N\) since the two copies of \(g\) upstairs cancel.
Reflection identifies the second term with the coefficient at \(b+N\), so reduction of the additive polynomial agrees with that fold.
The allowed powers of two are cofinal in the truncations at \(Z-1\).
In \((Z+Z^{-1})\mathcal A_N\) the odd coefficients vanish and the coefficients at zero and \(N/2\) each add equal reflected bits.
Each internal jump gives exactly the two distinct positions \(c,N-c\).
Hence a Laurent polynomial with finitely many monomials bounds \(2J\) at every level, including levels where some exponents coalesce.
In the reverse direction each double change in a lifted pair increases \(J\) by two and the central change increases it by one.
After stabilization each jump has a unique changed lift up to sign and there are no other changes.
Orienting these lifts compatibly gives distinct, nonzero even labels modulo signs and proves (2) by cofinal reduction.
This includes the empty set, and \(q=1\) gives the zero series.

I checked the two coefficient conventions separately.
The v12 logarithmic derivative retains odd coefficients after applying \(Z\,d/dZ\) and its root sum counts multiplicity, since the nonzero roots avoid one and hence all dyadic roots of unity in characteristic two.
For \(X+1\) the excluded residue modulo three is \(-N\).
At \(3b\) for an angular representative the reduced exponent is \(3b\) or \(3b-N\), with the latter case exactly the negative real sign.
Reading one member of each reflected pair gives \(B_{[3b]}=1+S_N(1,b)\).
The augmentation of \(B\) is one, so \(B\) and \(B^*\) are units in the group algebra of the cyclic group of order \(D_N\).
The coefficient at \([b]\) in \([3^{-1}]BE_N(r)^*\) is \(\sum_a e_a B_{[3ab]}\), as required for \(w_N\).
The multiplier in (3) times its involute is one, and inversion is a permutation, proving preservation of the coefficient pairing.

For fixed odd \(a>1\) the cumulative polynomial gives the geometric sum on passing to reciprocal coordinates.
It has constant term one after reduction in trace coordinates, by evaluation at \(Z=1\).
For \(a\equiv1\bmod8\) its trace degree is even and its sine quotient gives the stated floor bit at a sufficiently high level.
With \(y=ab/(2N)\) the two upper floors sum to \((a-1)/2-\mathbf1_{\{y\}>1/2}\), where \(\{y\}\) denotes the fractional part.
There is no tie since \(ab\) is odd.
The floor sum is therefore \(\lfloor 2y\rfloor\bmod2\), and the algebra projection commutes with the multiplier and inversion.
Thus (4) applies even when the test degree exceeds \(D_N\).
For (5), raising to \(-N\) permutes the nonidentity \(a\)-th roots.
Pairing inverses at zero gives \((a-1)/2\), the increment to one is zero, and every increment from one through \(a-1\) is one since the full root sum vanishes at those powers.
This includes composite \(a\) and \(T=a\).

### Period, prefixes and carry

For \(4k^2\mid N\) the square of \(hN/k\) vanishes modulo \(N\).
The residue \(\lambda=-b+r_bN/k+N\mathbf1_{b>r_bN/k}\) solves \(a\lambda\equiv-b\bmod N\) in \([0,N)\).
Consequently \(T=(b+a\lambda)/N\) has the required residue in \([1,a]\).
Using \(\lambda\equiv-b\bmod 2k\) in (5) gives (6) with the indicated constant one.
For fixed \(i\) the summand on the right of (7) on \(iN/k<b<(i+1)N/k\) extends to a periodic function of \(b\) of period \(2kd\) by using zero at even indices.
Here \(\mathcal B_N(r)_b\) uses only \(b,N\bmod d\), and the indicator in (6) tests \(r_b\le i\).
Matching phases modulo \(P\) makes the two functions identical and moves each endpoint by a multiple of \(4kd\), an even number of periods.
This works for \(d=1\) and gives the same \(P\) for all tests.

In the floor defining \(F_{a,N}\), the extra bit tests \(b>(k-r_b)N/k\), distinct from the test in (6).
There is no equality at an odd sample.
In a block of length \(2k\) the floor terms on odd indices form \(k/2\) pairs at distance \(k\) with sum one per pair.
This count is even since \(t\ge2\).
For an odd \(j=k-r_b<k/2\) the indicator contributes exactly \(N(k/2-j)/k^2\) times on the half grid, an even count.
Thus the constant part of \(w_N\) drops out.
The full-grid sum is zero by reflection, so the two prefix cuts at \(C_m(c)\) and \(N-C_m(c)\) have identical sums.
The floor prefix depends only on \(c\bmod 2k\).
For the indicator the residue class is \(-h^{-1}j\bmod k\), and each lower endpoint \(jN/k\) removes an even number of entries of that class.
Counting below the upper cutoff gives exactly \(U_{c,k}\) and (8) for either orientation of every label.

For \(m=l+t\) the nonzero remainder \(0<C_l(c)<2^l\) makes the strict cutoff equivalent to \(j\le n=\rho_k(T_l(c))\).
For odd \(j\) this is \(j<R(n)\).
Adding the next digit times \(k\) toggles each residue count when that digit is one, including \(R(k-1)+k=2k\).
The sum of \(U_{c,k}(xj)\) over odd \(j\) is \(c/2\bmod2\) for every odd \(x\), so the entire extra term is independent of \(x\).
In (9) the numerator is divisible by \((Z-1)^2\) and replacing \(c\) by \(\rho_{2k}(c)\) leaves order at least \(2k-2\ge k\) in the difference of the quotients.
The finite geometric sum then counts exactly the prescribed odd residues and reduction adds the two lifts.
As a diagnostic I also compared the floor and root-coefficient parities and the two prefix counts in memory for \(k=4,8,16,32,64\), \(N=4k^2,8k^2\), all allowed \(h\) and all internal even cuts with nonzero remainder modulo \(N/k\).
I found no discrepancy, including when toggling the carry in the counting formula.
The general calculation is independent of these finite checks.

### Two limiting windows

An eventually periodic tail sums geometrically in \(\mathbb Z_2\).
For a rational label in lowest terms the bounded integer \(H_cT_l(c)\) lies in \([-H_c,0]\) once \(2^l>|A|\).
Its nonzero residue determines it for \(H_c>1\), and the ordinary integer cases have eventual tails zero or minus one.
Thus equal phases modulo \(L\) suffice to cancel all rational tails after any common fixed shift.
Orienting the irrational labels relative to one member per group gives even integral differences.
A bounded subsequence of either distance of \(C_l(c_i)\) from the endpoints would make the label an ordinary integer, by fixing that distance along a subsequence.
Hence the finitely many offsets eventually produce identical tails in each group.

If there is any irrational label the joint digit sequence with phase cannot be eventually periodic.
In the compact space of its two-sided limits, a periodic member yields arbitrarily long matches.
Extending backwards to the first mismatch must give starts tending to infinity, since bounded starts along a subsequence with a fixed periodic phase would force eventual periodicity.
A limit there and the shifted periodic member agree in the future and differ at \(-1\) in a digit, since the phase is forced.
Equality of two distinct fractional binary strings requires the smaller digit at the first discrepancy to be followed entirely by ones and the larger entirely by zeros.
A periodic past cannot do this unless it is constant, and zero and one have unique strings in the given convention.

In the absence of a periodic member, the successive word exclusions preserve nonempty compact invariant sets.
A proper nonempty closed invariant subset of their intersection would exclude a word that survived its own exclusion step, which is impossible.
In this minimal set a unique preceding symbol for each future would, by compactness, be determined by a uniform finite prefix.
The graph of prefixes would have indegree one everywhere and positive outdegree everywhere, forcing a union of cycles by edge counting.
Thus two equal futures have differing preceding digits in some coordinate.
An eventual constant past in that coordinate would give a limit constant there by shifting backwards, forcing that same constant throughout the minimal set.
This excludes the equal-value ambiguity in the differing coordinate and gives \(I_0\ne\varnothing\).

For every coordinate the difference of \(R(b_{i,s})\) and \(2^s y_i\) has absolute value at most one.
This gives the claimed lower bound on \(|I_{i,s}|\).
For equal values with different strings, beyond the first discrepancy the two truncations are consecutive, the smaller odd and the larger even.
They round to the same endpoint, so these groups eventually disappear even in the ambiguous case.
The endpoints zero and \(2^s\) cause no loss of odd terms.

Fix \(s\) after these finite exclusions and only then fix \(k=2^t\).
At positions \(l_\nu-s,l'_\nu-s\) the last \(s\) digits contribute the integers \(b_{i,s},b'_{i,s}\) with digit \(-1\) most significant.
The remaining digits contribute the same \(2^s z_i\) in the limit.
Reduction modulo \(2k\) is eventually exact, and the shifted phases give (8) at both levels with \(l_\nu-s,l'_\nu-s\ge\max(l_0,t+2)\).
The rounding correction depends only on the finite block since \(s\ge1\).
Telescoping \(U_{v+2,k}+U_{v,k}\) counts each odd interior point once before reduction, keeping repetitions modulo \(k\).
Since \(x=-h^{-1}\) runs over all odd residues, the carry can leave only a constant function \(D_{s,k}\) of \(x\).
The argument at \(2k\) uses the same \(s,z_i,I_{i,s}\), with its own eventual threshold.
For odd \(u\) the two lifts of \(xu\) are \(xu,(x+k)u\bmod 2k\).
Adding the two equal constants at this higher modulus gives zero at \(k\).
Substitution by the inverse of \(u\) reads precisely these coefficients, and even coefficients vanish.
This proves (10) at all truncations without an interchange of two nonuniform limits.

### Finite identities and the ordered series

Telescoping \(U_{c+2}+U_c=Z^{c+1}\) leaves a single \(U_{c_i}\) for odd group size and none for even group size.
In the remaining finite sum the multiplicity of \(Z^{c_i+2j+1}\) is the number of offsets \(a>j\), read modulo two.
For even group size the term indexed by \(2\max E_i-1\) survives.
Equality of two finite numerators up to sign would put their labels in the same group, and a negative equality there would imply \(2c_i\in\mathbb Z\).
Thus these numerators are distinct even up to sign.

Any finite list of distinct \(2\)-adic exponents is separated by reduction at a single sufficiently large power of two.
The reduced powers of \(Z\) are different basis vectors, which proves injectivity for finite sums in the group algebra.
For fixed \(s\) every \(u=2^s z_i+b\) is odd, and \(1/u,c_i/u\) generate a group containing both numerator exponents and \(2/u\).
Each factor \(1+Z^{2/u}\) is nonzero.
Multiplying (10) by one factor per fractional term, with all multiplicities, gives a finite identity before using injectivity.
In particular coincident denominators need no cancellation assumption.

The rational span is finite dimensional and admits an injective \(\mathbb Q\)-linear map to \(\mathbb R\).
A nonempty support finite below every weight bound has a lower bound, even if the group of weights is dense.
For a product each lower bound imposes a finite cutoff on the other support at any prescribed output bound.
This justifies convolution and associativity and preserves the support condition.
For positive weight of \(2/u\) the inverse starts at exponent zero and progresses by \(2/u\).
For negative weight it starts at \(-2/u\) and progresses by \(-2/u\).
Multiplication by the binomial in either case cancels every term except the constant.
Thus the two numerator terms give exactly \(w/u,(c_i+w)/u\) with \(w\) positive odd in the first case and negative odd in the second.
Only the cleared finite identity is transported between rings.
No geometric expansion is being evaluated in the \(Z-1\) topology.

### Simultaneous exclusion of coincidences

For a coincidence with \(u'/u=p/Q\) in lowest terms, both integers are odd and
\[
 Qc_j-pc_i=pw-Qw'=\beta,\qquad
 2^s(Qz_j-pz_i)=pb-Qb'.
\]
For a fixed ordered pair, two distinct slopes with integral \(\beta\) would express the irrational \(c_i\) as a rational number.
This bounds the entire list independently of \(s,b,b',w,w'\).
For each tuple, \(D_l=(pC_l(c_i)-QC_l(c_j)+\beta)/2^l\) is a dyadic rational in \(\mathbb Z_2\), hence integral.
Its ordinary size is bounded by \(|p|+Q+|\beta|\).
Along the first sequence it converges \(2\)-adically to \(Qz_j-pz_i\), hence stabilizes in a finite set.
One late \(l=l_\nu>s\) works for the entire list.
Reducing the equality for \(2^lD_l\) modulo \(Q\) gives
\[
 2^{l-s}pb\equiv pC_l(c_i)+\beta\equiv p(C_l(c_i)+w)\pmod Q .
\]
Cancellation of \(p\) gives (12).
For fixed \(i,b\) every forbidden residue is the image of the same integer, even for moduli with common factors.
The odd least common multiple \(M\) can be fixed before increasing \(s\).

Among groups of odd size in \(I_0\), maximal absolute slope in one rational affine class forces \(|p|\le Q\) whenever \((c_i+w)/u=(c_j+w')/u'\) for two progressions with \(u'/u=p/Q\).
An intersection with \(w'/u'\) at rational ratio would make \(c_i\) rational.
When \(Q=1\), grouping forces \(j=i\), the negative sign is impossible by irrationality, and the positive sign gives exactly the original occurrence.
For fixed \(s,b\), shifting the common forbidden residue by one modulo \(M\) excludes every \(Q>1\).
Infinitely many odd \(w\) satisfy this in either prescribed direction.
Two distinct intersections with any one progression at irrational ratio would make that ratio rational by subtraction.
Only finitely many progressions and finite terms occur for fixed \(s\), so a coefficient one remains.

When all surviving groups are even, maximality is instead applied to a finite numerator \(v\) in its rational multiplicative class.
The interval belonging to \(v\) grows since \(y_i\ne y'_i\).
Choose \(s\) to supply at least \(M(B_0+1)\) consecutive odd integers and then one common \(l>s\).
The progression of \(2^{l-s}b\) has invertible increment modulo odd \(M\), leaving at least \(B_0+1\) choices with residue \(w+C_l(c_i)+1\).
These choices violate (12) simultaneously at every \(Q>1\).
For \(Q=1\) maximality and distinctness up to sign leave just the original triple.
Each \(v'\) determines its group uniquely, so for irrational \(v'/v\) two distinct choices of \(b\) would give \(v'/v=(b'_1-b'_2)/(b_1-b_2)\).
There are at most \(B_0\) such exclusions.
Both arguments include \(M=1\) and give a noncancelling term, contradicting (10).
This rules out irrational labels.

### Limits and arithmetic scope

With a common odd denominator \(H\), the integer \((A_c+j_{c,N}N)/H\) represents \(c\bmod N\).
Distance to the nearest integer is one-Lipschitz, giving the error \(|c|/N\) along each residue class and a limit with denominator dividing \(H\).
This permits negative labels, \(H=1\), coincident limits and a limit of zero.
The sign consequence uses only \(j=0\) in v11 (4).
Eventual zero signatures bound the number of changes by \(g\) on the tail, and finitely many initial levels do not affect boundedness.
Every actual interior jump is isolated from other jumps and from the endpoints on sufficiently fine grids.
It is nondyadic, so the adjacent samples straddle it strictly and the midpoint error is less than \(1/N\).
A fixed label and conductor residue recur along an infinite subsequence, giving the same denominator restriction.
With no labels there can be no such jump.

The full \(Q_1(t_N)\) retains all coefficients for \(D_N>g\) by the degree of \(t_N\).
The reciprocal trace change is triangular, so the rank on the \(g\) free coefficients is \(g\).
The lower-rank obstruction of C910 v16 concerns rational affine observations and processing of those data.
The sign restriction alone supplies no reconstruction of the input.
The theorem supplies neither a converse in terms of complete cyclotomic parity classes nor divergence for either individual order-seventeen orbit.
It constructs no ideals and proves no uniform cost estimate.
The exact negation of v11 (6) requires for each \(\varepsilon>0\) fixed \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) throughout a sufficiently large dyadic tail.
An upper limit below the threshold gives this tail, and the tail bound at \(\varepsilon/2\) gives the strict upper-limit inequality at \(\varepsilon\).
The data may vary with the threshold.
Even this negation would supply neither a polynomial sequence with positive total log measures tending to zero nor a resolution of the unrestricted Task.

### Source qualification and dependency evidence

I checked Vatsal's fourteen-page author version directly, including the rendered [page 5](../../literature/pdf/Vat06--author.pdf#page=5), Lemma 2.3.1 (Sinnott), the intervening formula and Remark 2.4.
The lemma attributes algebraic independence for \(\mathbb Q\)-linearly independent exponents in \(\mathbb Z_p\) to Sinnott.
The text immediately below it prints \(\binom{a}{n}=a(a-1)\cdots(a-n+1)\), omitting division by \(n!\).
At \(p=2,\ a=n=2\) the printed product is zero modulo two, whereas the coefficient of \((Z-1)^2\) in \(Z^2\) is one.
Thus I cannot endorse literal agreement with that displayed definition in v17 line 462.
With the usual binomial coefficients the continuity argument on lines 463–464 is correct, and the finite-reduction proof on lines 466–469 uses neither the displayed definition nor an external independence theorem.
The source attribution needs this qualification in the responsible source or Claim record.
I did not inspect Sinnott's original proof or establish priority.

I verified that the mathematical prefixes of C933 v12, v11, v9 and C910 v16 match the digests in R1858, R1855, R1848 and R1668 respectively.
The selected v12 decision at 2026-12-15T11:37 UTC adopts R1858 for the 35,016-byte mathematical text and the finite calculations.
The current J209 README has SHA-256 `46A18D30A2BBE862F5620A0E05EF0E9DE29AFE59F4BE002086EFA81C632D6319`.
Restoring only the headings on lines 21 and 30 to `Files` and `Reproduction` in memory reproduced the 13,463-byte input with digest `8ACE90B37671BCE6B2AFF0FC1B3579AF458E491651EFB6738189AAC3A306CC1D`.
The 16,341-byte verifier matches `F3314D6B9815131FAB52BC3A8F7A4C9D72291F6A920C4EF1052BDE42159ABF7F` directly.
R1858 covers the recorded checks and both finite norm searches.
I checked the identity and scope of this evidence without rerunning J209.
None of its numerical outputs enters (1) or the real-sign implication.

I checked the uses of v12 (A) and (B) against its proofs and R1858.
At half-conductor \(M/2\) the full dyadic degree is \(M/2\), the real degree is \(M/4\), and the power basis and conjugation argument apply down to \(M=8\).
The norm \(-1\) of each unit gives odd row sum and the generator \(3\) makes the translates a basis.
The symbol formula uses global representatives for the real signs, with the unit in the first slot and trivial symbols at odd places of even valuation.
Modulo eight the two square-root classes \(\pm1\bmod4\) each have \(2^{D_M}\) lifts.
The norm quotient by signed squares removes at least one dimension, and the \(D_M\) independent units attain the bound.
The squaring contraction works with multiplicities and gives depth at least \(3-e/D_N>2\) for the ratio of \(\widetilde q^{(4)}(t_N)\) to \((t_N-2)^eR(t_N)\) relative to one.
For the fixed lift \(R\) of \(r\), the signed recurrence down to \(t_4=0\) gives \(\mathrm N_{F_M/\mathbb Q_2}R(t_M)=\pm1\).
Reduction one level higher pairs \(d_a,d_{N-a}\) exactly once and norm descent gives the sign exponent \(\deg r+\sum_a e_a\).
Together with \(e\) this gives the constant and the orientation of (A).
This calculation uses no class-number condition or polynomial weight asymptotic.

The C917 v42 and v49 mathematical prefixes match the digests in R1571 and R1573.
I used R1565 for the field source comparison alone.
For v50 I reproduced the digest of R1574's 17,629-byte input by the line 281 comparison in R1853, leaving the local count unchanged.
I checked the squaring argument against C904 v244 and R562 v1967.
I reused the source inspections below for established statements and applicability, without a new audit of the underlying external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v17](../../claims/Yin_C_G0933_v17.md) | Complete working revision identified above, including the introductory scope. |
| [Finding](#finding) | [Theorem](../../claims/Yin_C_G0933_v17.md#statement) | All quantifiers, (1), (2), empty and constant cases, denominator, error and real signs. |
| [Finding](#finding) | [Gap coefficients](../../claims/Yin_C_G0933_v17.md#proof) | Cofinal reduction, reflection, both directions and the remaining rationality obligation. |
| [Finding](#finding) | [Isometry](../../claims/Yin_C_G0933_v17.md#pairing) | Orientation, unit inverse, degree parity, projection and root sums in (3)–(5). |
| [Finding](#finding) | [Test period](../../claims/Yin_C_G0933_v17.md#periodic) | Auxiliary index, (6), pairing (7), period in the level and moving boundaries. |
| [Finding](#finding) | [Prefix counts](../../claims/Yin_C_G0933_v17.md#prefixes) | Half-grid sum, reflected cuts, residue count and common period in (8). |
| [Finding](#finding) | [Carry](../../claims/Yin_C_G0933_v17.md#tails) | Strict cutoff, rounding at both ends, multiplier independence, (9) and the lift sum. |
| [Finding](#finding) | [Digit sequences](../../claims/Yin_C_G0933_v17.md#digits) | Rational tails, group orientations, no carry, periodic and minimal cases and binary ambiguity. |
| [Finding](#finding) | [Two limiting windows](../../claims/Yin_C_G0933_v17.md#limits-of-windows) | Growth and disappearance of intervals, order of limits, constant removal and (10). |
| [Finding](#finding) | [Cleared identity](../../claims/Yin_C_G0933_v17.md#independence) | Finite numerators, source qualification, injection, repeated factors, ordered ring and both expansions. |
| [Finding](#finding) | [Common congruence](../../claims/Yin_C_G0933_v17.md#congruences) | Signs in (11), finite list, simultaneous stabilization, (12) and independence of the modulus from the interval length. |
| [Finding](#finding) | [Odd group](../../claims/Yin_C_G0933_v17.md#odd-groups) | Maximal slope, both progression types, isolated intersections, parity and infinite choice of exponent. |
| [Finding](#finding) | [Even groups](../../claims/Yin_C_G0933_v17.md#even-groups) | Distinct numerators, maximal multiplier, common residue, counting and surviving term. |
| [Finding](#finding) | [Real limits](../../claims/Yin_C_G0933_v17.md#real-signs) | Nearest-integer formula, error, boundary cases and passage from fixed real jumps to a subsequence. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v17.md#scope) | Full value, unresolved split case, tail quantifiers and distinction from the unrestricted problem. |
| [Finding](#finding) | [C933 v12 conventions](../../claims/Yin_C_G0933_v12.md#statement) | Fields, angular order, no closing comparison, degree range and degree zero. |
| [Finding](#finding) | [Two algebras](../../claims/Yin_C_G0933_v12.md#transform) | Coefficient representatives, projection, (A), (B), (1) and the common-function convention. |
| [Finding](#finding) | [Root formula](../../claims/Yin_C_G0933_v12.md#coefficients) | Odd coefficients with multiplicities, no degree condition for the unit calculation, (5) and invertibility. |
| [Finding](#finding) | [Local square classes](../../claims/Yin_C_G0933_v12.md#local) | Unit orbit, formula (6), signed norms and upper and lower dimensions. |
| [Finding](#finding) | [Fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Two digit gains, strict valuation, factor at zero, (8) and the norm recurrence (9). |
| [Finding](#finding) | [Sign formula](../../claims/Yin_C_G0933_v12.md#proof) | Reduction one level higher, reversal and relative norm signs giving (A). |
| [Finding](#finding) | [Cumulative units](../../claims/Yin_C_G0933_v12.md#complete) | Trace polynomial, reciprocal identity, nonidentity roots, unit and sine signs. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0933_v12.md#projection) | Reduction of symmetric arrays, group quotient and signature fold in (B). |
| [Finding](#finding) | [Coherent gaps](../../claims/Yin_C_G0933_v12.md#variation) | Paired gaps, central gap, stabilization, sign choices and nonzero labels. |
| [Finding](#finding) | [Split orbits](../../claims/Yin_C_G0933_v12.md#finite) | Meaning and finite scope of the order-seventeen comparison only. |
| [Finding](#finding) | [v12 dependencies](../../claims/Yin_C_G0933_v12.md#limits) | Separation of the transform from J209, the transfer theorem and the open converse. |
| [Finding](#finding) | [v12 decision](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | Selected mathematical text and identification of R1858 and the two J209 heading edits. |
| [Finding](#finding) | [C933 v11 notation](../../claims/Yin_C_G0933_v11.md#statement) | Ideal vectors, angular characters, projection and the unit ideal. |
| [Finding](#finding) | [Sign data](../../claims/Yin_C_G0933_v11.md#signs) | Hilbert symbol in (1), fourth power, domain and fixed nondyadic jumps. |
| [Finding](#finding) | [Sign equations](../../claims/Yin_C_G0933_v11.md#chains) | All admissibility conditions and (4), with only its zeroth level needed for the real-sign implication. |
| [Finding](#finding) | [Tower estimate](../../claims/Yin_C_G0933_v11.md#criterion) | Absolute constant and order of choices in the open assertion (6). |
| [Finding](#finding) | [Lift convention](../../claims/Yin_C_G0933_v11.md#dyadic) | Powers with multiplicity and square test for the dyadic data. |
| [Finding](#finding) | [Sign orientation](../../claims/Yin_C_G0933_v11.md#reciprocity) | Meaning of the real signs and the matrix equation. |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0933_v11.md#implications) | Both directions of the tail formulation, separate from the polynomial transfer. |
| [Finding](#finding) | [Full observation](../../claims/Yin_C_G0933_v11.md#scope) | Trace value at the original degree and the limits of sign data. |
| [Finding](#finding) | [v11 decision](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Identification of the sign data, conditional criterion and R1855. |
| [Finding](#finding) | [C933 v9 setting](../../claims/Yin_C_G0933_v9.md#statement) | Dyadic degree, representatives and character convention. |
| [Finding](#finding) | [Field and units](../../claims/Yin_C_G0933_v9.md#proof) | Valuation, norm, generator and signature basis including conductor eight. |
| [Finding](#finding) | [Square test](../../claims/Yin_C_G0933_v9.md#dyadic) | Normalization and strict derivative inequality only. |
| [Finding](#finding) | [Symbol convention](../../claims/Yin_C_G0933_v9.md#symbols) | Local norm calculation for units and real signs only. |
| [Finding](#finding) | [v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Field and symbol arguments and R1848, excluding the weight asymptotic. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree and scope of the perturbation assertion. |
| [Finding](#finding) | [Observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine data, all field coordinates and limits of further processing. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#rank) | One full primitive orbit, no prefix, trace transformation and rank saturation. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the rank argument and R1668. |
| [Finding](#finding) | [C917 v42 setting](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor convention distinguished from the polynomial grid restrictions. |
| [Finding](#finding) | [Dyadic field](../../claims/Yin_C_G0917_v42.md#field) | Cyclotomic degree, ramification, valuation and full power basis. |
| [Finding](#finding) | [C917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field argument and scope of the source clarification. |
| [Finding](#finding) | [C917 v49 setting](../../claims/Yin_C_G0917_v49.md#statement) | Half-conductor beginning at four. |
| [Finding](#finding) | [Real integers](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and trace basis. |
| [Finding](#finding) | [C917 v49 decision](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Identity of the field calculation and R1573. |
| [Finding](#finding) | [C917 v50 setting](../../claims/Yin_C_G0917_v50.md#statement) | Local degree and distinction from the conditional construction. |
| [Finding](#finding) | [Local count](../../claims/Yin_C_G0917_v50.md#local) | Unit classes modulo eight and the norm map modulo signed squares. |
| [Finding](#finding) | [Limit clarification](../../claims/Yin_C_G0917_v50.md#limits) | Line 281 only for the comparison with R1574. |
| [Finding](#finding) | [C917 v50 decision](../../claims/Yin_C_G0917_v50.md#decision-conditional-split-support) | Local count, separate limit clarification and R1574. |
| [Finding](#finding) | [C904 v244 setting](../../claims/Yin_C_G0904_v244.md#statement) | Full list of powers and reciprocal endpoints with multiplicity. |
| [Finding](#finding) | [Digit gain](../../claims/Yin_C_G0904_v244.md#digits) | Squaring at two on coefficients over the dyadic integers and the unique fixed lift. |
| [Finding](#finding) | [C904 v244 decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Adopted contraction and R562 v1967. |
| [Finding](#finding) | [Vat06 author PDF](../../literature/pdf/Vat06--author.pdf#page=5) | Direct inspection of Lemma 2.3.1, the coefficient display and Remark 2.4 for attribution only, subject to the discrepancy above. |
| [Finding](#finding) | [Mil96 U002](../literature/Mil96/Yin_U002.md#mil96-u002) | Version 4.03, local norm criterion, real symbol and quadratic product for global representatives. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 for the strict dyadic and simple odd lifting conditions. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion for the translated dyadic polynomial. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive-root divisor factorization and monic division for the cumulative polynomial. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Finite-field cardinalities and Frobenius over the prime field. |
| [Finding](#finding) | [J209 README](../../computations/programs/Yin_J_G0209/readme.md) | Current digest and comparison with the reviewed bytes after restoring only two headings in memory. |
| [Finding](#finding) | [J209 question](../../computations/programs/Yin_J_G0209/readme.md#statement) | Order-seventeen vectors, polynomial example and bounded norm tests for context. |
| [Finding](#finding) | [J209 inputs](../../computations/programs/Yin_J_G0209/readme.md#files) | Unchanged program and embedded-input description under the renamed heading. |
| [Finding](#finding) | [J209 reproduction](../../computations/programs/Yin_J_G0209/readme.md#reproduction) | Unchanged command and run description under the renamed heading. |
| [Finding](#finding) | [J209 scope](../../computations/programs/Yin_J_G0209/readme.md#outcome) | Finite scope of the evidence selected by v12. |
| [Finding](#finding) | [Orbit table](../../computations/programs/Yin_J_G0209/readme.md#orbits) | Conductor range, formal degree exception and cumulative sine comparisons. |
| [Finding](#finding) | [Finite searches](../../computations/programs/Yin_J_G0209/readme.md#search) | Two norm ceilings and limits of the exclusions only. |
| [Finding](#finding) | [J209 verifier](../../computations/programs/Yin_J_G0209/verify.py) | Byte identity with R1858 only, without a new code review or run. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Independent v12 proof, source checks and J209 coverage at the verified inputs. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent checks of the common sign data, full observation and negation in v11. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent field, signature and local place arguments of v9 only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank calculation and trace coordinates at fixed degree. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Milne v3.08 field comparison for the earlier v42 candidate only. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Digest of the v42 mathematical text and identification of the field passage. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent field checks of v49 and v42 including half-conductor four. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | Independent check of the unchanged local unit count in v50. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Line 281 and digest comparison for v50 only. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coefficient contraction at arbitrary multiplicity. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Identity and scope of the selected research question. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive convention and original unrestricted question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all integer polynomials and the total logarithmic measure. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identity of the adopted common question. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 signature question and full observation requirement for context. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Fixed common data and the missing ideal estimate for context. |
