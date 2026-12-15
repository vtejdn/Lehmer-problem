---
author: Yin
---
# Dyadic Hilbert symbols, angular projection and the order-seventeen computations

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T11:30 UTC I found the full [C933 v12 statement and proof](../../claims/Yin_C_G0933_v12.md#statement) and the entire [J209 computation](../../computations/programs/Yin_J_G0209/readme.md#statement) supported at their stated scopes.
The vector modulo constants determines every irreducible multiplicity parity away from \(X\).
One sign equation per level suffices with the same residue and real data throughout the tower.
The two searches exclude the required low variation only in their specified norm ranges.
I found no blocking mathematical or source defect.
This finding makes no Claim or Task decision.

Yin is the human record author.
I worked in a separate Codex context outside the development and repair of the proof and computation, with no collaborator dialogue, proposer discussion or defense.
I received the fixed locators, digests and review requirements.
I verified all three SHA-256 values before inspecting the files.
The following bindings refer to those working bytes before any later assessment append.

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| C933 v12, lines 1–588 | 35016 | `3640B340852CDCCEB076E50B7949068AC6580D147DF5E50EE7E7A4BB1171A4B6` |
| J209 README, lines 1–213 | 13463 | `8ACE90B37671BCE6B2AFF0FC1B3579AF458E491651EFB6738189AAC3A306CC1D` |
| J209 verifier, lines 1–472 | 16341 | `F3314D6B9815131FAB52BC3A8F7A4C9D72291F6A920C4EF1052BDE42159ABF7F` |

I read the applicable rules and Task context, examined the claim followed by the README and code, ran the verifier, checked the mathematical dependencies and sources, and independently recalculated the finite results.
I formed my first findings before consulting prior project verdicts.
I then compared the relevant decisions, findings and their bindings against the actual uses.
There was no local `mathematics/erratum.md`.

### The two divisions and the Hilbert symbol

In \(A_N\) the parameter \(Z+1\) has nilpotence index \(N\) and \(t\) has order two in that parameter.
Thus \(r(0)=1\) suffices for inversion.
The Euler derivation annihilates the relation, is idempotent on coefficients and sends \(t\) to \(t\).
The quotient rule gives \(\partial\ell=\ell+\ell^2\), so the array comprises just the odd coefficients and is invariant under inversion.
The extra power of \(Z\) in \(Z^{\deg r}r(t)\) contributes only a constant to the logarithmic derivative.
Each root \(\alpha\) of this polynomial differs from zero and one, hence \(1+\alpha^{-N}\ne0\).
The finite geometric sum for \(Z/(Z-\alpha)\) gives (1) with all multiplicities, including the empty sum.

For \(X+1\) the claimed array multiplied by \(1+Z^2+Z^{-2}\) gives zero at interior odd positions and one at each endpoint by reflection.
Of the first \(D\) odd positions the excluded residue occurs \(l\) times for \(D=3l+1\) and \(l+1\) times for \(D=3l+2\).
Both are odd in their respective cases, including \(D=2\).
As \(D\) is even the retained sum is odd.
The order of \(3\) modulo signs is \(D\) by successive squaring from \(9\) and exclusion of \(-1\) modulo eight.
Evaluation at \(T=1\) therefore tests units in \(\mathbb F_2[T]/((1+T)^D)\), verifying the second division.

I checked the C917 field arguments at half-conductor \(M/2\) down to four.
The translate of \(Z^{M/2}+1\) is Eisenstein at two.
The power basis discriminant has absolute value \((M/2)^{M/2}\), and the powers of \(1-\zeta_M\) have distinct valuation fractions \(j/(M/2)\) for \(0\le j<M/2\).
These facts give total ramification and exclude both odd and dyadic index factors.
Conjugation on \(c+d\zeta_M\) over \(\mathbb Z[t_M]\) fixes only the first summand.
Consequently the real global and completed degrees are \(D_M\), and \(v_2(t_M)=v_2(2-t_M)=1/D_M<1\).
The two trace lifts are opposite, giving the relative norm \(-u_{M,a}\) from conductor \(2M\).
The base product \((1+\sqrt2)(1-\sqrt2)=-1\) persists since \(D_M\) is even.
The signature rows in generator order are translates of an odd-weight vector, hence a basis by the same unit test.
Symmetry gives odd column sums too.

For odd places I checked the v9 norm argument for a unit \(u\).
A square residue lifts, while for a nonsquare residue removing a common uniformizer power in \(A^2-uB^2\) leaves a unit.
Every residue unit is represented since the two sets of squares and translated scaled squares each contain more than half the field.
A nonzero coordinate lifts with unit derivative, and uniformizer norms supply all even orders.
Thus the symbol contributes the residue character raised to the valuation.
The real negative case requires two negative entries.
The product formula with the unique dyadic place gives (6) and (7), keeping every degree-one factor of odd order in (7).
Only global representatives are used for the real signs.

The \(D_M\) units are independent modulo local squares by (6) and the signature basis.
For the upper bound, \(1+8O\) consists of squares by the strict Hensel inequality at one.
The kernel of squaring modulo eight consists of the two classes \(\pm1\bmod4O\) since the smaller valuation of \(w\pm1\) is at most one.
Each class has \(2^{D_M}\) lifts, giving \(2^{D_M+1}\) unit square classes by the finite kernel and cokernel count.
The norm image contains \(-1\) and \(5^{D_M}\), so the minimum \(l\) in the proof exists.
Changing sign puts a norm in \(1+4\mathbb Z_2\), whence its square is one modulo \(2^{l+1}\).
A negative square is three modulo four.
The minimizing norm survives modulo signed squares, leaving at most \(2^{D_M}\) classes of norm a sign.
The independent units attain this bound without the class-number assumption of the separate construction in C917 v50.

### Lifting, descent and recovery

For the power operation in C904 v244 every coefficient at two is a square plus twice an integral polynomial in the coefficients.
This also follows by pairing cross terms in \(W_H(Z)W_H(-Z)=W_{H^{(2)}}(Z^2)\).
The integral triangular trace conversion preserves the gain from depth \(s\ge1\) to \(s+1\), even for repeated roots.
Completeness and contraction give the unique fixed lift in the given residue class.
Two steps compare the fourth power with \((X-2)^e R\) modulo eight.
The fixed value has valuation \(e/D\), so the quotient differs from one at depth at least \(3-e/D>2\), strictly sufficient for a square.
The factor \(t_N-2\) has only dyadic support and is negative everywhere, giving (8).
For \(R=1\) this includes the constant and pure power cases.

Evaluating the fixed reciprocal identity at \(1\) gives \(W_R(-1)=1\) by cancellation of the unit \(R(2)\).
At \(i\) the monomial factors cancel and give \(R(0)^2=1\).
Removing them symbolically yields the sign \((-1)^h\) in (9), so iteration down to \(t_4=0\) gives norm a sign.
This permits the square-class expansion one level up.
Reduction in the full completion there gives exactly the length-\(N\) quotient ring.
The logarithmic derivative kills the reduced square, and substitution by an odd \(c\) permutes coefficients by \(b\mapsto c^{-1}b\) on reading position \(b\).
Reading one of each pair of opposite exponents gives \(e_a=d_a+d_{N-a}\).
The norm before reduction gives the sign exponent \(h+\sum_a e_a\).
Together with \(e\) from (8) and the real signs of the units this is precisely (A), with reversed exponents in the convolution.
Degree and logarithmic derivatives add on products in range.

A constant difference in (2) forces the group coefficient vector of the product to be constant by invertibility and preservation of constants.
In \(A_N\) the two possibilities are zero and the odd sum of order \(N-2\) at \(Z+1\).
For a nonsquare product the least odd exponent \(m\) gives exact order \(2m\) in \(L_r\) and \(B_r\), strictly between zero and \(N-2\) since \(2m\le N-4\).
The comparison uses the polynomial product only in the coefficient ring.
For a square product the derivative vanishes and the remaining constant is \(e_1+e_2\bmod2\).

### Complete classes and projections

For odd \(m>1\) the geometric sum gives the cumulative trace polynomial by inverse pairing.
Monic division gives integrality, and separability modulo two with distinct inverse-pair traces gives disjoint squarefree exact orders away from zero.
Every nonzero trace arises this way since its two reciprocal roots have finite odd order.
Squaring permutes each primitive set.
The cumulative value is a unit since the numerator and denominator of the cyclotomic ratio are conjugate up to the indicated unit factor.
Every integral factor is therefore a unit.
Equations (6) and (8) give the displayed signs after square factors disappear.
The distinct simple interior roots have distinct nondyadic angles, so sufficiently fine grids see every change exactly once.
The cumulative sine formula also checks the formal transform beyond the degree cutoff through the fixed unit calculation alone.

In passage from \(2N\) to \(N\), the two additive positions \(b,b+N\) agree under reflection with the group pair \(b,N-b\).
The quotient therefore respects the two arrays and the group division.
In (10) the negative norm sign contributes one.
Folding (A) cancels both constant parts upstairs and leaves the degree correction \(g\) in (B).
For an actual ideal, equal residue fields allow comparison of the unit characters at each prime, with even repetitions below cancelling.
The extra bit for \(-1\) in (11) equals the sum of the upper character bits by the unit product, hence the sum of the entries of \(w\).
It cancels the constant from the transposed (10), proving (3) also for empty support or complete cancellation.
Parity sums compose, so induction from (4) at all levels gives the projected equations for every \(j\) with the two arguments \(x/2,(1-x)/2\).
The reverse implication takes \(j=0\).
The two open branches separate at the dyadic point \(1/4\), so a nondyadic jump has only one possible preimage and the same jump bound persists.

The gap pairs \(k,N-k\) cover every upper internal gap except the middle one.
A double change contributes two to the increase and the middle change contributes one.
Thus bounded counts stabilize, after which each changed gap has one changed lift and no other changes occur.
Compatible choices of signs give distinct nonzero even \(2\)-adic labels modulo signs, with the empty set allowed.
Conversely those labels give constant counts on the stated tail.
Arbitrary gap subsets occur by successive toggling, proving (12) by symmetric difference.
The coherent label \(2\) illustrates the separate issue of fixed real cuts since both surrounding samples tend to zero.

For the common grid test the reduced denominators separate the levels and the mesh tends to zero.
A longest alternating list exists under the finite bound.
Any exterior disagreement extends it, and any reversal between adjacent members adds two changes.
Density therefore gives a single cut between successive members.
Local constancy at every dyadic point, including omitted coarser samples, keeps each cut strictly interior and nondyadic.
This proves sufficiency, including the constant case, and restriction proves necessity.

### Finite calculations and independent checks

I read every function, constant and loop of the retained verifier and ran `python -B mathematics/computations/programs/Yin_J_G0209/verify.py` at the repository root with Python 3.13.15.
It completed successfully.
I compared the output with the README, including the printed strings and all ties, and checked the reductions below.
All arithmetic is exact.
The program generates its data in memory and needs no stored outputs.
I also made separate in-memory calculations without importing the verifier or using its expected answers as inputs to the searches.

The binary multiplication folds at most once because the unreduced degree is at most \(2m-2\).
Odd weight gives \(x^m=1\) for the power-of-two sizes, so the products of successive squares give the inverse.
The mask selects precisely the odd exponents, the group list covers every angular representative once, and the convolution uses \(i+j\) in the sign row.
The bit reversal used for display puts the lowest bit first.
The change mask keeps just \(D-1\) comparisons and the fold pairs \(i,2D-1-i\).
I independently used binomial expansion of \(t^i\), the extended Euclidean algorithm for the inverses and the numerator \(t r'(t)(r(t)+t r'(t))\) over \(r(t)^2\).
In generator order I solved for the signature by dividing the product of the reflected \(\mathcal B_N(r)\) and the complemented sign row by the reflected \(\mathcal B_N(X+1)\), then adding degree parity.

