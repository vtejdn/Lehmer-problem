---
author: Yin
---

# Diagonal operators on two dyadic interpolation blocks in C933 v60

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T23:42 UTC I found the full [statement and argument of C933 v60](../../claims/Yin_C_G0933_v60.md#statement) supported at the stated scope.
This covers the finite equivalences, the eventual uniform conclusions (3), (5) and (6) under their respective hypotheses, the auxiliary results through (20), the examples and the supply quantifiers.
The selected-pair conclusions use the relative Jacobian inequality (J) as external mathematics at the depth specified below.
The operator classification through (3) is independent of that input.
I found no blocking mathematical defect.

Sheng Yin is the human record author.
I worked in a separate Codex context outside development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed locator, digest, Task and allocation limits, source authorization and questions for scrutiny.
Before inspection I verified working-file SHA-256 `4A5A8B0D65FD26179691D221D96397220AEC129ACC0BD9573ADAF53CE3C75CF1`.
I reviewed those 40,967 bytes through line 636 before any decision append.
I read the applicable rules and Task materials, then the candidate with its own provenance and citations, the necessary mathematical inputs and the source statements and conventions.
I formed my first findings before consulting prior project verdicts and then compared the relevant decisions, findings, relationships and bindings and completed the source checks.
I found no `mathematics/erratum.md` or applicable outstanding source objection.
This finding makes no Claim or Task decision.

### Finite test and the record hypotheses

The last column of the multiplication matrix gives the negatives of all nonleading coefficients.
On the reciprocal space of even degree it detects every free coefficient including the middle one, hence has rank \(d/2\).
The reductions used for the ideal retain less information, but the embeddings, exact evaluation and remainder at the original \(Q\) use the supplied characteristic-zero data.
Power-degree preservation gives \(K=\mathbb Q(\beta)\), the full conjugate list and \(h(\beta)=2\mu/d\).

The Frobenius congruence applies to the complete monic power polynomial even at repeated residue roots, so \((2,P)=(2,Q)\).
The \(Q\)-digits of degree below \(d\) are unique and additive by monic division.
At digit \(t<k\), the generators impose exactly divisibility by \(2^{k-t}\), and degree below \(b\) removes all higher digits.
This gives the first row of (1).
The \(b\) extra vectors have remainder parts in the first block, are multiples of \(Q^k\) and project to the standard basis on the second block, also at \(n=b\).
Subtracting them with the indicated coefficients proves generation for either additive target, including \(e=k\) when the tests are vacuous.
The first target maps into the second because \(Q(\beta)=0\).

The constant two and the coefficient bounds at measure at most two give attainment at every bounded degree.
A strict decrease below \(\ell\) excludes a larger content or leading modulus, a removable zero and a reducible minimizer by additivity.
The nonzero constant coefficient then has modulus one.
Smyth's strict threshold gives reciprocity eventually.
If \(E=\mathbb Q(\alpha^j)\) were proper, the common modulus over each embedding of \(E\) gives
\(m(P)=[E:\mathbb Q(\gamma)]m(\gamma)\) for \(\gamma=N_{K/E}\alpha\).
The resulting lower-degree unit has positive measure at most \(\mu\), contradicting strict descent even at equality.
Thus gap failure for the full integer domain supplies the required records, and such a sequence conversely violates the gap.

### The two uses of the median

The stabilizer acts freely since zero is absent.
It is finite of odd order \(g\) and consists of all \(g\)-th roots of unity.
The fibers of the \(g\)-th power map on \(Z\) are precisely its orbits.
Squaring permutes their images, so \(U\) is over the prime field and \(U(X^g)\) has just the simple roots in \(Z\).
Raising to \(p_0\) gives multiplicity \(p_0>M/2\).
At least half the distinct roots have multiplicity at least \(M\), giving \(\rho\ge B_0/(4D)\).

In C904 v48 the powered degree is \(d\) here.
I checked the complete digit blocks in the auxiliary lattice and the centered evaluation estimate, which leaves more good vectors than cosets.
Degree below \(d\) prevents a zero value for their nonzero difference.
The nullity modulo two of multiplication by the lifted substitution is the gcd degree, counting multiplicity.
The shifted determinant therefore has that many factors of two coefficientwise, and its Gauss valuation sums the truncated valuations, including exact zeros.
At auxiliary order \(r\) the resulting lower bound on the \(d\)-th root of the absolute norm is \(2^{r\rho}\).
The centered estimate gives the upper bound \(6\sqrt d\,2^{B_0r(r+1)/(2d)}\exp(s(d-1)\mu/d)\) in (4) there.
For \(x=\rho d/B_0\ge1\) the choice \(\lfloor x\rfloor\) is admissible and rounding adds \(\{x\}(1-\{x\})\) to \(x^2-x\).
For \(x<1\) the left side of that claim's (1) is nonpositive.
There is no full-overlap assumption.

Now \(\rho^2/B_0\ge B_0/(16D^2)\), \(s\le d/D\) and \(\rho\le1\) give (7).
Either \(D\mu\ge\ell/64\) or \(D\gg\sqrt{d/\log d}\).
In the latter range Voutier's \(2/\log^3(3d)\) lower bound for the total measure forces \(D\mu\to\infty\).
Thus \(1/\mu\ll D\) on the whole sequence and \(q<2d/D=o(d)\).

### Residue components and finite precision

All roots are units in the local splitting field.
The reductions of the roots of \(Q\) exhaust \(Z\) with the stated multiplicities.
Take a root reducing to \(z\) of residue degree \(h_z\) and let its individual local field have ramification index \(e_z\) and residue degree \(f_z\).
The corresponding local factor contributes \(e_z f_z/h_z\ge e_z\) roots over \(z\), by the residue Frobenius orbit and \(h_z\mid f_z\).
Simple-root lifting for \(X^{2^{h_z}-1}-1\) places the same lift in every such field.
The individual value group gives (8) even with several local factors above \(z\).
The same reasoning applies to \(P\).
Iterated squaring of each principal unit first reaches valuation at least one for its difference from one and thereafter gains at least one per step.
The indicated powers fix all the lifts.
Hence the integral power polynomials converge to \(F\) in the closed coefficient ring \(\mathbb Z_2\), with the same reduction modulo two.
This distinguishes a congruence modulo two from equality in the residue field of a ramified extension.

In (9) the degree is \(j+dt<b\), and \(G\equiv P\bmod 2\) gives \(G^t\in\mathfrak a^t\), so \(2^{k-t}X^jG^t\) belongs to the first-block intersection.
Every indicated embedding respects the congruence in the maximal order.
Cancelling that factor and the unit \(\beta_z^j\) gives precisely \(t-e\) digits.
Coefficientwise limits preserve this closed congruence.
Taking \(Q\) directly gives the second family of tests at the same precision.

In the quotient by \(2^{c-e}\) the centers for fixed \(z_0\) have pairwise unit differences.
The finite geometric inverses give projectors onto the kernels of the separate powers, since pairwise comaximal ideals have intersection equal to their product.
This works with nilpotents in the coefficient ring.
Polynomial operators in \(S\) commute with the recurrences and descend to every smaller precision.
On each component the difference from its own center is nilpotent, so factors with different residues stay invertible after these reductions.
At precision \(c-e\) a missing \(\lambda z\) therefore kills the component.
A surviving \(\lambda\) permutes \(Z\).

The upper median makes the set with multiplicity at most \(M\) strictly larger than half, also for even cardinality.
Its intersection with its inverse image under \(\lambda\) supplies one \(z\) controlling both \(v(a-[\lambda])\ge1/M\) and \(m'=m_{\lambda z}\le M\).
Cancellation gives (11) at each precision separately.
In the expansion at \(a\), the constant term gains one digit because \([\lambda]^q=1\), lower positive orders below \(2^\nu\) have even coefficients and higher orders in the displacement have valuation at least \(2^\nu/M\).
This also proves (12) for positive orders, including \(M=1\).

At total order \(I\) set \(B=\lfloor I/m'\rfloor\).
The coefficients gain at least \((j-B)_+\), since the individual floors sum to at most \(B\).
Equation (11) contributes \((\min(B,c)-e)_+\) for the operator, using no equation when \(B\le e\).
The sum dominates \((\min(j,c)-e)_+\) without using precision beyond \(c-e\).
For steps \(2q,8q\) the minima of \(i+v_2\binom li\) over \(1\le i\le l\) are two and four respectively.
The same addition with \(B=I\) and \(j\) replaced by \(2j,4j\) proves the remaining lines of (10).

### Extension and delayed interpolation

For \(h=\lfloor k/2\rfloor>e\) eventually, both end coefficients of \(F_{z_0}(S)^h\) are units.
The first interval satisfies every internal equation, so it extends uniquely in both directions modulo \(2^{h-e}\).
After each commuting test at order \(e<t\le h\) and its own precision, the resulting sequence still satisfies the order-\(dh\) recurrence and has \(b-dt\ge dh\) consecutive zeros.
This propagates (9) everywhere for (10) at \(c=h\).

Here \(l_0=8qr_0=o(b)\), \(4r_0\ge h\), and (2) gives
\[
 h-e-r_0-L\ge(1/24+2\eta)k-2.
\]
Thus every internal \(r_0\)-th difference with step \(8q\) is an integer of modulus at most \(2^{r_0}H\), strictly below its divisor \(2^{h-e}\).
The second extension uses the exact recurrence (13) with end coefficients \(\pm1\).
At \(c=k-\lceil l_0/d\rceil=k-o(k)\) one has \(e<c<k\) eventually and \(b-dt\ge l_0\) for \(t\le c\).
This time (13) propagates the congruences for both \(F_z\) and \(Q(\beta_z S)\).

Since \(L+e\le(1/3-2\eta)k\), \(r=\lfloor L+e\rfloor+1\) satisfies \(2r\le c\) eventually.
The second line of (10) gives divisibility by \(2^{2r-e}>2^rH\), so \(\Delta_{2q}^r w^*\) has \(b-2qr\ge l_0\) consecutive exact zeros and vanishes everywhere by (13).
The finite binomial expansion on each class and uniqueness backwards give the asserted integer values even at negative indices.
For \(t>c\), multiplying \((\Delta_q^2+2\Delta_q)^r w^*=0\) by \(\Delta_q^{t-2r}\) gives the displayed induction, with each lower term gaining at least \(i+(t-i-e)_+\ge t-e\) digits.
This proves the untruncated divisibilities in (3).

For any nonconstant \(p_a\) of degree \(1\le u<r\), \(N_a-1\ge b/(4q)\) and \(b/(4qu)\to\infty\) uniformly, hence \(v_a\ge b/(8qu)\).
The order-\(u\) unit difference is a nonzero integer.
Scaling the step gives \(v_a^u\le2^uH\), whence \(H\ge(D/32)^u\) by \(u\le k\) and \(q<2d/D\).
This gives the degree bound and \(u=o(k)\).
Every class has more than enough initial values for uniqueness, also for \(L=0\) and zero polynomials.
Only the first interval and its own size bound were needed so far.

For \(m=n+i\) the factorization by \(Q^k\) uses the actual minimal polynomial.
The propagated \(Q\)-equation at \(c\) applies to every translate in (15) since the remaining operator has integral local coefficients.
The remainder uses only initial weights.
Subtracting the second test and cancelling the unit \(\beta_z^m\) makes the integer difference divisible by \(2^{c-e}\).
No bound on weights inside the gap is needed.

For \(u>0\) the \(u+1\) distinct initial nodes have spacing at least \(b/(4u)\).
The reciprocal factorial factors sum to \(2^u/u!\), giving (16) with \(8\exp(1)\) by \(u!\ge(u/\exp(1))^u\).
The ceiling in \(n\) adds at most \(1/b\) to \(n/b\), so \((n+b)/b\ll1/\mu\ll D\).
Combining this with (14) bounds the extrapolated size by \(2^{2L+O(u)}\), with constants and the zero case also covered.
Since \(2L+e\le(1/3-2\eta)k\), the difference is strictly smaller than \(2^{c-e}\) in absolute value eventually.
The same polynomials therefore work on both blocks.

### Sufficiency and the comparisons

When \(\bar P=\bar V(X^q)\), extension of the ideal from \(\mathbb Z[X^q]\) separates all \(q\) residue summands at every power.
For squarefree reduction \(M=1\) and \(U(X^g)=\bar P\).
In (17) the binomial identity on each monomial uses the full sequence with step \(q\).
The order-\(i\) coefficient in a product can use positive orders from at most \(i\) ideal factors.
Thus the two contributions give \((k-i)_++(i-e)_+\ge k-e\), including \(i\ge k\).
This proves sufficiency on the full ring and hence on the lattice.
For the quadratic example the positive inverse roots remain distinct under every power and the reduction is \((X+1)^2\).
Projection onto the even powers preserves the ideal powers by this decomposition, despite odd ordinary first differences.

In (20) the coefficient at \(i\ge k\) supplies all \(k-e\) required powers of two.
The binomial difference formula only uses \(c_{l+i}\) in range.
All powers occurring in \(\Delta_2^r\) have orders from \(r>e\) through \(2r\le k\), so every term gains \(2r-e\) digits including its scalar.
The size bound on the two blocks separately forces the internal differences to vanish, giving the degree estimate of (14) with spacing two.
For the identity operator (6) at \(e=0\) exceeds that degree eventually by the fixed margin in (2).
Both signs are needed to retain this order on each parity part.
The shift by \(n\) can exchange parities and translate each polynomial without increasing its degree.
Each application of \(X\,d/dX\) loses at most one order, proving the comparison without invoking it to establish (5) or (6).

### The mean bound and the selected output

For v52 take the maximal order, \(N=2\), generator \(\beta\), exponents \(0,n\), \(\kappa=1\) and ideal \(2^jO\).
Here \(n\ge d^2\) eventually, \(\mathcal H=n h(\beta)=k\ell+O(\mu/d)\ge k\ell\), and the ideal has normalized log norm \(j\ell\) and radical at most \(\ell\), including \(j=0\).
The power basis of \(\alpha\) gives \(\delta_K\le\log d+2\mu\) by the squared embedding determinant and the integral index.
Thus \(d^{1/4}(1+\delta_K)=o(\mathcal H)\).
The single adjacent cost is \(\mathcal H\), so \(C(\tau)=j\ell\) gives \(\tau=j\ell/2\) throughout \(0\le j\le k\).

I checked the required lower bound of v52 (3) through its separation and mean arguments.
For the two full kernels the normalized log indices are both \(j\ell\).
The real minima in blocks of \(d\) bound the field minima from above by restriction of scalars and the Euclidean product estimate.
Independent minimizing columns generate a full sublattice and give the reverse volume bound, counting complex determinants twice.
The normalized error \(O(1+\log d+\delta_K)\) is negligible.
Each nonzero pairing belongs to the ideal, and dimensions adding to three force such a pairing.
The two sums therefore give complementary log minima summing to \(j\ell+o(\mathcal H)\).
The exact row has first log minimum \(\mathcal H+o(\mathcal H)\) by the two-position norm bound and the scaled embedding lattice.
If the first dual minimum in logarithms falls below the smaller of this level and the last dual minimum by a fixed fraction of \(\mathcal H\), the gap exceeds the radical by a fixed fraction of \(\mathcal H\).
The v51 corollary then forces exactness of the first row, contradicting the deficit.
Summation and the slope lower bound one for \(C\) give the last level.
The mean pairing bound still holds with \(T\) in place of the maximum log norm.
A nonzero row below that last level by a fixed fraction of \(\mathcal H\) must annihilate the first primal vector.
The first dual log minimum cannot exceed the mean of this row by any fixed positive fraction of \(\mathcal H\) along a subsequence, since that would force annihilation of both primal vectors.
The resulting gap makes the first minimizing dual row exact, and it spans the same one-dimensional annihilator.
This verifies the nonzero-value exclusion used in (18).

For exact cancellation of a nonzero pair, \(v\ne0\) and the mean of the untruncated log maximum is \(\mathcal H+d^{-1}\log|N_{K/\mathbb Q}v|\ge\mathcal H\).
This completes (18) including pairs with one zero entry, which can occur only in the noncancelling case.
Failure of uniformity would select a subsequence of ideals and pairs with fixed positive relative deficit, still satisfying the same hypotheses.
The upper bound from (4) costs \((k/3+L)\ell+\log b+2k\mu\).
At \(j=k-e\) the last two terms are \(o(k)\), so the deficit from \(j\ell/2\) is at least \(\eta k\ell-o(k)\).
This proves (5) even with weights chosen after the pair.

Substitution of \(-X\) preserves the ideal and gives precisely the factor \((-1)^n\) on the second block.
For the lesser finite order \(t\le k/\log_2d\), one has \(t<k-e\) eventually.
In the divided derivative of the sum all positive orders on \(X^n\) leave a zero derivative on the block.
At least one order-\(t\) block value survives and the sum has precision \(k-e-t\) by the product rule above.
The coefficient cost is at most \(\binom bt\), giving (19).
For \(t>0\), the excess above \(t\log_2d\) is bounded by \(t\log_2(\exp(1)k/t)\), uniformly \(o(k)\) on that range, as is \(t/2\).
At zero the binomial cost is zero on the log scale.
Larger orders already suffice, and identically zero blocks have the stated infinite-order convention.
This proves (6) for both signs under the ideal hypothesis.

### Relative Jacobian input

I accept Ope26u-U001 (J) at statement and applicability depth under the authorized literature scope.
The retained revision is `0a7d702ba75db81ba09de7600adeefcd637588c1` and the inspected unit has SHA-256 `62406C8761A07EA0C2B0E012BA5BBECFB3C901C6E57BFDAB0FA4BE84C778399B`.
I compared the declaration and its defining interfaces with the specialization used through v51.
Both number fields at each index are \(K\) with the identity extension, so the relative degree is one and the relative charge is zero.
For the constant rate \(1/4\), each function in the cost hypothesis supplies only a fixed factor at that rate.
There is no absolute degree cap.

The field generated by finitely many chart entries is essentially of finite type over \(\mathbb Q\).
Ultraproduct representatives preserve each required operation eventually for the specified elements.
Heights of ratios of minors are bounded by the projective height and each fixed rational expression has height \(O(\mathcal H)\), with nonzero denominators eventually.
The source adjoins one for the affine height and divides once by the generated field degree.
Extension multiplies both the embedding counts and the total finite contributions by the relative degree, so computation in \(K\) agrees.
At a prime above \(p\), the absolute value has log step \(\log p/e_v\) and weight \(e_v f_v/d\), giving \(\log N\mathfrak p/d\) once if any selected entry is a nonunit.
The penalty vanishes at infinity, with multiplicities one and two.

The restricted bases recover the differentials of the nonpivot entries.
Changes of chart preserve contractions because the annihilator kills the extra term from the basis change.
For positive differential dimension the generating entries give a nonempty finite list of nonzero logarithmic determinants, using \(dG=G\,d\log G\) for nonzero \(G\).
Only finitely many identities and nonvanishings need simultaneous specialization before making local choices.
For each fixed error the eventual conclusion of (J) allows **every** assignment at that index, including the placewise maximum.
The maximizing weighted pivot bounds each replacement coefficient by the tolerance ratio, cancelling the two tolerance factors in the contraction.
Outside the selected primes a nonunit pays the whole tuple penalty.
At a selected prime at most one step is lost.
The contraction determinant is fixed independently of the local presentations, so the infima and the product formula give the claimed bound with one radical charge.
In differential dimension zero the finitely generated field is algebraic and finite, leaving only finitely many chart values on a member.
These two cases exclude a subsequence of distinct spaces under the v51 gap.

For the unit application the inverse diagonal change preserves the pairing.
The infinite tolerances cancel the units and the finite congruences give dual log cost at most the primal log radius minus the ideal cost.
This gives the required height gap, with the Plücker height \(O(\mathcal H)\) by integrality and the fixed number of unit heights.
If the sum form were nonzero on the resulting line, its value on the diagonally scaled first minimizing row would be nonzero and belong to the ideal.
The common ideal of the coordinates is unchanged by unit scaling, so bounded projective height would give \(j\ell\le t_1+O(1)\) in v51 notation.
This contradicts the total of the two minima when the second retains a positive fraction of the scale.

The solution entry applies `HigherAbc.of_relativeJacobian` to `relativeJacobianBound`.
The Sut26 configuration selects only `sharp_higher_abc`.
The judge log reports four external kernel acceptances and the default kernel acceptance.
The standalone log distinguishes the challenge placeholder from the solution export and records a successful comparison.
This evidence concerns the final theorem and supplies no separate challenge comparison for (J).
I performed no local Lean replay or audit of the transitive Lean proof.

### Scope and source completeness

For one short pair the converse to (5) is immediate since two zero values give a zero sum.
For a fixed operator passing the evaluation test on every short pair the two vanishings extend by linearity to their rational span.
Applying (5) to the identity gives \(A(\beta)=B(\beta)=0\) for all short pairs.
Projection onto the first block passes this restricted evaluation test yet sends \(X^n-R_n\) to a polynomial of unit value \(-\beta^n\).
The initial values force constant continuations one, incompatible with the zero second block.
The index \(2^{dk(k+1)/2}\) in v57 gives a nonzero short coefficient vector for \(k>3\), with no guarantee of a nonzero block evaluation.

For each fixed admissible \(\eta\), supply requires infinitely many witnesses on **every** shrinking record sequence.
Such supply would contradict (5) on any sequence produced by gap failure, proving a uniform positive gap.
The negation of supply requires **one such sequence** and a tail on which no admissible choice yields a witness.
The exclusion gives the tail condition on any hypothetical sequence and supplies no sequence.
It settles neither the supply proposal nor either alternative of the unrestricted Task.

I found the source evidence adequate at the checked uses.
For attribution, the residue projectors are an instance of Hun74, III.2.25 in a unital polynomial ring with comaximal factors, and the interpolation in (16) is Nat26, DLMF 3.3(i), (3.3.1)–(3.3.2) at distinct real nodes.
The local calculations supply the inverses and extrapolation bound.
I checked Sho26, Lemma 5.1 only as a comparison.
Its shifted columns use a separate spanning hypothesis, and in one variable the first surviving order \(t\) leaves precisely the ideal generated by \(Z^t\) modulo \(Z^T\).
No estimate from Sho26 enters the proof.
I used the remaining established inputs at the recorded statement and applicability scopes without repeating their original proofs.

The mathematical prefixes of C933 v35, v45, v50, v51, v52 and v57 and C910 v16 match the candidate digests in the respective findings below.
Removing just the two later KS21 attribution lines in memory from the C872 v2 proof reproduces R1956's digest and leaves (9) unchanged.
R515 is self-review.
I checked the norm descent directly and compared R1890's independent coverage.
Earlier reviews supply evidence only for their indicated inputs.
I make no claim of historical priority, independent external verification or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v60 statement](../../claims/Yin_C_G0933_v60.md#statement) | All finite and asymptotic hypotheses, both targets, indexing, normalizations and conclusions (1)–(6). |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0933_v60.md#origin) | Mathematical comparison, shifted columns and the scope of the question only. |
| [Finding](#finding) | [Finite equivalence](../../claims/Yin_C_G0933_v60.md#test) | Both rows of (1), first interval alone, all losses and shifts without size bounds. |
| [Finding](#finding) | [Shrinking records](../../claims/Yin_C_G0933_v60.md#records) | Upper median, spacing, (2)–(3), integral extension, uniqueness, uniformity and converse domain. |
| [Finding](#finding) | [Individual pair](../../claims/Yin_C_G0933_v60.md#pair) | Shortness (4), adaptive weights, (5) and the stronger hypothesis for both signs in (6). |
| [Finding](#finding) | [Lattice proof](../../claims/Yin_C_G0933_v60.md#proof) | Entire basis argument for both tests and the spacing bound through (7). |
| [Finding](#finding) | [Modular substitution](../../claims/Yin_C_G0933_v60.md#spacing) | Orbits, multiplicities, overlap fraction, both ranges in (7) and the bound on \(q\). |
| [Finding](#finding) | [First-interval recurrences](../../claims/Yin_C_G0933_v60.md#powers) | Splitting field, individual valuation in (8), limits, embeddings and both versions of (9). |
| [Finding](#finding) | [Simultaneous recurrences](../../claims/Yin_C_G0933_v60.md#local) | Quotient projectors, lower precisions, both median bounds, (10)–(12) and both enlarged steps. |
| [Finding](#finding) | [Two extensions](../../claims/Yin_C_G0933_v60.md#extension) | Unit ends, lengths, exact (13), recovered precision, polynomial classes and all orders of divisibility. |
| [Finding](#finding) | [Delayed interpolation](../../claims/Yin_C_G0933_v60.md#continuation) | Counts, (14), integer congruence (15), extrapolation (16) and equality uniformly across the second interval. |
| [Finding](#finding) | [Converse](../../claims/Yin_C_G0933_v60.md#sufficiency) | Direct sum, (17), squarefree case and the finite parity example. |
| [Finding](#finding) | [Cost and vanishing](../../claims/Yin_C_G0933_v60.md#selected) | All \(j\) in (18), exact cancellation, mean cost, uniformity and fixed margin in (5). |
| [Finding](#finding) | [Orders of vanishing](../../claims/Yin_C_G0933_v60.md#orders) | Sign, zero blocks, divided derivatives, (19), uniform error and the full range of (6). |
| [Finding](#finding) | [Derivative combinations](../../claims/Yin_C_G0933_v60.md#backward) | Saturation in (20), parity restriction, shift and survival of the two orders. |
| [Finding](#finding) | [Logical consequences](../../claims/Yin_C_G0933_v60.md#limits) | Individual and universal tests, rational span, projection example, supply, precise negation and Task boundary. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v60.md#inputs) | Direct mathematical uses, selected versions, evidence and separation of the two arguments. |
| [Finding](#finding) | [External input](../../claims/Yin_C_G0933_v60.md#source) | Exact Jacobian substitution, normalization, selector order, evidence limits and comparison scope. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives only. |
| [Finding](#finding) | [Adopted joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, total measure and both alternatives, without a completion review. |
| [Finding](#finding) | [Research allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full data and nonzero-value requirement only. |
| [Finding](#finding) | [Short representatives](../../strategies/Yin_S_G0004.md#periodic-lifts) | Route context only. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Even degree, reciprocity and the degree-preserving hypothesis. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on all reciprocal directions. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment, strict decrease, reduction of the full domain, reciprocity and power degrees. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), fiber multiplicities, positive total logarithm and degree loss. |
| [Finding](#finding) | [C933 v57 setup](../../claims/Yin_C_G0933_v57.md#statement) | Power fields, height, full list and arithmetic data. |
| [Finding](#finding) | [Two blocks](../../claims/Yin_C_G0933_v57.md#blocks) | Lattice, shift, index and nonzero short coefficient pair in (4) only. |
| [Finding](#finding) | [Interpolation argument](../../claims/Yin_C_G0933_v57.md#proof) | Initial division and supply discussion only. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0933_v57.md#colon) | Expansion, ideal powers, surjection and box count for \(k>3\). |
| [Finding](#finding) | [Earlier supply question](../../claims/Yin_C_G0933_v57.md#supply) | Relation of the unweighted proposal to the present witnesses. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) at two for full lists with arbitrary residue multiplicities. |
| [Finding](#finding) | [C904 v244 powering](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient map and Frobenius congruence only. |
| [Finding](#finding) | [C904 v48 bound](../../claims/Yin_C_G0904_v48.md#statement) | Equation (1) at prime two with partial overlap and unrestricted positive substitution exponent. |
| [Finding](#finding) | [Higher congruences](../../claims/Yin_C_G0904_v48.md#jets) | Index, centered evaluation and norm bounds in (4) with powered degree \(d\). |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0904_v48.md#records) | Rounding to (1), including the range below one. |
| [Finding](#finding) | [C904 v44 centering](../../claims/Yin_C_G0904_v44.md#determinant) | Variance of normalized evaluations and collision estimate only. |
| [Finding](#finding) | [C904 v47 valuation](../../claims/Yin_C_G0904_v47.md#depth) | Nullity and Gauss valuation in (2), also with exact zeros. |
| [Finding](#finding) | [C901 v260 setting](../../claims/Yin_C_G0901_v260.md#statement) | Geometric multiplicity at a prime of a unit minimum. |
| [Finding](#finding) | [Individual root field](../../claims/Yin_C_G0901_v260.md#discriminant) | Orbit size, ramification, lift and valuation iteration for \(P,Q\) at two. |
| [Finding](#finding) | [C901 v192 lifts](../../claims/Yin_C_G0901_v192.md#packing) | Common simple lift in individual local fields only. |
| [Finding](#finding) | [C872 v2 differences](../../claims/Yin_C_G0872_v2.md#differences) | Step rescaling and bounded initial samples in (9) only. |
| [Finding](#finding) | [C933 v52 hypotheses](../../claims/Yin_C_G0933_v52.md#statement) | Two positions, maximal order, height scale, small radical and mean with truncation by one. |
| [Finding](#finding) | [Levels](../../claims/Yin_C_G0933_v52.md#costs) | Equation (1) for the single adjacent cost and ideal \(2^jO\). |
| [Finding](#finding) | [Nonzero value](../../claims/Yin_C_G0933_v52.md#nonzero) | Lower bound and uniform exclusion in (3) only for nonzero sums. |
| [Finding](#finding) | [Exact rows](../../claims/Yin_C_G0933_v52.md#proof) | Full exponent, scaled embedding lattice and exact relation cost at two positions. |
| [Finding](#finding) | [Gap argument](../../claims/Yin_C_G0933_v52.md#separation) | Unit corollary, complementary minima and level inversion in (8)–(10). |
| [Finding](#finding) | [Mean lower bound](../../claims/Yin_C_G0933_v52.md#mean) | Pairing (11), annihilator dimension and transfer to the mean. |
| [Finding](#finding) | [C933 v51 finiteness](../../claims/Yin_C_G0933_v51.md#statement) | Local norms, height hypotheses and positive gap. |
| [Finding](#finding) | [Differential estimate](../../claims/Yin_C_G0933_v51.md#joint) | Single-space use of (3)–(4) with a fixed basis. |
| [Finding](#finding) | [Field of definition](../../claims/Yin_C_G0933_v51.md#proof) | Ultrafilter, evaluations, heights, differential span and change of basis. |
| [Finding](#finding) | [Chart selection](../../claims/Yin_C_G0933_v51.md#charts) | Specialization before local presentations, determinant and fixed tuples in (5)–(6). |
| [Finding](#finding) | [Local determinant](../../claims/Yin_C_G0933_v51.md#local) | Weighted pivots, infima and penalty in (7)–(9). |
| [Finding](#finding) | [Global comparison](../../claims/Yin_C_G0933_v51.md#sum) | Product formula, choices in (J) and both differential dimensions. |
| [Finding](#finding) | [Unit corollary](../../claims/Yin_C_G0933_v51.md#units) | Kernels and eventual exactness under (10) for two units. |
| [Finding](#finding) | [Proof for units](../../claims/Yin_C_G0933_v51.md#unit-proof) | Complementarity in (11), tolerances, common ideal and nonzero sum restriction. |
| [Finding](#finding) | [C933 v50 minima](../../claims/Yin_C_G0933_v50.md#dual) | Definition with independence over the number field and embedding norm. |
| [Finding](#finding) | [Embedding convention](../../claims/Yin_C_G0933_v50.md#proof) | Field error and normalization only. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0933_v50.md#volumes) | Both bounds in (6) on the full space. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_G0933_v50.md#pairing) | Equation (7) with the actual maps in v51. |
| [Finding](#finding) | [Common ideal](../../claims/Yin_C_G0933_v50.md#minors) | Unit factors and sum of minors in (11)–(13) at a nonzero restriction. |
| [Finding](#finding) | [C933 v45 weights](../../claims/Yin_C_G0933_v45.md#weights) | Ideal cost and one contribution per prime. |
| [Finding](#finding) | [Order and norm](../../claims/Yin_C_G0933_v45.md#lattices) | Maximal-order row only. |
| [Finding](#finding) | [Ideal norms](../../claims/Yin_C_G0933_v45.md#proof) | Embedding counts, extension of ideals and radical. |
| [Finding](#finding) | [Field estimate](../../claims/Yin_C_G0933_v45.md#field) | Power-basis bound (5) and real embedding factors, independent of the triple inequality. |
| [Finding](#finding) | [Covolumes](../../claims/Yin_C_G0933_v45.md#index) | Maximal-order index, Euclidean product and scaling at complex pairs. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, leading coefficient, all embeddings and absolute logarithmic height. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict threshold for the monic irreducible minimizer. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the nontorsion unit of degree \(d\ge2\). |
| [Finding](#finding) | [Voutier manuscript](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Page 4, explicit lower bound for \(d h(\alpha)\). |
| [Finding](#finding) | [Local fields and extension](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09ED and 09E8, Frobenius lifts and the full ramification and residue degree sum. |
| [Finding](#finding) | [Hensel lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 for a simple root over each complete individual field. |
| [Finding](#finding) | [Ideal normalization](../literature/BGH21/Yin_U001.md#normalization) | Integer orders, absolute norms and division by the field degree. |
| [Finding](#finding) | [Minkowski bound](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3, upper product estimate with the inscribed cube. |
| [Finding](#finding) | [Chinese remainder theorem](../../literature/pdf/Hun74.pdf#page=157) | III.2.25, printed pp. 131–132, simultaneous residues modulo pairwise comaximal ideals, attribution. |
| [Finding](#finding) | [Lagrange formula](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3(i), (3.3.1)–(3.3.2), distinct nodes and evaluation outside the interval, attribution. |
| [Finding](#finding) | [Sho26](../../literature/pdf/Sho26--hexagon-v1.pdf#page=10) | Hexagon 2612.01725v1, Lemma 5.1, pp. 10–12, spanning and shifted Taylor columns with local congruences, comparison only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identification of the cited works and keys only. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | OpenAI family 383, fixed revision and separate Jacobian declaration. |
| [Finding](#finding) | [Source unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Rolling unit at the digest above for the scoped uses below. |
| [Finding](#finding) | [Relative Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | All hypotheses and quantifiers of (J), fixed list, error and arbitrary place assignment. |
| [Finding](#finding) | [Substitution](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Equal fields, negligible cost, individual heights, weights, step and single penalty. |
| [Finding](#finding) | [Evidence for (J)](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Theorem as a direct proof input and limits of the external evidence. |
| [Finding](#finding) | [Height](../literature/Ope26u/Yin_U001.md#normalization) | Absolute projective normalization, complex multiplicities and finite norm. |
| [Finding](#finding) | [Identity extension](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree, ramification and normalized discriminant only. |
| [Finding](#finding) | [Published checks](../literature/Ope26u/Yin_U001.md#evidence) | Distinction between challenge, solution and evidence for the final theorem. |
| [Finding](#finding) | [Height convention](../literature/The26c/readme.md#edition) | Pinned Mathlib modules identified for the normalization in U001. |
| [Finding](#finding) | [Direct theorem](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 10–12, actual declaration and proof term. |
| [Finding](#finding) | [Proposition](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost, evaluations, determinants and selector order. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, single absolute degree division. |
| [Finding](#finding) | [Evaluation laws](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four laws, step and penalty. |
| [Finding](#finding) | [Differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, inverse factor and recovery of \(dG\). |
| [Finding](#finding) | [Affine height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 26–47, generated field, tuple and adjoining one. |
| [Finding](#finding) | [Absolute values](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, ramification, residue degree, multiplicities and weights. |
| [Finding](#finding) | [Solution entry](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 11–25, use of the Jacobian theorem in relative Theorem B. |
| [Finding](#finding) | [Sut26](../literature/Sut26/readme.md#edition) | Report and evidence files for SharpHigherABC, 12 December 2026. |
| [Finding](#finding) | [Comparator](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Target theorem, modules, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41, reported kernel acceptances and exit status. |
| [Finding](#finding) | [Comparison log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, challenge warning, solution export and successful comparison. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected reduction and R1890. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent inspection of (9) including full degree descent. |
| [Finding](#finding) | [R1890 record argument](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment, extreme coefficients, norm fibers and converse only. |
| [Finding](#finding) | [Norm decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selection of (17)–(19) and R515. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed norm and degree calculation only. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Domain and R1668. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation space and rank convention. |
| [Finding](#finding) | [Lattice decision](../../claims/Yin_C_G0933_v57.md#decision-simultaneous-contour-obstruction) | Selected digit and supply arguments and R1997. |
| [Finding](#finding) | [R1997](Yin_R_G1997_v1.md#finding) | Independent coverage of the polynomial data, index, box count and earlier supply question. |
| [Finding](#finding) | [Power decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selection of (3) and R1126. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent coverage of full-list coefficient congruences. |
| [Finding](#finding) | [Coefficient decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selection of the contraction and R562 v1967. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coverage of the universal powering calculation. |
| [Finding](#finding) | [Substitution decision](../../claims/Yin_C_G0904_v48.md#decision-logarithmic-modular-powers-and-bounded-relative-index) | Selection of (1), (4) and R562 v1675. |
| [Finding](#finding) | [R562 v1675](Yin_R_G0562_v1675.md#finding) | Independent coverage of the partial gcd, norm estimate and optimization. |
| [Finding](#finding) | [Centering decision](../../claims/Yin_C_G0904_v44.md#decision-prime-power-returns-and-derivative-primes) | Selected variance argument and R562 v1670. |
| [Finding](#finding) | [R562 v1670](Yin_R_G0562_v1670.md#finding) | Independent coverage of the evaluation and collision calculation. |
| [Finding](#finding) | [Depth decision](../../claims/Yin_C_G0904_v47.md#decision-positive-rank-sparse-modular-relation) | Selected truncated depth calculation and R562 v1671. |
| [Finding](#finding) | [R562 v1671](Yin_R_G0562_v1671.md#finding) | Independent coverage of modular nullity and Gauss valuation. |
| [Finding](#finding) | [Local decision](../../claims/Yin_C_G0901_v260.md#decision-residue-multiplicities-of-prime-powers) | Individual root field argument and R562 v1373. |
| [Finding](#finding) | [R562 v1373](Yin_R_G0562_v1373.md#finding) | Independent coverage of the multiplicity bound on ramification and the common lift. |
| [Finding](#finding) | [Lift decision](../../claims/Yin_C_G0901_v192.md#decision-mahler-cost-for-local-degree-density) | Individual-field lifting and R562 v1271. |
| [Finding](#finding) | [R562 v1271](Yin_R_G0562_v1271.md#finding) | Independent coverage of the common simple lift. |
| [Finding](#finding) | [Difference decision](../../claims/Yin_C_G0872_v2.md#decision-binomial-threshold) | Selection of (9) and R1956 with the later attribution distinguished. |
| [Finding](#finding) | [R1956](Yin_R_G1956_v1.md#finding) | Independent coverage of the integral top difference at two steps. |
| [Finding](#finding) | [Field decision](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selected field bound, norms and R1978. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent coverage of field estimates, norm and determinant conventions including Sut21c and Mah64. |
| [Finding](#finding) | [Volume decision](../../claims/Yin_C_G0933_v50.md#decision-four-entries-and-complementary-spaces) | Selection of the volume, pairing and minor arguments with R1987. |
| [Finding](#finding) | [R1987](Yin_R_G1987_v1.md#finding) | Independent coverage of the two volume bounds and complementarity in their original setting. |
| [Finding](#finding) | [Unit decision](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Selection of the determinant, finiteness and corollary with R1990. |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent coverage of the differential argument, unit gap and (J) at external statement depth. |
| [Finding](#finding) | [Mean decision](../../claims/Yin_C_G0933_v52.md#decision-all-fixed-lengths-and-nonzero-values) | Selection of the exact rows, gap and mean arguments with R1992. |
| [Finding](#finding) | [R1992](Yin_R_G1992_v1.md#finding) | Independent coverage of the levels, nonzero-value exclusion and underlying v51 proof at the stated source depth. |
