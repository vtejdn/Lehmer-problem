---
author: Yin
---

# Prime orders in a sum of a fixed number of terms in C933 v53

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T22:39 UTC I found the full [statement and argument of C933 v53](../../claims/Yin_C_G0933_v53.md#statement) supported, including (1)–(18), the uniformity in \(D\mid G\), both strengthenings and the sharpness assertions.
I accept (J) at the external statement and applicability scope specified below.
I found no unresolved mathematical or source obligation for this use.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed input and digest, Task and allocation scope, source authorization and requested review questions.
Before inspection I verified working SHA-256 `14BECD9E553A4EF18ACE791E33ABC36D7CE59DDB38AC24B1CD23628A6C024144`.
This finding covers the 35,125 bytes through line 566 before any decision append.
I read the applicable rules and Task materials, then the candidate with its own provenance and citations, the needed mathematical arguments and the source statements and definitions.
I formed my first findings before consulting the earlier project verdicts.
I then compared the selected dependency decisions, findings, bindings and verification evidence.
There was no `mathematics/erratum.md` at inspection.
I make no Claim or Task decision.

### Heights, indices and archimedean errors

The finite part of the projective height is \(-L(G)\) since adjoining the sum preserves the generated ideal.
Factoring out \(|\sigma g|\) in each infinite maximum gives \(P+L(g)-L(G)\).
The affine height condition suffices since \(\mathcal H\le\log N+\sum_{i=1}^N h(x_i)\).
Multiplying the tuple by one scalar shifts all orders and the order of its generated fractional ideal equally.
Thus the \(G\)-relative conclusions survive any common denominator clearing in the specified field.

At a prime the orders required in (6) have minimum \(a\).
Deleting any minimizing form leaves a unimodular system whose signed sum recovers that form with the required order.
This identifies the localized integral dual by inverse ideals, also for ties.
The finite membership conditions localize by clearing denominators outside the prime.
A row belonging locally everywhere has multiplier ideal contained in no maximal ideal, giving global membership.
The pairing takes values in \(O\) without a trace dual.

The coordinate ideals already sum to \(G\).
The extra sum condition contributes \([G:B_0]=\mathrm N B_0/\mathrm N G\).
For rows, a diagonal multiple already in the coordinate dual requires its scalar to lie in all \(B_i^{-1}\), hence in \(G^{-1}\) when restricted to \(B_0^{-1}\).
The enlargement contributes \([B_0^{-1}:G^{-1}]=\mathrm N B_0/\mathrm N G\) as well.
Each coordinate contributes \(\mathrm N B_i\) to its respective index.
This gives normalized log index \(N L(G)+\sum_j E_t^G(x_j)\) on both sides, with opposite signs in the covolumes.

Omitting a largest modulus costs at most \(N\) in (8), including ties.
The row coordinates \(w A_v^{-1}\) give the stated representation with zero omitted coefficient.
The complex coordinate change with the two factors \(\sqrt2\) has determinant of modulus one on the conjugate rows.
Each complex weight contributes twice to the log determinant.
Consequently the normalized log covolumes are \(N\delta_K/2\pm(M_t-W)\).
Subtracting the mean log maximum from \(\sum_j L(x_j)\) gives \(W\), so
\[
 M_t-W=\mathcal H-\sum_{j=0}^N T_t^G(x_j).
\]
This cancellation requires no upper bound on \(L(G)\).

The real transformations are invertible and the transformed Euclidean length dominates each local norm.
Among \((i-1)d+1\) real independent lattice vectors there must be \(i\) independent over \(K\).
Averaging each block of \(d\) Euclidean log minima and using the cube of side \(2/\sqrt{Nd}\) in Minkowski's bound gives errors above \(\pm(M_t-W)\) of at most
\[
 A=\tfrac N2(\delta_K+\log(Nd)).
\]
A nonzero integral pairing exists for dimensions summing to \(N+1\).
The inverse transformations cancel in that pairing, giving a lower bound \(-\log N\) for each complementary sum by the absolute norm.
Its upper bound is therefore \(2A+(N-1)\log N\), and the column sum is at least \(M_t-W-A-N\log N\).
Since \(u>0\) is fixed, \(1+\log d+\delta_K=o(H)\).
These estimates prove (9) independently of the size of any common multiplier.

### The two levels and the determinant

Failure of (10) implies \(r_{k+1}(t+1)\ge\eta H\) on a member of the ultrafilter for some fixed \(\eta>0\).
The complementary minimum is \(p=p_{N-k}(t+1)\), so (9) and the upper bound on \(r=r_k(t)\) give \(r+p\le-\eta H+o_{\mathcal U}(H)\).
Inclusion of the column lattices makes the cross pairings integral.
Their moduli are eventually less than one at every embedding, forcing zero and identifying the annihilator by dimension.
The norm-one column \(x\) must belong to \(Z\) by the same gap.
For each chosen column the finite contribution is at most \(-L(G)\), hence \(h([c])\le\mathcal H+r+\log N\).
Expansion of minors adds at most \(\log(k!)\) to the sum of column heights and nothing at finite places.

An ordinary pivot minor can be fixed on a member by finite choice.
Ratios with this minor have height at most \(h([Z])\) by projective restriction.
Field operations on any fixed rational expression thus give the individual height bounds in (J), since the denominator stays nonzero on a member.
Representatives satisfy each evaluation law eventually.
The field \(F\) is the fraction field of a finitely generated rational algebra.
If \(m=0\), finite separability puts \(F\) inside \(C\), contradicting independence because the proper space \(Z\) defined over \(F\) contains \(x\).

In the ordinary chart the pivot rows are constant, and restriction to the complementary coordinates identifies the annihilator with the full row space on those coordinates.
The two restricted bases therefore recover all nonpivot differentials from the contractions over \(\mathscr K\).
These differentials generate, so \(1\le m\le k(N-k)\).
For a different pivot basis \(Q^I S\), \(wQ^I=0\) kills the term involving \(\mathrm dS\), and \(S^{-1}\) on the coordinate column cancels \(S\).
Thus the determinant of the selected contractions is one global \(\mathcal D_l\in K_l^\times\) eventually, even when pivots move with the index and place.
The functions and their logarithmic Jacobians lie in \(F\) even though the class of \(\mathcal D_l\) may lie outside \(F\).

All candidate minors, chart entries, nonzero row quotients, differential coordinates and zero or nonzero determinant tests involve a fixed finite collection of identities.
They specialize simultaneously before choosing local presentations.
The ordinary chart generators give a nonempty list of nonsingular logarithmic tuples.
Local coefficients in (11) enter by linearity after specialization.
No derivative of a moving choice is needed.
Multilinearity in the specialized rows leaves only products of coefficients times \(J_\tau(l)\), since the excluded singular tuples still have zero determinant.

Replacing pivot row \(i\) by \(\ell_j Q\) multiplies the determinant by \(G_{ji}\), with zero allowed for a repeated row.
Comparison of the tolerance products gives \(q_{v,j}/q_{v,i}\) in (13).
At infinity the omitted form in (8) need not be omitted in this new pivot set.
The bounds on all forms and the row representation still give \(N e^{r+p}\) per coefficient.
There are at most \((k(N+1))^m\) terms in the multilinear expansion there, so the additive error beyond \(m(r+p)\) is at most \(m\log(Nk(N+1))\).
The infinite weights sum to one.

At a finite prime the common orders \(a,-a\) cancel in (14).
A pivot with \(d_i>0\) contributes \(d_i-d'_i=1\) even for a pole of \(G_{ji}\).
For the remaining pivots the least order of a nonzero row entry is \(\nu(Y)\ge d'_j\).
If there are no such pivots or all their entries in the row vanish, this part contributes nothing.
Writing \(G_{ji}=Yq_i\) gives (15), with orders at least \(\nu(q_i)\ge0\) on the quotient coefficients.
For \(d_j>0\) both \(\ell_j(c)\) and each removed positive-pivot product have order at least \(a+d'_j+1\), so \(\nu(\lambda_j C_j)\ge1\).
For \(d_j=0\) the sum over zero-order pivots gives \(\nu(\lambda_j C_j)\ge\nu(Y)\).
Thus each nonunit function in a surviving term has a coefficient gaining at least one order, and all other coefficients are integral.
The single penalty of its tuple is covered before taking the ultrametric maximum.

Only finitely many places contribute at each index.
The product formula applies to the unchanged determinant, while (12) applies to the maximizing choices of logarithmic tuples.
This gives \(0\le(\varepsilon-m\eta)H+o_{\mathcal U}(H)+O_N(1)\), impossible for fixed \(0<\varepsilon<m\eta\).
Starting with \(r_1(0)\le0\), the \(N-1\) transitions bound all final minima from above.
Equation (9) yields (3) and hence (16) under independence.

### Reduction, quantifiers and examples

A basis of summands expresses \(g\) on a nonempty independent support.
When all coefficients are one, replacing the full common order of this sublist by the order of \(D\) leaves a minimum residual order \(c\).
The left side of (17) costs at most an extra \(\min(c,q)\) since \(c+q-\max(c,q)=\min(c,q)\).
One index attaining \(c\) supplies this much extra truncation on the right, and the other changes are nonnegative.
This includes a singleton, where (16) with \(q=0\) is immediate.

Each algebraic coefficient is fixed on a member of the ultrafilter because a fixed polynomial has finitely many roots in \(\overline{\mathbb Q}\).
The common integer \(b_0\) then makes all multipliers integral and preserves membership in \(D\).
Projection and scaling change the height upper bound by \(O(1)\).
For \(P_I\) the common \(b_0\) cancels, and the two directions of comparison cost at most the sums of the heights of the \(\theta_i\) and their inverses.
The order increments have bounded total normalized weight by extension of principal ideals.
Minima, maxima and positive parts in (17) therefore cost \(O(1)\) uniformly in \(D\), including when the original coefficients have denominators.

For \(j\in I\), the larger cutoff \(\max(s,n_{\mathfrak p}^D(x_j))\) in (18) leaves at least the difference of the two excesses prime by prime.
One such index proves (1) with the maximum.
In the absence of a vanishing proper subsum, a basis component missing the support of \(g\) would give exactly such a subsum.
On a shortest path the second vertex initially has zero coefficient in \(g\).
The exchange makes it nonzero and keeps \(x_j\).
A witness for a later edge involving the eliminated vertex would shorten the path, so all later witnesses retain their expansions.
This proves termination and allows every prescribed \(j\).
There are only finitely many indices, giving the minimum simultaneously.
For \(D=G\) a term of residual order zero at each prime recovers the full excess of \(g\) in the sum of (18).
At each embedding the singleton maxima similarly cover \(P\), giving (2).

Escape excludes every dependence over \(C\) by the fixed representatives, giving the factor one.
A failure by a fixed positive multiple of \(H\), even with different divisors at different indices, persists on a subsequence and hence along a nonprincipal ultrafilter there.
This proves sequential uniformity without uniform bounds on the algebraic coefficients across ultrafilters.
Summing the input excesses instead of taking their maximum gives the first bound of (4).
For \(A\mid gO\), the local excess over the radical allowance is bounded by the excess of \(g\) with \(D=O\).
The inequality \(b\le N(b-s)\) for \(b\ge N\) proves (5) with full multiplicities.
The same comparison and \(T_s^G(x_i)\le sR_K(x_i O G^{-1})\) give the relative variant under (2).

In the quadratic example the binomial coefficients have bounded log norms and \(x_1=1\).
The two embeddings give the stated height bound and \(L(1-U)=H+\log(1-U^{-1})\).
A fixed nonzero linear form gives a nonzero polynomial in \(U\) since all binomial coefficients are nonzero and the exponents are distinct.
Only finitely many of the distinct values \(U=\alpha^n\) can be its roots.
Since \(sb-(s-1)\ge b\) for \(b\ge1\), the lower cutoff fails by order \(H\), including \(s=1\).
Applying (1) at \(s\) gives \(L(1-U)-R_K(1-U)=o(H)\).
Primes of order at least two in \(1-U\) have weight at most that difference.
Thus order exactly \(s\) in \(g\) has weight \(H+o(H)\), and \(L(g)/R_K(g)\to s\) with bounded input norms.
For \(1,-1,2^n\) the excess above two grows as \((n-2)\log 2\) while the minimum version allows only \(2\log 2+o(n)\).
This failure concerns the strengthening without its subsum hypothesis.

### Sources and limits

I checked [Ope26u-U001 (J)](../literature/Ope26u/Yin_U001.md#jacobian) against the retained declaration and defining interfaces at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
The unit digest is `62406C8761A07EA0C2B0E012BA5BBECFB3C901C6E57BFDAB0FA4BE84C778399B`.
Taking both number fields equal to \(K_l\) gives relative degree one and zero relative charge.
The constant rate \(u\) satisfies the source condition for every fixed function \(C_0\) because \(C_0(u)d^u(1+\delta_K)=o(H)\).
There is no absolute degree cap.
Affine height adjoins one, with extension multiplicities and the sum of relative \(ef\) cancelling the degree change.
At a prime above \(p_0\) the absolute value is \(p_0^{-\nu/e_v}\) and \(w_v=e_v f_v/d\), giving \(w_v s_v=\log\mathrm N\mathfrak p/d\).
At infinity multiplicities are one or two.
For a fixed finite list and each fixed positive error, the eventual assertion covers every place assignment, precisely as required in (12).

The solution invokes `relativeJacobianBound` directly.
The external comparison names `sharp_higher_abc` alone.
The retained logs record successful solution checks and distinguish the challenge placeholder, package warnings and separate exports.
The report distinguishes successful module replays from a bundled reader unable to handle the export.
These checks provide no separate comparison with an independent specification of (J).
I performed no Lean replay or audit of the transitive proof.

The pre-assessment texts of C933 v45, v50 and v51 match the digests in R1978, R1987 and R1990 respectively.
I used those findings only for the ideal conventions, the embedding and pairing arguments and the preceding chart construction with (J).
I checked the new lattices, weights, two levels and quotient terms directly.
The comparison texts of C933 v48 and C910 v16 likewise match R1988 and R1668.
The former concerns a special three-term classification.
The latter defines the reciprocal directions on which the last multiplication column has rank \(g\) at degree \(2g\), since it records every nonleading coefficient up to sign.
Prime orders use the full ring of integers even when the marked power order is smaller.

I found the source identifications sufficient at the scopes below.
I checked the cited ideal, minima and differential statements and the attribution to Bruhn and Wollan, without auditing their general proofs.
Every summand and the sum occur with nonzero coefficient in the displayed dependence, so every element belongs to a circuit.
The finite exchange proof stands on its own.
The estimates are for fixed \(N\).
They supply no nonzero returns with the required divisibility on shrinking records.
Failure of such a supply mechanism would leave both alternatives of the unrestricted Lehmer problem undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v53 theorem](../../claims/Yin_C_G0933_v53.md#statement) | Field cost, nonzero terms and sum, height, common ideals, (1)–(3), both extra hypotheses, uniformity and scalar invariance. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0933_v53.md#provenance) | Earlier contraction method and comparison with v48, excluding independent verification of development history. |
| [Finding](#finding) | [Orders and divisors](../../claims/Yin_C_G0933_v53.md#consequences) | Both parts of (4), full multiplicities in (5) and the relative radical consequence. |
| [Finding](#finding) | [Whole argument](../../claims/Yin_C_G0933_v53.md#proof) | The chain (6)–(18), the ultraproduct constants and the passage from independence to arbitrary terms. |
| [Finding](#finding) | [Integral dual](../../claims/Yin_C_G0933_v53.md#lattices) | All conditions of (6), localization, global membership, the two quotients and (7). |
| [Finding](#finding) | [Archimedean norms](../../claims/Yin_C_G0933_v53.md#minima) | Omitted form, both transformations, (8)–(9), index signs, block means and complementary bounds. |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_G0933_v53.md#transition) | Indices in (10), inclusion, annihilator, containment of \(x\) and projective minor heights. |
| [Finding](#finding) | [Moving charts](../../claims/Yin_C_G0933_v53.md#jacobian) | Field, evaluation, positive differential dimension, spanning, specialization, (11) and selection in (12). |
| [Finding](#finding) | [Local determinant](../../claims/Yin_C_G0933_v53.md#relaxation) | (13)–(16), pivot replacement, poles, pivots with \(d_i=0\), row quotients, prime penalty, archimedean count and iteration. |
| [Finding](#finding) | [Sublist](../../claims/Yin_C_G0933_v53.md#reduction) | (17)–(18), singleton, arbitrary \(D\), rescaling at all places and the maximum in (1). |
| [Finding](#finding) | [Prescribed summand](../../claims/Yin_C_G0933_v53.md#subsum) | Exchange path, simultaneous minimum, sum of singleton estimates, escape and subsequence argument. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0933_v53.md#sharpness) | Both examples, escape, order exactly \(s\), cutoff, radical coefficient and failed unrestricted minimum. |
| [Finding](#finding) | [Dependencies and scope](../../claims/Yin_C_G0933_v53.md#inputs) | Use of (J), earlier methods, arithmetic observation and limits on applications to G0001. |
| [Finding](#finding) | [Vanishing differentials](../../claims/Yin_C_G0933_v53.md#jacobian) | [The26b, Lemma 10.158.1](https://stacks.math.columbia.edu/tag/031U) for finite generation and \(\Omega_{F/\mathbb Q}=0\). |
| [Finding](#finding) | [Common circuit](../../claims/Yin_C_G0933_v53.md#subsum) | [BW12, §3, Lemma 7, p. 5](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.081/Henning/InfMatConn.pdf#page=5) for attribution in the finite vector case. |
| [Finding](#finding) | [Direct sum](../../claims/Yin_C_G0933_v53.md#subsum) | [BW12, Lemma 11, p. 6](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.081/Henning/InfMatConn.pdf#page=6) for the comparison with connected components. |
| [Finding](#finding) | [v45 weights](../../claims/Yin_C_G0933_v45.md#weights) | Normalization of \(L\) and the radical, counting prime ideals separately. |
| [Finding](#finding) | [v45 norm formulas](../../claims/Yin_C_G0933_v45.md#proof) | Absolute principal norm, generated ideal, index and extension conventions. |
| [Finding](#finding) | [Real embedding](../../claims/Yin_C_G0933_v45.md#field) | Only the discriminant determinant and real coordinates at a complex pair in (5). |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selected ideal conventions and R1978. |
| [Finding](#finding) | [v50 minima](../../claims/Yin_C_G0933_v50.md#dual) | Independence over \(K\) and distinction from the earlier pairing modulo an ideal. |
| [Finding](#finding) | [v50 embedding](../../claims/Yin_C_G0933_v50.md#proof) | Embedding and normalization used in (6)–(7), with the present field cost assumed directly. |
| [Finding](#finding) | [v50 volumes](../../claims/Yin_C_G0933_v50.md#volumes) | Restriction of scalars and block upper bound in (6). |
| [Finding](#finding) | [v50 pairing](../../claims/Yin_C_G0933_v50.md#pairing) | Complementary dimensions, norm lower bound and summation in (7). |
| [Finding](#finding) | [v50 selection](../../claims/Yin_C_G0933_v50.md#decision-four-entries-and-complementary-spaces) | Selection of the two arguments and R1987. |
| [Finding](#finding) | [v51 setting](../../claims/Yin_C_G0933_v51.md#statement) | Base field, scale, bilinear annihilator, Plücker height and earlier local norm assumptions. |
| [Finding](#finding) | [v51 joint estimate](../../claims/Yin_C_G0933_v51.md#joint) | Ultraproduct, chart field and differential contractions in (3), without importing a bound at exceptional primes. |
| [Finding](#finding) | [v51 field](../../claims/Yin_C_G0933_v51.md#proof) | Representative evaluations, height bounds, generation, spanning and chart invariance. |
| [Finding](#finding) | [Ultrafilter](../../claims/Yin_C_G0933_v51.md#proof) | [Tao07, Proof 1](https://terrytao.wordpress.com/2007/06/25/ultrafilters-nonstandard-analysis-and-epsilon-management/comment-page-1/) through the cofinite extension argument and its check in R1990. |
| [Finding](#finding) | [Differential rules](../../claims/Yin_C_G0933_v51.md#proof) | [The26b, §10.131](https://stacks.math.columbia.edu/tag/00RM) through Definition 10.131.2 and Lemma 10.131.3 on generators, relations and the universal derivation. |
| [Finding](#finding) | [v51 specialization](../../claims/Yin_C_G0933_v51.md#charts) | (5)–(6), local presentations after evaluation, fixed Jacobians and the global determinant. |
| [Finding](#finding) | [v51 pivot estimate](../../claims/Yin_C_G0933_v51.md#local) | Row replacement in (7) and the determinant expansion, with the two-level prime estimate checked in v53. |
| [Finding](#finding) | [v51 global comparison](../../claims/Yin_C_G0933_v51.md#sum) | Product formula, infinite weights and finite separability in dimension zero. |
| [Finding](#finding) | [v51 selection](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Selected chart argument and independent evidence in R1990. |
| [Finding](#finding) | [v48 comparison](../../claims/Yin_C_G0933_v48.md#statement) | Special power hypotheses and the order-two classification in (2) only. |
| [Finding](#finding) | [v48 selection](../../claims/Yin_C_G0933_v48.md#decision-prime-orders-of-three-terms) | Identification of the comparison result and R1988. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Monic reciprocal setting at degree \(2g\). |
| [Finding](#finding) | [Reciprocal directions](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rank of the observation on the perturbation space. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the rank restriction and R1668. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent v45 coverage of the ideal, height, index and embedding conventions. |
| [Finding](#finding) | [R1987](Yin_R_G1987_v1.md#finding) | Independent v50 coverage of the original volume and complementary pairing estimates. |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent v51 coverage of (J), ultrafilter, contractions, specialization, ordinary prime estimate and source limits. |
| [Finding](#finding) | [R1988](Yin_R_G1988_v1.md#finding) | Independent identification and scope of v48 (2) for comparison only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent v16 coverage of the full-rank observation criterion. |
| [Finding](#finding) | [Orders](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders, absolute norms and local normalization with ramification. |
| [Finding](#finding) | [Local degree sum](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for all extensions of a discrete valuation in finite separable number fields. |
| [Finding](#finding) | [Minkowski bound](../literature/Hen02/Yin_U001.md#minima) | Full Euclidean lattice and cube estimate in dimension \(Nd\). |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and identification of the declaration, proposition and pins. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Rolling source unit at the digest above, limited to the following uses. |
| [Finding](#finding) | [Projective height](../literature/Ope26u/Yin_U001.md#normalization) | Embedding multiplicities and finite contribution of the generated ideal in (2), divided once by the field degree. |
| [Finding](#finding) | [Field terms](../literature/Ope26u/Yin_U001.md#equal-field) | Normalized discriminant and zero relative ramification for the identity extension. |
| [Finding](#finding) | [Relative Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | Full (J) including the fixed finite list, evaluation heights, negligible cost and arbitrary place assignment. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Rate, essential finite type, evaluation laws, absolute values, degrees and one charge per selected tuple. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Statement and direct use, including absence of a separate challenge comparison for (J). |
| [Finding](#finding) | [Evidence for Theorem B](../literature/Ope26u/Yin_U001.md#evidence) | Scope of the challenge, solution and external verification records. |
| [Finding](#finding) | [Mathlib edition](../literature/The26c/readme.md#edition) | Pinned revision of the tuple and number field height definitions. |
| [Finding](#finding) | [Sut26 edition](../literature/Sut26/readme.md#edition) | Identification of the 12 December 2026 verification report and retained logs. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 on principal norms and multiplicativity. |
| [Finding](#finding) | [Prime norms](../../literature/pdf/Sut21c.pdf#page=5) | Corollary 6.8, Theorem 6.10 and Corollary 6.11 for fractional indices, residue degrees and extension. |
| [Finding](#finding) | [Additive index](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12, pp. 7–8, for nested ideals in the full ring of integers. |
| [Finding](#finding) | [Absolute norms](../../literature/pdf/Sut21c.pdf#page=8) | Fractional ideal reduction and Remark 6.13 on positive generators. |
| [Finding](#finding) | [Successive minima](../../literature/pdf/Hen02--arxiv-v1.pdf#page=1) | Definition 1.1 in the preprint for full real lattices. |
| [Finding](#finding) | [Product bound](../../literature/pdf/Hen02--arxiv-v1.pdf#page=2) | Theorem 1.3 for the symmetric Euclidean ball with nonempty interior. |
| [Finding](#finding) | [Degree identity](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Remark 15.113.6, including ramified primes. |
| [Finding](#finding) | [Jacobian declaration](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 3–12, theorem and proof term invoking transfer from the rational bound. |
| [Finding](#finding) | [Relative proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, cost and quantifiers for the relative Jacobian estimate. |
| [Finding](#finding) | [Evaluation and penalty](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four eventual identities and the step charged for any nonunit. |
| [Finding](#finding) | [Logarithmic differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, inverse scaling and recovery of the ordinary differential. |
| [Finding](#finding) | [Field cost](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, degree power, base cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, logarithm of the absolute discriminant divided by degree. |
| [Finding](#finding) | [Evaluation height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47, adjoining one and computing in the generated subfield. |
| [Finding](#finding) | [Place conventions](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, absolute values and weights. |
| [Finding](#finding) | [Tuple height](../../literature/pdf/Ope26u/ProjectiveRadical.lean) | Lines 12–22, normalization and distinction from the penalty in (J). |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, invocation of the relative Jacobian declaration. |
| [Finding](#finding) | [Challenge](../../literature/pdf/Ope26u/SharpHigherABC-statement.lean) | Concluding inequality and placeholder, with byte comparison against the retained challenge. |
| [Finding](#finding) | [Lean version](../../literature/pdf/Ope26u/lean-toolchain) | Lean v4.34.1 as recorded. |
| [Finding](#finding) | [Mathlib pin](../../literature/pdf/Ope26u/lake-manifest.json) | Recorded revision d13f23b723b8a846827a245b89c10fc7d3f11612. |
| [Finding](#finding) | [Local maxima](../../literature/pdf/The26c/Basic.lean) | Lines 231–240 and 271–274, multiplicative and logarithmic heights. |
| [Finding](#finding) | [Number field convention](../../literature/pdf/The26c/NumberField.lean) | Lines 50–64, 126–133 and 197–201, infinite multiplicities and the finite part for nonzero tuples allowing zero entries. |
| [Finding](#finding) | [External report](../../literature/pdf/Sut26/index.html#SharpHigherABC) | Revision, module replay, solution identification and comparison results including the bundled reader limitation. |
| [Finding](#finding) | [Compared challenge](../../literature/pdf/Sut26/SharpHigherABC.lean) | Digest agreement with the retained Ope26u specification. |
| [Finding](#finding) | [Comparator scope](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Only the final theorem selected, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge evidence](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–17 and 39–41, reported kernel acceptances and exit status. |
| [Finding](#finding) | [Standalone evidence](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, challenge warning, package warnings, separate exports and exit status. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive reduction, total measure and completion criteria for scope comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both unrestricted alternatives, without completion review. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the common contract only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 arithmetic observation, rank increase and nonzero return requirement. |