The two degree-eight masks multiply to the order-seventeen cyclotomic polynomial.
The order of \(2\) modulo \(17\) is eight, with \(2^4\equiv-1\pmod{17}\), so each irreducible factor has degree eight and each trace orbit has size four.
The verifier evaluates both quartics on the traces of all sixteen nonidentity powers and uses the field inverses in (1) to check the periodic row at every representative.
As a separate check, for a nonidentity seventeenth root \(y\) in characteristic two the inverse of \(1+y\) is the sum of \(y^j\) over odd \(1\le j\le15\).
The sums of the powers in the two Frobenius orbits are zero and one by the degree-seven coefficients of their masks.
This recovered both coefficient arrays and the ten variation rows, including \(2024,2018,8\) at \(16384\).
The \(N=32\) product has degree \(D\) and tests only the formal expression and complete unit lift.
I confirmed the 228 cumulative sine checks, the 255 projections from 64 to 32 and all 32640 unordered pairs including the diagonal, comparing factor parities separately from the verifier's odd-exponent test.
The product has eight changes from 64 onward by the mesh and endpoint distances.
Monotonicity and (12) give the respective lower bounds \(2020,2014\) after adding any vector with at most four changes and exclude eventual zero ideal signatures for these two quartics.
Complete classes allow formal cancellation with the designated real function.

