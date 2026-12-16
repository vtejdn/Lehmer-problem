---
author: Yin
---

# Fixed groups and sparse corrections in the power basis of C933 v64

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-16T00:03 UTC I found [C933 v64](../../claims/Yin_C_G0933_v64.md#statement) supported at its stated scope.
This covers Theorems 1–3, (1)–(17), both examples, the conditional record criterion and its negation.
The estimates apply to the original units with the stated total measures.
The construction with prescribed residues leaves freedom in the higher coefficients.
It gives no such construction for the canonical binary table on shrinking records and settles neither alternative of the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed input, digest, review questions, Task scope and authorization for the external source.
Before inspecting v64 I verified SHA-256 `624305C9EF2DC4A6C45B1F2C95E8E14FA43C09A14DFAFA5E8646936B980D5968`.
This finding covers the 37,795 working bytes through line 650 before any decision append.
I read the applicable rules and Task contracts, then the candidate with its own provenance and citations, the needed mathematical arguments and the source statements and definitions.
I formed my first findings before consulting prior project verdicts.
I then compared the relevant allocation, dependency selections, actual findings, bindings and external verification evidence.
There was no `mathematics/erratum.md` at inspection.
I make no Claim assessment or Task decision.

### Nonvanishing and the common error

The last multiplication column varies by the negatives of the nonleading coefficients of the perturbation.
This is injective on the \(d/2\) reciprocal directions, including the middle coefficient.
The power order retains the whole input, even if a power used later has smaller degree.
A unit has \(\alpha^{-1}\in R\) and \(h(\alpha^n)=|n|\mu/d\), with multiplicities computed in \(K\).
For \(n=\pm\lceil H/h(\alpha)\rceil\) this gives \(0\le h(\alpha^n)-H<h(\alpha)\).

At the first changed position of any nonempty sublist, division by its power of two leaves one nonzero class modulo \(2R\).
The remaining multiplier is a unit and every later contribution vanishes in that quotient.
This proves (2) also for unions of selected groups.
The free rank \(d\) gives \(3^{d^2}\) classes modulo \(3^dR\), fewer than the \(2^{rd}\) words because \(rb>H\).
The resulting difference is nonzero and belongs to \(3^dO\).
Dividing by \(2^{p_1}\) preserves membership there since the quotient is integral and two is invertible modulo \(3^dO\).
The argument uses no converse from an ideal of \(O\) to the corresponding ideal of \(R\).

The power basis embedding determinant has squared modulus \(|\operatorname{disc}K|[O:R]^2\).
Hadamard's inequality gives \(\delta_K+2\log[O:R]/d\le\log d+2(d-1)\mu/d\), so the rate \(1/2\) gives \(o(H)\) uniformly.
This part of v45 (5) uses no lower bound on the shift.
For (11), \(\log m+\sum_i h(z_i)\) bounds both the projective height and \(L(z)\) from above.
The minimum in v53 (1) with \(D=G_z\) is at most \(E_s^{G_z}(z_1)\).
Restoring the common order adds at most \(L(G_z)\) to the output excess, and
\[
 L(G_z)+T_s^{G_z}(z_1)+E_s^{G_z}(z_1)=L(z_1).
\]
Thus (11) has finite positive-part supremum.
Failure of the claimed little-oh bound would give a subsequence of near maximizers with discrepancy at least a fixed positive multiple of \(H\) and one fixed \(m\le k\), contrary to v53.
The constants used here depend only on \(k,M_0,C_0\).
For \(m=1\) the formula is exact at \(s=0\).

### The truncation input and its source

I checked the passage to the minimum in v53 and its dependence on the two levels of the lattices.
At each finite prime omission of a form of least order leaves a unimodular basis and an implied last condition.
The extra sum condition contributes the factor \(\mathrm N B_0/\mathrm N G\) to both indices in opposite lattice inclusions.
The inverse archimedean transformations and the block bound on the Euclidean minima give the opposite main terms in v53 (9).
A nonzero integral pairing bounds each complementary sum below by \(-\log N\), so their upper errors are \(o(H)\) for fixed \(N\).
A gap between consecutive levels then forces the cross pairings to vanish and puts the original column in the proper space spanned by the short columns.
The projective height of the list of maximal minors is \(O(H)\) after accounting for the common ideal.

I accept [Ope26u-U001 (J)](../literature/Ope26u/Yin_U001.md#jacobian) as external mathematics at statement and applicability depth at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The entries of a fixed pivot chart generate a field essentially of finite type over \(\mathbb Q\).
A zero differential space would make it finite separable, contrary to independence over the algebraic constants in this part of v53.
The minor ratios and each fixed rational expression have the required individual height bounds.
Representatives satisfy each evaluation identity eventually along the ultrafilter, with nonzero denominators ensured by the inverse identity.
The ordinary chart supplies spanning differentials, and the change of chart term is killed by the annihilating row.
Only finitely many chart entries, row quotients, Jacobians and identities are needed before specialization.
The nonzero logarithmic determinants are in the chart field, while the determinant of contractions used in the product formula need only specialize in \(K\).

The declaration and its defining proposition permit every place selection after the fixed nonempty list and the positive error have been chosen.
Taking both fields equal to \(K\) gives relative degree one and zero relative charge.
The constant rate \(1/2\) works for each multiplier function because its value at that rate is fixed.
Affine height adjoins one, and passage from the generated subfield to \(K\) cancels the degree change by extension multiplicities.
At a prime over \(p\) the local logarithm on \(z\ne0\) is \(-v_{\mathfrak p}(z)\log p/e_v\).
The weight \(e_v f_v/d\) gives exactly \(\log\mathrm N\mathfrak p/d\) per step.
The penalty is one step for a selected tuple having any nonunit, and vanishes at infinity, where multiplicities count all embeddings.

In v53 (14) a positive pivot gains \(d_i-d'_i=1\) even at a pole.
On the other pivots the least-order entry \(Y\) makes the quotients integral, and their coefficients gain at least their respective orders.
The coefficient of \(\mathrm d\log Y\) gains one order when \(d_j>0\) by subtracting the positive pivots, and at least \(\nu(Y)\) when \(d_j=0\).
This pays the single penalty in each surviving determinant term.
The product formula then contradicts a fixed positive gap after choosing the error below the differential dimension times that gap.
Iteration takes only \(N-1\) steps.

In the reduction to an independent sublist the extra cost of a common residual minimum \(c\) at cutoff \(q\) is at most \(\min(c,q)\), supplied by one minimizing index.
Fixed algebraic rescalings cost \(O(1)\) including at finite primes.
A component missing the support of the sum would give a vanishing subsum.
The shortest-path exchange retains the prescribed vector and shortens its distance to that support because later edge witnesses have zero coefficient at the eliminated vertex.
This validates the choice of the first term in (11), including singleton sublists.
No error estimate for growing arity enters v64.

### Losses for arbitrary fixed partitions

For each embedding the factor from the powers within a group is at most \(2^{l_i}\max(1,|\sigma\alpha|)^{dl_i}\).
Each digit difference satisfies \(|\sigma\delta_j|\le dM_i\max(1,|\sigma\alpha|)^{d-1}\) for \(j\in F_i\).
Averaging gives \(L(Y_i)\le h(Y_i)\le C_i\).
Since \(p_i+l_i<r\), the stated size bound gives \(h(x_i)\le r(b+\mu)+C_0H+\beta_i\le CH\), including for negative shifts.
The first term has norm cost \(L(Y_1)\).
At primes above two the increase in truncation for \(i>1\) is bounded by both \((p_i-p_1)b\) and \(sb\).
At primes above three the excess of \(f\) is at least \(H-s\log3\).
Both bounds use \(\sum_{\mathfrak p\mid p}e_v f_v=d\), allowing ramification.

Inserting these bounds in (11) leaves exactly the nonnegative savings \(T_s(x_i)-T_s^G(x_i)\) on the left.
Adding the differences from \(C_i\) and substituting their sum gives (3), with the term \(rb-H\) on the right.
Disjoint occupied spans give \(\sum_i(l_i+1)\le r\).
When \(\mu\to0\), the right side is \(o(H)\) since \(k\) is fixed, \(\log M=o(H)\) and the extra dyadic cost is at most \(b(k-1)^2\).
Consequently both halves must be occupied, and cutting also at the ends of a longest unchanged interval uses at most four groups and bounds that length by \(o(d)\).

In a partition with a bounded number of intervals each nonempty interval differs in length from its occupied span by \(o(H)\).
Moving the normalization to its left endpoint adds \(vb\) to the log norm and at most \(vb\) to any truncation, with \(v=o(H)\).
For later groups \(T_s\le T_{k-1}\le L\).
For the two halves \(s=1\), and restoring \(2^{p_1}\) adds at most \(p_1b=o(H)\) to \(E_1(f)\).
These give (4) and the stated block conclusions on the full \(H\) scale.
This gives no matching lower bound for \(\mathcal R(X)\).

### Sparse covering

In C929 v2 (1) take the original power and \(k=\lceil\sqrt d\rceil\le d\).
The confluent determinant for the separable monic minimum has a discriminant factor at least one.
The costs after division by \(k\) are bounded by \(d(\log(2d)+2\mu)/k+k\log(2\mathrm e d/k)\).
Circle integration and the factor \(d(d+1)\) give (14) without a power-degree condition.

Reversing the columns of the top-coefficient pairing gives a triangular integral matrix with unit diagonal.
For \(V=P/(X-\alpha)\) the identity \(\ell(\alpha^i V)=X^i\) follows since the coefficients of \((X^i-\alpha^i)V\) involve only powers through \(d-2\) for \(1\le i<d\), and \(\ell(V)=1\).
Thus the \(q_h\) are the exact dual basis.
The high coefficients for \(|\sigma\alpha|\le1\) and the low coefficients with negative powers for \(|\sigma\alpha|>1\) give \(|\sigma q_h|\le\|P\|_1\).
The centered lift in (15) is congruent to \(\gamma w_j\) by this pairing, is nonzero since \(w_j\) is invertible modulo \(QR\), and has all conjugates bounded by \(QA\rho\).
The parameter here is scaled by \(Q\), whereas v61 (11) uses a fractional parameter.

A nonzero within-half difference in \(QR\) has normalized log norm at least \(W\).
Its upper bound is \(W+\log(2A\rho)+\Delta(b+\mu)\), giving the first case of (5).
Otherwise exact propagation costs \(\lambda_i b\) in each half by multiplicativity of the absolute norm.
A zero crossing difference costs another \(\kappa b\) before the second span, giving the second case.
For a nonzero crossing difference both terms satisfy the height cutoff since \(\log A=o(H)\), \(W\le H+\log3\) and \(|n|h(\alpha)\le C_0H\).
Its excess is at least \(W-\log3\).
The two-term bound (11) charges \(L(z_1)\) and at most \(L(z_0)+b\) for the other term, since only primes above two can be added.
Consequently
\[
 2\log(1/\rho)\le 2\log A+W-(\lambda_0+\lambda_1)b+\log6+\varepsilon_2(d).
\]
The two spans sum to at least \(r-2-4D\), and \(\lambda_1+\kappa\ge r-1-2D\).
These bounds and \(D=o(d)\) give the asserted little-oh estimate even for positive limiting measure.
Differences of distinct characters are nonzero, giving the separation assertion.

For \(q=\lceil1/\rho\rceil\), a generator witnessing distance at least \(\rho\) gives a geometric average of modulus at most \(1/(2q\rho)\le1/2\).
Coefficient independence suffices even when generators satisfy relations.
The \(Q^d\) character sum factors in the power coordinates, and \(2^{k_*}>Q^d\) makes the lower bound in the inversion strictly positive for every target.
Summing the coefficient ranges gives (6) with logarithm \(o(H)\) since \(k_*=O(d^2)\).
Counting signed arrays gives (7).

### Prescriptions and the limits of the construction

There are \(r/t+O(1)\) full intervals.
Selecting every \(m_*=\lfloor\sqrt{d/t}\rfloor\)-th start from index zero in each half leaves distance at most \((m_*+1)t=o(d)\), including at the remainders.
The selected fraction is \(O(1/m_*+t/d)=o(1)\).
With the nonzero word taken positively, the additions \(2U_j\) preserve parity and solve the congruence with \(e=0\).
The expression \(g=3^d(1+3z)\) shows exact order at every prime above three.
Each unselected full interval has normalized value one.
Every summand in either loss is between zero and \(tb\), and the unselected ones attain the upper endpoint.
Since the remainders total less than \(2t\) and \(rb/H\to1\), both limits in (9) equal one.

For an arbitrary lower table there is exactly one representative per coefficient in \([0,2\cdot3^e)\) of the required parity and residue, also for \(e=0\).
Here \(l=o(d)\), \(k_e/l=O(\sqrt{(e+1)/d})=o(1)\) and \(2^{dk_e}>3^{ed}\).
The strict count yields a collision modulo \(3^eR\) on each interval of length between \(l\) and \(2l\), and concatenation preserves the congruence.
Each interval contributes between one and \(k_e\) changes, giving \(D\le4l\) and \(|J|=O(dk_e/l)=O(\sqrt{d(e+1)})=o(d)\).
The quotient in (17) belongs to \(R\) since \(e\le d\) and \(g_0\in3^eR\).
Only the entry for the label occurring with positive sign at each changed position receives \(2\cdot3^e U_j\).
This preserves all lower classes, including those for labels never used, and the bound in (6) costs \(e\log3+o(H)=o(H)\) in logarithms after lifting.
Multiplication back gives (8) with one completed table.
The two existence statements need no common choice of words or lifts.

For at most \(m=o(d)\) positions, the union over supports costs at most \(r\log2\) in logarithms.
The additional costs \(dm\log(2U+1)\) under the stated smallness condition, or \(2dm\log2\) for two labels in a fixed table, are \(o(d^2)\).
The target space has log size \(dW\sim d^2\log3\).
This excludes full covering in those regimes while leaving a specified target undecided.
The unrestricted-support collision count still works for every fixed table.

### Actual examples and the conditional test

In C162 v3 both degree choices preserve the required divisibilities and tend to infinity.
The coefficients in the classes \(0,1,5\bmod6\) give the stated reciprocal minimum of coefficient height one.
For the cubic \(f\) and its reverse, strict Rouché comparison with \(0<\lambda<1\) and passage to the limit allow at most one exterior root.
The signs at each fixed \(s\in(1,\theta)\) and at \(\theta\) give that root and convergence to \(\theta\).
The three torsion substitutions would give a cyclotomic factor of degree at most twelve, excluded by the reduction at two for either degree.
Unit constant terms put the inverse root in the same factor as the exterior root, and Kronecker excludes any remaining factor.
Thus \(\mu\to\log\theta>0\).
For \(t=\lfloor d^{1/3}\rfloor\) the selection gives \(D=O(d^{2/3})\) and \(|S|=O(d^{1/3})\).
This tests (5)–(9) under bounded measure without giving shrinking records.

For the quadratic example the ceiling compares \(\alpha^4,\alpha^5\) with \(e^{2H}=81\), giving \(n=5\).
Successive multiplication using \(\alpha^2=3\alpha-1\) gives \(\alpha^9=2584\alpha-987\) and \(g=-3933+10368\alpha=9+54(-73+192\alpha)\).
Here \(Y=1\).
Reducing the changed entry to \(5+2\alpha\) subtracts \(12+24\alpha\) and leaves \(-3(1+2\alpha)\) modulo \(9R\).
The norm \(11\) excludes \(1+2\alpha\in3O\).
This comparison concerns just the indicated pair.

The bounded-degree coefficient box at measure at most two gives attainment.
A zero infimum of positive total logarithms forces infinitely many strict drops with positive values tending to zero.
Below \(\log2\) both nonzero extreme coefficients have modulus one, while a zero root or proper factorization would give a lower-degree competitor.
Smyth's strict threshold then gives reciprocity below \(\log\theta\).
For a degree drop to \(L=\mathbb Q(\alpha^n)\), the conjugates over each embedding of \(L\) have a common modulus.
Their product gives a lower-degree unit \(\gamma=\mathrm N_{K/L}\alpha\) with \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)>0\), contradicting strict improvement even at equality.
This is the norm calculation checked in v35, also recorded in C231 v1 with self-review.

For fixed \(\eta>0\), the stated positive shift and the binary table, (4) forces \(E_1(Y)=o(H)\) uniformly over collisions along any shrinking sequence.
Thus finding such a large excess infinitely often on every shrinking sequence would imply the gap.
Its exact negation requires an actual shrinking sequence with an entire tail on which no collision satisfies both \(Y\ne0\) and \(E_1(Y)\ge\eta H\).
The conditional exclusion alone supplies no such sequence.
Failure of simultaneous saturation with freely chosen lifts neither decides this supply question nor refutes G0001.

### Evidence and source limits

The pre-assessment prefixes of C933 v35, v45, v50, v51, v53 and v61, C929 v2 and C910 v16 match the respective digests in the reviews bound below.
The Ope26u unit matches the digest recorded in R1994.
I used prior findings only at the indicated unchanged interfaces and checked the new applications directly.
I found adequate source identification and applicability for the mathematics used.
I inspected the Jacobian declaration and definitions, the invocation in the solution and the recorded Comparator scope and logs.
They document external checks of `sharp_higher_abc`, with the placeholder warning in the challenge.
They supply no separate comparison of (J) against an independent specification.
I performed no Lean replay or audit of the transitive proof.
The other established source statements were used at the indicated scopes without a new full audit of their proofs.

I checked [Tang and Zhang, TZ23, arXiv:2308.08867v3, pp. 2–3](https://arxiv.org/pdf/2308.08867#page=2) for comparison only.
Conjecture 1.1 and Theorem 1.3 allow dependence on a field degree bound and a progression modulo a possibly different ideal.
They supply no premise for (6).
The [bibliography](../../literature/references.bib) identifies this version under TZ23.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v64.md#origin) | Mathematical motivation and role of the two primes, excluding independent verification of development history. |
| [Finding](#finding) | [Words and modulus](../../claims/Yin_C_G0933_v64.md#statement) | Full input, both signs, ceilings, (1)–(2), nonvanishing, finite count and ideal conventions. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0933_v64.md#groups) | Every admissible grouping with bounded group count, all losses in (3), size threshold, (4) and block quantifiers. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0933_v64.md#covering) | Both halves, mesh, precision, phase distance, explicit estimates (5)–(7) and rate limits. |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0933_v64.md#sparse) | Both existence statements, exact orders, limits (8)–(10) and order of choices. |
| [Finding](#finding) | [Uniform truncation](../../claims/Yin_C_G0933_v64.md#proof) | Supremum in (11), v45 (5), fixed arity, common ideal, minimum and singleton. |
| [Finding](#finding) | [Prime costs](../../claims/Yin_C_G0933_v64.md#loss) | Subsum condition, height bound, (12)–(13), ramification, savings and signs in (3). |
| [Finding](#finding) | [Cuts and normalization](../../claims/Yin_C_G0933_v64.md#intervals) | Adaptive cuts, both halves, endpoint shifts, later truncations and restoration of the initial power of two. |
| [Finding](#finding) | [Character lifts](../../claims/Yin_C_G0933_v64.md#characters) | Circle estimate (14), pairing, dual coefficients, centered lifts, within-half bounds (15)–(16) and exact propagation. |
| [Finding](#finding) | [Crossing the cut](../../claims/Yin_C_G0933_v64.md#crossing) | Zero and nonzero cases, two heights, one dyadic charge, all constants and span bounds in (5). |
| [Finding](#finding) | [Residue covering](../../claims/Yin_C_G0933_v64.md#fourier) | Nontrivial character bound, convolution length, positivity, coefficient ranges and counting converse. |
| [Finding](#finding) | [Sparse changes](../../claims/Yin_C_G0933_v64.md#construction) | Mesh including remainders, changed starts, parity, exact orders and both limits in (9). |
| [Finding](#finding) | [Arbitrary prescriptions](../../claims/Yin_C_G0933_v64.md#prescriptions) | All entries, zero precision, interval counts, support, division in (17) and one consistent completion. |
| [Finding](#finding) | [Fixed lifts](../../claims/Yin_C_G0933_v64.md#canonical) | Both union bounds, full covering versus a single target and unrestricted collisions. |
| [Finding](#finding) | [Degree and lift tests](../../claims/Yin_C_G0933_v64.md#examples) | Actual degrees, limiting measure, mesh and size, quadratic powers, congruences, norm and same-pair restriction. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v64.md#records) | Reduction, fixed parameters, conditional supply, exact negation and canonical limitation. |
| [Finding](#finding) | [Source uses](../../claims/Yin_C_G0933_v64.md#inputs) | Proof inputs, earlier methods, adaptations and comparison with bounded generation. |
| [Finding](#finding) | [External input](../../claims/Yin_C_G0933_v64.md#jacobian) | Application through v53, field and local costs, specialization, quantifiers and verification limits. |
| [Finding](#finding) | [Comparison source](../../claims/Yin_C_G0933_v64.md#inputs) | [Tang and Zhang, TZ23, arXiv:2308.08867v3](https://arxiv.org/pdf/2308.08867#page=2), Conjecture 1.1 and Theorem 1.3, pp. 2–3, only for the degree and ideal comparison, with the version identified in [the bibliography](../../literature/references.bib). |
| [Finding](#finding) | [v52 setting](../../claims/Yin_C_G0933_v52.md#statement) | Fixed lists of powers of units, for provenance only. |
| [Finding](#finding) | [v52 nonzero cost](../../claims/Yin_C_G0933_v52.md#nonzero) | Motivation from (3), with no transfer of the minimum formula to the mixed radix. |
| [Finding](#finding) | [v45 parameters](../../claims/Yin_C_G0933_v45.md#statement) | Original unit and distinction between its power scale and the present scale. |
| [Finding](#finding) | [v45 weights](../../claims/Yin_C_G0933_v45.md#weights) | Ideal log norm, radical and integer orders. |
| [Finding](#finding) | [v45 norms](../../claims/Yin_C_G0933_v45.md#proof) | Principal ideals, embedding multiplicities, extension and degree formula. |
| [Finding](#finding) | [v45 determinant](../../claims/Yin_C_G0933_v45.md#field) | One-generator part of (5), including the power order index. |
| [Finding](#finding) | [v45 quotient](../../claims/Yin_C_G0933_v45.md#index) | Index of an integer multiple of the power order and distinction from contraction. |
| [Finding](#finding) | [v45 return](../../claims/Yin_C_G0933_v45.md#records) | Earlier proposed supply only as motivation. |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Adoption of the ideal and determinant arguments with R1978. |
| [Finding](#finding) | [v53 estimate](../../claims/Yin_C_G0933_v53.md#statement) | Only the minimum form of (1) with fixed summand count, scale, projective height and common divisor. |
| [Finding](#finding) | [v53 argument](../../claims/Yin_C_G0933_v53.md#proof) | Independence over the algebraic constants and passage to the general case. |
| [Finding](#finding) | [v53 duality](../../claims/Yin_C_G0933_v53.md#lattices) | Omission at minimum order, dual ideals and both indices in (6)–(7). |
| [Finding](#finding) | [v53 minima](../../claims/Yin_C_G0933_v53.md#minima) | Weighted embeddings, opposite main terms in the log covolumes and complementary minima in (8)–(9). |
| [Finding](#finding) | [v53 transition](../../claims/Yin_C_G0933_v53.md#transition) | Pairing across levels, proper subspace and projective height of the maximal minors in (10). |
| [Finding](#finding) | [v53 charts](../../claims/Yin_C_G0933_v53.md#jacobian) | Evaluation laws, spanning, changes of chart, fixed Jacobians and (11)–(12). |
| [Finding](#finding) | [v53 prime step](../../claims/Yin_C_G0933_v53.md#relaxation) | Tolerance ratios, both pivot cases, single penalty and product formula through (16). |
| [Finding](#finding) | [v53 sublists](../../claims/Yin_C_G0933_v53.md#reduction) | Common minimum, bounded rescaling, singleton and excess comparison in (17)–(18). |
| [Finding](#finding) | [v53 prescribed index](../../claims/Yin_C_G0933_v53.md#subsum) | Basis exchange and sequential uniformity giving the minimum in (1). |
| [Finding](#finding) | [v53 quadratic unit](../../claims/Yin_C_G0933_v53.md#sharpness) | Identification of the root and its conjugate only. |
| [Finding](#finding) | [v53 inputs](../../claims/Yin_C_G0933_v53.md#inputs) | Source boundaries and distinct role of (J). |
| [Finding](#finding) | [v53 selection](../../claims/Yin_C_G0933_v53.md#decision-fixed-sum-truncation) | Fixed-sum result and R1994 at this version. |
| [Finding](#finding) | [v50 volumes](../../claims/Yin_C_G0933_v50.md#volumes) | Real dimension and Euclidean block upper estimate behind v53 (9). |
| [Finding](#finding) | [v50 pairing](../../claims/Yin_C_G0933_v50.md#pairing) | Complementary dimension and summation argument only. |
| [Finding](#finding) | [v50 selection](../../claims/Yin_C_G0933_v50.md#decision-four-entries-and-complementary-spaces) | Adopted volume and pairing arguments with R1987. |
| [Finding](#finding) | [v51 contractions](../../claims/Yin_C_G0933_v51.md#joint) | Ultraproduct, chart field and contracted differentials in (3). |
| [Finding](#finding) | [v51 field](../../claims/Yin_C_G0933_v51.md#proof) | Cofinite extension, representatives, height, spanning and chart invariance. |
| [Finding](#finding) | [Differential source](../../claims/Yin_C_G0933_v51.md#proof) | [The26b, §10.131](https://stacks.math.columbia.edu/tag/00RM) through Definition 10.131.2 and Lemma 10.131.3 on the differential presentation. |
| [Finding](#finding) | [v51 specialization](../../claims/Yin_C_G0933_v51.md#charts) | Fixed functions, nonzero tests and local coefficients after specialization in (5)–(6). |
| [Finding](#finding) | [v51 pivots](../../claims/Yin_C_G0933_v51.md#local) | Determinant ratio (7) only, with the extra order checked in v53. |
| [Finding](#finding) | [v51 summation](../../claims/Yin_C_G0933_v51.md#sum) | Product formula and the zero-dimensional case. |
| [Finding](#finding) | [Vanishing differentials](../../claims/Yin_C_G0933_v51.md#sum) | [The26b, Lemma 10.158.1](https://stacks.math.columbia.edu/tag/031U) for the finitely generated chart field, also used in v53. |
| [Finding](#finding) | [v51 selection](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Adopted chart method with R1990. |
| [Finding](#finding) | [C929 v2 setting](../../claims/Yin_C_G0929_v2.md#statement) | Original conjugate list and measure. |
| [Finding](#finding) | [Power convention](../../claims/Yin_C_G0929_v2.md#powered-coefficients) | Power one has the original minimal polynomial. |
| [Finding](#finding) | [Circle bound](../../claims/Yin_C_G0929_v2.md#height) | Finite estimate (1) at degree \(d\) with \(k=\lceil\sqrt d\rceil\). |
| [Finding](#finding) | [C929 v2 selection](../../claims/Yin_C_G0929_v2.md#decision-complete-resultant-triples) | Only the coefficient bound and its coverage by R1688. |
| [Finding](#finding) | [C345 v73 estimate](../../claims/Yin_C_G0345_v73.md#statement) | Separable monic integral polynomial and allowed multiplicity. |
| [Finding](#finding) | [Confluent determinant](../../claims/Yin_C_G0345_v73.md#determinant) | Discriminant lower bound, normalized derivative rows and binomial costs. |
| [Finding](#finding) | [C345 v73 selection](../../claims/Yin_C_G0345_v73.md#decision-endpoint-height-discriminants-reviewed) | Finite bound with R562 v73. |
| [Finding](#finding) | [v61 data](../../claims/Yin_C_G0933_v61.md#statement) | Power order and full coefficient observation. |
| [Finding](#finding) | [v61 modulus](../../claims/Yin_C_G0933_v61.md#laws) | Principal ideal convention, distinguished from the cardinality notation in v64. |
| [Finding](#finding) | [v61 orthogonality](../../claims/Yin_C_G0933_v61.md#fourier) | Character inversion in (7) only. |
| [Finding](#finding) | [v61 lift](../../claims/Yin_C_G0933_v61.md#defects) | Pairing and quotient polynomial in (11)–(12), adapted directly for the rational modulus. |
| [Finding](#finding) | [v61 selection](../../claims/Yin_C_G0933_v61.md#decision-carry-chain-and-two-sign-tests) | Scope of the character calculations and R2001. |
| [Finding](#finding) | [C901 v400 setting](../../claims/Yin_C_G0901_v400.md#statement) | Coordinate order context, excluding the Smith bounds from the present premises. |
| [Finding](#finding) | [Top coefficient](../../claims/Yin_C_G0901_v400.md#coordinate) | Unimodularity on a monogenic order. |
| [Finding](#finding) | [C901 v400 selection](../../claims/Yin_C_G0901_v400.md#decision-full-coordinate-trace-profile) | Coordinate pairing and R562 v1517. |
| [Finding](#finding) | [C162 v3 family](../../claims/Yin_C_G0162_v3.md#statement) | Unbounded degrees, coefficient height one, irreducibility and measure limit only. |
| [Finding](#finding) | [Polynomial and degree](../../claims/Yin_C_G0162_v3.md#choice) | Both multiples of six, the formula (3) and residue-degree exclusion at two. |
| [Finding](#finding) | [Salem quotient](../../claims/Yin_C_G0162_v3.md#salem) | Exterior root, torsion exclusion and irreducibility of the entire displayed polynomial. |
| [Finding](#finding) | [Degree selection](../../claims/Yin_C_G0162_v3.md#adaptive-return) | Choice between \(d_0\) and \(2d_0\) preserving the divisibilities. |
| [Finding](#finding) | [C162 v3 selection](../../claims/Yin_C_G0162_v3.md#decision-adaptive-returns-reviewed) | Family and degree assertions covered by R387 v4. |
| [Finding](#finding) | [v35 records](../../claims/Yin_C_G0933_v35.md#records) | All integer competitors, attainment, (9), reciprocity, degree preservation and shrinking sequence. |
| [Finding](#finding) | [v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Record reduction with R1890, excluding the code proposal. |
| [Finding](#finding) | [C231 v1 norm statement](../../claims/Yin_C_G0231_v1.md#statement) | Part D for a degree-lowering positive exponent. |
| [Finding](#finding) | [C231 retained proof](../../claims/Yin_C_G0231_v1.md#argument) | Location of the norm argument covered by R515. |
| [Finding](#finding) | [Norm calculation](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), embedding multiplicities and possible equality in total measure. |
| [Finding](#finding) | [C231 selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Norm argument and actual self-review. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Original degree and scope of the perturbation theorem. |
| [Finding](#finding) | [Reciprocal directions](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and injectivity of the full multiplication column, independent of any hypothesis on powers. |
| [Finding](#finding) | [Compressed data](../../claims/Yin_C_G0910_v16.md#filters) | Limits of the deficient-rank test. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation comparison covered by R1668. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent v45 check of orders, heights, determinant and index. |
| [Finding](#finding) | [R1994](Yin_R_G1994_v1.md#finding) | Independent review of v53 including the minimum, uniformity, source interfaces and limits on (J). |
| [Finding](#finding) | [R1987](Yin_R_G1987_v1.md#finding) | Independent v50 coverage of (6) and complementary pairing in (7). |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent v51 coverage of the chart method, differential sources and specialization. |
| [Finding](#finding) | [R1688](Yin_R_G1688_v1.md#finding) | Independent C929 v2 check of (1) including the reduction to the finite determinant estimate. |
| [Finding](#finding) | [R562 v73](Yin_R_G0562_v73.md#endpoint-height-review) | Independent finite determinant and row estimates in C345 v73. |
| [Finding](#finding) | [R2001](Yin_R_G2001_v1.md#finding) | Independent v61 coverage of orthogonality, parameter lifts and quotient coefficients. |
| [Finding](#finding) | [R562 v1517](Yin_R_G0562_v1517.md#finding) | Independent C901 v400 verification of the top-coefficient pairing on the order. |
| [Finding](#finding) | [R387 v4](Yin_R_G0387_v4.md#salem-local-review) | Independent C162 v3 verification of both degrees, coefficients, roots, irreducibility and measure. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage and bindings for v35 (9). |
| [Finding](#finding) | [R1890 record argument](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment, descent and all-power preservation only. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 v1 norm calculation, also checked directly here. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent check of the C910 v16 observation space and limits. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Printed pp. 322–323, total measure, absolute height, extension and Kronecker convention. |
| [Finding](#finding) | [BGH21-U001](../literature/BGH21/Yin_U001.md#normalization) | Version 5, §2, p. 4, integer orders, residue degrees and absolute prime norms. |
| [Finding](#finding) | [The26b-U001](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for the full degree sum in finite separable extensions, ramification included. |
| [Finding](#finding) | [Hen02-U001](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3, preprint p. 2, upper product estimate for a full real lattice and Euclidean ball. |
| [Finding](#finding) | [Smy71-U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Scope of the recorded inspection of printed pp. 169–175. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for the minimal polynomial of an algebraic unit other than one. |
| [Finding](#finding) | [Smyth limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Applicability to the strict records after the unit reduction. |
| [Finding](#finding) | [Sha23-U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44, p. 83, strict disk comparison counting multiplicities. |
| [Finding](#finding) | [Hir06-U001](../literature/Hir06/Yin_U001.md#hir06-u001) | Salem–Boyd attribution and exterior-root comparison, with the particular polynomial checked in C162 v3. |
| [Finding](#finding) | [Sut21c principal norms](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 for principal ideals and multiplicativity. |
| [Finding](#finding) | [Sut21c prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Corollary 6.8, Theorem 6.10 and Corollary 6.11 for indices, prime norms and extension. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, original p. 257, determinant bound applied to the transposed embedding matrix. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and identification of the declaration and solution. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Unit at the R1994 digest, limited to the following source uses. |
| [Finding](#finding) | [Field conventions](../literature/Ope26u/Yin_U001.md#equal-field) | Identity extension and normalized discriminant only. |
| [Finding](#finding) | [Height conventions](../literature/Ope26u/Yin_U001.md#normalization) | Embedding weights, ideal minimum and the single degree normalization in the recorded Mathlib conventions. |
| [Finding](#finding) | [Relative Jacobian estimate](../literature/Ope26u/Yin_U001.md#jacobian) | Equal-field (J), its hypotheses, fixed finite list and arbitrary place assignment. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Evaluation, height, rate, local absolute values and one prime step for a selected tuple. |
| [Finding](#finding) | [Evidence for (J)](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Direct use in the solution and limits of the external comparison. |
| [Finding](#finding) | [SharpHigherABC evidence](../literature/Ope26u/Yin_U001.md#evidence) | Scope of the recorded external checks and distinction between challenge and solution. |
| [Finding](#finding) | [Jacobian declaration](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, theorem type and explicit proof term at the accepted revision. |
| [Finding](#finding) | [Relative proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost, degree, evaluations, determinants and placement of the selector. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge for equal fields. |
| [Finding](#finding) | [Log discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, single division by the field degree. |
| [Finding](#finding) | [Evaluation and penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four eventual identities, local step and all-unit test. |
| [Finding](#finding) | [Logarithmic differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, inverse factor and recovery for nonzero entries. |
| [Finding](#finding) | [Affine height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47, adjoining one and normalization over the generated field. |
| [Finding](#finding) | [Place data](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, absolute values, degrees and weights. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, direct invocation of the relative Jacobian theorem. |
| [Finding](#finding) | [Sut26 edition](../literature/Sut26/readme.md#edition) | Identification of the retained external verification evidence. |
| [Finding](#finding) | [Compared theorem](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Only the final theorem selected, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–17 and 39–41, reported kernel acceptances and exit status. |
| [Finding](#finding) | [Comparator log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, challenge warning, package warnings, separate exports and exit status. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive reduction, total logarithm and scope of a resolution. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adoption of the common objective. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and both alternatives, without a completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 directions on full observations, nonzero returns and fixed arity, for scope only. |
