---
author: Yin
---

# Independent review of paired block polynomials and escape under root powering

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T10:22 UTC I independently reviewed for Yin the entire [C930 v7 candidate](../../claims/Yin_C_G0930_v7.md#statement), lines 5–175, file SHA-256 `F1F09C3D353534E5173DCC270B0C36D8F2B3CDF83462F17CEF947AFBA0603584`.
I was the reviewing agent, outside the development of this proof.
I received the fixed candidate and the review questions without proposer discussion.
I formed my findings from the mathematical texts and their necessary inputs before consulting the earlier dependency reviews identified below.

**I recommend acceptance of all three claims at their stated scopes.**
I found no mathematical gap or unresolved premise.
The interpolation test uses the sufficiently large record of the escape argument.
The uniform assertion fixes both the rank ceiling and the positive integer power base.
The alternative at width \(K\ge3\) permits the successful power to depend on the record.
I give additional source identifications below for arguments proved in the candidate.
This finding makes no adoption and covers neither later revisions nor completion of the [unrestricted Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract).

### Records, powers and relations (lines 10–23, 64–67 and 103–113)

I used the [two full orbits](../../claims/Yin_C_G0930_v6.md#data) with \(d=2g=2ub\to\infty\), total log measure \(\mu\to0^+\), fixed integral \(K\ge2\), \(j=K-1\), \(b>K^2\), and a single common integer \(m\) with \(2\le a=|m|\le M\) and \(M\mu=o(d)\).
The ceiling on the original measure for the block results can be one eventually, independently of \(M\).
The minimum positive total log measure through degree \(d\) first occurs at \(d\).
Any factor with positive log measure must have full degree, and \(e^\mu<2\) eventually forces both nonzero endpoint coefficients to have modulus one.
A zero constant term would allow division by the variable without changing the measure.
Thus the minimizer is an irreducible unit polynomial up to sign, and [Smyth's threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity eventually.

For a root \(x\), the embedding average of \(\log^+|x|\) is \(\mu/d\).
The mean of \(\log|x|\) is zero for this unit, so \(h_{\rm abs}(x^n)=|n|\mu/d\) for every nonzero integer \(n\), including inverses.
The fibers of the map from conjugates to classes modulo torsion have equal size \(s\) by transitivity.
Each fiber product is a unit equal to a root of unity times the \(s\)-th power of any member.
Distinct fibers give products distinct even modulo torsion, so the degree is \(d/s\) and the total log measure is \((d/s)(s\mu/d)=\mu\).
Strictness forces \(s=1\).
This verifies [C904 v82](../../claims/Yin_C_G0904_v82.md#records) directly, including the [norm step](../../claims/Yin_C_G0345_v421.md#norm) checked in [R562 v1725](Yin_R_G0562_v1725.md#finding).
Only this step is needed from the open v421 submission, and [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) gives the same calculation with [independent coverage](Yin_R_G0562_v264.md#finding).

Every nonzero common power therefore keeps the entire list of \(2g\) roots distinct and avoids \(\pm1\).
Representatives of two different inverse pairs are multiplicatively independent since a relation modulo torsion would force equal absolute exponents by height and then a forbidden torsion quotient after possible inversion.
For two labels in one block the joint degree is at most \(\min(d^2,2db)\).
The logarithmic exponent in [the two-height bound](../literature/AD99/Yin_U001.md#ad99-u001) is \(2(3(3!)^2-2)=212\), giving \(u\ll\log^{212}(3d)\) by [C345 v264](../../claims/Yin_C_G0345_v264.md#block).
Thus \(b-1>u\) eventually.

I used [C345 v270](../../claims/Yin_C_G0345_v270.md#partition) and [R562 v270](Yin_R_G0562_v270.md#finding) for the independent alternating factors on these same minimal blocks and the rank bound \(g-u\).
Its [whole-block support argument](../../claims/Yin_C_G0345_v270.md#rank) excludes a nonzero relation supported on at most two labels for the large blocks here.
In the inversion case a double flip meeting any nonzero coefficient, followed by subtraction, would give just such a relation.
In the oriented case [C345 v274](../../claims/Yin_C_G0345_v274.md#fields) gives each canonical half-product degree at most \(2u<d\) and height at most \(b\mu/d\).
Its total log measure is at most \((2u)b\mu/d=\mu\), so positivity would contradict strictness.
The products are therefore torsion, and the \(u\) block sums give independent relations by disjoint support.
The rank bound leaves exactly their span as kernel.
This checks [C901 v84](../../claims/Yin_C_G0901_v84.md#modules) against [R562 v274](Yin_R_G0562_v274.md#finding) and [v1144](Yin_R_G0562_v1144.md#finding).
In particular all coefficients in a relation on a canonical half are equal, including their signs.
No independence of that whole half is assumed.

### Evaluation and accessibility (lines 25–27 and 39–59)

By the [supported lifts](../../claims/Yin_C_G0345_v274.md#cycles), canonical halves travel as halves in the oriented case.
In the other case the fourth power of a lift of a supported three-cycle kills signs off the triple and has positive sign product on it.
An available double flip corrects two negative images.
Thus the pure even permutations act independently, with all even masks available in each signed block.
Applying any fixed automorphism after this subgroup gives a complete layer because entrywise automorphisms and common powering commute with slot permutations and inversions.
This covers both orbits, including their identity assignments, without any specified image on the set of blocks.

I checked the [factorization](../../claims/Yin_C_G0930_v5.md#factor) against the [integral basis](../../claims/Yin_C_G0930_v4.md#basis) and its [restriction](../../claims/Yin_C_G0930_v4.md#restriction).
At a fixed basis index the invariant products have cost at most the unused width, with equal parity required in the signed case.
On the full lifted orbit the unrestricted \(B_w\) span by interpolation at the distinct tuples and specialization of the invariant factors.
Their number equals the orbit size, proving independence.
At odd signed slack a nonzero spin factor is available since the two endpoint products are nonzero.
For \(b>K^2\), transposing repeated ordered pairs of source letters in the squared functional gives the even-permutation span, also for every fixed inversion mask.
The block evaluation factors consequently have full column rank, so within each layer their tensor product separates the copies over the field.
A common column combination killing all old invariant rows and surviving on a powered row therefore gives \(k_{\mathbf t}>0\).

For an oriented half \(y\), \(Z^bf(1/Z)=\prod_s(1-y_sZ)=f(0)\prod_s(Z-y_s^{-1})\).
Convolution realizes \(f(0)a_i\) using at most two elementary factors, with \(e_0=1\) allowed.
The same formula gives the powered vector with its own unit scalar.
Reversing the half changes only the scalar, and a degree-\(q\) product acquires its \(q\)-th power.

For a signed block choose \(r_s^2=y_s\) and transport the lifts with the permutations and inversions.
Centering multiplies a row by the unit \(\prod_s r_s^{-j}\).
Changing lifts multiplies both spin sums by the same sign, which disappears on the even products used here.
Squaring \(\prod_s(r_s\pm r_s^{-1})\) gives respectively \(F_i(-1)\) and \((-1)^b F_i(1)\).
The descending entries \(A_t\) through \(b-2\) are \((-1)^t C_t\) with \(C_0=1\), and \(A_{2b-t}=A_t\).
After removing the known terms from \(F_i(1)\) and \((-1)^b F_i(-1)\) the residuals are \(2A_{b-1}+A_b\) and \(-2A_{b-1}+A_b\).
Their difference divided by four and sum divided by two recover the missing entries.
The terms cost zero or two and have even parity, also for the powered list.
Neither a compatible Galois action on the square roots nor division by two in any local integer ring is needed.

Thus in both actions fixed linear combinations in width \(2q\) give the whole tensor evaluation up to a common nonzero row scalar.
The empty product works at every untouched position of unused width zero.
The test uses field rank only and requires no height estimate on the separating functional.
In particular, evaluating with different choices on the square-root cover cannot turn a vanishing value into a nonzero one.

### Hyperplanes, positions and the cost threshold (lines 25–37 and 61–88)

The leading tensor entry is one, and looking at one index at a time recovers every coefficient.
Disjoint root sets give distinct points within each list, and \(a\mu/d>\mu/d\) separates the lists.
An outside vector admits a linear separator over the evaluation field and one position suffices.
This includes \(r_q=1\), in particular \(u=1\).

Otherwise put \(R=r_q\ge2\) and work in the old span.
Suppose every hyperplane spanned by old vectors contains at least as many new points as old ones.
Write \(N\) and \(O\) for the respective counts.
For the induction step take a subspace \(D\) spanned by old vectors, of codimension at least two, and its distinct covers \(D_l\) obtained by adjoining one old point outside \(D\).
Assume \(N\ge O\) in dimension \(\dim D+1\) for such spans.
The old images span the quotient, so there are \(v\ge2\) distinct lines there.
Each old point outside \(D\) lies in exactly one cover, each new point outside in at most one, and points of \(D\) occur \(v\) times.
Consequently
\[
 u+(v-1)N(D)\ \ge\ \sum_l N(D_l)\ \ge\ \sum_l O(D_l)
 =u+(v-1)O(D).
\]
Descending gives \(N\ge O\) at an old line, impossible since the counts there are zero and one.
For \(R=2\) the line is already a hyperplane.

A violating hyperplane contains at least \(R-1\) old labels, giving \(1\le h\le u-R+1\) nonzeros of its defining form on the old list and at least \(h+1\) on the new list.
Extend the form to the ambient tensor space and use its product on \(h+1\le u\) distinct positions of the powered identity support.
Every old assignment uses distinct labels, so at least one evaluation vanishes, while the powered identity product is nonzero.
No arbitrary reassignment of labels is required.
The tensor product of the accessible combinations above therefore gives the asserted witness on at most \(u-r_q+2\) positions.

I checked the [v6 estimate](../../claims/Yin_C_G0930_v6.md#statement) and its [comparison](../../claims/Yin_C_G0930_v6.md#first) at the full old kernel.
Writing \(h=j-t\) now for the basis cost, the count is one for \(h=0\) and \((h+1)^b+O_K((b+1)^h h^b)\) otherwise.
Their relative errors remain negligible after \(u\) factors, giving positive multiplicities \(n_{\mathbf t}=(1+o(1))K^g e^{-b C(\mathbf t)}\) uniformly, where \(C=\sum_B c_{t_B}\).
In particular \(2q=j\) is allowed, and \(K=2\) admits no positive evaluation degree.
A positive stratum of cost \(C_*\) gives \(r=\sum n_{\mathbf t}k_{\mathbf t}\ge n_{\mathbf t_*}>0\).

The old row bound uses multiplicity \(\lceil n_B/\sqrt b\rceil\) in the [confluent inequality](../../claims/Yin_C_G0930_v5.md#heights), with \(n_B=b\) or \(2b\).
The discriminant has nonnegative mean log by integrality and distinctness.
After division by that multiplicity the cost per block is \(O(\sqrt b(\log(3b)+\mathbb E m_{\ell B,\iota}))\).
The total mean block measure is at most \(\mu\) on the old side and \(a\mu\) on the powered side.
This gives \(H_0=d^{1/2+o(1)}\) with \(K\) fixed.
On preselected powered rows the bound with fixed \(0<\tau<1\) is
\(O_K((u\log(3b)+M\mu)/\tau+d\tau\log(2e/\tau))\).
Taking the upper limit after division by \(d\) and then letting \(\tau\downarrow0\) gives \(o(d)\).

At each active pattern v6 fixes \(p_{\mathbf t}\) independent old and \(k_{\mathbf t}\) additional powered rows and a nonzero full-row minor before taking valuations.
Local diagonalization of the old rows factors the stacked minor ideal into the old diagonal product times the powered minor ideal on the kernel.
Dropping the nonnegative diagonal valuations bounds the latter by the valuation of the fixed minor.
The product formula with \(\nu_v(p)=1\) and weights \([F_v:\mathbb Q_p]/[F:\mathbb Q]\) therefore charges the old rank once per copy.
In the triangular assembly each selected block pivot of cost \(h\) repeats \(n_{\mathbf t}/n_{B,h}\) times.
The [exact-cost estimate](../../claims/Yin_C_G0930_v5.md#pivots) cancels the denominator and \(\sum_i h_{\rm abs}(x_i^m)=a\mu/2\), so the total pivot cost is \(O_K(r(u\log(3b)+M\mu))=o(d)r\).
This gives the needed inequality
\[
 \frac{\mathcal D_+}{r}\ \le\ o(d)+
 \frac{H_0}{r}\sum_{k_{\mathbf t}>0}n_{\mathbf t}p_{\mathbf t}.
\]
It concerns the ideal of all maximal minors on the saturated kernel.

Here \(C_*\le s_0c_1\) with \(s_0=(u-r_q+2)c_{2q}/c_1\).
Costs at least \(C_*+c_1\) contribute at most \((1+o(1))H_0 K^u2^u u!\exp(-bc_1)=o(1)\) to the quotient since \(c_1>0\) is fixed and \(u\log(2u)=o(b)\).
The remaining patterns have fewer than \(s_0+1\) positive widths, with at most \(2u\) old directions per such position.
By (1) their ranks are at most \((2u)^{s_0+1}\le 2u\,d^{1/2-\epsilon}\).
Since the sum of active multiplicities is at most \(r\), their charge is bounded by \(d^{1-\epsilon+o(1)}=o(d)\).
For a one-block witness take \(s_0=\log K/c_1\) instead, which suffices since \(c_{2q}\le\log K\) and \(\log(2u)=o(\log d)\).
These comparisons allow the witness to vary along the sequence and give no corresponding estimate for a prescribed minor.

### Escape of each point (lines 90–117)

For any nonzero polynomial of degree at most \(2b\), the product over all \(a\)-th roots of unity is nonzero and has only powers of \(Z^a\), of degree at most \(2b\) in that variable.
Its coefficients are homogeneous of degree \(a\) in the input and descend to the base field because the roots of unity are permuted under conjugacy.
This includes the lower-degree locus, so the projective map has no base point.
For one linear factor the product is \((-1)^{a-1}(Z^a-x^a)\).
The sign cancels over \(2b\) factors, giving monic output with multiplicities and, by iteration, the paired polynomial of the \(a^l\)-th powers.
Negative \(m\) merely exchanges the two members of each powered pair.

Fix the record and block.
There are \(b-1>u\ge\dim W\) coordinates indexed \(2,\ldots,b\), so a nonzero annihilator \(L\) on these coordinates exists over the number field.
For the largest index \(k\) with \(L_k\ne0\) we have \(2\le k\le b\).
In the coefficient of index \(t\), choosing both roots of a pair costs two selections and contributes exponent zero.
Thus a specified vector with \(k\) nonzero entries, including \(+1\) and \(-1\), occurs exactly once at \(t=k\), even for \(k=b\), and never for \(t<k\).
Its coefficient in the exponential sum is \((-1)^k L_k\).

The base \(\gamma\) of this term has no torsion quotient with any other contributing base.
In the signed case equality modulo torsion would require the same exponent vector.
In the oriented case the only possible difference is constant on the block, and shifting both extremal signs within \([-1,1]\) forces shift zero.
Other terms may collide.
On any progression \(n=n_0+st\), \(s>0\), the base \(\gamma^s\) therefore retains the nonzero coefficient \((-1)^kL_k\gamma^{n_0}\).
After merging equal bases and removing zero coefficients, the first \(s'\) values for \(s'\) remaining bases give an invertible Vandermonde system.
Hence no such progression consists of zeros.
The [Lech lemma](../literature/Lec53/Yin_U001.md#zero-set) applies to finitely many nonzero algebraic bases and constant coefficients in one fixed number field, so there are only finitely many zeros.
The distinct positive integers \(a^l\) give escape for every block and every \(a\ge2\).
No bound on the exceptional indices across records is used.

### Interpolation (lines 119–137)

Over the algebraic closure, rank is unchanged and contracting a \(q\)-fold pure power with coordinate functionals realizes every monomial of degree \(q\), hence all forms by linear combination.
Thus \(T_a(X)\subseteq Z_q\) is equivalent to membership of every powered tensor in the old span.
At a projective test point a nonzero coordinate can raise the degree of any lower-degree form without losing nonvanishing.
In particular \(Z_{aq}\subseteq Z_q\subseteq Z_1=\mathbb P(W)\).
Under that membership, pullback carries \(I_q(X)\) into \(I_{aq}(X)\), giving \(T_a(Z_{aq})\subseteq Z_q\).
Equality of the loci would trap every orbit starting in \(X\) inside \(\mathbb P(W)\), contradicting escape.

Evaluation in degree \(aq\) has rank \(r_{aq}\) by the same tensor description, with \(2b+1\) ambient coordinates including the leading one.
Its kernel has dimension \(\binom{2b+aq}{aq}-r_{aq}\).
The indicated products lie in the kernel, so matching its dimension suffices for equality of the spaces and hence of the zero loci by coordinate padding.
At \(q=1\), spanning \(\operatorname{Sym}^a W\) makes every vanishing degree-\(a\) form zero on \(W\) by duality in characteristic zero.
In dimension two choosing the point at infinity outside the finite set gives \(u\) distinct affine arguments, and \(a+1\) zeros force a polynomial of degree at most \(a\) to vanish identically.
These are sufficient tests and do not require \(2aq\le j\).

### Uniformity and powers (lines 139–175)

For the projection splitting \(T_a|_W=(f,g)\), remaining in \(W\) through step \(l\) is equivalent to vanishing of every component of \(g\circ f^i\) for \(0\le i<l\).
Indeed, as long as \(g\) vanishes at the current vector \(z\), the next vector is \(T_a z=f(z)\).
The constraints have degrees at most \(a^{i+1}\).
If \(J_l=J_{l+1}\), substitution by \(f\) takes every generator of \(J_l\) into it, including the last by this equality.
It then takes the whole ideal into itself, so all later constraints belong to \(J_l\).
This also holds for \(l=0\) when \(g=0\).

All strict steps thus form an initial segment.
At step \(l\) reduce a new component outside \(J_l\) as in the candidate.
Each subtraction preserves its nonzero residue class and decreases the leading monomial without increasing total degree because the order is degree-compatible.
The process terminates with leading monomial in \(\operatorname{in}(J_{l+1})\setminus\operatorname{in}(J_l)\) of degree at most \(a^{l+1}\).
Divisibility by any earlier chosen monomial would put it in \(\operatorname{in}(J_l)\).
After zero padding, the tree of allowed exponent sequences in \(R_0\) coordinates has at most \(\binom{R_0+a^{l+1}}{R_0}\) choices at level \(l\) for the next term.
Arbitrarily long branches would give an infinite branch by repeatedly choosing a child with unbounded extension length.
Successive extraction of an infinite nondecreasing subsequence in each coordinate would then yield a forbidden comparable pair.
This bounds the number of strict steps independently of the field, the coefficients, \(b,u\) and the number of complementary components.

Take \(B\ge1\) at least this bound.
Then \(J_B=J_{B+1}=\cdots\), and survival through step \(B\) forces survival forever, contradicting pointwise escape.
If all powered tensors at degree \(q\) were in the old span, every form of positive degree at most \(q\) vanishing on \(X\) would vanish on \(T_a(X)\) by coordinate padding.
For \(L\) annihilating \(W\), survival of all points through step \(l-1\) makes \(L\circ T_a^{l-1}\) vanish on \(X\).
Its degree is at most \(a^{l-1}\), so evaluation on \(T_a(X)\) forces survival through step \(l\) by varying \(L\).
For \(1\le l\le B\) the largest degree used is at most \(a^{B-1}\), so the stated \(q\ge a^B\) is sufficient with room to spare.
This conclusion is for the original specified power, for every such integer \(q\), with \(2q\le K-1\) needed only to use it in the box.

Alternatively take an escaping iterate of any one old point.
The corresponding common exponent \(a^l\), \(1\le l\le B\), gives an outside vector already at \(q=1\), so \(K\ge3\) suffices.
The ceiling \(M=a^B\) is fixed and \(M\mu=o(d)\).
This proves existence per record, without asserting success for every power in the list or for a single index throughout the sequence.
The argument gives no fixed width as the rank ceiling or power base grows.

### Source completeness and limits of reliance

I checked [Smyth, pp. 322–323, (2)–(5)](../../literature/pdf/Smy08.pdf#page=2) against the [height conventions](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and [Lech, §1, pp. 417–418](../../literature/pdf/Lec53.pdf#page=1) against the cited source unit.
I accept the lemma at statement and application depth and read the number-field sketch on p. 418.
The progression argument uses only the constant-coefficient case of the [torsion-class calculation](../literature/Lec53/Yin_U001.md#torsion-classes).
Invertibility here also follows from [finite interpolation at distinct complex nodes](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) after embedding.
The [Graeffe identity](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) identifies the even-degree squaring case, with general \(a\) verified directly above.

The descent in lines 71–81 is the counting step of Kruskal's permutation lemma.
I checked [Stegeman and Sidiropoulos, *Linear Algebra and its Applications* 420 (2007), §4.1, Lemmas 4.2–4.3 and (4.1)–(4.4), pp. 549–551](https://www.alwinstegeman.nl/docs/Stegeman%20Sidiropoulos%20LAA%20%282007%29.pdf#page=10).
Their \(\bar C\) supplies the old columns and \(C\) the powered columns.
The candidate starts the descent directly at hyperplanes spanned by old vectors inside the old span containing both lists.
The cover count above works over the number field and needs no real inner product or tensor uniqueness theorem.

I checked the cited [Aschenbrenner–Pong, Corollary 3.24, PDF p. 43](https://www.math.ucla.edu/~matthias/pdf/rd2.pdf#page=43).
With ideals indexed from zero as \(I_i=J_{i+1}\) during strict growth, the generators have degree at most \(a^{i+1}\), in at most \(R_0\) variables over a field.
One can take the maximum of the bounds over the finitely many possible dimensions.
The direct proof also realizes [Dickson's lemma, same PDF p. 10](https://www.math.ucla.edu/~matthias/pdf/rd2.pdf#page=10) and [König's lemma, Kfoury, MA 531, Fall 1995, Handout 5, Theorem 2](https://www.cs.bu.edu/faculty/kfoury/UNI-Teaching/CS512/AK_Documents/First-order-logic/hand5.pdf#page=1).
These identifications supplement the local arguments and supply no unproved premise.
The attribution to Moreno Socías is checked through the stated corollary.
I found no outstanding source issue affecting validity.

I compared the inspected prefixes of C930 v1, v4 and v5 through lines 237, 227 and 247 respectively with the hashes in [R1696](Yin_R_G1696_v1.md#finding), [R1699](Yin_R_G1699_v1.md#finding) and [R1700](Yin_R_G1700_v1.md#finding).
They match before the appended assessments.
For [R1715](Yin_R_G1715_v1.md#finding) I reproduced the reviewed v6 hash through line 250 by accounting in memory for just its recorded clarifications at lines 78 and 236–237.
The current readings concern a nonzero quotient determinant and basis cost zero.
I used this coverage for the underlying block actions, filtered bases and determinant estimates at the interfaces checked above.
I relied on the earlier primary checks for Smy71 and AD99 at statement and application depth and the reviewed block results for the underlying group classification.
I did not re-audit those external proofs, rerun unrelated finite checks or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C930 v7 statement](../../claims/Yin_C_G0930_v7.md#statement) | Entire fixed candidate, both actions, every admissible degree, positive stratum, one-block cases, (1) and the two further tests. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0930_v7.md#coordinates) | Unit factors, lifts, endpoint signs, denominator four, parity, width and field rank. |
| [Finding](#finding) | [Hyperplanes](../../claims/Yin_C_G0930_v7.md#flats) | Heights, projective separation, cover counts, product on actual assignments, support and quantitative transfer. |
| [Finding](#finding) | [Escape](../../claims/Yin_C_G0930_v7.md#escape) | All nonzero input forms for the map, both signs of the power, mixed support and finite zeros for each fixed record and block. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0930_v7.md#ideals) | Positive degrees, zero loci, pullback, dimension test, symmetric powers and the binary case under the escape hypotheses. |
| [Finding](#finding) | [Uniform escape](../../claims/Yin_C_G0930_v7.md#uniform) | Stabilization, controlled degrees, every old point, every \(q\ge a^B\), specified power, bounded list alternative and identification of Corollary 3.24. |
| [Finding](#finding) | [C930 v6 estimate](../../claims/Yin_C_G0930_v6.md#statement) | Weighted full-orbit estimate (1) and its hypotheses, using the full old rank. |
| [Finding](#finding) | [Two orbits](../../claims/Yin_C_G0930_v6.md#data) | Actual records and blocks, fixed box, common signed power, ceiling, saturation and normalization. |
| [Finding](#finding) | [Strata](../../claims/Yin_C_G0930_v6.md#strata) | Layer rows, costs, positive multiplicity, rank increment and weighted inequality. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0930_v6.md#heights) | Old and powered height orders and uniformity for preselected rows. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G0930_v6.md#characters) | At most two local directions per label, with only the constant at width zero. |
| [Finding](#finding) | [Mixed determinants](../../claims/Yin_C_G0930_v6.md#mixed) | Rank decomposition and one old rank charge per active copy. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G0930_v6.md#assembly) | Local kernel determinants, pivot repetitions and sum of powered heights. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0930_v6.md#first) | Fixed cost gap, pattern counts, \(s_0\), fixed saving and bounded support. |
| [Finding](#finding) | [C930 v5 layers](../../claims/Yin_C_G0930_v5.md#layers) | Complete cosets at each common power, distinctness and supported subgroup. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0930_v5.md#quotient) | Localized saturated kernel and ideal under field extension. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0930_v5.md#factor) | Invariant rows, tensor products and isolation of each copy over the field. |
| [Finding](#finding) | [Confluent estimate](../../claims/Yin_C_G0930_v5.md#heights) | Discriminant mean, two smoothing choices and endpoint bounds. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_G0930_v5.md#pivots) | Exact-cost estimate (6) at every used width. |
| [Finding](#finding) | [Triangular assembly](../../claims/Yin_C_G0930_v5.md#assembly) | Tensor order and local ideal inclusion as used by v6. |
| [Finding](#finding) | [C930 v4 counts](../../claims/Yin_C_G0930_v4.md#statement) | Exact cost counts and both cumulative ranks for fixed widths. |
| [Finding](#finding) | [Box basis](../../claims/Yin_C_G0930_v4.md#basis) | Integral change, cost and signed parity in (4). |
| [Finding](#finding) | [Lifted evaluation](../../claims/Yin_C_G0930_v4.md#evaluation) | Coherent lifts, spin identities, row scaling and independence. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0930_v4.md#restriction) | Even permutations at \(b>K^2\) for each allowed mask. |
| [Finding](#finding) | [Invariant coordinates](../../claims/Yin_C_G0930_v4.md#invariants) | Elementary coefficients, signed paired coefficients through \(b-2\) and triangular substitution. |
| [Finding](#finding) | [C930 v1 records](../../claims/Yin_C_G0930_v1.md#data) | First attainment, reciprocal unit, degree, box and power convention. |
| [Finding](#finding) | [Root action](../../claims/Yin_C_G0930_v1.md#action) | Pure alternating lifts on actual representatives in both alternatives. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G0930_v1.md#places) | Embedding average and finite weights. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0930_v1.md#parity) | Paired-letter cancellation over characteristic zero. |
| [Finding](#finding) | [C904 v82](../../claims/Yin_C_G0904_v82.md#records) | Torsion separation at the original degree for all nonzero powers. |
| [Finding](#finding) | [C901 v84](../../claims/Yin_C_G0901_v84.md#modules) | Exact kernels modulo torsion for arbitrary signed representatives and canonical oriented halves. |
| [Finding](#finding) | [C345 v421](../../claims/Yin_C_G0345_v421.md#norm) | Equal-measure unit norm on the torsion fibers only. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Fiber products, degree, height and pair independence. |
| [Finding](#finding) | [Block sizes](../../claims/Yin_C_G0345_v264.md#block) | Joint degree and logarithmic exponent 212. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Independent alternating factors on the same large blocks. |
| [Finding](#finding) | [Whole blocks](../../claims/Yin_C_G0345_v270.md#rank) | Sparse relation exclusion and rank at least \(g-u\). |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Local even inversions or transport of entire halves. |
| [Finding](#finding) | [Half-products](../../claims/Yin_C_G0345_v274.md#fields) | Lower degree, height upper bound and torsion at strict records. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unit height and positive total log measure, including negative powers. |
| [Finding](#finding) | [Lech](../literature/Lec53/Yin_U001.md#zero-set) | Fixed number field, nonzero bases, infinitely many integral zeros imply a progression. |
| [Finding](#finding) | [Progressions](../literature/Lec53/Yin_U001.md#torsion-classes) | Torsion collision criterion and independence after grouping. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Eventual reciprocity below the strict multiplicative threshold. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent labels with absolute joint degree. |