For the integer example the full expansion and reduction agree with the first mask.
Its irreducibility modulo two gives rational irreducibility by monicity.
The six evaluations bracket four distinct trace roots, three inside \((-2,2)\) and one above two.
Only one conjugate lies outside the unit circle, positive and real, so no other conjugate can have the same positive integral power.
Separability gives preservation of the degree and the total log measure is positive.
The quartic transform multiplies the even and odd parts as \(A(X+2)^2-(X+2)B(X+2)^2\) for \(f(t)=A(t^2)+tB(t^2)\).
The relative sign is positive in degree four and \(\log_2 D\) steps reach conductor four.
The signed norms are \(-7297,-45643777,84691812974591\).
Trial division, distinctness, the progression checks and vanishing at the listed labels account for the full absolute norms with each listed prime ideal occurring once.
Every descent uses \(a^2-2\) at the same prime.
The scaled square roots round outwards on the correct angular branch and the four endpoint products bound every Horner multiplication.
All final intervals exclude zero.
I independently computed determinants of multiplication modulo \(C_D\), factored the norms and obtained the same labels and signs for all six choices of top and projected level.
For these signs I recursively split into even and odd parts, comparing their squares in the lower field when their signed contributions opposed each other.
The recomputed ideal and real vectors satisfy the folds and their sum gives the transform, with unprojected ideal counts \(4,10,17\).

