---
author: Yin
---

# Independent whole-proof review of four-label extraction in Yin_C_G0928_v3

<a id="finding"></a>
## Saturation, insertion rank and the limits of decoding

The complete argument of [C928 v3](../../claims/Yin_C_G0928_v3.md#statement) supports its stated conclusions.
I found no mathematical gap or unresolved premise at that scope.
The rank obstruction excludes a literal restriction to the specified ideal sum for every allowed \(m\ge2\).
The one-factor obstruction also applies at \(m=1\), under its separate requirement of a common test leaving the original \(M\)-space intact.
The functional conclusions are conditional on the rules specified in the respective sections.
This finding supplies review evidence only and makes no assessment selection.

At 2026-12-13T06:25 UTC I conducted this independent mathematical review for Sheng Yin outside development of the proof.
I received the fixed candidate and review instructions without proposer discussion or defenses.
I checked the argument, the required premises in v2 and their mathematical inputs, and the original decoder and functional passages before consulting prior findings.
I then compared the corresponding reviews and source units and checked the additional attribution to Mazur and Petrenko.
The inspected SHA-256 values were `974CA9A76C06C34EB2FE0E678C3D8AC2CAA4CF784C11D1737999ED1C6F221D83` for v3 and `B74EE9E1D0087A6747872A8A03C13760E0ED251A5F627BFC4517DF75BD50ECC2` for [v2](../../claims/Yin_C_G0928_v2.md#statement).
The [v2 review](Yin_R_G1672_v1.md#finding) binds this same v2 revision and agrees on the interfaces checked below.
I verified that the first 19,871 bytes of v2 still have the inspected digest after its [assessment](../../claims/Yin_C_G0928_v2.md#decision-powered-coefficient-probes) was appended.

### Arithmetic inputs

Take a monic reciprocal \(P\in\mathbb Z[z]\) of degree \(d\ge1\) without roots of unity and with total logarithmic measure \(\mu\le1/6\), counting all multiplicities.
Use the [v2 schedule](../../claims/Yin_C_G0928_v2.md#parameters) with \(N\ge5,\ m_*\ge1\), \(H_\ell=L_d b_\ell\), \((b_\ell,6)=1\), \(H_1\ge1000(d+L_d+1+\log(Nm_*))\) and successive ratios at least \(100m_*\).
The test uses four distinct planar sites and integers \(5\le i\le N,\ 1\le m\le m_*,\ t\ge1\), with \(r=t+1\).

The powered lists preserve integrality by symmetric polynomials, so the first denominator maximizer is the leading one, \(B_{ba}=1\).
For each \(p=2,3\) the [coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) applies to the full root list.
Indeed, powering by \(p\) acts in monic coefficient coordinates by \(c_j^p+pF_j(c)\) with integral \(F_j\), by reduction of the elementary symmetric polynomials in the formal roots.
The first step fixes the coefficients modulo \(p\), and the binomial expansion gains a digit on differences divisible by \(p^u\) for \(u\ge1\), including at two.
Thus [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) with \(a=p^{H_b-1}\) gives \(p^{H_b}\mid\delta_{bp}\) by comparing the coefficients \(-T_{pa}\) and \(-T_a\) just below the leading terms.
The [representative](../../claims/Yin_C_G0928_v2.md#probes) has valuation in \([H_b,2H_b]\), attaining the upper endpoint for the zero class.
This verifies [v2 (8)](../../claims/Yin_C_G0928_v2.md#height) even at the first label, without any condition on collisions or preservation of degree.

The constant term one makes every root a unit at both primes.
Its reduction has degree \(f\le d\), so its order divides \(p^f-1\), a divisor of \(L_d\), as in the [residue calculation](../../claims/Yin_C_G0910_v8.md#finite-primes).
For \(s_a=6,7,8\) in block order \(0,2,3\), no factor \(1-\alpha^{s_aL_d}\) vanishes.
The geometric sum for the multiplier \(H_b/L_d\) reduces to \(H_b/L_d\), a unit at the chosen prime.
Multiplying with multiplicity therefore gives [v2 (12)](../../claims/Yin_C_G0928_v2.md#torsion), since
\[
  0\le v_p(R_{ba})=v_p(P_{[s_aL_d]}(1))
  \le \frac{d\log 2+8L_d/6}{\log p}
  \le d+2L_d<0.4H_b .
\]
Here the absolute value of the nonzero integer inside the valuation is at most \(2^d\exp(s_aL_d\mu)\), and \(\log p\ge\log2>2/3\).

For attribution, [Mazur and Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) gives the same congruence for the integral companion matrix at \(k=H_b\).
Their [Theorem 2.5 and Proposition 2.6, p. 187](../../literature/pdf/MP10.pdf#page=5) give the contraction and initial digit for monic integral polynomials.
These identify locally proved steps.
I also checked agreement with [R562 v1967](Yin_R_G0562_v1967.md#finding), [R1126 v1](Yin_R_G1126_v1.md#finding) and [R1245 v1](Yin_R_G1245_v1.md#finding) on the contraction, iteration and residue-degree facts used here.

I checked the [example](../../claims/Yin_C_G0928_v2.md#example) against [McM02, Table 6, p. 180, row 1](../literature/McM02/Yin_U002.md#small-canonical-spectrum) for identification only.
Expansion gives the displayed reciprocal polynomial.
The values \(-1,3/32,-1,3,-1\) at \(-2,-3/2,-1,0,1\) account for four roots inside \((-2,2)\).
The change from \(f(2)=-1\) to \(f(73/36)=3275389/60466176\) accounts for the fifth.
Modulo two there is no linear factor and the remainder modulo the only irreducible quadratic is \(x\), proving irreducibility of the quintic.
A negative discriminant \(x^2-4\) at an interior embedding rules out splitting the quadratic lift over the trace field.
The irreducible lift has one root \(e^\mu>1\) outside the circle, hence no torsion root, and \(2+\mu^2\le2\cosh\mu<2+1/36\) gives the required range.

### The two graphs and saturation

In the [v2 format](../../claims/Yin_C_G0928_v2.md#tensors) only \(M\) separates the blocks \((b,p)\).
Fixing its row \(y\) leaves the same \(y\) at \(T\) and the vector \(w_{by}\) in the two-dimensional diagonal space on \(A,L\).
Since \(\det V_{ba}=R_{ba}\ne0\), the block-zero projection sends the column vector \(v\) bijectively to \(z=\rho_t(V_{b0})v\).
The other projection is \(-\rho_t(u_{bp}V_{bp})\rho_t(V_{b0})^{-1}z=-D_{bp}z\).
This verifies the order and sign in (3).
For \(y=0,1\) the determinants on columns \(b,c\) are respectively \(c-b\) and \((c-b)(bc-1)\).
The pairs \(12,34\) thus give \(1,1\) and \(1,11\), all units at both primes.
Resolving the first component in the corresponding basis recovers two independent \(r\)-vectors, giving exactly the graph of \(-K_{bc}\) in (4).

Every \(V_{ba}\) is integral with an entry one, and the adjugate bounds its inverse norm by \(p^{v_p(R_{ba})}\).
The unnormalized monomial convention gives \(\|\rho_t(B)\|_p=\|B\|_p^t\) by integrality of the coefficient polynomials and the pure extreme powers.
Using the inverse of \(V_{b0}\) forward and of \(V_{bp}\) backward gives exponents \((-1+0.4)tH_b\) and \((2+0.4)tH_b\), respectively.
Both basis changes and their inverses have norm at most one.
The ultrametric entry maximum is submultiplicative, so the worst inverse exponent comes from label two and the worst forward exponent in the other pair from label three.
Hence the exponent in (5) is \(t(2.4H_2-0.6H_3)\le(2.4-60m_*)tH_2<0\).
The reduction of \(I-K_{12}^{-1}K_{34}\) is the identity, so \(K_{12}-K_{34}\) is invertible over \(\mathbb Q_p\) and its rational determinant is nonzero.
The two \(2r\)-dimensional graphs therefore fill the \(4r\)-dimensional space for the fixed \(y,p\).

Over \(\mathbb Q\) the two resulting spaces share exactly the diagonal space tensored with \(E_0\) at that \(y\).
Their sum has dimension \(4r+4r-2r=6r\).
The two disjoint \(y\) coordinates double this to \(12r\).
All later slices lie in the same space and the original ones remain separately selectable.
This proves (1) for every \(4\le j\le N\), including the stacks needed at \(i=5\) and \(i=N\).
Four labels suffice without a claim of minimality.

### Extraction and exact ranks

A map at \(M\) forms arbitrary linear combinations of the old slices, one row per new slice.
This gives maps both ways between \(U=U_{i-1}\) and \(U_i\), and from \(U\) to each padded \(C_a\).
The block \((1,2)\) fits in \(s=4(i-1)r\) dimensions.
For \(C=C_0\) the resulting endomorphism \(D_M\) gives (6) by stacking the \(m\) placements of \(D_M\) among identities in a single map from dimension \(s^m\) to \(ms^m\).
Acting on \(U^{\otimes m}\) gives exactly v2 (5).
Product additivity and restriction monotonicity alone give (7).

Each \(C_a\) has \(r\) independent slices per \(y\) because its active block is invertible and \(w_{iy}\ne0\).
The same count holds for \(C_0-C_p\) by projection to block zero.
For an inserted slice space \(\mathcal C\) of dimension \(2r\) inside \(\mathcal D\), the position tag at \(M\) permits separate selection of every position.
On the opposite side the spans overlap.
At each position the product slices span all words with a letter from \(\mathcal C\) there, in a basis extending one of \(\mathcal C\).
Exactly \((10r)^m\) words avoid those letters everywhere, giving
\[
 r_M(U)=12r,\qquad r_M(C_a)=2r,\qquad
 r_M(X_m)=(12r)^m-(10r)^m.
\]
The last count also holds for every \(E_v\) and for \(Y_v\) above two or three, and gives \(2r\) at length one.
Elsewhere \(Y_v=0\).
Both lengths \(m,m-1\) are available when \(2\le m\le m_*\).

For any \(1\le b<c\le N\) the same inverse and forward bounds give \(\|D_{bp}^{-1}D_{cp}\|_p\le p^{t(2.4H_b-0.6H_c)}<1\).
The two unweighted graphs span \(E_0\oplus E_p\), so the four difference images for both primes span the entire \(3r\)-space.
After fixing all data one can exclude a finite set of primes for the denominators, graph determinants and rank witnesses over all the indicated labels and lengths.
Nonzero witness minors survive and identically zero larger minors stay zero.
This argument gives no uniform exceptional set as the data vary and needs neither two nor three as a good reduction prime.

In [Ope26l](../literature/Ope26l/readme.md), §§2.1–2.2, pp. 9–10, setting the Witt increment to zero in (2.2) uses one polynomial matrix for all labels at a fixed target.
If its target tuple and another tuple coincide in the Witt input space, their common \(r\)-by-\(3r\) value must annihilate all four images just computed.
It must then vanish, contradicting recovery of \(I_r\) at the target.
This uses only constant terms at good primes and imposes no such common value at distinct tuples.

### Ideal matching and the common test

Across \(M\mid A,L,T\) all independent \(AT\) wires have rank one, for arbitrary positive integer packet dimensions \(D,b\).
The two rows of \(W_i\) remain independent by the copies at \(T\), so the \(MT\) wire in (8) gives \(r_M(C_{\rm id})=2r\) even with the fixed padding.
For \(m\) slots the input dimensions in site order are \((2^m mD,2^m,ms^m,(6r)^m mD)\).
The ideal output keeps the middle two dimensions and replaces the first and last by \(2^m mb\) and \((6r)^{m-1}2rmb\).
There is just one tested packet and one common position.
Disjoint tags on both sides of the cut give a block diagonal matrix of rank \(m(2r)(12r)^{m-1}\), unchanged by reordering or adding the tag at \(L\).
The coarser input rank bound \((12r)^m\) gives only \(m\le6\).
Local maps cannot raise the flattening rank.
Dividing the required output-to-input comparison by \((12r)^m\) gives \(m/6\le1-(5/6)^m\), impossible for \(m\ge2\) since \(\sum_{j=0}^{m-1}(5/6)^j<m\).
At \(m=1\) equality leaves this test inconclusive.
Independent crossing wires multiply the ranks on their respective sides of the comparison, yielding exactly \(d_{\rm out}m/6\le d_{\rm in}(1-(5/6)^m)\).

For a common auxiliary tensor and common maps away from the original \(M\), the operation commutes with \(D_M\) on that space.
This proves (10) even for maps depending on the target and residue field.
An exact zero on \(U\) forces zero on \(C\).
Writing \(Z=\mathcal A(C)-(\mathcal A(C)-Z)\), rank subadditivity and (10) bound \(r_M(Z)\) by the sum of the two error ranks, so at least one is \(\ge r\) for (8).
Restriction monotonicity gives \(H(\mathcal A(C))\le H(\mathcal A(U))\).
Invariance under multiplication by \(-1\) and the two-term sum rule therefore give
\[
 \max\{H(\mathcal A(U)),H(\mathcal A(C)-Z)\}\ge H(Z)-w\log 2,
\]
also if either error vanishes, since \(H(0)=-\infty\).
A fixed number of \(o(1)\) losses still gives \(o(1)\).
The proposed separate bounds thus require \(\eta-\epsilon\le w\log 2+o(1)\), excluding a fixed positive excess.
In the notation of Ope26l, p. 54, the corresponding difference would be \((c_0-5e)nB\).
The source's hypotheses cannot be inferred for \(J_i\).
In particular, reading the binary transport as a single channel would give \(\log(3)>1=n\) in place of Definition 8.1 (8.2), p. 37, independently of its discrepancy assumptions.

I checked (11.3), (11.6) and §§12.1–12.2, especially (12.3)–(12.5), against Ope26l, pp. 50–57.
Here \(D,b\) denote the whole packet dimensions \(d_V^n,b_{\rm source}^n\).
The actual test supplies both \(AT\) wires once and keeps the independent guess \(j\) at \(A,T\) alone.
For this fixed \(j\) the matched error factors as \(U^{\otimes(m-1)}\otimes(\mathcal A(C)-C_{\rm id})\) up to tags and order.
For \(m\ge2\), deleting \(j\) from all mismatches retains every possible insertion among the remaining slots once, giving \(X_{m-1}\otimes\mathcal A(U)\) with the increasing relabeling onto the complement of \(j\).
There is no mismatch for \(m=1\).
The source explicitly defines the ideal sum separately on pp. 56–57.
The shorthand about annihilation and matching in [Ope26l-U001, §3](../literature/Ope26l/Yin_U001.md#ope26l-u001) applies to the ideal behavior only.
It cannot justify exact matching by the actual test with transport errors.
The candidate respects this distinction, and (11) leaves possible cancellation in a combined estimate open.

### Functional accounting and source scope

The shared binary index on \(A,L,M\) times \(I_{MT}(6r)\) has slices given by the diagonal basis at \(A,L\) times the full \(6r\)-basis at \(T\).
The resulting mutual restrictions at \(M\) justify the equality for \(H(U)\).
Under product additivity and the shared-index rule this gives
\[
 H(U)=W(\{A,L,M\})\log2+|MT|\log(6r),\qquad
 H(C_{\rm id})=H(W_i)+|MT|\log r+|AT|\log b .
\]
The usual actual test costs at most \(mH(U)+|AT|(\log m+\log D)\) by (7).
For the ideal sum the tag already agrees at \(A,M\), so the copying premise applies with endpoints \(A,M\) and destination \(L\).
Only after copying are there disjoint blocks at all four sites.
The direct sum of \(m\) equal-valued blocks adds \(w\log m\) to \((m-1)H(U)+H(C_{\rm id})\).
Subtracting the copying upper bound and charging the guess leaves coefficient \(w-|AL|-|LM|+|AM|-|AT|\) on \(\log m\), with net packet cost \(|AT|\log(D/b)\).
Even positive gain gives no identification of the two tensors.

I found the source identifications adequate for these comparisons.
Ope26l, pp. 41–42, gives the placement and direct sum conventions and (9.2)–(9.3), with natural logarithms and segment width equal to length.
Lemma 10.2 and Corollary 10.3, pp. 48–49, give the stated copying cost and its residue version.
For Proposition 9.4, pp. 44–45, one fixes a totally imaginary field such as \(\mathbb Q(\mathrm i)\), a finite list of nonzero characteristic-zero tensors, lengths and placements first.
Along unramified degree-one places over primes \(q\to\infty\), all formats used must fit fixed width and \(q^{D_0}\) entry bounds for a fixed \(D_0\).
The same residue functional serves the finite calculation, with scalar invariance up to \(o(1)\) by applying scalar restrictions both ways.
Only the fixed list is compared to characteristic-zero values.
The [recorded inspection](../literature/Ope26l/Yin_U001.md#ope26l-u001) of Lemma 9.2 and Propositions 9.3–9.4 is conditional on Theorem 9.1.
I checked the statement and normalizations of [Ope26k, Theorem A.1](../literature/Ope26k/Yin_U001.md#ope26k-u001), pp. 5–6, without auditing existence or assuming it for the rank proof.

The deduction uses neither v1 nor the signed height and denominator conclusions of v2.
This review covers only the v2 interfaces used here and does not certify the full external arguments, the source's Hermite transports, a general obstruction for moving Witt inputs, or a proof of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v3.md#statement) | All hypotheses, (1)–(2), extraction, reductions and stated decoder consequences. |
| [Finding](#finding) | [Graphs](../../claims/Yin_C_G0928_v3.md#graphs) | Slice conventions, signs, basis determinants and both graph maps (3)–(4). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0928_v3.md#separation) | Both prime estimates, all constants in (5), complementary graphs and full saturation. |
| [Finding](#finding) | [Extraction](../../claims/Yin_C_G0928_v3.md#extraction) | Padded maps, (6)–(7), every insertion rank, both lengths and good reductions. |
| [Finding](#finding) | [Equalizer](../../claims/Yin_C_G0928_v3.md#equalizer) | Every pair of labels, four images and the coincident-tuple obstruction at order zero. |
| [Finding](#finding) | [Ideal matching](../../claims/Yin_C_G0928_v3.md#rank) | Dimensions, (8)–(9), rank comparison, endpoints and independent crossing wires. |
| [Finding](#finding) | [Two errors](../../claims/Yin_C_G0928_v3.md#errors) | Common test, (10)–(11), strict margin and exact grouping of mismatches. |
| [Finding](#finding) | [Wire costs](../../claims/Yin_C_G0928_v3.md#wires) | Mutual restrictions, shared indices, copying, direct sum and net costs. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0928_v3.md#scope) | Actual inputs, external comparisons, order of limits and excluded conclusions. |
| [Finding](#finding) | [v2 conventions](../../claims/Yin_C_G0928_v2.md#statement) | Full root list, measure, traces and definitions of the placewise insertions only. |
| [Finding](#finding) | [v2 parameters](../../claims/Yin_C_G0928_v2.md#parameters) | Residue exponents, prime-to-six multipliers, initial size, spacing and caps. |
| [Finding](#finding) | [v2 probes](../../claims/Yin_C_G0928_v2.md#probes) | Integral matrices, representatives, symmetric powers and block orientation. |
| [Finding](#finding) | [v2 tensors](../../claims/Yin_C_G0928_v2.md#tensors) | Four sites, row copies, stacks, padding and insertion (5). |
| [Finding](#finding) | [v2 valuations](../../claims/Yin_C_G0928_v2.md#height) | Finite maximum norm and (8) at every label for integral inputs. |
| [Finding](#finding) | [v2 determinants](../../claims/Yin_C_G0928_v2.md#torsion) | Nontorsion invertibility and (12) at both primes throughout the stated measure range. |
| [Finding](#finding) | [v2 example](../../claims/Yin_C_G0928_v2.md#example) | Identification and admissibility of the unpadded degree-ten example. |
| [Finding](#finding) | [Coefficient powering](../../claims/Yin_C_G0904_v244.md#digits) | Contraction for the full list at two and three. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) at the preceding prime power. |
| [Finding](#finding) | [Residue orders](../../claims/Yin_C_G0910_v8.md#finite-primes) | Residue degree and unit exponent only. |
| [Finding](#finding) | [McM02](../literature/McM02/Yin_U002.md#small-canonical-spectrum) | Table 6, first polynomial only. |
| [Finding](#finding) | [Ope26l](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Formal constant terms, conditional functional conventions and actual versus ideal tests at the passages specified above. |
| [Finding](#finding) | [Ope26k](../literature/Ope26k/Yin_U001.md#ope26k-u001) | Theorem A.1 statement and conventions only. |
