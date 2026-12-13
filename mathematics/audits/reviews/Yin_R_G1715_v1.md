---
author: Yin
---

# Independent review of the weighted determinant bound for the full old orbit

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T10:12 UTC I independently reviewed for Yin [C930 v6](../../claims/Yin_C_G0930_v6.md#statement), lines 5–250, SHA-256 `4513BF7C101D0FF0E2297F5F6FED27D343965750A9CA3E4DBF847FC4BC776E01`.
As the reviewing agent I took no part in proof development and received the fixed candidate and review questions without proposer discussion.
I formed my findings from the statement, proof and necessary mathematical inputs before consulting the earlier dependency findings identified below.

**I recommend acceptance of (1)–(5) and the stated consequences at their precise hypotheses.**
I found no unresolved mathematical input or unaccounted loss in passing to the full old kernel.
The bound charges the old rank once per active copy, and its sublinear consequences require the indicated controls.
Two readings matter for adoption.
At line 78 the assertion is absence of a **nonzero** positive-order determinant.
At lines 236–237 the cost with count one at zero is the basis cost \(h\) of v4, as distinguished below from \(C(\mathbf t)\).
Neither qualification changes the estimates.
This finding makes no assessment selection.

### Records, actions and complete layers (lines 10–30 and 49–68)

The input is a sequence of strict first attainments of the minimum positive **total** log Mahler measure through degree \(d\), with \(\mu\to0^+\).
Coefficient bounds \(\binom d i e^\mu\) give finiteness at bounded degree and measure, hence \(d\to\infty\).
A positive-measure irreducible factor must already have full degree by strictness.
Below \(\log 2\) the nonzero endpoint coefficients have modulus one, and a zero root would lower degree.
Choosing the leading sign gives the irreducible unit minimum.
Eventually \(e^\mu\) is below the real root greater than one of \(X^3-X-1\), so Smyth's theorem applies to this algebraic integer distinct from \(0,1\).
Reciprocity and nontorsion give \(d=2g\).

Classes of conjugates modulo torsion have a common size \(f\).
Their products are conjugate units, distinct even modulo torsion, and each is a root of unity times the \(f\)-th power of a member.
The degree \(d/f\) times the height \(f\mu/d\) is still \(\mu\), forcing \(f=1\).
This checks [C904 v82](../../claims/Yin_C_G0904_v82.md#records) directly by [C345 v264](../../claims/Yin_C_G0345_v264.md#labels).
It agrees with the [fiber norm](../../claims/Yin_C_G0345_v421.md#norm) reviewed in [R562 v541](Yin_R_G0562_v541.md#finding) and [v1725](Yin_R_G0562_v1725.md#finding).
Thus the compressed degree is the original degree, the labels are the inverse pairs, and taking any common nonzero power preserves distinctness of the entire reciprocal list.
No entry becomes \(1\) or \(-1\).

The measure ceiling in [C345 v270](../../claims/Yin_C_G0345_v270.md#partition) can be one, independently of the exponent bound \(M\).
Two different labels give independent roots since a power relation forces equal absolute exponents by their equal positive heights.
Their joint degree within a block is at most \(\min(d^2,2db)\).
With exponent \(2(3(3!)^2-2)=212\), the two-height bound gives \(b\gg d/\log^{212}(3d)\).
Hence \(u=g/b\ll\log^{212}(3d)\), \(b>u+2\) and \(b\ge9\) eventually.
I used [R562 v264](Yin_R_G0562_v264.md#finding), [v268](Yin_R_G0562_v268.md#finding) and [v269](Yin_R_G0562_v269.md#finding) at the block-size and primitive-action interfaces.
The alternatives and exclusion concern the same minimal blocks and leave natural \(A_b\) or \(S_b\) actions.
The block kernel projects normally with index at most \(u!<b!/2\), so its commutator projects onto each \(A_b\).
A diagonal link would identify point stabilizers up to letter relabeling.
Equality of stabilizers in the normal commutator subgroup defines a \(G\)-invariant partition, so the resulting class of size between two and \(u\) would violate the block-size bound.
This checks the use of the independent factors in [R562 v270](Yin_R_G0562_v270.md#finding).

For a lift \(a\) of a supported three-cycle, \(a^4\) has order three, fixes all other roots and has positive sign product on the triple.
A nonconstant kernel sign on a block gives a double flip by a commutator with such a cycle.
Conjugation supplies all localized double flips, so one can correct the two negative images when present and obtain pure alternating actions in arbitrary orientations.
Otherwise kernel signs are constant per block, so supported lifts are unique.
The square of the product of lifts of \((1\,2\,i),(1\,2\,j)\) for distinct \(i,j\ge3\) is a kernel sign supported on at most four pairs and hence trivial.
Its sign at 1 gives agreement of the two transports from 1 to 2.
This yields the two canonical halves transported by \(G\), as in [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) and [R562 v274](Yin_R_G0562_v274.md#finding).

Let \(H\) be the resulting product of supported alternating actions, including every even mask independently in each signed block.
Each coset \(\sigma H\) supplies a complete layer on the original positions since applying \(\sigma\) entrywise commutes with slot permutations and inversions, as does the common power.
This works for either sign of \(m\), with \(1\le |m|\le M\) and \(M\mu=o(d)\).
It does not require the power to be a Galois operation.
Repetitions preserve the row module and its minor ideals.

### Saturation, the integral basis and the rank (lines 32–68 and 170–175)

Write \(R=\mathcal O_{F,v}\).
The quotient \(\mathcal O_F^N/\Lambda_0\) embeds into the old target module, hence is torsion-free.
Clearing denominators gives the whole field kernel over \(F\) and, using denominators outside the prime, the whole local kernel over \(R\).
Choose invertible \(U,T\) over \(R\) making \(U E_0 T\) diagonal with \(s\) nonzero entries first.
The saturated old row span in the new coordinates is \(R^s\oplus0\).
The column kernel is \(T(0\oplus R^{N-s})\).
Thus the last \(N-s\) columns of \(E_+T\) have rank \(r\) and generate the evaluated kernel locally.
For \(r>0\) their order-\(r\) ideal is \(I_+R\) by multilinearity.
This argument applies at arbitrary old rank, even if the global kernel is nonfree.
The same diagonalization survives finite local extension, normalized valuations restrict unchanged, and the weights above a place sum to its old weight.
For \(r=0\) the entire evaluated kernel vanishes, in particular when \(m=1\).

I checked the common integral coordinates in [C930 v4](../../claims/Yin_C_G0930_v4.md#basis) for \(K\ge2\) fixed, \(j=K-1\), \(N=K^g\) and \(b>K^2\).
Sorting after perturbation by \(\varepsilon\rho\) selects the unique chamber and imposes a mandatory positive weight coordinate precisely at each outward wall.
In type \(D\) the last sign is fixed by even parity and the two final coordinates \(\lambda_{b-1}\pm\lambda_b\) are integral also for half-integers.
In the perturbed squared norm the product's unique largest term takes \(w\omega_i\) in each orbit sum.
These choices maximize every pairing with \(wd_w+\varepsilon\rho\) strictly and all pairwise cross terms weakly, since a forced spin sign reversal costs least at the smallest absolute entry.
The term has coefficient one.
The bounds on the coordinates and the parity of the signed cost keep all terms inside the box after shifting back.
Replacing signed integer factors by paired coefficients has diagonal one, with lower coefficients \(\binom{b-r'}{(i-r')/2}\) from quadratic terms in unused slots.
The inverse respects the same cost and parity restrictions.
The resulting common integral basis has integral inverse.
Transported square roots of units are units, so centering only scales rows by units.

On a full block orbit the unrestricted \(B_w\) span by interpolation and invariant specialization, and their number equals the number of distinct tuples.
In the signed case the centered box for sufficiently large even \(j\) contains all monomials of any fixed interpolant.
Odd unused width in a signed block admits one nonzero spin factor since the two spin sums cannot both vanish.
For each width \(q\le K\) the paired-letter cancellation in [C930 v1](../../claims/Yin_C_G0930_v1.md#parity) works since \(b>q^2\).
Transposing two positions with the same ordered pair of source letters reverses the sign while fixing both matrix entries in the squared functional expansion.
A functional killing the even operators thus kills the odd ones by positivity over the complex numbers.
Rational elimination gives the same span over the field, also for each fixed input mask.
This gives the full column rank of every cost prefix of \(D_{\ell B}\) by factoring the corresponding width through it.

The tensor product in [v5 (3)](../../claims/Yin_C_G0930_v5.md#factor) consequently has a field left inverse within **each** layer.
Thus for every \(w\) the simultaneous old equations are exactly \(A_{\mathbf t}z_w=0\), with \(t_B=j-h(w_B)\).
Intersecting this direct sum with the integral columns preserves it since the box change is unimodular.
The new layers separate in the same way over \(F\).
On each copy the image dimension is the stacked rank minus the old rank, so \(r=\sum_{\mathbf t}n_{\mathbf t}k_{\mathbf t}\).
No field left inverse acts on the integral row module in the determinant construction.

### Invariant heights and integral presentations (lines 88–121)

At an embedding use \(n=n_B\in\{b,2b\}\), multiplicity \(a\), \(N'=n+a\) and block log measure \(m_{\ell B,\iota}\).
At a circle maximum the polynomial is nonzero by monicity.
Confluence with divided derivatives gives determinant modulus
\(\lvert\iota\operatorname{disc} F_{\ell B}\rvert^{1/2}\exp(a H_{\ell B,\iota})\).
The derivative of order \(i\) divided by \(i!\) costs at most \(\sqrt{N'}\binom{N'-1}i\) in row norm.
Each root \(y\) costs at most \(\sqrt{N'}\max(1,|\iota y|)^{N'-1}\).
This verifies the finite inequality of [v5](../../claims/Yin_C_G0930_v5.md#heights) using [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) before discarding the discriminant.
Its log is nonnegative **in the mean** by the norm of a nonzero algebraic integer.

For \(a=\lceil n/\sqrt b\rceil\), \(N'\le4b\), \(N'/a\le\sqrt b+1\) and \(a-1\le2\sqrt b\).
After division by \(a\) the three upper bounds can be taken as
\[
 \tfrac12(\sqrt b+1)\log(4b),\qquad
 (\sqrt b+1)m_{\ell B,\iota},\qquad
 \tfrac12(a-1)\log(4eb).
\]
The last uses \(\sum_{i<a}i=a(a-1)/2\).
Each old root has height \(\mu/d\), so the sum of mean block measures is \(\mu/2\) in the oriented case and \(\mu\) in the signed case.
Ordinary and paired integral coefficients are bounded by the circle maximum.
For \(U=S_++S_-\) and \(V=S_+-S_-\) in signed blocks, \(U^2=F_{\ell B}(-1)\) and \(V^2=(-1)^b F_{\ell B}(1)\), so each spin modulus is bounded by \(\exp(H_{\ell B,\iota}/2)\).
At most \(j\) factors per block give \(H(c_{\ell,\mathbf h})\ll_K u\sqrt b\log(3b)\).
At a fixed position, the old possibilities up to lift signs come from at most \(2u\) halves or paired blocks with inversion parity.
Summing the nonnegative bounds over these possibilities and positions costs at most \(O_K(u^2\sqrt b\log(3b))=d^{1/2+o(1)}\) even for the maximum inside the mean.

For powered rows use \(a=\lceil\tau n\rceil\), \(0<\tau<1\), and \(\sum_B n_B\le d\).
Monotonicity of \(i\log(eN'/i)\) up to \(a\) bounds the binomial cost after division by \(a\) by \(a\log(2e/\tau)\).
For every layer,
\[
 \sum_B\mathbb E_\iota H_{\ell B,\iota}
 \le \frac{u\log(4b)+2M\mu}{\tau}
       +(\tau d+u)\log(2e/\tau).
\]
Divide by \(d\), take the upper limit for fixed \(\tau\), then let \(\tau\downarrow0\).
This gives a uniform \(o(d)\) for each preselected powered row along the sequence, with no rate imposed on \(M\mu/d\).
Taking a growing maximum of powered rows inside this average is unnecessary.

For a common integral presentation matrix \(T'\) of full row rank, \(T'\) maps the field kernel of \(A_{\mathbf t}T'\) onto that of \(A_{\mathbf t}\).
Thus the ranks and evaluated field image are preserved.
The local integral image may be smaller.
After assembly the resulting determinants generate a subideal of \(I_+R\), giving an upper bound on its valuation.
The original invariant length is at most \((b+1)^{ju}\) by padding factor lists with blanks.
A presentation with both logarithms in line 119 bounded by \(O_K(u\log(3b))\) preserves the height orders by the column sum bound.
There is no height charge for expanding the unimodular box basis back into monomials.

### Block transport and character restriction (lines 123–165)

With source bits \(\delta_B\) and block permutation \(\pi\), composition satisfies
\[
 \delta_B(\sigma\gamma)=\delta_B(\gamma)+\delta_{\pi_\gamma B}(\sigma)
 \quad\text{in }\mathbb F_2.
\]
Transporting halves or summing individual inversion bits over a block gives this same law.
Thus over one permutation the masks form one translate of \(D\) by right composition, with no assumption that the image splits.

For an oriented block, padding with \(e_0\) bijects the products of degree at most \(t\) with the degree-\(t\) monomials in \(e_0,\ldots,e_b\).
Inversion gives \(e_i(y^{-1})=e_{b-i}(y)/e_b(y)\).
Each two-element reversal orbit gives sum and difference columns of determinant \(\pm2\), and a fixed monomial contributes just a positive column.
The factor \(e_b^{-t}\) is common to the row.
For \(t>0\), proportionality of the monomial vectors would imply proportionality of the underlying vectors by comparing \(e_0^t\) and \(e_0^{t-1}e_i\) with their reversals.
This would identify the two disjoint root sets.
Hence neither sign part vanishes.

In a signed block inversion of one transported square root fixes \(U\) and negates \(V\), while the paired coefficients stay fixed.
For each fixed product of integer factors and spin degree \(s'\), the \(U,V\) monomials are an integral change of the complete degree-\(s'\) spin list, invertible over \(F\).
Their absolute column sums are at most \(2^{s'}\).
Together with reversal pairs this costs at most \(2^{ju}\) in tensor column sum, with unchanged length.
Changing the lift signs multiplies both spin factors by the product of those signs.
Since \(s'\equiv t\bmod 2\), this changes only a common row sign.
The two values \(U^t,U^{t-1}V\) are nonzero for \(t>0\) by exclusion of \(\pm1\), even if one of \(S_\pm\) vanishes.
Both block arguments apply to \(x^m\) with lifts transported from the powered tuple.
At \(t=0\) only the constant positive part is present.

For a fixed pattern, scale each translated row back by its common nonzero scalar over \(F\).
On mask \(e\) its multiplier is then \((-1)^{e\cdot d_0}\) for \(d_0\in D\).
Averaging with \(\chi(d_0)\) retains precisely the masks restricting to \(\chi\), since translation by an element with value \(-1\) cancels any nontrivial product character.
This works also for trivial \(D\) and coinciding restrictions.
The old and new spans and hence their sum split over these groups.
In particular \(k_{\mathbf t}=\sum_\chi k_{\mathbf t,\chi}\).
Setting discarded domain coordinates to zero leaves the entire rank increase and old rank \(p'=\sum_{\chi:k_{\mathbf t,\chi}>0}p_{\mathbf t,\chi}\).
For each permutation there is at most one old projected line per character.
Each retained group contributes at least one new dimension, so \(p'\le |P|k_{\mathbf t}\).
This proves the rank comparison in (3).
At places over two the lattice calculation uses neither the inverse changes of basis nor division by \(|D|\) on integral rows.
Only forward integral columns and zero extension are needed there.

### The mixed determinant and small columns (lines 177–202)

In all columns or just the retained groups let \(p\) denote the old rank and \(k=k_{\mathbf t}>0\).
Choose \(p\) actual independent old rows and \(k\) actual powered rows independent modulo them, and fix a nonzero order-\((p+k)\) minor \(\Delta\) before choosing places.
The selected old rows \(A\) and the full old matrix have identical kernels on these coordinates over \(F\), hence also after intersection with \(R\).
For the selected powered rows \(B\), invertible column operations on the stack and invertible operations within the old rows preserve its full-row minor ideal in both directions.
With \(A\) reduced to \((\operatorname{diag}(a_1,\ldots,a_p),0)\), expansion requires all first \(p\) columns and allows every \(k\)-subset of the rest.
Consequently
\[
 \nu_v I_k(B|_{\ker_R A})
 =\nu_v I_{p+k}\!\left(\binom{A}{B}\right)-\sum_{i=1}^p\nu_v(a_i)
 \le \nu_v(\Delta).
\]
Here the restriction and the ideal on the right refer to the same stack, using the transformed kernel coordinates on the left.
A minimizing \(k\)-subset supplies the required local integral columns, also for the empty old diagonal if \(p=0\).
The columns may vary by place while the selected layers stay fixed.

With \(\nu_v(p_0)=1\) at \(v\mid p_0\), the factor \(w_v\nu_v\) equals \(f_v\operatorname{ord}_v/[F:\mathbb Q]\), for residue degree \(f_v\).
The weighted log sum for \(\Delta\) is therefore \(\mathbb E_\iota\log|\iota\Delta|\), counting conjugate embeddings separately.
Hadamard charges each selected row its own \(H\) and \(\tfrac12\log(p+k)\), bounded in the latter term by half the log presentation length.
This gives (4), with \(p\) old charges in total, independent of \(k\).

For (2) select \(k\) integral columns in \(\ker A_{\mathbf t}\) of uniformly \(o(d)\) height whose evaluations span \(B_{\mathbf t}(\ker A_{\mathbf t})\) over \(F\).
Select \(k\) powered rows giving an invertible evaluation, again before taking valuations.
For length \(L\) the mean log determinant is bounded by the sum of the \(k\) row heights and the \(k\) column heights plus \(k\log L+\tfrac k2\log k\), by extracting the two sets of maxima separately.
This is \(k\,o(d)\) uniformly by hypothesis.
One can use the original invariant coordinates on these strata and the character restriction elsewhere.
Only spanning over the field after evaluation is required.

### Exact pivot costs and assembly (lines 204–223)

I checked [v5 (6)](../../claims/Yin_C_G0930_v5.md#pivots) at every width \(q=h+1\le K\).
Eliminating by least valuation in the next column uses integral row operations and keeps earlier columns triangular.
The valuation of the prefix ideal equals the sum of its pivot valuations.
At width \(q\) the raw evaluation factors through that same prefix by integral invariant values up to unit rows and unimodular columns.
Its rank is the prefix length \(R_h\).
Cauchy–Binet puts its maximal-minor ideal **inside** the prefix ideal, giving an upper bound on the prefix loss.

For \(h\ge1\) the empty mask supplies the pure even rows required by [v1 (4)–(6)](../../claims/Yin_C_G0930_v1.md#minor).
Write \(A_B=\sum_{i\in B}h_{\rm abs}(y_{\ell i})\).
Clearing the even-operator relation once at \(q^2+1\) positions costs a fixed \(C_q\).
Alternation on \(q\) nodes gives the Vandermonde, and on \(q+1\) nodes the quotient by the Vandermonde omitting the reserved node cancels all interpolation denominators.
The pair probability at most \(q/(b-1)\) and nonnegative log norms of differences bound the mean log of the common multiplier by
\(\log C_q+\frac{qb}{2(b-1)}\log b+qA_B\).
For \(s'\equiv b\bmod q\) between \(b^{4/5}\) and \(2b^{4/5}\), the number of required disjoint decreasing groups is \((b-s')/q\ge s'\) eventually.
The greedy recurrence counts the minimum over interval cuts by the one-letter update.
Each cut hits every complete group, and deleting the positions of a minimizing cut for a bad word leaves at most \(q-1\) weakly increasing classes by decreasing subsequence length.
Thus the class rearrangement columns annihilate the alternating tensors by a transposition in a group missing all deletions.
Their least terms and the greatest terms of the good rows give the integral triangular bases.
The binomial lower tail at a fixed cut is at most \(\exp(-(s')^2/(2qb))\), giving missing fraction at most
\(\delta_q=(b+1)^{q-1}\exp(-b^{3/5}/(2q))\).

The complementary rank is at most \(\delta_q q^b\) while \(R_h\ge(1-\delta_q)q^b\).
For units the mean absolute log modulus is twice the height, so \(2h A_B\) bounds the mean positive logarithm of the raw entry maximum even with all inversions.
Thus the complementary cost per rank is at most
\(\frac{\delta_q}{1-\delta_q}(2h A_B+\tfrac32 b\log q)\).
Since \(b\delta_q\to0\) and \(R_h/n_{B,h}\to1\) uniformly over the finitely many widths by v4, nonnegativity bounds the exact-cost pivot sum over all places by \(O_K(n_{B,h}(\log(3b)+A_B))\).
For \(h=0\) the single pivot is a unit.

Apply the tensor row operations to **all** rows within each powered layer before selecting any pivot rows.
A later row tuple has a zero at the first differing block against an earlier column tuple.
The selected pairs of layer and row tuple are distinct even when a layer recurs.
The local kernel columns at each \(w\) map back into \(\Lambda_0\otimes R\).
The resulting order-\(r\) determinant belongs to \(I_+R\) by multilinearity and is nonzero by the diagonal blocks.
Each such block contributes its invariant determinant and one product of pivots per chosen layer.
For each pattern the invariant bound occurs \(n_{\mathbf t}\) times, and each chosen layer's block pivot of cost \(h_B\) occurs \(n_{\mathbf t}/n_{B,h_B}\) times.
The exact-cost bound cancels this denominator.
Since \(\sum_B A_B=g|m|\mu/d=|m|\mu/2\), the total pivot cost is \(O_K(r(u\log(3b)+M\mu))=o(d)r\).
Writing \(p^{\rm eff}_{\mathbf t}\) for the full old rank, the sum in (3), or zero where (2) applies, the resulting bound is
\[
 \mathcal D_+\le
 \sum_{\mathbf t:k_{\mathbf t}>0} n_{\mathbf t}
   \bigl(p^{\rm eff}_{\mathbf t}H_0+k_{\mathbf t}H_+\bigr).
\]
One can take \(H_0\) a sufficiently large \(K\)-dependent constant times \(u\sqrt b\log(3b)\), which is \(d^{1/2+o(1)}\).
The powered row bound, logarithmic length and pivot costs, and the uniform column bound where used yield one \(H_+=o(d)\).
This proves (1) and the refinements without any factor \(N/r\).

### Weighted estimates and limits (lines 70–86 and 225–250)

For \(S_b(z)=\sum_{a\ge0}(a+1)^bz^a\), the exact basis counts are the coefficients of \((1-z)^{b+1}S_b(z)\) and \((1-z)^2(1-z^2)^{b-1}S_b(z)\) respectively.
The latter has two spin factors of step one and \(b-2\) ordinary factors plus unused slack of step two in the box enumeration.
For \(1\le h\le j\) the relative error from the leading \((h+1)^b\) is \(O_K((b+1)^j((K-1)/K)^b)\), and \(n_{B,0}=1\) exactly.
Since \(h+1=K-t_B\), multiplying the \(u\) factors gives (5) uniformly.
In particular \(h=0\) corresponds to \(t_B=j\).
Reading line 237 as \(C(\mathbf t)=0\) would be false, since then every \(t_B=0\), \(n_{\mathbf t}\sim K^g\) and \(k_{\mathbf t}=0\) by the constant invariant row.

Each orbit has at most \(2^u u!\) invariant directions at fixed pattern.
Both \(u\log K\) and \(u\log(2u)\) are \(o(b)\).
For a witness with \(k_{\mathbf t_*}>0\), \(r\ge n_{\mathbf t_*}\).
Every pattern with \(C(\mathbf t)\ge C(\mathbf t_*)+\eta\) therefore has \(n_{\mathbf t}/r\le(1+o(1))e^{-\eta b}\).
This comparison remains valid with a separate witness for each discarded pattern.
For fixed \(\eta>0\) even the full discarded old term divided by \(r\) is at most
\[
  (1+o(1))H_0 K^u 2^u u!\,e^{-\eta b}=o(1).
\]
No separation is used between other costs.

An old weight at most \(r d^{1/2-\epsilon}\) contributes at most \(d^{1-\epsilon+o(1)}=o(d)\) per new rank for fixed \(\epsilon>0\).
The refined weight in (3) is at most \(|P|r\), so \(|P|\le d^{1/2-\epsilon}\) suffices regardless of \(|D|\).
With \(s\) positive widths, only those slots vary projectively, giving \(p_{\mathbf t}\le(2u)^s\).
If \(C_*\le s_0 c_1\), restricting to \(C<C_*+c_1\) leaves \(s<s_0+1\), since \(c_t\ge c_1>0\) for positive \(t\).
Under \(s_0\log(2u)\le(1/2-\epsilon)\log d\), the rank there is at most \(d^{1/2-\epsilon+o(1)}\).
Summing over active copies uses \(\sum_{k_{\mathbf t}>0}n_{\mathbf t}\le r\), and the fixed-gap estimate handles the rest.
A witness on at most \(s\) blocks for fixed \(s\) allows \(s_0=\lceil s\log K/c_1\rceil\).
These are sufficient conditions.
The proof gives no unconditional sublinear estimate for arbitrary growing old ranks, no bound of this order for a prescribed individual minor, and no completion of the [unrestricted gap question](../../tasks/Yin_T_G0002_v1.md#contract).

### Source coverage and review limits

I matched the mathematical texts of C930 v1 through line 237, v4 through line 227 and v5 through line 247, each ending with one newline before later assessment material, to the input hashes of [R1696](Yin_R_G1696_v1.md#finding), [R1699](Yin_R_G1699_v1.md#finding) and [R1700](Yin_R_G1700_v1.md#finding).
Their earlier coverage is used only at the checked interfaces.
In particular v5 supplies the layer factorization, finite height argument, pivot bound and triangular construction.
Its one-layer conclusion alone would not justify (1).

I found the source identifications sufficient at the actual uses.
I accept [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) and [AD99, Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) at statement and application depth using the source units and R1696's primary checks.
[Smy08, (3)–(5)](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and [Xia24, §2.1](../literature/Xia24/Yin_U001.md#almost) supply the height and place conventions.
I used the identifications in R1696 for interpolation, chain packing and Mahler's Lemma 1 on complex determinants, and in R1700 for Stanley Theorem 2.1(4) over a local principal ideal domain, Stacks 0F0K for minor expansion and Krattenthaler Theorem 20 for divided confluence.
The [basis attributions](../../claims/Yin_C_G0930_v4.md#sources) retain R1699's limits on the displayed comparison formulas.
Only the local triangular proof is needed here.
For the sign average, choosing a binary basis of \(D\) gives the uniform Walsh convention of [ODo07, p. 4](../literature/ODo07/readme.md#boolean-hypercontractivity-attribution) and [L223, §3](../../ledger/Yin_L_G0223_v1.md#partial-mask-collision-information-retention).
The cancellation above is direct and imports no norm inequality.
I did not re-audit the external proofs, the underlying classification or the finite-field controls of v4.
This is an independent mathematical review of the fixed text, without proof-assistant verification or coverage of subsequent versions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C930 v6 statement](../../claims/Yin_C_G0930_v6.md#statement) | Whole weighted bound (1), alternative (2), refinement (3), estimates (4)–(5), fixed positive savings, zero rank and scope limits. |
| [Finding](#finding) | [Two full orbits](../../claims/Yin_C_G0930_v6.md#data) | Strict records with \(\mu\to0^+\), \(d=2g=2ub\to\infty\), \(u\ll\log^{212}(3d)\), fixed integral \(K\ge2\), \(b>K^2\), both orientations, all \(\sigma\), one common integer \(1\le\lvert m\rvert\le M\), \(M\mu=o(d)\), field, saturation and normalization. |
| [Finding](#finding) | [Strata and claim](../../claims/Yin_C_G0930_v6.md#strata) | Complete cosets, all even masks when signed, \(t_B=j-h(w_B)\), multiplicities, field ranks and both height orders, including the uniform spanning hypothesis (2). |
| [Finding](#finding) | [Invariant heights](../../claims/Yin_C_G0930_v6.md#heights) | Finite smoothing for old rows, old maximum, discriminant mean, fixed-parameter powered limit and quantifier order. |
| [Finding](#finding) | [Presentations](../../claims/Yin_C_G0930_v6.md#presentation) | Common integral maps of full row rank, both logarithmic size bounds, field images and local ideal inclusion. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0930_v6.md#characters) | Source-bit transport, both integral changes, lift parity, nonvanishing, restricted characters, (3) and the permutation-size criterion. |
| [Finding](#finding) | [Mixed minor](../../claims/Yin_C_G0930_v6.md#mixed) | All old equations, rank identity, preselected rows, local diagonalization, (4), empty diagonal and alternative (2). |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G0930_v6.md#assembly) | Local rows and columns, full ideal, tensor ordering, exact repetitions, powered height sum and total cost. |
| [Finding](#finding) | [First positive strata](../../claims/Yin_C_G0930_v6.md#first) | Uniform (5), two cost conventions, fixed-gap comparisons, variable witnesses, support bound and sublinear consequences. |
| [Finding](#finding) | [C930 v5 layers](../../claims/Yin_C_G0930_v5.md#layers) | Complete layers on fixed positions for the common powers and actual supported subgroup. |
| [Finding](#finding) | [Saturated quotient](../../claims/Yin_C_G0930_v5.md#quotient) | Local kernel and minor ideals for arbitrary old rank, including extension. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0930_v5.md#factor) | Invariant lists, lengths, all cost prefixes and tensor formula (2)–(3). |
| [Finding](#finding) | [Row heights](../../claims/Yin_C_G0930_v5.md#heights) | Finite determinant with algebraic discriminant, spin endpoints and powered layer limit. |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_G0930_v5.md#pivots) | Prefix ideals and exact-cost bound (6) on each block including cost zero. |
| [Finding](#finding) | [Triangular assembly](../../claims/Yin_C_G0930_v5.md#assembly) | Operations on complete layers, row selection and pivot multiplicities in (7). |
| [Finding](#finding) | [One-layer limits](../../claims/Yin_C_G0930_v5.md#limits) | Comparison with the single old row at each pattern only. |
| [Finding](#finding) | [C930 v4 counts](../../claims/Yin_C_G0930_v4.md#statement) | Both cumulative and exact basis counts at widths through \(K\). |
| [Finding](#finding) | [Block orbits](../../claims/Yin_C_G0930_v4.md#orbits) | Characteristic zero, distinct reciprocal lists, permutations and even inversions. |
| [Finding](#finding) | [Basis sources](../../claims/Yin_C_G0930_v4.md#sources) | Identification and comparisons at the scope of R1699. |
| [Finding](#finding) | [Chambers](../../claims/Yin_C_G0930_v4.md#chambers) | Mandatory weights, uniqueness, costs and lattice parity. |
| [Finding](#finding) | [Integral basis](../../claims/Yin_C_G0930_v4.md#basis) | Triangular leading terms, box restrictions and integral inverse. |
| [Finding](#finding) | [Orbit evaluation](../../claims/Yin_C_G0930_v4.md#evaluation) | Coherent lifts, spin identities, independence, parity and series (5). |
| [Finding](#finding) | [Even restriction](../../claims/Yin_C_G0930_v4.md#restriction) | Fixed masks and even permutations over the field at \(b>K^2\). |
| [Finding](#finding) | [Invariant coordinates](../../claims/Yin_C_G0930_v4.md#invariants) | Paired coefficients, triangular substitution and cost preservation. |
| [Finding](#finding) | [C930 v1 records](../../claims/Yin_C_G0930_v1.md#data) | Actual strict records, inverse representatives, box and power restrictions. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G0930_v1.md#places) | Local weights, embeddings, absolute heights and unit scalings. |
| [Finding](#finding) | [Root action](../../claims/Yin_C_G0930_v1.md#action) | Independent supported pure permutations in both alternatives. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0930_v1.md#parity) | Field span and fixed clearing integer at each required width. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_G0930_v1.md#packets) | Integral alternating tensors and interpolation for distinct units. |
| [Finding](#finding) | [Alternating space](../../claims/Yin_C_G0930_v1.md#space) | One common integral multiplier on the single block. |
| [Finding](#finding) | [Packet cost](../../claims/Yin_C_G0930_v1.md#cost) | Pair probability, Vandermonde norms and (4). |
| [Finding](#finding) | [Words](../../claims/Yin_C_G0930_v1.md#words) | Packing, integral annihilator and missing fraction (5). |
| [Finding](#finding) | [Minor bound](../../claims/Yin_C_G0930_v1.md#minor) | Finite (6) on each raw block orbit including extra integral rows. |
| [Finding](#finding) | [C901 v80](../../claims/Yin_C_G0901_v80.md#statement) | First attainment in the definition of a strict degree record. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | Degree growth, irreducible unit reduction and reciprocity. |
| [Finding](#finding) | [C904 v82](../../claims/Yin_C_G0904_v82.md#records) | Torsion quotients excluded at the original degree by equal-measure descent. |
| [Finding](#finding) | [C345 v421](../../claims/Yin_C_G0345_v421.md#norm) | Unit fiber norm, degree and height scaling only. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Equal-size torsion classes, distinct products, precise measure and inverse pairs. |
| [Finding](#finding) | [C345 v264 blocks](../../claims/Yin_C_G0345_v264.md#block) | Joint degree for independent labels and the exponent 212. |
| [Finding](#finding) | [C345 v268](../../claims/Yin_C_G0345_v268.md#statement) | Primitive alternatives on minimal blocks at fixed measure ceiling. |
| [Finding](#finding) | [Subdirect products](../../claims/Yin_C_G0345_v268.md#normal) | Induction on the number of simple factors only. |
| [Finding](#finding) | [C345 v269](../../claims/Yin_C_G0345_v269.md#statement) | Classical exclusion at that same scope as a reviewed input. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | Compressed degree, block sizes and natural independent actions. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | Block kernel projections and exclusion of linked factors. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | Reciprocal input and two alternatives on actual roots. |
| [Finding](#finding) | [Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Local even inversions or canonical halves and their transport by the full group. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) | Divided derivatives and row bounds with discriminant retained. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold for reciprocity. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height of algebraic units and total log measure. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#almost) | Normalized absolute values only. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent labels and their absolute joint degree. |