The two progression loops cover every prime candidate through the inclusive bounds and agree with sieving the whole intervals.
The least primes \(3583,5119\) have squares above their respective bounds, excluding any second factor even over the same prime.
The trace powering recurrence maintains two consecutive traces.
The search must succeed for every retained prime or raise an error.
The check \(v_{N/2}=-2\) forces exact order \(N\) in odd characteristic.
The \(D\) distinct traces exhaust the linear factors of the degree-\(D\) minimal polynomial in the full monogenic ring.
This covers both congruence classes, including roots outside the prime field.
The matrix inequality for negativity is strict, and Euler's criterion is applied to nonzero residues.
The verifier checks its angular inverse on a basis and compares every translated solution to angular inversion.
A character shift by \(+i\) gives the solution indexed by \(j-i\) since the matrix uses \(i+j\).
The minimum starts above every possible cost, resets the list on improvement and retains every tie.
Each minimizing trace is checked afresh.

I independently sieved the progression indices by odd divisors through \(\lfloor\sqrt B\rfloor\), retaining a candidate equal to the divisor.
Starting at trace zero at conductor four I took both modular square roots of \(2+x\) at each ascent, checking every square and the doubling of distinct labels.
Iteration of \(x^3-3x\) covered precisely this set.
I computed characters by quadratic reciprocity and solved in angular coordinates by binary column elimination.
Counting adjacent differences gave the following full agreement, including every minimizing pair in [the search table](../../computations/programs/Yin_J_G0209/readme.md#search).

| \(N\) | \(B\) | Primes | Labels | Minima for \(q_1,q_2,X^4\) | Numbers attaining them |
| ---: | ---: | ---: | ---: | --- | --- |
| 128 | \(2^{17}\) | 100 | 3200 | \(6,6,6\) | \(1,2,2\) |
| 256 | \(2^{24}\) | 4206 | 269184 | \(14,13,15\) | \(1,1,4\) |

All minima exceed four.
The polynomial value at 128 lies outside that search bound.
The durable reproduction basis is the retained verifier and its embedded inputs.

### Source scope and prior evidence

I checked the linked source inspections and the cited passages in the local editions for their statements and applicability.
Milne's quadratic norm criterion uses the second argument as the norm, and the global product applies since \(-1\) belongs to the field.
Conrad's strict derivative inequality applies in the actual completions.
Sutherland's principal and prime norm formulas apply over \(\mathbb Z\) and in the finite separable tower, with the full integer ring required for the prime labels.
Euler's criterion and the quadratic reciprocity laws apply at the odd primes in the searches.
I checked the monic factor and Eisenstein statements, Bell's divisor factorization and monic division, and Hungerford's finite-field Frobenius convention.
Hungerford's symmetric polynomial statement is over a field.
For the integral squaring operation the paired cross terms above verify integrality directly.
The Teichmüller description uses the odd-order representatives at two as in Bui15 U001.
DDK19 gives the signature-rank attribution and describes a different orbit with exponent five.
The proof for exponent three is internal.
I reused the Mil20b comparison recorded in the earlier field reviews.
I did not re-audit the underlying external proofs or run a proof assistant.

The mathematical prefixes of C933 v11 and v9, C917 v49 and C910 v16 match the digests in R1855, R1848, R1573 and R1668 respectively.
The 12017-byte C917 v42 prefix matches R1571.
R1565 inspected an earlier candidate, so I used its field comparison and checked the current argument directly, including the smallest case covered by R1573.
For C917 v50 I verified the comparison in R1853 by restoring only the opening of line 281 through the comma to “Along any unbounded sequence satisfying (I)” in memory.
The resulting 17629 bytes matched the R1574 digest and the local count was unchanged.
I checked the coefficient contraction directly against the reasoning and binding of R562 v1967.
The older findings are used only at the interfaces below.

### Limits for the tower question

The full value \(Q_1(t_N)\) retains all the coefficients when \(D_N>g\) by the degree of \(t_N\), giving rank \(g\) on the free coefficients.
I used C910 v16 at its rational affine observation scope.
No reconstruction of the original polynomial from residue and sign bits is assumed.
The sign equivalence leaves the nontrivial support, progression, global multiplicity budget and distinctness of the required projections intact.
The v11 transfer and any higher height estimate are unnecessary for this calculation.

Negating v11 (6) requires, for every \(\varepsilon>0\), fixed \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) throughout a sufficiently large dyadic tail.
An upper limit below the threshold gives this tail, and the tail bound at \(\varepsilon/2\) gives the strict upper-limit inequality at \(\varepsilon\).
The data may vary with the threshold.
The finite results give neither divergence for the split orbits nor a converse characterizing all bounded variation by complete classes.
No uniform cost estimate or construction of an admissible sequence from formal signs follows.
Even a violation of the tower estimate by ideals would leave the unrestricted alternative for integer polynomials unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v12](../../claims/Yin_C_G0933_v12.md) | Complete mathematical working file identified above, including the introductory scope. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v12.md#statement) | All hypotheses, normalizations, degree range and conclusions (A), (B) and (1)–(4). |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0933_v12.md#transform) | Both rings, representatives, divisions, projections, products and exact quantifiers. |
| [Finding](#finding) | [Odd array](../../claims/Yin_C_G0933_v12.md#coefficients) | Logarithmic derivative, root formula, endpoint coefficients and invertibility in (5). |
| [Finding](#finding) | [Local classes](../../claims/Yin_C_G0933_v12.md#local) | Unit orbit, all places in (6)–(7), independence and upper count for norms a sign. |
| [Finding](#finding) | [Fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Contraction, strict valuation, pure powers, (8) and the signed norm tower (9). |
| [Finding](#finding) | [Exponent recovery](../../claims/Yin_C_G0933_v12.md#proof) | Higher completion, coefficient pairing, norm descent, constants and orientation in (A). |
| [Finding](#finding) | [Parity recovery](../../claims/Yin_C_G0933_v12.md#injectivity) | Both implications of (2) and the strict product order bound. |
| [Finding](#finding) | [Complete classes](../../claims/Yin_C_G0933_v12.md#complete) | Trace factors, exact orders, unit lifts, eventual jump count and formal extension. |
| [Finding](#finding) | [Two projections](../../claims/Yin_C_G0933_v12.md#projection) | Reduction of arrays, (10)–(11), cancellation, (3) and equivalence of the sign equations. |
| [Finding](#finding) | [Angular gaps](../../claims/Yin_C_G0933_v12.md#variation) | Monotonicity in (B), stabilization, coherent residues, boundary example and (12). |
| [Finding](#finding) | [Common real signs](../../claims/Yin_C_G0933_v12.md#grids) | Disjoint dense samples, extremal list, both cut conditions and extension. |
| [Finding](#finding) | [Order seventeen](../../claims/Yin_C_G0933_v12.md#finite) | Factor orbits, finite counts, lower bounds on the tail and scope of zero signatures. |
| [Finding](#finding) | [Integral example](../../claims/Yin_C_G0933_v12.md#polynomial) | Full polynomial, degree under powers, signed norms, all labels and projected signs. |
| [Finding](#finding) | [Bounded cost](../../claims/Yin_C_G0933_v12.md#cost) | Exact ideal domain, completeness, minima and exclusions at both conductors. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v12.md#limits) | Arithmetic observation, unresolved converse, exact negation and distinction from G0001. |
| [Finding](#finding) | [J209](../../computations/programs/Yin_J_G0209/readme.md) | Whole fixed README and agreement of all reported results with the run. |
| [Finding](#finding) | [Finite question](../../computations/programs/Yin_J_G0209/readme.md#statement) | Three order-seventeen vectors, actual divisors and two bounded problems. |
| [Finding](#finding) | [J209 Files](../../computations/programs/Yin_J_G0209/readme.md) | Lines 20–27 at `#files`, embedded inputs, generated search and absence of external output dependencies. |
| [Finding](#finding) | [J209 Reproduction](../../computations/programs/Yin_J_G0209/readme.md) | Lines 29–41 at `#reproduction`, root command, runtime, arithmetic, explicit checks and successful execution. |
| [Finding](#finding) | [Indexing](../../computations/programs/Yin_J_G0209/readme.md#indexing) | Bit masks, cyclic inverses, reversed exponents, angular order, jumps and folds. |
| [Finding](#finding) | [Signs and ideals](../../computations/programs/Yin_J_G0209/readme.md#arithmetic) | Trace order, complete prime labels, characters and both matrix solutions. |
| [Finding](#finding) | [Results and limits](../../computations/programs/Yin_J_G0209/readme.md#outcome) | All finite tables, comparison ranges, formal exceptions and qualifications. |
| [Finding](#finding) | [Orbit checks](../../computations/programs/Yin_J_G0209/readme.md#orbits) | Field masks, exponent sets, ten rows, strings, 228 controls, 255 projections and 32640 pairs. |
| [Finding](#finding) | [Polynomial checks](../../computations/programs/Yin_J_G0209/readme.md#polynomial) | Integer expansion, powers, signed norms, factorization, interval signs and all six level pairs. |
| [Finding](#finding) | [Exhaustion](../../computations/programs/Yin_J_G0209/readme.md#search) | Both progressions, primality, label generation, every minimum, tie and witness. |
| [Finding](#finding) | [Native verifier](../../computations/programs/Yin_J_G0209/verify.py) | All 472 lines including helpers, constants, full loops, failure conditions, reporting and actual run. |
| [Finding](#finding) | [C933 v11 notation](../../claims/Yin_C_G0933_v11.md#statement) | Unit ideal, degree-one characters, parity projection and odd valuations. |
| [Finding](#finding) | [Sign data](../../claims/Yin_C_G0933_v11.md#signs) | Full trace powers, Hilbert symbols, single initial function and recursion (1)–(2). |
| [Finding](#finding) | [Admissible sequences](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions, tail, order of choices and every projected equation (4). |
| [Finding](#finding) | [Tower bound](../../claims/Yin_C_G0933_v11.md#criterion) | Exact open assertion (6) and its conditional role. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0933_v11.md#norm) | Opposite traces, signed product and parity under descent for the polynomial example. |
| [Finding](#finding) | [Lift comparison](../../claims/Yin_C_G0933_v11.md#dyadic) | Arbitrary multiplicities, triangular change and strict square test. |
| [Finding](#finding) | [Sign convention](../../claims/Yin_C_G0933_v11.md#reciprocity) | Local factors, row orientation and real recursion only. |
| [Finding](#finding) | [Tail formulation](../../claims/Yin_C_G0933_v11.md#implications) | Strict negation of (6) with common data, without importing the transfer proof. |
| [Finding](#finding) | [Observation scope](../../claims/Yin_C_G0933_v11.md#scope) | Original trace value and distinction from the weight asymptotic. |
| [Finding](#finding) | [C933 v11 selection](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Identification of the reviewed definitions, conditional assertion and R1855. |
| [Finding](#finding) | [C933 v9 notation](../../claims/Yin_C_G0933_v9.md#statement) | Fields, angular order, character bits and change convention. |
| [Finding](#finding) | [Trace field and signs](../../claims/Yin_C_G0933_v9.md#proof) | Real basis, valuation, degree-one primes, norm sign, generator and signature matrix. |
| [Finding](#finding) | [Square criterion](../../claims/Yin_C_G0933_v9.md#dyadic) | Valuation normalization and strict Hensel inequality only. |
| [Finding](#finding) | [Odd places](../../claims/Yin_C_G0933_v9.md#symbols) | Local norm argument for units and real product convention, separate from the quotient application. |
| [Finding](#finding) | [C933 v9 selection](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Field and local symbol arguments and R1848. |
| [Finding](#finding) | [C917 v42 notation](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor and valuation distinguished from polynomial grid conditions. |
| [Finding](#finding) | [Cyclotomic basis](../../claims/Yin_C_G0917_v42.md#field) | Full degree, power basis, ramification, real subfield and action. |
| [Finding](#finding) | [C917 v42 selection](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Location of field argument, source clarification and earlier candidate review. |
| [Finding](#finding) | [C917 v49 notation](../../claims/Yin_C_G0917_v49.md#statement) | Half-conductor starting at four. |
| [Finding](#finding) | [Real integer ring](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and trace basis independently of class numbers. |
| [Finding](#finding) | [C917 v49 selection](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Identity of the field calculation and R1573. |
| [Finding](#finding) | [C917 v50 notation](../../claims/Yin_C_G0917_v50.md#statement) | Degree, normalization and separation from the block and class-number hypotheses. |
| [Finding](#finding) | [Unit count](../../claims/Yin_C_G0917_v50.md#local) | Square classes modulo eight and the norm quotient by signed squares. |
| [Finding](#finding) | [Later qualification](../../claims/Yin_C_G0917_v50.md#limits) | Line 281 only for the digest comparison with R1574. |
| [Finding](#finding) | [C917 v50 selection](../../claims/Yin_C_G0917_v50.md#decision-conditional-split-support) | Local argument, later limiting qualification and R1574. |
| [Finding](#finding) | [C904 v244 notation](../../claims/Yin_C_G0904_v244.md#statement) | Full powered multiset and reciprocal unit endpoints. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Gain at two, repeated roots, unique fixed lift and Teichmüller description. |
| [Finding](#finding) | [C904 v244 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Coefficient argument and R562 v1967. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original reciprocal degree and permitted input data. |
| [Finding](#finding) | [Observation restriction](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank, common kernel and limits of postprocessing. |
| [Finding](#finding) | [Full observation](../../claims/Yin_C_G0910_v16.md#rank) | Trace coordinates with one complete primitive orbit and no prefix. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Use of the rank calculation and R1668. |
| [Finding](#finding) | [Milne edition](../literature/Mil96/readme.md) | Class Field Theory, version 4.03. |
| [Finding](#finding) | [Hilbert symbols](../literature/Mil96/Yin_U002.md#mil96-u002) | Local square classes and norms, real case and global product with \(n=2\). |
| [Finding](#finding) | [Hensel lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 for complete fields, strict dyadic and simple odd cases. |
| [Finding](#finding) | [Monic criteria](../literature/Con26d/Yin_U001.md#con26d-u001) | Gauss factorization and Eisenstein at two. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, factorization and monic division. |
| [Finding](#finding) | [Finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius and its orbits over the prime field. |
| [Finding](#finding) | [Buium edition](../literature/Bui15/readme.md#edition) | Journal pagination for the unramified digit convention. |
| [Finding](#finding) | [Unramified lifts](../literature/Bui15/Yin_U001.md#bui15-u001) | Odd-order Teichmüller representatives and Frobenius at two. |
| [Finding](#finding) | [Sutherland edition](../literature/Sut21c/readme.md) | MIT 18.785, Fall 2021, Lecture 6. |
| [Finding](#finding) | [Prime factorization](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Dedekind–Kummer with a full monogenic integer ring and degree-one factors. |
| [Finding](#finding) | [Signature attribution](../../literature/pdf/DDK19.pdf#page=8) | Printed p. 291, Proposition 3 and the following paragraph on Weber and Hasse. |
| [Finding](#finding) | [Local symbols](../../literature/pdf/Mil96--v4.03.pdf#page=122) | III, Theorem 4.4, pp. 113–114, square classes, multiplicativity and norm criterion. |
| [Finding](#finding) | [Real place](../../literature/pdf/Mil96--v4.03.pdf#page=124) | III, Remark 4.8, p. 115, real quadratic symbol. |
| [Finding](#finding) | [Global symbols](../../literature/pdf/Mil96--v4.03.pdf#page=188) | V, Example 5.4, p. 179, root-of-unity hypothesis and all places. |
| [Finding](#finding) | [Characters](../../literature/pdf/Mil96--v4.03.pdf#page=252) | VIII, §5, p. 243, Euler's criterion, reciprocity and supplements for the independent check. |
| [Finding](#finding) | [Strong lifting](../../literature/pdf/Con26e.pdf#page=18) | Theorem 9.1 and the strict derivative threshold. |
| [Finding](#finding) | [Monic factors](../../literature/pdf/Con26d--author.pdf#page=2) | Theorem 2.1, pp. 2–3, and reduction in Theorem 3.1. |
| [Finding](#finding) | [Eisenstein](../../literature/pdf/Con26d--author.pdf#page=3) | Theorem 4.1, pp. 3–4, for the translated dyadic polynomial. |
| [Finding](#finding) | [Bell factorization](../../literature/pdf/Bel17--author-2017.pdf#page=3) | Primitive-root definition and Lemma 1. |
| [Finding](#finding) | [Bell integrality](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Theorem 7 and induction by monic division. |
| [Finding](#finding) | [Symmetric polynomials](../../literature/pdf/Hun74.pdf#page=280) | V, §2 appendix, Proposition 2.20, pp. 254–255, field statement only. |
| [Finding](#finding) | [Frobenius](../../literature/pdf/Hun74.pdf#page=305) | V, §5, pp. 279–281, especially Lemma 5.5 and Proposition 5.10. |
| [Finding](#finding) | [Frobenius lift](../../literature/pdf/Bui15.pdf#page=2) | Section 1, p. 246, first paragraph with the U001 qualification at two. |
| [Finding](#finding) | [Principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 on field norms and multiplicativity. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and residue-degree exponents. |
| [Finding](#finding) | [Monogenic labels](../../literature/pdf/Sut21c.pdf#page=9) | Theorem 6.14, factor ideals and residue degrees. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, signature and local place checks only. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 sign, projection, common data and negation checks. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier v42 field comparison and Mil20b v3.08, Propositions 3.53 and 6.2. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Identification of the current v42 prefix and dyadic field interface. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent v49 and v42 basis checks including half-conductor four. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | Independent v50 unit count and the separate limitation on the asymptotic statement. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Local count down to conductor eight, field attribution and v50 text comparison. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coefficient contraction with repeated roots and fixed lift. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rational rank and trace-coordinate checks at the original degree. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the selected research question only. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and both unrestricted completion alternatives. |
| [Finding](#finding) | [Joint objective](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and total logarithmic measure, for scope only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the common contract. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 observation requirement and signature question for context. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Common residue and real data, actual ideals and missing estimate for context. |
