---
author: Yin
---

# Fixed angular cuts for the dyadic signature transform

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T12:14 UTC I found the full [conditional theorem of C933 v19](../../claims/Yin_C_G0933_v19.md#statement), its proof, the equivalence (11) and the order-seventeen consequences supported at their stated scopes.
I found no blocking mathematical defect or outstanding source issue for this deduction.
The forward implication assumes rationality of the coherent labels.
The reverse implication from (11) supplies the labels directly.
The classification by complete cyclotomic parity classes remains open.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I verified SHA-256 `3D9D2B31275C6EDD81D5DA42D7CE4D5CBDC775C7CE71A7057B738847EBA12C3A` before opening the working file.
This finding covers lines 1–546, all 32,157 bytes before any assessment append.
The assignment identified R1863 as supporting v17 with a binomial qualification in advance.
I read the rules and Task context, examined v19, its mathematical inputs, the source units and the relevant J209 code and counts, and formed my first findings before reading earlier review texts or consulting the selected dependency decisions.
I then compared the applicable decisions, findings and bindings with the inspected inputs.
I found no local `mathematics/erratum.md`.
This is an agent's mathematical review without proof-assistant verification or a Claim or Task decision.

### Which signatures and which labels

The same fixed monic \(q=X^e r\), the fourth-power lift in v11 (1), \(D_N=N/4>g\), angular representatives and omission of the closing comparison occur throughout.
The degree-zero convention gives \(w_N=0\) for \(q=1\).
More generally \(r=1\) gives the zero normalized vector, and even multiplicities disappear from the logarithmic derivative.
The degree correction in v12 (B) gives \(P_K w_{2K}=w_K\).
Every pair of changes over one gap adds two to the increase in \(J\), and the central change adds one.
After stabilization there is exactly one changed lift per changed gap and no central change.
This identifies the labels up to sign, since distinct pairs in any two finite descriptions separate at one sufficiently high level.

The bounded-variation implication in v17 gives rationality for precisely these labels, including the empty case.
Its error bound along conductor residue classes alone permits boundary limits and coincidences.
I used R1863 at the rationality interface and checked the pairing separately.
In particular v17 (4) treats \(a\equiv1\bmod8\), whereas v19 needs all powers of an auxiliary \(p\equiv3\bmod8\).

### The pairing and its arithmetic inputs

I checked v12 (A) against its local argument and R1858.
At half-conductor \(M/2\) the translated cyclotomic polynomial is Eisenstein at two.
The powers of \(1-\zeta_M\) have distinct valuation fractions up to degree \(M/2-1\), and the power basis discriminant excludes odd index factors.
Conjugation fixes just the first summand of \(c+d\zeta_M\) over the integral trace ring.
This gives real degree \(D_M=M/4\) and \(v_2(t_M)=1/D_M\), including \(M=8\).
The norm of the unit orbit starts at \(-1\) at eight and stays there by the relative norm sign and even lower degree.
Its signature rows are translates of odd weight, hence a basis.
For global representatives of even valuation at every odd prime, the product formula gives the real signs after applying the inverse signature matrix to the dyadic symbol vector.
Thus the \(D_M\) orbit units are independent in local square classes.

The two classes \(\pm1\bmod4O\) each contribute \(2^{D_M}\) square roots of one modulo eight, and \(1+8O\) consists of squares.
A norm \(v\ne1\) in \(1+4\mathbb Z_2\) minimizing \(v_2(v-1)\) survives modulo signed squares, since a square after adjusting the sign of its root has greater depth and a negative square is three modulo four.
The minimum exists by \(5^{D_M}\ne1\).
Thus units of norm \(\pm1\) represent at most \(2^{D_M}\) square classes, and the orbit generates that many.
The coefficient contraction at two works with multiplicities and passes through the triangular trace substitution.
Two steps give depth at least \(3-e/D_N>2\) for the quotient relative to one in v12 (8).
The fixed lift satisfies the signed norm recursion down to \(t_4=0\), with \(R(0)^2=1\).
Reduction at \(2N\) pairs the exponents \(d_a,d_{N-a}\) once, and norm descent contributes \(\deg r+\sum_a e_a\) to the sign exponent.
Together with the \(X^e\) contribution this gives the degree and orientation of (A) without any class-number or ideal-weight hypothesis.

For an angular representative \(b\), the coefficient at \([3b]\) in \(B\) is one exactly when \(3b<N\), by the excluded residue \(-N\bmod3\).
Hence \([3^{-1}]B(x_N/B)^*\) reads the complemented sign row at the products \(ub\).
The multiplier in \(W_N\) times its involute is one and inversion permutes coefficients, proving the isometry for a single entry per sign pair.
The cumulative trace polynomial is a fixed unit lift for all odd \(a>1\).
The formal extension in v12 applies even for \((a-1)/2\ge D_N\), since the unit calculation there does not need the comparison of two arbitrary lifts.
The sine sign is the floor bit and the normalized vector retains \(\delta_a\).
Reflection gives the same bit since the two floors sum to \(a-1\).
This proves (3) in the required range.

All roots of \(Z^{\deg r}r(Z+Z^{-1})\) avoid zero and one.
Inversion and Frobenius preserve their multiplicities, so the change of variable \(\alpha\mapsto\alpha^{-N}\) gives (4), with \(f\) binary, \(f(1-z)=f(z)\) and zero sum over the odd period \(d\).
For the cumulative array, inverse pairs give \(\delta_a\) at zero.
The increment to one is zero and each subsequent increment through \(T=a\) is one by the sum over all \(a\)-th roots.
For \(1\le T<a\) some root has \(T\)-th power different from one, also for composite \(a\).
This argument includes the representative \(a\) for residue zero.

### Negative residues and the periodic pairing

For nonconstant \(r\), \(d>1\), so the orders defining \(h\) exist also when \(H=1\).
The congruence modulo \(3ML_o\) permits division by three to give \(p\equiv1\bmod ML_o\).
Odd \(h\ge3\) gives \(p\equiv3\bmod8\).
In raising \(-1+p^n v\) to \(p\), the linear term contains \(p^{n+1}\) and all higher terms contain \(p^{2n}\).
No primality of \(p\) is needed.
Since \((e_n,L)=1\), the common divisor of \(2e_n,L\) is one or two and the prescribed residues \(e_n,1\) agree modulo it.
Thus arbitrarily large exponents give (5) for each \(n\), with \(s\equiv2\bmod 2d\) and odd \(t=(s+1)/a\equiv3\bmod d\).

The representatives \(u+Kj\equiv1\bmod4\) count each pair once.
The sum of \(D(z+j)\) reduces to two terms by its zero period sum, and taking square roots of the reciprocal roots gives \(D(z)+D(z+1)=f(z)\).
The integer \(T=(u+a r_u)/K\) lies strictly between zero and \(a+1\).
At the upper conductor its replacement is \(a-\rho_a(T+j)\), even when that residue is zero.
Consequently the difference of the two \(Y\) entries is \(j+1+\lfloor(T+j)/a\rfloor\bmod2\).
The bounds on the indices give \(T+j\le(t+1)a-2\).
The \(t\) carry thresholds lie in \([0,s]\), including a full sum at \(T=a\) and an empty last sum at \(T=1\).

The term weighted by \(j+1\) sums to zero over \(2d\) consecutive indices by pairing at distance \(d\), leaving \(D(z)\) in the last two places.
The zero-sum primitive \(P\) exists by recursion and is unique because \(d\) is odd.
Reflection sends it to \(P(3-v)\) with the same difference \(D(v)\) and sum zero, so \(Q(1-v)=Q(v)\).
Each threshold contributes \(P(z+s)+P(z+\ell a-T)\), including the two endpoint cases.
Odd \(t\) retains one upper term \(P(z+2)\).
The lower terms reduce to \(Q(1-r_u/K)\) by \(z-T=-a r_u/K\), \(a\equiv1\bmod d\), \(t\equiv3\bmod d\) and the zero sum of \(P\).
The remaining \(D(z)+P(z+2)\) is \(Q(z)\).
Multiplication by \(-a^{-1}\bmod K\) maps the chosen representatives bijectively to them or their negatives.
The two sums therefore cancel by reflection, proving (8) after summation over \(u\).

### Prefixes and uniformity in the auxiliary power

Each class modulo odd \(H\) has exactly one even representative in \((-H,H)\).
At this stage replacement may delete zeros or cancel coincident sign pairs.
The two possible upper gaps \(k,K-k\) each project their prefix to the prefix at \(k\), since no odd sample equals \(k\).
For \(w_K\) the first bit is the sum of the two extreme upper bits, hence the parity of the stabilized jump count.
This fixes the additive constant even for the empty set.
Only the sum over the full reflected interval vanishes automatically, giving \(F_{a,K}(C)=F_{a,K}(K-C)\) for even \(C\).
This permits both unfolded cutoffs and cancellation in the replacement list.

For \(H\theta=\rho_H(-A'_c/K)\), the two numerators \(H\theta N+A_c\) and \(H\theta K+A'_c\) are even multiples of \(H\) by (5).
Their quotients have the required residues.
For \(\theta=0\) the positive integral orientation gives \(C_N=c\) and \(C'_K=0\).
Otherwise \(a\theta\) is nonintegral and \(aC_N/N\) tends to it with \(a,K\) fixed.
Thus the upper cutoff eventually gives exactly the range in (9), empty in the integral case.
For the lower cutoff the closed interval from \(C'_K\) to \(\theta K\) contains no odd integer, since \(C'_K\) is even and \(|c'|<1\).
Consequently counting samples below either endpoint gives the same answer for each threshold \(jK/a\), including thresholds between them.
This justifies (9) at \(K\) even for arbitrarily large \(a\).

For \(1\le j<a\) the two thresholds are nonintegral.
Their sum is a multiple of four because \(N+K=Kta\).
The counting function \(R\) is odd off the odd integers and translation by four adds two.
Its two contributions therefore cancel modulo two.
The number \((a-1)\theta=\lfloor a\theta\rfloor\) is even, and \(4\mid K\) gives the two half-cutoff parities \(A_c/2,A'_c/2\).
Only the degree correction remains.
Equations (3) and (8) thus give (10) with one \(\gamma\) since \(\delta_{p^n}=n\bmod2\).
The common tail for \(K\) depends on the finite labels.
Choosing \(N\) separately for each \(K,n\) leaves (10) valid for every \(n\ge1\) at that same \(K\).

As a diagnostic I checked (7) and the total excess in (8) in memory for \(K=8,16,32,64,128,256\) and
\[
 (d,s,a)=(3,128,43),(3,512,19),(5,32,11),(5,512,171),
 (7,128,43),(17,512,171),(21,128,43).
\]
I used the indicators of the two-element orbits of \(v\mapsto2-v\bmod d\) as coordinates for \(D\), compared the two residue formulas directly and counted the carry thresholds.
All 245,952 terms agreed.
Of 882 rows, 481 had nonzero excess in some coordinate, and every total vanished.
For the same parameters with \(H=d\) I directly summed the odd floor bits with \(\delta_a\) at both cutoffs for even \(0<|A_c|\le6H\), orienting integral labels positively and retaining \(0<C_N<N\) with \(\lfloor a C_N/N\rfloor=\lfloor a\theta\rfloor\).
All 2,022 comparisons agreed with the single-label parity after (9), including 1,170 with \(a>K\).
These finite tests use the indicated congruences and supply no uniformity argument.

### Translates and the exact cuts

Writing \(vb\) as a multiple of \(K\) plus its odd residue proves the product identity for \(G_{av,K}\), since \(a\) is odd and \(\delta_{av}=\delta_a+\delta_v\).
Replacing \(a\) by \(a+K\) or reflecting it changes \(G_{a,K}\) by at most a constant.
The constant sums to zero since \(K/4\) is even.
The coefficient sum therefore descends to a homomorphism from \(G_K\) to the additive group of \(\mathbb F_2\).
At \(3\) it is one by the unit \(B\).
Reduction to \(G_8\) makes \([p]\) an odd power of the generator \([3]\), so it generates and has the same character value.
Thus \(G_{p,K}\) is a unit.
The differences for consecutive \(n\ge1\) test its translates by \([p]^{-n}\), including the identity translate after a full period.
One period gives a basis and each pairing equals \(\gamma\).
The constant vector with bit \(\gamma\) has exactly these pairings.
Nondegeneracy gives equality to that vector, and projection from \(2K\) kills it.
This proves exact equality of the two coherent families.

Separation of the finite union of sign pairs now gives equality of the label sets.
A zero or cancellation would have decreased cardinality, so every label has ordinary absolute value strictly below one and division by two permutes its residue pairs.
This proves (1) for the chosen arbitrary denominator.
The even representatives are distinct modulo \(H\) and no nonzero class is its own negative.
Hence the folded cuts are distinct, interior, of odd denominator and permuted by doubling.
For each \(N\), multiplication by \(-N^{-1}\bmod H\) permutes those pairs.
The corresponding folded midpoint differs from the scaled cut by at most \(|c|<1\).
Its even parity places every odd sample on the correct side, giving (2) exactly.
Any finite set in (2) bounds the changes, and two different sets would disagree on an open interval just below their largest differing cut.

For complete classes the distinct simple zero angles give the claimed cuts by v12 and the first bit already computed.
Conversely a union of complete sets gives the product of the corresponding \(\overline H_m\).
At a level exceeding both individual degree bounds the signatures agree up to a constant.
The order estimate \(2m\le N-4<N-2\) for the least odd exponent \(m\) of a nonsquare product in v12 (2) excludes either constant array.
Thus the multiplicity parities away from \(X\) agree, also for the empty product.

### Both directions of the orbit equation

The symmetric odd arrays agree under reduction because \(b+N\) reflects to \(N-b\) upstairs.
Their cofinal reductions determine a series at \(Z=1\).
Multiplication by \(t\) reads each change and its reflection, with zero at \(0,N/2\).
Multiplication by \([H]\) permutes the array exponents by \(H\), giving the substitution in (11).
Thus the coherent gaps in (1) give \(t(Z^H)\mathcal A(Z^H)=V(Z)\).

On \(\mu_H\) the values of \(V\) are bits by doubling, invariant under inversion and zero at one.
The selected inverse pairs have distinct nonzero traces permuted by Frobenius, giving the squarefree \(r_*\) over \(\mathbb F_2\).
In the expansion at zero of the middle term of (12), the sum of \(\xi^{A-b}\) selects \(A\equiv b\bmod H\) with factor one since \(H\) is odd.
For each even \(A\) with \(|A|<H\) the first positive odd exponent is \(A+H\), followed by steps of \(2H\).
This verifies the first equality even for negative \(A\).
For each reciprocal root \(\xi\), the logarithmic derivative term plus its square is \(Z\xi/(Z-\xi)^2=H_0(Z/\xi)\).
The monomial contributes zero.
The resulting rational identity is regular at one because the term for \(\xi=1\) is absent.
After multiplication by \(t(Z^H)\), cancellation is in the power series domain at one, where that factor is nonzero.
No division by a nonunit in a finite truncation is required.

Conversely, the root condition in (11) excludes trace zero, and simplicity gives distinct inverse pairs.
The coefficients \(v_A\) are binary, symmetric, constant under doubling of residues and zero at \(A=0\).
Summation over the full system of even representatives gives \(V(\xi')=\mathbf1_{\Omega_*}(\xi')\) on \(\mu_H\).
Thus the same rational identity applies.
Equality on the tail gives equality of the series, and the compatible inverse substitutions by \(H^{-1}\bmod N\) recover the exponents \(A/H\).
The nonzero pairs separate on a tail, giving all jumps and (1) without assuming rationality.
For \(H=1\) only the empty support occurs.

### The split example and the limits of the test

I inspected J209's orbit, coefficient, convolution and angular-count routines and ran `check_orbits()` and the three transforms with `jumps` at \(64,16384\) under Python with bytecode disabled.
The two quartic masks multiply to the cumulative trace polynomial of order seventeen.
Frobenius has order eight modulo seventeen and order four modulo signs.
The two inverse-stable orbits partition the sixteen nonidentity roots.
The verifier compares the periodic root sums with the binary derivative arrays, reverses the group coefficients in the convolution and counts only \(D_N-1\) successive angular pairs.
The respective counts were \((7,7,8)\) and \((2024,2018,8)\).
The product has eight changes from \(64\) onward by the mesh \(2/N<1/17\) and the two endpoint distances.
The formal product at \(32\) is outside the degree range and unused.

Additivity and the eight-change bound make boundedness simultaneous, and monotonicity gives the stabilization or divergence alternative.
In the bounded case with rational labels every distinct cut eventually gives one change.
There are at most \((H_i-1)/2\) possible positive folded fractions, so \(H_1\ge4049\) and \(H_2\ge4037\).
Neither factor has complete parity at order seventeen.
Uniqueness forces the symmetric difference to be exactly the eight primitive fractions.
Each of their two four-element doubling orbits belongs entirely to one side.
The cardinality difference is therefore \(-8,0\) or \(8\).
The sets agree at every cut of reduced denominator other than seventeen, and \(17\) divides the joint least common multiple.
This does not decide divergence.
Already the finite counts and monotonicity exclude eventual zero ideal signatures for either quartic, since v11 (4) at \(j=0\) would give at most four changes.

For the original monic reciprocal polynomial the complete \(Q_1(t_N)\) has rank \(g\) on the free coefficients when \(D_N>g\), by the trace degree and triangular change of coordinates.
I read C910 v16 at its rational affine rank and postprocessing scope.
The sign and residue calculation supplies no general reconstruction of the integer input.
No ideal sequence or cost bound follows from the cut or orbit equations.
Negating v11 (6) requires for every \(\varepsilon>0\) a choice of \(g,q,f_0\) and one admissible sequence, fixed throughout a dyadic tail, with \(\log\mathrm N J_N<\varepsilon D_N\) there.
All support, multiplicity, projected sign and separation requirements remain.
A strict upper-limit inequality gives the tail condition, and using the tail condition at \(\varepsilon/2\) gives the strict upper-limit inequality at \(\varepsilon\).
The choices may depend on \(\varepsilon\).
Even this negation would leave both alternatives for the unrestricted total Mahler measure unresolved.

### Source scope and prior evidence

I verified the mathematical prefixes of C933 v17, v12, v11, v9 and C910 v16 against the digests in R1863, R1858, R1855, R1848 and R1668 respectively.
The v17 decision appended during this review adopts R1863 and records its source qualification.
The usual binomial coefficients include division by \(n!\), omitted in the display following Lemma 2.3.1 on p. 5 of the Vat06 author version.
The independent finite-reduction argument in v17 separates exponents in a single large quotient and uses no such display.
I relied on R1863 for that source comparison and the proof of rationality, without repeating the full digit argument or reading the PDF afresh.
The ordinary integer expansion used in v19 for \(p^n\) is independent of the comparison.

The J209 verifier matches R1858 byte for byte.
Restoring only the two README headings on lines 21 and 30 in memory reproduced its reviewed digest.
I did not rerun the unrelated ideal searches.
For the field inputs the C917 v42 and v49 mathematical prefixes match R1571 and R1573.
R1565 concerns an earlier candidate and supplies the Mil20b comparison only.
For v50 the line 281 comparison in R1853 reproduced the 17,629-byte input of R1574 and leaves the local count unchanged.
I checked the coefficient gain against C904 v244 and R562 v1967.

I reused the inspected source statements and checked their applicability.
Hun74, Chapter V, §5, pp. 279–281 gives squaring as Frobenius on the finite extensions of \(\mathbb F_2\) containing the relevant roots.
Bel17, p. 3 and Theorem 7 on p. 6 gives the cyclotomic factorization and monic division, with separability after reduction here ensured by odd order.
For v12 the quadratic product formula in Mil96 applies to global representatives since the fields contain \(-1\), and the strict derivative test in Con26e applies in the indicated completions.
I found no additional unverified theorem needed for v19.
I did not conduct new audits of external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v19](../../claims/Yin_C_G0933_v19.md) | All working bytes identified above, including the opening scope and provenance. |
| [Finding](#finding) | [Conditional theorem](../../claims/Yin_C_G0933_v19.md#statement) | Fixed input, variation, label premise, all odd common denominators, (1), (2) and the converse. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_G0933_v19.md#proof) | Both algebras, sign orientation, isometry, degree term, multiplicities and (3)–(4). |
| [Finding](#finding) | [Conductors](../../claims/Yin_C_G0933_v19.md#indices) | Composite auxiliary powers, simultaneous congruences in (5) and the order of choices. |
| [Finding](#finding) | [Periodic sums](../../claims/Yin_C_G0933_v19.md#carries) | Negative residue, full and empty carries, zero-sum primitive, reflection, permutations and (6)–(8). |
| [Finding](#finding) | [Folded prefixes](../../claims/Yin_C_G0933_v19.md#prefixes) | Replacement, cancellations, coherence, initial bit and full-interval reflection. |
| [Finding](#finding) | [Angular comparison](../../claims/Yin_C_G0933_v19.md#comparison) | Both cutoffs, zero angle, exact lower-level range, parity in (9) and all powers in (10). |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0933_v19.md#translates) | Product identity, generator, coefficient sum, translated basis, projection and recovery of all labels. |
| [Finding](#finding) | [Angular samples](../../claims/Yin_C_G0933_v19.md#cuts) | Separation, doubling, strict odd-sample comparison, uniqueness and both parity implications. |
| [Finding](#finding) | [Orbit criterion](../../claims/Yin_C_G0933_v19.md#orbits) | Both directions of (11), the Laurent polynomial, root sums, (12), cancellation and empty support. |
| [Finding](#finding) | [Order seventeen](../../claims/Yin_C_G0933_v19.md#split) | Both quartics, finite counts, tail alternatives, denominator bounds, symmetric difference and zero signatures. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v19.md#limits) | Source roles, rationality premise, observation, classification question, exact negation and unrestricted goal. |
| [Finding](#finding) | [C933 v17 theorem](../../claims/Yin_C_G0933_v17.md#statement) | Rationality for exactly the same coherent labels, including degree zero, without an interior or separation conclusion for their limits. |
| [Finding](#finding) | [v17 gap reduction](../../claims/Yin_C_G0933_v17.md#proof) | Reflected exponents, cofinal reductions and labeling up to signs. |
| [Finding](#finding) | [v17 pairing](../../claims/Yin_C_G0933_v17.md#pairing) | Orientation and root residues in (3)–(5), with the restriction on the earlier floor formula. |
| [Finding](#finding) | [v17 periodic comparison](../../claims/Yin_C_G0933_v17.md#periodic) | Earlier variable auxiliary index and test period for comparison only. |
| [Finding](#finding) | [v17 prefix comparison](../../claims/Yin_C_G0933_v17.md#prefixes) | Earlier half-grid vanishing distinguished from the full-grid reflection used here. |
| [Finding](#finding) | [v17 carry comparison](../../claims/Yin_C_G0933_v17.md#tails) | Earlier odd-cutoff convention only, independent of the negative-residue calculation. |
| [Finding](#finding) | [v17 exponent comparison](../../claims/Yin_C_G0933_v17.md#independence) | Ordinary binomial convention and the separate finite-reduction argument on lines 457–469. |
| [Finding](#finding) | [v17 angular limits](../../claims/Yin_C_G0933_v17.md#real-signs) | Error along each conductor residue class, including possible boundary or coincident limits. |
| [Finding](#finding) | [v17 limitations](../../claims/Yin_C_G0933_v17.md#scope) | Dependence on v12 and distinction from a norm bound. |
| [Finding](#finding) | [v17 decision](../../claims/Yin_C_G0933_v17.md#decision-rational-jump-labels) | Selection of R1863 and the recorded qualification of Vat06. |
| [Finding](#finding) | [C933 v12 conventions](../../claims/Yin_C_G0933_v12.md#statement) | Angular order, degree range, Hilbert symbols and degree zero. |
| [Finding](#finding) | [v12 arrays](../../claims/Yin_C_G0933_v12.md#transform) | Definitions, sign pairs, projection, product law, (A), (B), (1) and (2). |
| [Finding](#finding) | [v12 coefficients](../../claims/Yin_C_G0933_v12.md#coefficients) | Odd powers, root formula, coefficient at each sign pair, generator and unit test. |
| [Finding](#finding) | [v12 local classes](../../claims/Yin_C_G0933_v12.md#local) | Global sign representatives, local square classes, independent units and signed norm bound. |
| [Finding](#finding) | [v12 fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Repeated roots, fourth power, strict depth, zero factor and norm recursion. |
| [Finding](#finding) | [v12 sign recovery](../../claims/Yin_C_G0933_v12.md#proof) | One-level descent, sign exponent, degree correction, reversal and additivity. |
| [Finding](#finding) | [v12 parity detection](../../claims/Yin_C_G0933_v12.md#injectivity) | Constant differences, product order bound and the converse without a product degree assumption. |
| [Finding](#finding) | [v12 complete orders](../../claims/Yin_C_G0933_v12.md#complete) | Trace factors, parity definition, unit lifts, simple cuts and formal sine formula at arbitrary test degree. |
| [Finding](#finding) | [v12 projection](../../claims/Yin_C_G0933_v12.md#projection) | Group and symmetric array reduction, norm sign and fold in (B). |
| [Finding](#finding) | [v12 gap criterion](../../claims/Yin_C_G0933_v12.md#variation) | Monotonicity, central gap, stabilization, sign choices and empty sets. |
| [Finding](#finding) | [v12 real grids](../../claims/Yin_C_G0933_v12.md#grids) | Dyadic mesh and common-function interpretation only. |
| [Finding](#finding) | [v12 split factors](../../claims/Yin_C_G0933_v12.md#finite) | Order-seventeen orbits, finite counts, product spacing and zero-signature exclusion. |
| [Finding](#finding) | [v12 scope](../../claims/Yin_C_G0933_v12.md#limits) | Arithmetic inputs, scope of J209 and remaining tower estimate. |
| [Finding](#finding) | [v12 decision](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | Proof selection, R1858 and the two J209 heading changes. |
| [Finding](#finding) | [C933 v11 notation](../../claims/Yin_C_G0933_v11.md#statement) | Fields, angular symbols, ideals, projection and normalization. |
| [Finding](#finding) | [v11 sign data](../../claims/Yin_C_G0933_v11.md#signs) | Fourth-power lift in (1), fixed step function and recursion. |
| [Finding](#finding) | [v11 admissibility](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions, projected equations (4) and the zeroth equation for the split test. |
| [Finding](#finding) | [v11 criterion](../../claims/Yin_C_G0933_v11.md#criterion) | Uniform upper-limit lower bound in (6) as an open sufficient condition. |
| [Finding](#finding) | [v11 lift convention](../../claims/Yin_C_G0933_v11.md#dyadic) | Integral trace substitution, repeated roots and strict local square test. |
| [Finding](#finding) | [v11 signs](../../claims/Yin_C_G0933_v11.md#reciprocity) | Matrix orientation, real samples and the common step function. |
| [Finding](#finding) | [v11 negation](../../claims/Yin_C_G0933_v11.md#implications) | Strict tail and upper-limit formulations in both directions. |
| [Finding](#finding) | [v11 observation](../../claims/Yin_C_G0933_v11.md#scope) | Recovery of the original reciprocal input and limits of the transfer. |
| [Finding](#finding) | [v11 decision](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Selected sign conventions, conditional criterion and R1855. |
| [Finding](#finding) | [C933 v9 setting](../../claims/Yin_C_G0933_v9.md#statement) | Dyadic degrees, representatives, units and characters. |
| [Finding](#finding) | [v9 field and units](../../claims/Yin_C_G0933_v9.md#proof) | Valuation, norm sign, generator and invertibility at all levels from eight. |
| [Finding](#finding) | [v9 square test](../../claims/Yin_C_G0933_v9.md#dyadic) | Normalization and strict square-root inequality only. |
| [Finding](#finding) | [v9 symbol calculation](../../claims/Yin_C_G0933_v9.md#symbols) | Norm criterion for units at odd places and real signs for global representatives. |
| [Finding](#finding) | [v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Identification of the field and symbol arguments with R1848. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal degree and scope of the perturbation theorem. |
| [Finding](#finding) | [Rank restriction](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine data, field coordinates, common kernels and subsequent processing. |
| [Finding](#finding) | [Trace rank](../../claims/Yin_C_G0910_v16.md#rank) | Triangular coordinates and rank with no prefix and one primitive orbit. |
| [Finding](#finding) | [C910 v16 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the observation argument and R1668. |
| [Finding](#finding) | [C917 v42 setting](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor and valuation normalization apart from the polynomial size restrictions. |
| [Finding](#finding) | [Full dyadic field](../../claims/Yin_C_G0917_v42.md#field) | Translated polynomial, degree, power basis, ramification and conjugation. |
| [Finding](#finding) | [C917 v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Location of the field argument, source clarification and earlier candidate review. |
| [Finding](#finding) | [C917 v49 setting](../../claims/Yin_C_G0917_v49.md#statement) | Half-conductor starting at four. |
| [Finding](#finding) | [Real integer ring](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and trace basis independently of class numbers. |
| [Finding](#finding) | [C917 v49 decision](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Identification of the field calculation and R1573. |
| [Finding](#finding) | [C917 v50 setting](../../claims/Yin_C_G0917_v50.md#statement) | Local degree convention distinct from the conditional construction. |
| [Finding](#finding) | [Signed norm count](../../claims/Yin_C_G0917_v50.md#local) | Kernel modulo eight and the norm quotient only. |
| [Finding](#finding) | [v50 clarification](../../claims/Yin_C_G0917_v50.md#limits) | Line 281 only for the comparison with R1574. |
| [Finding](#finding) | [C917 v50 decision](../../claims/Yin_C_G0917_v50.md#decision-conditional-split-support) | Independent local count and separate clarification of the limit. |
| [Finding](#finding) | [C904 v244 setting](../../claims/Yin_C_G0904_v244.md#statement) | Full powered multiset, even reciprocal degree and fixed endpoints. |
| [Finding](#finding) | [Coefficient gain](../../claims/Yin_C_G0904_v244.md#digits) | Contraction at two, repeated roots and unique fixed lift. |
| [Finding](#finding) | [C904 v244 decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selected contraction and R562 v1967. |
| [Finding](#finding) | [J209 README](../../computations/programs/Yin_J_G0209/readme.md) | Current working revision and in-memory comparison of the two headings with R1858. |
| [Finding](#finding) | [J209 inputs](../../computations/programs/Yin_J_G0209/readme.md#statement) | Two quartics, product, consecutive angular comparisons and finite scope. |
| [Finding](#finding) | [J209 program](../../computations/programs/Yin_J_G0209/readme.md#files) | Embedded inputs and self-contained arithmetic. |
| [Finding](#finding) | [J209 execution](../../computations/programs/Yin_J_G0209/readme.md#reproduction) | Recorded Python requirements and in-memory verification method. |
| [Finding](#finding) | [Angular indexing](../../computations/programs/Yin_J_G0209/readme.md#indexing) | Bit masks, cyclic inverses, reversed exponents, angular map and change mask. |
| [Finding](#finding) | [J209 results](../../computations/programs/Yin_J_G0209/readme.md#outcome) | Order-seventeen data only. |
| [Finding](#finding) | [Orbit table](../../computations/programs/Yin_J_G0209/readme.md#orbits) | Two exponent sets, product, counts at 64 and 16384 and the formal degree exception at 32. |
| [Finding](#finding) | [J209 verifier](../../computations/programs/Yin_J_G0209/verify.py) | Byte identity, inspection of the orbit and transform routines and targeted exact execution as described above. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, §5, pp. 279–281, finite fields and arithmetic Frobenius. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Page 3 and Theorem 7 on p. 6, divisor factorization and monic integrality. |
| [Finding](#finding) | [Mil96 U002](../literature/Mil96/Yin_U002.md#mil96-u002) | Version 4.03, III Theorem 4.4 and Remark 4.8, V Example 5.4, local norm criterion and quadratic product. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 for strict dyadic and simple odd lifting in completions. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic Eisenstein criterion at two in Theorem 4.1. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | Independent v17 rationality proof, precise labels, limits and source qualification only. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Independent v12 argument, supporting source checks and J209 orbit evidence. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 sign, observation, admissibility and exact negation checks. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, signature and local place arguments only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank calculation at the original degree. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier v42 field comparison with Mil20b v3.08, Propositions 3.53 and 6.2. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Current v42 mathematical prefix and field binding. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent dyadic field and basis calculations in v49 and v42 including half-conductor four. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | Independent v50 unit count and signed norm quotient, separate from the limit qualification. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | v50 prefix comparison for line 281 and applicability of the local calculation. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coefficient gain at arbitrary multiplicity. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Identity and scope of the selected research question. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive convention and alternatives for the full polynomial question. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and total logarithmic measure. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identity of the adopted common question. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 signature question and full observation requirement for context. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Common signs, actual ideal restrictions and missing cost estimate for context. |
