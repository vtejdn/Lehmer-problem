---
author: Yin
---

# Divisibility on root neighborhoods and Frobenius matching depths

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T08:24 UTC a separate Codex reviewer for Yin checked the entire [fixed candidate](../../claims/Yin_C_G0930_v3.md#statement), SHA-256 `EBD4C0EA4AAF5B8BC8A071505048074EC0C42A61173DE8B60456970FCCA2B795`.
I took no part in development and received no proposer discussion or prior verdict on this candidate.
I formed my findings from the statements, proofs and necessary mathematical inputs before consulting the earlier reviews of those inputs.

**The proof passes at its stated scope.**
I support adoption of (1)–(8) and the qualified applications in this version.
The estimate for a fixed polynomial concerns the average of local Taylor minima, with content charged separately.
The actual depths concern one simultaneous lift at a time.
Even with squarefree reduction and bounded block cycles the determinant conclusion concerns divisibility throughout the indicated balls.
This finding makes no adoption or Task decision.

### Record hypotheses and the action on roots

The [cited contract](../../tasks/Yin_T_G0002_v1.md#contract) and the [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) agree on the total logarithmic measure used here.
Along shrinking strict records \(0<\mu\to0\), coefficient finiteness forces \(d\to\infty\).
A positive-measure factor of smaller degree would violate minimality, and the two endpoint coefficients force a unit once \(M(P)<2\).
[Smyth, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity eventually since \(M(P)\) falls below the plastic number.
No root equals its inverse.

For a torsion-quotient class of size \(s\), its product is a unit of height \(s\mu/d\).
Distinct classes have distinct products since equality would make the quotient of their representatives a root of unity.
Transitivity gives degree \(d/s\), hence the same positive total measure.
Strict decrease forces \(s=1\), so **all** positive powers have \(d\) distinct images, even for exponents growing with the record.
This checks both the [class argument](../../claims/Yin_C_G0345_v264.md#labels) and the use of the [norm argument](../../claims/Yin_C_G0345_v421.md#norm) in C904 v82.
Only this descent is needed from the latter argument.

The compressed labels are now the \(g=d/2\) inverse pairs.
For two distinct labels in a nonsingleton block the representatives are independent by equality of their positive heights and exclusion of torsion ratios and products.
Their joint degree is at most \(2db\), so [AD99, Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001) with \(2\kappa(2)=212\) gives \(b\gg_M d/\log^{212}(3d)\) at a fixed ceiling \(\mu\le M\).
In [C345 v270](../../claims/Yin_C_G0345_v270.md#partition) the [primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) and [classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) apply at this same compressed degree.
The block kernel has projected index at most \(u!<b!/2\) eventually, so its derived group projects onto each natural \(A_b\).
A diagonal link would identify point stabilizers across linked blocks and give a block of size between two and \(u\), contradicting the same size bound.
Thus the alternating actions are independent on labels.

To lift them, in the oriented case the supported cycles of [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) act purely on either canonical half in each block.
In the other case a three-cycle lift \(h\) has \(h^6=1\).
Its fourth power induces the original cycle, fixes the other roots and has sign product \(+1\) on the triple since its cube is trivial.
A supported double flip cancels the two negative signs if present.
These pure cycles generate the required product in \(G\).
The asymptotic uses of \(u\) below refer to this choice with \(u\ll\log^{212}(3d)\).
An arbitrary singleton partition would not supply that estimate.

### Local minima and symmetrization

For rational depths substitute \(Z_i=\eta_B U_i\) with \(\nu_v(\eta_B)=t_B\).
Dividing each polynomial by a coefficient of minimum valuation gives nonzero reduction, whose product remains nonzero.
Thus (1) is additive on products.
An evaluation realizing the minimum exists over some finite extension since a nonzero reduction cannot vanish on every tuple over the infinite algebraic residue field.
Positive depths keep every coordinate a unit, so clearing Laurent exponents by any permitted monomial leaves the minimum unchanged.
For real depths the finite minimum is continuous and equals the infimum of evaluations over finite extensions by rational approximation from above.
Attainment at an irrational depth is unnecessary.

In particular \(F=P(X_1)+p^N\) has exact valuation \(N\) at \(x\) but \(J_{v,t}\le dt\) by the leading Taylor coefficient.
One can take \(N>dt\).
Even testing only the base local field can overstate the minimum.
For \(P=X^2-5X+1\) at the split prime \(5\), choose the root reducing to \(2\).
On its depth-one ball \(F=(X-2)^5-5^4(X-2)\) becomes \(5^5(U^5-U)\) with \(X=2+5U\).
The Taylor minimum is five by integral translation, whereas every evaluation on this ball over \(\mathbb Q_5\) has valuation at least six.

In a block, scaling each linear factor at \(y_i\) costs \(\min(t,\nu_v(y_i-y_j))\).
Its normalized reduction has degree one precisely for roots in the closed ball, including equality at the boundary.
The total cost is at most \(s_B\).
Changing the nonleading coefficients by terms of valuation strictly above \(s_B\) leaves that reduction unchanged since \(y_i\) and \(\eta_B\) are integral.
Factoring again counts the same roots with multiplicity in each distinct ball.
The balls are disjoint or equal, so the counts give a simultaneous ordering and the asserted inclusion of coefficient balls.

The symmetric product has individual degree at most \(b!D\) and coefficient minimum \(b!c\).
At each step the leading exponent tuple is decreasing in the weak sense by symmetry.
Lexicographic elimination subtracts the leading coefficient times \(\prod_j e_j^{a_j-a_{j+1}}\), where \(a_{b+1}=0\).
This product has leading coefficient one, total degree \(a_1\) in the generators and individual degree at most \(a_1\) in the original variables.
The strictly decreasing leading terms stay in a finite box.
Integral expansion in either direction of this calculation forces the coefficient minimum of \(Q\) to equal \(b!c\), also when \(p\mid b!\).
Translation by the integral vector \(e(y)\) and its inverse preserve that minimum.
For rational \(s'>s_B\), scaling the translated variables costs at most \(b!D s'\) on a coefficient attaining the minimum.
The image inclusion therefore bounds the root-ball minimum **above** by \(b!(c+Ds')\).
Multiplicativity identifies it with the sum over all permutations.
Letting \(s'\downarrow s_B\) gives mean excess at most \(Ds_B\).
Every excess over \(c\) is nonnegative, so restriction to \(A_b\) costs at most a factor of two, harmless also for \(b=1\).

### Several blocks, places and minors

Fix the permutations of the later blocks.
Write the translated polynomial as \(\sum_{\lambda,\alpha}c_{\lambda\alpha}X_1^\lambda Z'^\alpha\), with \(X_1\) denoting the entire first block and \(w(\alpha)\) the later weight.
Choose \(\alpha\) minimizing \(\min_\lambda\nu_v(c_{\lambda\alpha})+w(\alpha)\) before averaging the first block.
Keeping that increment coefficient gives an upper bound and costs at most \(2Ds_1\) above the chosen minimum.
Interchanging the two minima now permits fixing a single \(\lambda\) whose original coefficient polynomial has minimum \(c_p(F)\), independently of the later permutations.
Induction applies to that polynomial with the same individual degree bound.
This proves (3) with additive losses, including constant polynomials.

For the maximizing center the diagonal terms of \(s_B^2\) sum to at most \(t_Bs_B\).
Ultrametricity bounds each ordered off-diagonal term by \(t_B\nu_v(y_j-y_k)\).
Hence \(s_B\le t_B+\sqrt{t_BD_B}\).
The ordered differences used across all blocks form a subset of the full discriminant differences, all of nonnegative valuation.
Cauchy–Schwarz gives (4) with coefficient one on both terms.

For \(v=\tau^{-1}v_0\), rational coefficients give the same Taylor valuations at \(x,v\) as at \(\tau x,v_0\).
By transitivity and equal local degrees the fraction of elements giving \(v\) is \([L_v:\mathbb Q_p]/[L:\mathbb Q]\), so the weights sum to one with no second ramification factor.
On \(\tau A\) the right factor permutes only positions within blocks.
This proves (2) for common \(t\), and the stated variant for choices fixed on each coset.
An arbitrary assignment of different radii at conjugate places need not have this invariance.

For a fixed nonzero minor of size \(r\ge1\), every row contributes at most \(p(K-1)\) in absolute exponent per label.
Collecting terms can only shrink the width, so \(D=2rp(K-1)\) suffices.
For a separable monic integer polynomial \(R\) of degree \(m\) and log measure \(H\), squaring the product of the Vandermonde row bounds gives
\[
 v_p(\operatorname{disc}R)\log p\le\log|\operatorname{disc}R|
 \le m\log m+2(m-1)H .
\]
Thus (2) after subtracting content and multiplying by \((\log p)/r\) costs at most \(4p(K-1)\log p\,(ut+\sqrt{utD_p})\).
Since \(D_p=O_p(d\log d)\) and \(u\ll\log^{212}(3d)\), the bound is \(O_{p,K,t}(u+\sqrt{ud\log d})=o(d)\).
This gives (5) uniformly in the minor with the same polynomial used across places.
There is no bound here on the content itself or reliance on the [common-minor estimate](../../claims/Yin_C_G0930_v1.md#statement).

### Matching and actual depths

For the DVR \(\mathbb Z_{(p)}\) and finite Galois \(L/\mathbb Q\), residue fields are finite and separable.
The decomposition group therefore supplies a lift of arithmetic Frobenius even at a ramified prime.
The resulting simultaneous congruences have depth at least \(1/e_v\).
Inversion on units preserves the valuation of a difference, and taking equal positive integral powers cannot decrease it.
Independent depth-one perturbations thus preserve these inequalities with the same matching.
They need not be Galois conjugates.
With distinct residues the mixed label list consists of the complement of \(S\) and \(\pi(S)\), giving bijectivity exactly for \(\pi(S)=S\).
The set criterion alone does not justify a prescribed sign pattern or membership in a particular subgroup.

For squarefree reduction the simple roots lift in an unramified extension and the match on roots is unique.
Write \(x_i=\omega(1+z)\) with \(\omega\) the Teichmüller representative of the residue of \(x_i\).
Then \(\sigma\omega=\omega^p\) and \(\nu_v((1+z)^p-1)\ge\nu_v(z)+1\) for \(\nu_v(z)\ge1\), also at \(p=2\).
Comparison with \(\sigma z\) gives \(t_i=\nu_v(z)\) as claimed.
In all reductions the unequal heights \(p\mu/d\) and \(\mu/d\) rule out \(x_i^p=\sigma x_i\).
Applying the isometry \(\sigma\) and allowing inversion gives \(t_{\pi(i)}=t_i\), hence constancy of \(T_B\) along block cycles.

The \(k\) power lists have simple roots by strictness and are disjoint by their distinct positive heights.
Their union has monic integral polynomial by Galois invariance and integrality, with degree \(kd\) and log measure \(\mu(p^k-1)/(p-1)\).
For \(a<b'<k\) successive nodes in the displayed chain compare the \(p^{b'-j-1}\)-th powers of \(\sigma^j(x_i^p)\) and \(\sigma^{j+1}x_i\).
Every step, hence the endpoint difference, has valuation at least \(t_i\).
For each layer pair the upper-layer nodes distinguish all \(2g\) matches, including inverses, and the layers distinguish different pairs.
Counting both orders gives the lower bound \(4\binom{k}{2}\sum_i t_i\) for the discriminant valuation.
Multiplication by \(\log p\) and the Vandermonde estimate give (8) at a single place with no averaging loss.
With \(k=\lfloor\log_p(1/\mu)\rfloor\) eventually at least two, the log measure is at most \(1/(p-1)\).
Division gives \(O_p(d(\log(kd)+1)/(k-1))=o(d\log d)\) since \(k\to\infty\).

For label period \(f\) the same chain ends at \(x_i^\epsilon\).
Taking out a unit gives depth at least \(t_i\) for \(x_i^{p^f-\epsilon}-1\).
If \(f\le\log d/(8\log p)\), then \(1\le n=p^f-\epsilon\le d^{1/8}+1\le d^{1/4}\) eventually.
The integer \(P_{[n]}(1)\ne0\) has valuation at least \(t_i\) by integrality of all other factors.
For \(h=\lceil d^{5/8}\rceil\le d\), the confluent bound with \(N=d+h\le2d\) yields
\[
 t_i\log p\le\log|P_{[n]}(1)|
 \le \frac{d\log(2d)+2dn\mu}{h}+h\log(2ed/h)
 =O(d^{5/8}\log d)=o(d^{3/4}).
\]
Here the polynomial is separable of degree \(d\), its log measure is \(n\mu\), and the divided derivative rows cost \(\binom{N-1}{j}\) apart from \(\sqrt N\).
Thus any depth above \(d^{3/4}\) occurs on more than \(\log d/(8\log p)\) labels of equal depth.
The maximum is therefore at most \(d^{3/4}+(8\log p/\log d)\sum_i t_i=o(d)\), uniformly in place and lift.

On each block cycle of length \(\ell\) with maximum \(T>d^{3/4}\), a maximizing label has orbit length \(f\) divisible by \(\ell\).
Its orbit contributes \(fT\) to the label sum, whereas the blocks contribute \(\ell T\le(8L_p\log p/\log d)fT\).
The chosen orbits are disjoint across block cycles.
Adding at most \(ud^{3/4}\) proves (7) and gives \(o(d)\) for bounded \(L_p\) since \(ud^{3/4}=o(d)\) for the stated record partition.

### Transport, controls and limits

Keep \(\sigma\) fixed at \(v_0\) when evaluating \(\tau x\).
In the original coordinates this is \(\tau^{-1}\sigma\tau\) at \(\tau^{-1}v_0\).
If \(\bar\tau\) acts on labels, the maximum in position block \(B\) for \(\tau x\) is \(T_{\bar\tau B}(x)\) by inversion invariance.
This is constant on \(\tau A\), and matched blocks have equal maxima.
Perturbing each coordinate to at least its block maximum preserves every lower bound \(t_i\), without asserting equality of perturbed depths.
In the squarefree case \(D_p=0\) and matching is unique, so (3)–(4) bound the normalized excess per rank by \(4p(K-1)\log p\sum_B T_B=o(d)\) for bounded \(L_p\).
For growing cycles (7) retains \(L_p\), and collisions can introduce the square-root cost in (4).

For \(\Phi_q\) with \(q\ne p\) prime, multiplication by \(p\) permutes the nonzero indices modulo \(q\).
The full permutation evaluation thus gets no new rows from the whole powered list.
At \(q=5,p=2\) powering only the first entry repeats \(\zeta^2\).
The layers can coincide and the actual depths can be infinite.
These controls use no alternating action.
The proof gives neither the analogous excess bound for the valuation of a selected minor at the exact tuple nor a uniform Mahler gap.

### Sources and prior coverage

The cited inputs suffice mathematically.
I checked [Xia24, arXiv v3, §2.1, p. 7](../literature/Xia24/Yin_U001.md#almost) for the factor \(-\log|z|_v=w_v\nu_v(z)\log p\) and the [retained Stacks passages](../literature/The26b/Yin_U001.md#the26b-u001) for Tags 09EC, 09ED and 09E8, including the short surjectivity proof but without reauditing its ancestors.
The [height convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and [unramified digits](../literature/Bui15/Yin_U001.md#bui15-u001) agree with these uses.

For source completeness, v3 leaves two classical identifications implicit.
I checked J. S. Milne, [Fields and Galois Theory](../../literature/pdf/Mil22.pdf#page=110), Kea Books, 2022, Chapter 5, Theorem 5.36 and its proof, printed pp. 99–101 (PDF 109–111).
The theorem covers any commutative coefficient ring with identity.
Its graded leading-term subtraction identifies the symmetric representation, with the finite box and valuation controls checked above for v3's lexicographic order.
I used the edition identified on the PDF title and copyright pages without assuming identical pagination in the course notes.
I also checked [Mahler, Theorem 1](../../literature/pdf/Mah64--reprint.pdf#page=6), original p. 261 (2019 reprint p. 636), and the row estimate on pp. 257–258 for degrees \(d\) and \(kd\).
These locators supply attribution for the local calculations and can accompany the corresponding uses in any adoption.
The [divided derivative convention](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) agrees with the application of C345 v73.

I compared the prior independent findings on [records](Yin_R_G0562_v1223.md#finding), [norm descent](Yin_R_G0562_v1725.md#finding), [alternating factors](Yin_R_G0562_v270.md#finding), [lifts](Yin_R_G0562_v274.md#finding), [simple roots](Yin_R_G0562_v1967.md#finding) and [confluence](Yin_R_G0562_v73.md#endpoint-height-review) at the interfaces used above.
I rely on the existing reviewed [block bound](Yin_R_G0562_v264.md#finding), [primitive reduction](Yin_R_G0562_v268.md#finding) and [classical exclusion](Yin_R_G0562_v269.md#finding) for their underlying results.
This is a mathematical proof review of v3, with no new full audit of those antecedent chains, external proofs or other versions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0930_v3.md#statement) | Entire proposition, hypotheses, normalization and separation of the two conclusions. |
| [Finding](#finding) | [Taylor coefficients](../../claims/Yin_C_G0930_v3.md#jets) | Record specialization, Laurent widths, local depths, ordered differences and (1)–(2). |
| [Finding](#finding) | [Root balls](../../claims/Yin_C_G0930_v3.md#balls) | Gauss minima, finite extensions, real depths, perturbations and root counts. |
| [Finding](#finding) | [Symmetrization](../../claims/Yin_C_G0930_v3.md#symmetric) | Individual and total degrees, content, image inclusion, permutation average and parity. |
| [Finding](#finding) | [Several blocks](../../claims/Yin_C_G0930_v3.md#average) | Induction, clustering, (3)–(4), weighted places, right factors and allowed radii. |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G0930_v3.md#minors) | Degree width, discriminant, fixed parameters and excess per rank in (5). |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0930_v3.md#matching) | Residue lift, ramification, perturbations, mixed labels, signs and simple residues. |
| [Finding](#finding) | [Actual depths](../../claims/Yin_C_G0930_v3.md#depth) | All of (6)–(8), including the power layers, confluence, both signs and cycle counts. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0930_v3.md#controls) | Transport of maxima, precision, squarefree bounded cycles, cyclotomic examples and remaining limitations. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Definition and comparison of scope only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0901_v163.md#rows) | Degree growth, unit and reciprocal reduction and all positive powers. |
| [Finding](#finding) | [Alternating actions](../../claims/Yin_C_G0345_v270.md#statement) | Bounded measure at large compressed degree, pair blocks, count and product action. |
| [Finding](#finding) | [Block kernel](../../claims/Yin_C_G0345_v270.md#partition) | Canonical minimal blocks and independent natural factors on labels. |
| [Finding](#finding) | [Signed lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Supported double flips or pure action on the canonical halves. |
| [Finding](#finding) | [Normalized places](../literature/Xia24/Yin_U001.md#almost) | Finite-place absolute values and weights only. |
| [Finding](#finding) | [Residue action](../literature/The26b/Yin_U001.md#the26b-u001) | Decomposition group, lift at every prime and ramification normalization. |
| [Finding](#finding) | [Simple roots](../../claims/Yin_C_G0904_v244.md#local) | Exact Teichmüller distance at squarefree reduction, including the binary prime. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0904_v82.md#records) | Strict minimality excludes torsion quotients on the original list. |
| [Finding](#finding) | [Circle estimate](../../claims/Yin_C_G0345_v73.md#statement) | Finite inequality for a separable monic integer polynomial at every admissible multiplicity. |
| [Finding](#finding) | [Confluent estimate](../../claims/Yin_C_G0345_v73.md#determinant) | Normalized derivative rows, binomial cost and substitution at the powered polynomial. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v264.md#labels) | Equal total measure and identification of multiplicative labels. |
| [Finding](#finding) | [Block size](../../claims/Yin_C_G0345_v264.md#block) | Two independent labels, pair degree and exponent 212. |
| [Finding](#finding) | [Norm competitor](../../claims/Yin_C_G0345_v421.md#norm) | Only the equal-measure descent used for original strict records. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strictly subplastic multiplicative measure for the nonzero nontorsion algebraic integer. |
| [Finding](#finding) | [Two heights](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for a pair of independent conjugates with bounded joint degree. |
| [Finding](#finding) | [Heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute versus total logarithmic measure and positivity for nontorsion units. |
| [Finding](#finding) | [Digits](../literature/Bui15/Yin_U001.md#bui15-u001) | Arithmetic Frobenius on unramified Teichmüller representatives. |
| [Finding](#finding) | [Confluence](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Lemma 4 and its divided derivatives only. |
| [Finding](#finding) | [Symmetric functions](../../literature/pdf/Mil22.pdf#page=110) | Theorem 5.36 in the retained 2022 book, for attribution. |
| [Finding](#finding) | [Discriminant bound](../../literature/pdf/Mah64--reprint.pdf#page=6) | Theorem 1 for both monic polynomials, with the row calculation checked directly. |
