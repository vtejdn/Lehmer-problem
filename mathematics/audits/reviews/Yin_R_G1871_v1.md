---
author: Yin
---

# Binary rank and complete orders on a fixed odd denominator grid

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T12:31 UTC I found the full [C933 v25 argument](../../claims/Yin_C_G0933_v25.md#statement) and [J211 computation](../../computations/programs/Yin_J_G0211/readme.md#statement) supported at their stated scopes.
At \(N=16384\) the rank equals \(2r_d-\tau(d)+1\) for every odd \(1\le d\le4095\).
For each of those grids this forces completeness at every higher level and for every fixed eventual solution.
The converse from bounded variation assumes an eventual description by one stable set of cuts on the chosen grid.
I found no blocking mathematical, computational or source defect.
This finding makes no Claim or Task decision.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof and program development and repair, without collaborator dialogue, proposer discussion or defense.
I received the review requirements, fixed locators and digests and verified the three SHA-256 values before inspecting the files.
The bindings below identify the following working revisions before any subsequent assessment append.

| Input | Lines | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| C933 v25 | 1–317 | 19208 | `D58179847BC27043E9265C2658B0061A7C11104C31724BEFC91B3CDE9F71CC48` |
| J211 README | 1–117 | 6693 | `6BC409EBCBFA0A05CACE4418B80D94DDA351F72E788068DA012531199C873D29` |
| J211 verifier | 1–149 | 4838 | `94B3CBC62E9A3474CFDE07512CA24E293DD5042D856D26CE5B4355619E93FC8A` |

I read the applicable rules and Task context, then the claim, README and native program in that order.
I ran the verifier, reconstructed the ranks independently and checked the necessary mathematical passages and source units before consulting earlier project verdicts.
I then compared the relevant decisions, findings and bindings against the inputs used here and compared the two computations row by row.
There was no local `mathematics/erratum.md`.

### The two spaces

There is one sample per sign pair, in increasing odd order in \((0,N/2)\).
For \(d>1\) the mesh \(2/N\le1/(2d)\) is smaller than the interior cut spacing \(1/d\), and the end samples lie \(1/N<1/(2d)\) from the endpoints.
All cuts have odd reduced denominator greater than one, so equality with a sample is impossible.
The difference of bits across each cut recovers exactly its membership, including at the first and last cuts.
Disjoint orbit indicators form a basis before sampling since doubling is invertible modulo \(d\), including on nonunits.
The sampling map is linear for symmetric difference and injective in this range.
For \(d=1\) the only pair is \(R=E=\varnothing\), both spaces vanish and \(\tau(1)=1\).

The root denominators are nonzero since the order of every root used is odd and greater than one.
Squaring permutes the terms and inversion interchanges the expressions at \(b,N-b\).
For \(h(j)=\sum_{\alpha\in R}\alpha^j\), the distinct inverse pairs give \(h(0)=0\).
The function \(h\) is even and constant on doubling orbits with values in \(\mathbb F_2\).
Thus the set \(F\) of cuts \(j/d\) selected by \(h(j)=1\) is stable.
In the inverse sum at \(\xi\), the geometric sum for \(\alpha/\xi\) is zero except at equality, where the sum of \(d\) ones is one in characteristic two.
Conversely the reflected extension of any stable set with zero at the origin has inverse coefficients invariant under inversion and squaring by reindexing.
They are bits, with the coefficient at one zero by pairing.
The second inversion uses all \(d\) distinct roots, whose \(\ell\)-th powers sum to zero off multiples of \(d\) by multiplication by a root with nontrivial \(\ell\)-th power.
Such a root exists by reducing the exponent modulo \(d\) and comparing degrees.
This checks bijectivity without a choice of primitive root or an assumption of exact common order.

For \(n=\lfloor db/N\rfloor\), the odd residue \(db-nN\) lies strictly between zero and \(N\).
Reflection permits that residue even when it lies above the angular half.
The substitution \(\xi=\alpha^N\) permutes \(R\), and the numerator becomes \(\xi^{-n}\).
The adjacent sums at \(n,n-1\) add to \(h(n)\).
At zero each inverse pair contributes one both to \(s(0)\) and to the half sum of \(h(j)\), since the paired exponents exhaust \(1,\ldots,d-1\).
Thus the surviving bits are exactly those for \(j>n\), including the cases \(n=0,(d-1)/2\).
Reading this answer at \([db]\) gives \(\mathcal B_{R,N}=[d]w_{F,N}\) with the forward shift.
The identity holds down to \(N=8\), and sampling adds injectivity in \(R\) for \(N\ge4d\).

### The transform and its inputs

The class of \(3\) has order \(D\) modulo signs by \(v_2(3^{2^j}-1)=j+2\) for \(j\ge1\) and exclusion of \(-1\) modulo eight.
In v12 the quotient by \(Z^N-1=(Z+1)^N\) permits division by \(r(t)\) since \(t=(Z+1)^2/Z\) is nilpotent and \(r(0)=1\).
The Euler derivative keeps odd powers, and the geometric sum for each logarithmic factor gives the coefficients in (1) with multiplicity.
Inversion of the root list converts negative exponents to the positive ones in v25.
For \(X+1\), multiplying the proposed array by \(1+Z^2+Z^{-2}\) gives just \(Z+Z^{-1}\), including the two cyclic endpoints.
The excluded residue occurs an odd number of times among the \(D\) angular samples by the period three count in v12.
Hence \(B\) has augmentation one and is a unit modulo \((1+[3])^D\).
The coefficient at \([3b]\) is one exactly when \(3b<N\), agreeing with \(1+S_N(1,b)\).
The coefficient at \([b]\) of \([3^{-1}]B E_N(r)^*\) is consequently \(\sum_a e_a(1+S_N(a,b))\).
The multiplier of \(x^*\) in \(W_N\) times its involute is one, proving invertibility and preservation of the pairing that counts each sign pair once.

I checked the passage from v11's Hilbert symbols to v12 (A) at \(D>g\).
The half-conductor in C917 is \(N/2\), down to four.
The translate of \(Z^{N/2}+1\) is Eisenstein at two, giving full degree \(2D\) and total ramification.
The powers of \(1-\zeta_N\) through degree \(2D-1\) have distinct valuation fractions, giving the local integral basis.
Conjugation fixes precisely the first summand in \(c+d'\zeta_N\) over the trace ring.
The real degree is \(D\) and \(v_2(t_N)=v_2(2-t_N)=1/D\) with \(v_2(2)=1\).
The opposite trace lifts give norm \(-u_{N,a}\) from \(2N\) to \(N\), so the field norm to \(\mathbb Q\) stays \(-1\) from conductor eight.
Thus the signature rows are translates of an odd-weight vector in generator order and form a basis.

For a global second argument of even valuation at every odd place, v9's norm test makes every odd symbol trivial.
For a nonsquare unit residue the two residue sets for the norm equation intersect since each contains more than half the field.
A nonzero coordinate lifts with unit derivative and uniformizer norms supply all even orders.
A square unit residue lifts directly.
The real sign requires both entries negative, so the product formula gives v12 (6) at the unique dyadic place.
This gives \(D\) independent local unit classes of norm a sign.
Modulo eight the kernel of squaring consists of \(\pm1\bmod4\) since the smaller valuation of \(w\pm1\) is at most one.
Each class has \(2^D\) lifts and every unit congruent to one modulo eight is a square.
The norm image contains \(-1\) and \(5^D\).
A nonidentity norm in \(1+4\mathbb Z_2\) of least depth relative to one survives modulo signed squares, since squares have strictly greater depth and negative squares are three modulo four.
Hence at most \(2^D\) unit classes have representatives of norm a sign, exactly the span used in v12.

Pairing cross terms in the reciprocal product at \(Z,-Z\) gives a signed square plus twice an integral polynomial for each powered coefficient.
The triangular trace change preserves the one-digit gain at each squaring, including repeated roots.
For the fixed lift \(\widehat r\) of \(r\), the polynomial \((X-2)^e\widehat r\) therefore agrees with \(\widetilde q^{(4)}\) modulo eight, and the ratio at \(t_N\) differs from one at depth at least \(3-e/D>2\), sufficient for Hensel lifting.
The factor \(t_N-2\) is supported over two and negative at every real place.
For the remaining fixed lift the reciprocal identity evaluated at \(1,i\) gives the square of its constant coefficient equal to one, and (9) gives norm a sign down to \(t_4=0\).
Reduction at \(2N\) uses the full quotient modulo two of length \(N\), killing the square under the logarithmic derivative and adding \(d_a,d_{N-a}\) just once.
Taking the norm before reduction gives the sign exponent \(\deg r+\sum_a e_a\).
Including the factor at zero yields the constant \(g\) in (A) and hence \(W_N(\mathcal B_{R,N})=\eta_N(q)+g\mathbf1\).

### Complete pairs and persistence

For each odd \(m\mid d\), \(m>1\), the cumulative reciprocal polynomial is the geometric sum with \(m\) terms.
Its reduction is one at \(Z=1\) and has exactly the nonidentity \(m\)-th roots, all simple.
The trace degree \((m-1)/2\) is below \(D\) for \(N\ge4d\).
The sine quotient has positive denominator and numerator sign bit \(\lfloor mb/N\rfloor\bmod2\).
Adding the degree bit leaves the parity of the number of cuts above \(b/N\), which is precisely (5).
This uses the full degree correction for general odd \(m\), without extrapolating the special congruence in v17 (4).
The \(m=1\) contribution is zero.
In increasing divisor order the two disjoint partitions subtract matching proper divisors, giving \(W_N(\mathcal B_{U_m,N})=w_{\Theta_m,N}\).
The nonempty disjoint cut sets then give \(\tau(d)-1\) independent vectors by sampling.
For all nonidentity \(d\)-th roots, \(h(j)=1\) off zero by removing the identity term from the full sum.
This verifies (6), including the empty grid.

The reduction \(R_{2N}\to R_N\) carries \(B\) to \(B\) at the lower level, commutes with inversion and therefore intertwines \(W\).
Above \(b\) the two angular indices are \(b,N-b\).
Their cut bits test \(b/N<2x\) and \(b/N>1-2x\).
Below \(x=1/4\) only the first test can hold, and above it the first is automatic.
With no ties, their sum gives the prefix cut at \(\|2x\|\).
Stability gives the same set below, and (4) with the same \(F\) gives the root projection since \([d]\) reduces to \([d]\).
This proves coherence independently of (5), which therefore also projects to all smaller allowed levels.
The rank level can be below the first level satisfying \(D>g\).

Each space in the sum has dimension \(r_d\), and each vector in their intersection specifies exactly one pair by the two injections and the invertibility of \(W_N\).
Complete pairs fill precisely the span of the matched divisor vectors.
The dimension formula for a sum now gives (2) exactly when those pairs exhaust the intersection.
Any deficit gives an incomplete pair at that level.
Projection preserves the actual pair, so the sets of incomplete solutions decrease inside a fixed finite set.
If all are nonempty, their intersection is nonempty.
If one is empty, every higher one is empty.
This proves both tail implications and explains why a deficit at a single level would be inconclusive.

### Native computation

I ran `python -B mathematics/computations/programs/Yin_J_G0211/verify.py` from the repository root with Python 3.13.15.
The code reconstructs its inputs and rows entirely in memory with exact integer operations and no dependence on earlier outputs.
The loop visits every odd \(d\) from \(1\) through \(4095\), with \(4d\le16384\) throughout.
I checked the following features against the actual code and the README.

* Multiplication by \(B^*\) gives the first columns \(z_O=B^*w_{O,N}\).
  On the second family it cancels the inverse unit and leaves \([3^{-1}]B[d^{-1}]w_{O,N}^*=[(3d)^{-1}]z_O^*\).
  Bit \(i\) indexes \([3^i]\), with the sorted representative check covering all \(4096\) angular classes exactly once.
  The unit mask places the allowed coefficients at \(-i\bmod D\).
  The masked shift and wrap have disjoint support, also for zero shift.
  Translating the little-endian bytes by the reversal table and reading them as big-endian sends \(i\) to \(D-1-i\).
  One more left rotation gives \(-i\bmod D\).
* At \([s]\) the reflection of the increment \([a]B^*\) has bit \(B_{[as]}\).
  Direct multiplication and folding of \(as/3\) thus test every increment via the strict threshold \(3b<N\), with the digits read highest index first.
  This covers all \(4096^2\) entries.
  The final prefix is constant one by augmentation.
  For \(a/m\) the index \(k=\lfloor(\lfloor aN/m\rfloor+1)/2\rfloor\) satisfies \((2k-1)m<aN<(2k+1)m\), so exactly the first \(k\) odd samples contribute.
* Doubling preserves the reduced denominator \(m\), and each traversal of coprime numerators modulo signs closes at its starting point.
  Every nonzero sign pair modulo \(d\) reduces to exactly one such pair for a unique divisor \(m>1\).
  This justifies reuse of first columns, including nonunits modulo \(d\).
  The second column reflects the entire first column and uses the inverse of \(3d\) modulo signs even when \(m<d\).
  In the separate count each sign pair has one odd representative, and marking both signs under repeated doubling covers exactly \(d-1\) residues.
  The divisor count includes one.
* The first family has the checked orbit count and full column rank.
  The cumulative comparison is (6) after multiplication by \(B^*\).
  In either elimination a pivot cancellation preserves the span with the stored vectors and moves the leading bit strictly until storage or zero.
  Bit length and the lowest set bit each distinguish the relevant pivot positions.
  The stored vectors are independent by their distinct pivots.
  The highest-first and reversed lowest-first ranks agree and the final loop checks each against (2).
  At \(d=1\) the loops have no columns and give rank zero.

### Independent recomputation in angular order

I separately computed every rank in memory in the untransformed angular basis, without the verifier's generator ordering, rotations, reflection code or cache of primitive columns.
For \(u=W_N([1])\) I solved the binary system \(B^*u=[3^{-1}]B\) by elimination and substitution.
Row \(s\), column \(a\) has entry \(B_{[a/s]}\) and the right side is \(B_{[3s]}\), with modular inverses and sign representatives computed directly.
There were \(4096\) pivots and \(u\) had weight \(2037\).
Since \(W_N([a])=[a^{-1}]u\), the coefficient at \(s\) for the transformed sample \([db]\) is \(u_{[dbs]}\).

For each \(d\) I formed the components on all nonzero residues by joining \(j\) to \(-j\) and \(2j\) modulo \(d\).
For \(1\le j\le(d-1)/2\) I accumulated the angular unit vectors and their transformed samples using the integer comparison \(bd<jN\).
I added the two resulting prefixes separately within each component.
For each family and their union I selected a largest nonzero packed column, removed its copies and cancelled its leading bit in every other column that had it.
I repeated this step until only zero columns or no columns remained.
Each step splits off one independent dimension since the remaining span is zero at that bit.

I also counted divisors by pairing factors up to \(\sqrt d\), counting a square root once.
For \(m>1\) the least \(t_m>0\) with \(2^{t_m}\equiv\pm1\bmod m\) is the common cycle length on coprime numerators because they can be cancelled.
Counting those numerators and dividing by \(2t_m\) thus gives the number of reduced orbits.
Their sum over \(m\mid d,\ m>1\) matched the component count and each separate rank.
The joint ranks satisfied (2) throughout.

All \(2048\) independent tuples \((d,N,r_d,\tau(d),\mathrm{rank})\) agreed entry by entry with `rows(16384, 4095)`.
The last three columns sum to \(22696,10108,37332\), respectively.
All six displayed rows agree, and the unique maximum is \(335\) at \(d=4095\).
Increasing odd \(d\), comma-separated ASCII decimal fields and one LF per row without a header gave SHA-256 `dbc5d59a1f3ed052cba6895e26bf18100058c121f85853a25ac7efb71c85b467` in both computations.
The digest identifies the rows.
The rank evidence comes from the exact computations and their mathematical correspondence.
The earlier delegate's run is reported by J211, separately from my reproduction.

### Variation and arithmetic scope

For a fixed \(q=X^e r\), the reciprocal polynomial for \(r\) excludes zero and one and retains the multiplicity of each nonzero trace root on both members of its pair.
Indeed \(Z^2-XZ+1\) has derivative \(-X\ne0\) at such a trace and distinct pairs have distinct traces.
In characteristic two only odd multiplicities survive.
A union of exact orders therefore gives precisely the product of the corresponding disjoint squarefree \(\overline H_m\) times a square over \(\mathbb F_2\), since all remaining irreducible exponents are even.
Conversely that factorization gives the matched cuts, each causing at most one angular change.
This direction needs no extra hypothesis.
For \(r=1\) the normalized vector vanishes, including \(q=1\) by the degree-zero convention.

For the other direction the hypothesis supplies one stable \(E\subseteq A_d\) for the entire tail, with all reduced denominators dividing the same chosen \(d\) as the root orders.
Then (3) and one successful rank test imply completeness.
If the common grid satisfies \(d\le4095\) and \(\varnothing\ne R\cap U_m\subsetneq U_m\) for some \(m>1\) dividing \(d\), bounded variation is consequently impossible under that hypothesis.
The lower changes are sums modulo two of disjoint upper gap pairs \(k,N-k\), with the upper central gap left out.
Thus \(J\) is nondecreasing without an endpoint comparison, so unboundedness gives divergence along the dyadic tail.
Neither v24 nor a rationality or pushforward theorem is used to obtain the hypothesis here.

For the original degree \(2g\), the full value \(Q_1(t_N)\) at \(D>g\) determines the trace polynomial since a nonzero difference of degree at most \(g\) cannot vanish at \(t_N\).
The triangular trace substitution recovers every coefficient of \(P\), giving rational rank \(g\) on the free monic reciprocal coefficients.
C910 v16 concerns rational affine observations and further processing of those data.
The binary computation gives no substitute for retaining the full value and no bound for the ideal norms.

Negating v11 (6) requires for each \(\varepsilon>0\) fixed \(g,q,f_0\) and one admissible sequence with \(\log\mathrm N J_N<\varepsilon D_N\) eventually on all dyadic levels.
A strict upper-limit inequality gives this tail, and the tail formulation at \(\varepsilon/2\) gives the strict upper-limit inequality at \(\varepsilon\).
The data may depend on the threshold.
Nontrivial squarefree support, the rational prime conditions and global budget, all projected signs and the growing separation requirement remain in force.
The computation supplies neither such ideals nor a uniform rank conclusion for unbounded \(d\).
Even a violation by ideals would leave both alternatives for positive total logarithmic Mahler measure on unrestricted integer polynomials undecided.

### Sources and prior evidence

I found the source coverage adequate for these uses.
I used the recorded primary-source inspections at statement and applicability depth.
Hungerford V, §5, pp. 279–281 gives arithmetic Frobenius by squaring in the finite splitting fields over \(\mathbb F_2\).
Bell, p. 3 and Theorem 7 on p. 6 give the primitive cyclotomic factorization and monic integrality.
The trace conversion and separability for odd orders modulo two are checked in the project argument.
The finite inversion uses only the geometric sums verified above.
For the earlier transform I checked the monic Eisenstein and strict Hensel hypotheses and Milne's local norm convention and global product with the required second roots of unity.
The signature-rank attribution in DDK19 concerns a different example with exponent five.
The proof for three is internal.
I did not re-audit the original external proofs or use a proof assistant.

The mathematical prefixes of C933 v9, v11, v12 and v17 and C910 v16 match the respective digests in R1848, R1855, R1858, R1863 and R1668.
R1863's binomial-coefficient source qualification lies outside v17 (3) and the finite root sum used here.
The J209 searches in R1858 play no role.
I used v19 and v22 for comparisons of formulas and conventions only.
For C917 v42 and v49 the mathematical prefixes match R1571 and R1573.
R1565 concerns an earlier candidate and supplies the Milne field comparison only.
For v50, replacing the opening of line 281 through the comma by “Along any unbounded sequence satisfying (I)” in memory reproduced the 17629-byte input digest of R1574 as described in R1853.
That clarification leaves the local count unchanged.
I checked the coefficient gain against the argument and binding in R562 v1967.
The class-number hypothesis and the asymptotic weight arguments are outside the inputs needed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v25](../../claims/Yin_C_G0933_v25.md) | Whole fixed working text, including the opening scope and relation to J211. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v25.md#statement) | Full statement with dyadic levels, angular representatives, unit, involution, isometry, grid hypotheses, rank equivalences and finite result. |
| [Finding](#finding) | [Spaces and completeness](../../claims/Yin_C_G0933_v25.md#spaces) | Odd grid, both stability conditions, orbit count, root and cut arrays, matched divisor sets and empty cases. |
| [Finding](#finding) | [Rank theorem](../../claims/Yin_C_G0933_v25.md#test) | Basis, both parts of (1), dimension and the two equivalences for (2) and (3). |
| [Finding](#finding) | [Finite result](../../claims/Yin_C_G0933_v25.md#range) | All odd denominators through 4095 at one level, every higher level and the stated tail restriction. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v25.md#proof) | Both end intervals, strict comparisons, recovery, linearity and independence. |
| [Finding](#finding) | [Root transform](../../claims/Yin_C_G0933_v25.md#fourier) | Both inversions, bit conditions, reflection, constant, increments, orientation of (4) and its full domain. |
| [Finding](#finding) | [Complete orders](../../claims/Yin_C_G0933_v25.md#complete) | Degrees, unit and sine signs, (5), projection to smaller levels, divisor subtraction, dimension and (6). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0933_v25.md#projection) | Group homomorphism, inverse unit, two lifts, both cut cases and persistence for the same pair. |
| [Finding](#finding) | [Rank criterion](../../claims/Yin_C_G0933_v25.md#criterion) | Unique pairs, exact dimension deficit, nesting, finite intersection and both tail implications. |
| [Finding](#finding) | [Rank calculation](../../claims/Yin_C_G0933_v25.md#matrix) | Change by the unit, reflection and common shift in (7), reusable columns and all finite assertions. |
| [Finding](#finding) | [Conditional consequence](../../claims/Yin_C_G0933_v25.md#variation) | Degree range, parity, fixed common grid hypothesis, both directions, monotonicity and divergence. |
| [Finding](#finding) | [Arithmetic limitations](../../claims/Yin_C_G0933_v25.md#scope) | Provenance, sources, full trace value, precise negation and limits for the joint problem. |
| [Finding](#finding) | [J211 README](../../computations/programs/Yin_J_G0211/readme.md) | Whole fixed text and agreement of all reported numerical results with reproduction. |
| [Finding](#finding) | [Question and scope](../../computations/programs/Yin_J_G0211/readme.md#statement) | Level, sign convention, nonunits, all odd grids and binary rank target. |
| [Finding](#finding) | [Files](../../computations/programs/Yin_J_G0211/readme.md#program) | Lines 22–28, self-contained native program, parameters and absence of auxiliary input or output files. |
| [Finding](#finding) | [Reproduction](../../computations/programs/Yin_J_G0211/readme.md#run) | Lines 29–41, repository-root command, exact arithmetic, exception checks and observed execution. |
| [Finding](#finding) | [Cyclic multiplication](../../computations/programs/Yin_J_G0211/readme.md#columns) | Lines 43–72, bit direction, reversal, all increment entries, strict prefix lengths, primitive orbits and common shift. |
| [Finding](#finding) | [Coverage and elimination](../../computations/programs/Yin_J_G0211/readme.md#checks) | Lines 74–86, second traversal, basis, cumulative identity, empty grid and both pivot orders. |
| [Finding](#finding) | [Results and limits](../../computations/programs/Yin_J_G0211/readme.md#outcome) | Lines 88–117, all rows, sums, maximum, examples, serialization, digest, totient count and finite limitations. |
| [Finding](#finding) | [Native verifier](../../computations/programs/Yin_J_G0211/verify.py) | All 149 lines and actual execution, including parameters and helpers on lines 9–38, columns on 41–79, counting and pivots on 82–106, rows on 109–132 and all final tests and reporting on 135–149. |
| [Finding](#finding) | [C933 v12 conventions](../../claims/Yin_C_G0933_v12.md#statement) | Fields, angular order, no closing comparison, degree range and degree zero. |
| [Finding](#finding) | [Algebras and transform](../../claims/Yin_C_G0933_v12.md#transform) | Array representatives, quotient and projection definitions, (A), (B) and (1). |
| [Finding](#finding) | [Odd coefficients](../../claims/Yin_C_G0933_v12.md#coefficients) | Geometric sum with multiplicities, modulus, equation (5), augmentation and unit test. |
| [Finding](#finding) | [Local classes](../../claims/Yin_C_G0933_v12.md#local) | Quadratic symbols, global representatives in (6), independence and upper bound on the signed norm subgroup. |
| [Finding](#finding) | [Fixed lift](../../claims/Yin_C_G0933_v12.md#lift) | Contraction, fourth powers, strict square condition, trace zero and norm recurrence (8)–(9). |
| [Finding](#finding) | [Signature formula](../../claims/Yin_C_G0933_v12.md#proof) | Coefficient pairing at the higher level, norm descent, degree correction and reversal in (A). |
| [Finding](#finding) | [Trace products](../../claims/Yin_C_G0933_v12.md#complete) | Exact-order factors, disjoint squarefree reductions, parity definition, cumulative units and sine signs. |
| [Finding](#finding) | [Array reduction](../../claims/Yin_C_G0933_v12.md#projection) | Group algebra projection, reflected coefficients and normalized signatures in (B). |
| [Finding](#finding) | [Angular monotonicity](../../claims/Yin_C_G0933_v12.md#variation) | Gap pairing and the omitted central gap, including an empty change set. |
| [Finding](#finding) | [Scope of v12](../../claims/Yin_C_G0933_v12.md#limits) | Separation of the binary transform from the earlier finite searches and weight estimates. |
| [Finding](#finding) | [Selection in v12](../../claims/Yin_C_G0933_v12.md#decision-binary-signature-transform) | Selected transform, proof inputs and R1858. |
| [Finding](#finding) | [C933 v17 normalization](../../claims/Yin_C_G0933_v17.md#statement) | Meaning of the degree-corrected vector for positive degree. |
| [Finding](#finding) | [Isometry](../../claims/Yin_C_G0933_v17.md#pairing) | Threshold for the coefficient at the triple, orientation and multiplier in (3), scope of (4) and the root sum in (5). |
| [Finding](#finding) | [Selection in v17](../../claims/Yin_C_G0933_v17.md#decision-rational-jump-labels) | Pairing argument and R1863, with its unrelated source qualification excluded. |
| [Finding](#finding) | [C933 v19 angular comparison](../../claims/Yin_C_G0933_v19.md#statement) | Form of (2) and stable cuts, without assuming its premises or inferring the chosen denominator. |
| [Finding](#finding) | [Orbit comparison](../../claims/Yin_C_G0933_v19.md#orbits) | Earlier Fourier coefficients and inversion for comparison with the direct finite proof only. |
| [Finding](#finding) | [C933 v22 conventions](../../claims/Yin_C_G0933_v22.md#statement) | Root and angular arrays, reflection and distinction between least common multiples and a common multiple. |
| [Finding](#finding) | [Cut projection comparison](../../claims/Yin_C_G0933_v22.md#translates) | Two lifts of a single cut only, independently checked here. |
| [Finding](#finding) | [C933 v11 notation](../../claims/Yin_C_G0933_v11.md#statement) | Fields, ideal character bits and parity of projected prime multiplicities. |
| [Finding](#finding) | [Sign data](../../claims/Yin_C_G0933_v11.md#signs) | Fourth powers, Hilbert symbol (1), domain and common real data (2). |
| [Finding](#finding) | [Admissibility](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions, the same data at all levels, support, global prime budget and separation. |
| [Finding](#finding) | [Tower hypothesis](../../claims/Yin_C_G0933_v11.md#criterion) | Open assertion (6), uniform constant and order of choices. |
| [Finding](#finding) | [Exact negation](../../claims/Yin_C_G0933_v11.md#implications) | Strict upper limit and equivalent tail formulation, separate from proving the transfer. |
| [Finding](#finding) | [Arithmetic observation](../../claims/Yin_C_G0933_v11.md#scope) | Retention of the original full trace value and limits of the sign information. |
| [Finding](#finding) | [Selection in v11](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Identification of the definitions, conditional assertion and R1855. |
| [Finding](#finding) | [C933 v9 fields](../../claims/Yin_C_G0933_v9.md#statement) | Degree, dyadic indexing, sign matrix and no endpoint comparison. |
| [Finding](#finding) | [Field and generator](../../claims/Yin_C_G0933_v9.md#proof) | Trace degree, dyadic valuation, norm and signature basis, order of three and unit criterion. |
| [Finding](#finding) | [Local characters](../../claims/Yin_C_G0933_v9.md#symbols) | Odd-place norm argument and the real and global sign conventions. |
| [Finding](#finding) | [Selection in v9](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Field and symbol arguments and R1848, excluding the weight asymptotic. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original monic reciprocal degree and domain of the rational observation restriction. |
| [Finding](#finding) | [Rational rank](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the free coefficient space, all field coordinates and postprocessing of the same observations. |
| [Finding](#finding) | [Trace rank](../../claims/Yin_C_G0910_v16.md#rank) | Triangular change and (2) with one primitive orbit, no prefix and saturation. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Identification of the rank calculation and R1668. |
| [Finding](#finding) | [C917 v42 setting](../../claims/Yin_C_G0917_v42.md#statement) | Half-conductor and valuation normalization apart from the polynomial size conditions. |
| [Finding](#finding) | [Cyclotomic field](../../claims/Yin_C_G0917_v42.md#field) | Degree, power basis, ramification, valuation, conjugation and action. |
| [Finding](#finding) | [Selection in v42](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field argument and scope of the earlier candidate review. |
| [Finding](#finding) | [C917 v49 setting](../../claims/Yin_C_G0917_v49.md#statement) | Half-conductor beginning at four. |
| [Finding](#finding) | [Real integers](../../claims/Yin_C_G0917_v49.md#field) | Trace basis by conjugation invariance only. |
| [Finding](#finding) | [Selection in v49](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Identification of the field argument and R1573. |
| [Finding](#finding) | [C917 v50 setting](../../claims/Yin_C_G0917_v50.md#statement) | Local degree distinguished from the block and class-number assumptions. |
| [Finding](#finding) | [Local count](../../claims/Yin_C_G0917_v50.md#local) | Kernel modulo eight and quotient of the norm image by signed squares. |
| [Finding](#finding) | [Text comparison](../../claims/Yin_C_G0917_v50.md#limits) | Opening of line 281 for the digest comparison with R1574 only. |
| [Finding](#finding) | [Selection in v50](../../claims/Yin_C_G0917_v50.md#decision-conditional-split-support) | Local argument and later clarification of the separate asymptotic assertion. |
| [Finding](#finding) | [C904 v244 conventions](../../claims/Yin_C_G0904_v244.md#statement) | Monic reciprocal endpoints, full list of powers and repeated roots. |
| [Finding](#finding) | [Coefficient gain](../../claims/Yin_C_G0904_v244.md#digits) | Squaring over the dyadic integers, additional precision and unique fixed lift. |
| [Finding](#finding) | [C904 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Adopted contraction and R562 v1967. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/Yin_U006.md#hun74-u006) | Chapter V, §5, pp. 279–281, Lemma 5.5 and Proposition 5.10 for squaring over the prime field. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Page 3 and Theorem 7 on p. 6 for primitive factors, divisor product and monic integrality. |
| [Finding](#finding) | [Monic Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on pp. 3–4 applied at two to the translated dyadic polynomial. |
| [Finding](#finding) | [Hensel lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 on p. 18 at simple odd roots and for the strict inequality in the dyadic completion. |
| [Finding](#finding) | [Quadratic symbols](../literature/Mil96/Yin_U002.md#mil96-u002) | Version 4.03, III Theorem 4.4 and Remark 4.8 and V Example 5.4 for norms, square classes and the global product. |
| [Finding](#finding) | [DDK19 edition](../literature/DDK19/readme.md) | Published pagination and context for the signature attribution recorded by v9 and R1858. |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | Existing entries Hun74, Bel17, Con26d, Con26e, Mil96, Mil20b and DDK19 for the cited editions. |
| [Finding](#finding) | [R1858](Yin_R_G1858_v1.md#finding) | Independent v12 transform, local computations, complete classes, projections, monotonicity and checked source interfaces. |
| [Finding](#finding) | [R1863](Yin_R_G1863_v1.md#finding) | Independent v17 pairing and root sum, distinguishing the qualification on the separate source comparison. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 sign convention, shared data, observation and strict negation. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, generator, signature and local norm checks. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent fixed-degree observation and trace rank checks, including the limits on postprocessing. |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier v42 field attribution to Milne v3.08, Propositions 3.53 and 6.2 only. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Identification of the current v42 mathematical text and the dyadic field argument. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Independent v49 and v42 integral basis checks down to half-conductor four. |
| [Finding](#finding) | [R1574](Yin_R_G1574_v1.md#finding) | Independent v50 square class count and separate limit qualification. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Reported v50 comparison and distinction between local and block hypotheses. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent C904 coefficient contraction for arbitrary multiplicities. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected G0001 research scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial domain, primitive normalization and completion alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total logarithmic measure, thresholds and limits of a conditional test. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Identification of the adopted common question. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 observation requirement and signature question for context. |
| [Finding](#finding) | [Tower question](../../strategies/Yin_S_G0020.md#tower) | Common sign data, actual ideals and missing estimate for context. |
