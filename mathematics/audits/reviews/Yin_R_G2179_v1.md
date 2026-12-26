---
author: Yin
---

# Independent review of the entropy threshold for sums of periodic points

## Finding

At 2026-12-26T14:55 UTC I found no mathematical gap in the full [C933 v143 candidate](../../claims/Yin_C_G0933_v143.md#statement) at its stated scope.
In particular (4) holds for each fixed positive threshold up to one, with arbitrary laws within the independent summands.
The primary and lifting applications hold under their respective extra hypotheses.
The comparison for arbitrary laws establishes (20) and explains the failure of the threshold conclusion for mixtures on the indicated hypothetical sequences.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, questions to test, original objective and startup facts.
I verified all 29,763 working bytes, lines 1–503 of `mathematics/claims/Yin_C_G0933_v143.md`, SHA-256 `54462B2224DA35E64FAF900C5270312239D3EADEF63B6543FDE88F584846FCA8`.
I formed my initial findings from the candidate and the mathematical passages of its inputs before checking earlier decisions, source evidence and the findings and bindings below.
I used no development dialogue, author defense or prior verdict on v143.

### The subgroup and its window

A torsion root would force all conjugates to be roots of unity.
Consequently the shift spectrum gives a nonsingular integer matrix \(P(S)\), and multiplication by it identifies \(K\) with \(\mathbb Z^n/P(S)\mathbb Z^n\).
Factoring the absolute determinant over the shift eigenvalues gives (1), since \(|1-\beta^n|\le 2\max(1,|\beta|)^n\).
On coefficient columns multiplication by \(T\) uses \(S^{\mathsf T}\), so characters of the quotient by the relations are precisely the points of \(K\).
This part of v66 needs only nonsingularity.
For \(U\) the identity \(\chi_x(\alpha g)=\chi_{Sx}(g)\) gives closure of \(J_U\) under multiplication by the generator of \(O\).
Summation over \(U\) detects its annihilator, while summation over \(R\) detects \(x=0\) because some power detects each nonzero \(x\).
The resulting index is exactly \(|U|\), including for a nonmaximal order.

In v68 (1) the maximum precedes the expectation and the exponent counts the original positions.
The full Gram updates at omissions have mass one.
The limiting leverage \(1-e^{-2\mu}<1/2\) and the extra factor in the Gaussian tail yield the exponential error at fixed input.
Prescribing maximizing values on disjoint translated copies forces one value of their sum, giving a lower bound by the product of those maxima.
Replication thus removes the initial constant before the parameters vary.
Monic division identifies this experiment with evaluation in \(O\), and the empty mask gives equality in (5).

For fixed \(D\) the centered coefficients, including those at omitted sites, have modulus \(1/2\).
A half-open cell bounds a real difference strictly by \(R_\sigma\), and the two side lengths \(R_\sigma/\sqrt2\) give the same strict modulus bound at a complex place.
Counting both conjugates gives \(|N_{F/\mathbb Q}y|<e^{(L-1)\mu}<e^b\) for distinct values in one cell.
In one fiber \(yO\subseteq J_U\) forces the reverse bound by the multiplication determinant.
This proves (6) by counting the intervals in each of the \(d\) real coordinates.
It bounds the number of distinct evaluations merged, even if many words already gave one evaluation.
For two conditionally independent samples with the same mask, the collision probability is bounded by the largest merged mass.
Character averaging gives the squared cosine factors, and independent retention gives (7) with the factor \(|U|\) restored.

### Entropy, cyclic translation and independence

For \(Y=Z-Z'\) with an independent copy, \(H(Y)\ge H(Y\mid Z')=H(Z)\).
The unconditional moment \(c_j(Y)=|c_j(Z)|^2\) gives \(\mathbb E\sin^2(\pi Y_j)=(1-|c_j(Z)|^2)/2\), cancelling the factor two in the logarithm bound.
All weights are positive since \(\rho\le1/2\).
The finite entropy inequality follows by Jensen on the positive masses, giving (8) even with restricted support.

For any weights \(a_j\) on the period, the masks satisfy
\[
 \sum_{s=0}^{n-1}\sum_{l\in M_s} a_{(s+l)\bmod n}
   = L\sum_{j\in I}a_j .
\]
For each pair \((l,j)\) there is exactly one \(s=j-l\bmod n\).
The translated law has the same entropy because \(S\) permutes \(U\).
Its evaluation window always uses exponents starting at zero, even across the seam.
Repeated coordinates when \(L>n\) keep separate retention trials and bits.
Taking \(a_j=1\) and \(a_j=1-|c_j(Z)|^2\) gives both averages.
The negative term uses \(L\mu\ge b\) and \(\gamma_A\ge0\), while the positive term uses \(L\mu<b+\mu\).

The deterministic translate contributes a unit phase.
Mutual independence of the points gives the product of the marginal means at each fixed position.
On the common set \(I_t(X)\) every factor has positive modulus, so \(1-u\le-\log u\) applied to their squared moduli bounds the sum of deficiencies by \(2\log(1/t)\), zero at \(t=1\).
Bounding each \(b_i+\mu\) by \(b_*+\mu\) now gives exactly the last term of (11).
Addition is deterministic and the inputs are independent, so \(H(X)\le H((X^{(i)})_i)=\sum_i H(X^{(i)})\) even with overlaps and coincidences.
Trivial summands can be dropped, and a deterministic output satisfies (4) directly.

Under (2)–(3), \(\lambda\to\infty\) and \(b_*+d\log(2n)=o(w)\) with \(w=o(\lambda)\).
Disjoint blocks preserve independence.
The sum subgroup in each block has log order at most the block total by surjectivity of addition, so its length is eventually at most \(n\).
The cell error is \(O((B/w+1)d\log(2n))=o(\lambda)\).
For fixed \(t>0\) and fixed sufficiently large \(A\), eventually \(A\mu\le1/2\) and the last term is also \(o(\lambda)\).
Since \(1-\gamma_A\eta\ge0\), using the original \(B\) in place of the smaller grouped total preserves the upper bound.
The normalized excess over \((1-\eta)B\) has upper limit at most \(Ce^{-cA}\) because \(\eta B/\lambda\le1+o(1)\).
Only then may \(A\) increase.
This proves (4), since \(B/\lambda\le1+o(1)\).
If \(H(X)/\lambda\ge h>0\) for fixed \(h\), the fraction below \(t\) is at least \(h-o(1)\).
For a shift-invariant output the threshold fraction is zero or one, so it must eventually be zero for each fixed \(t>0\), forcing the common moment to vanish in the limit.
The real-part consequence follows by taking the upper limit before decreasing \(t\).

### The first residues and the external input

The CRT idempotents modulo \(|K|\) commute with \(S\) and project onto the primary components.
The component log orders sum to \(\log|K|\le\lambda+d\log2\), so (12) suffices under (2) for independent components with arbitrary dependence inside each component.
The character pairing identifies the dual of \(R/pR\) with \(K[p]\).
For the quotient needed here, (13) kills both defining relations and intertwines \(T\) with \(S\).
The shifts of \(e_0\) span the integer lattice, proving surjectivity, and the two lattice determinants have equal absolute value.
Thus \(K/pK\simeq R/pR\) equivariantly.
Multiplication by \(p\) is invertible on the other components.
The gcd quotient in (14) has dimension at most \(d\), and multiplying by \(p^{a-1}\) maps the first layer onto the \(a\)-th.
Counting successive indices proves the entropy bound also for dependent digits.
Only for \(p\nmid n\) is separability of \(T^n-1\) used to split the quotient into fields.

I accept the three-term specialization of Ope26u, relative Theorem B, family 383 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, as an external mathematical input on the evidence in U001 and R1812.
For each twist in v2 take the enlarged field itself as base and extension.
The relative degree bound is one, the relative ramification charge vanishes and the exceptional polynomial for \(r=2\) is one.
The constant for fixed \(\varepsilon,u>0\) precedes the varying field.
For \(x=\xi^{-1}\alpha^k\) nontorsion ensures \(x\ne1\), so \((x,-1,1-x)\) is a zero-sum triple with nonzero entries.
The unit gives orders \(0,0,v_{\mathfrak q}(1-x)\), so each prime dividing \(1-x\) contributes once.
The projective height dominates \(h(x)=kh(\alpha)\), with a single division by the enlarged field degree in both height and radical.
This is the inequality required in v2 (3).
The recorded declaration, definitions, immediate proof interfaces and published kernel and Comparator evidence distinguish the solution from the challenge containing a placeholder.
The separate four-term minimality issue has no bearing on triples.
I did not rebuild the formalization, replay kernels or audit the transitive external proof.

In v2 with separation exponent \(\kappa/2\), put \(\theta=(\kappa/2)/(1+\kappa/2)\).
At index \(s\) the normalized main term \(\varphi(s)h(\alpha)\) is at least \(s^{\theta-o(1)}\) by Voutier.
The twist count is at most \(s^{\theta/8}\) and the enlarged degree at most \(s\).
Taking \(u=\theta/4\) makes the summed field cost \(O_{\varepsilon,\kappa}(s^{3\theta/8}(1+\log s+\mu))\), negligible here.
The unwanted cyclotomic degrees are \(o(\varphi(s))\), and the combined coefficient errors are \(s^{o(1)}\).
The lower limit precedes \(\varepsilon\downarrow0\).
The inequality \(\mathbf1_{v=1}\ge2-v\) for positive valuations and separability away from primes dividing \(s\) recover the simple exact-order weight.
Ope26u enters v143 through (17) only.
In particular the proof of (16) and the applications relying on it inherit that input.
The threshold proof, the upper norm estimate in (19) and the pressure comparison do not require it.

### The image of the order and the higher digits

The coefficient bounds force \(d\to\infty\), and \(1\le |P(0)|\le e^\mu<2\) eventually gives a unit.
Multiplication by \(d\) converts v2 (1) to (17) since \(dh(\alpha)=\mu\).
The common relative error tends to zero over the retained divisors because their minimum tends to infinity.
Their weights sum with error \(o(n\mu)\) by the totient identity.
The omitted totients cost at most \(d^{1+\kappa/2}\tau(n)=o(n)\) by the fixed separation.
This recomputes the sum beyond the degree squared example in v97.
Exact orders give disjoint ideals, and divisibility at \(n\) suffices even if multiplicity has increased.
Deleting characteristics dividing \(n\) costs at most \(d\log n\) since the product of the distinct residue fields over \(p\) is an image of the ring of integers modulo \(p\).

Let \(f:\mathcal O_F\to D\) be the CRT map.
Distinct maximal ideals are comaximal and the ring has identity, so \(f\) is onto.
The additive surjection
\[
  \mathcal O_F/O\longrightarrow D/f(O),\qquad y+O\longmapsto f(y)+f(O)
\]
bounds the possible loss even if different primes contract to the same ideal of \(O\).
The discriminant index formula and the product of the embedding row lengths give
\(\log[\mathcal O_F:O]\le(d/2)\log d+(d-1)\mu=o(\lambda)\).
The restricted map factors through \(R\).
Using the inverse of (13), its projection to a field of characteristic \(p\) kills every other primary component and \(pG_p\).
All retained characteristics are prime to \(n\), so the map factors through \(Q\).
Thus \(\log|D|-o(\lambda)\le\log|Q|\le\log|K|\le\lambda+d\log2\).
This proves (16), including the bound for \(N\) by subtraction.
For every law, \(H(X)-H(\pi X)=H(X\mid\pi X)\) is between zero and \(\log|N|\) by the fiber size.

### Independent lifts and factorial periods

The projection commutes with the shift.
For each block the full preimage has exactly \(|N|\) points over each residue, so its log order adds \(\log|N|\) just once.
Writing \(m=\max_a\log|Q_a|\), we have \(m+\log|N|+d\log(2n)=o(w')\) and \(w'=o(\lambda)\).
The maximum block log order is at most \(\log|N|+w'+m\), and the repeated cost is at most \((\log|Q|/w'+1)\log|N|=o(\lambda)\).
There is eventually a nonzero residue summand, so zero summands can join an existing block.
This verifies (3) for the grouped sums of the actual independent lifts.
It gives no such budget for counting the full kernel separately for every original summand.
Independence of residues alone can miss dependence in the lifts.
For instance, when \(N\ne0\), two constant zero residues can have lifts \(Y,-Y\) with \(Y\) uniform on \(N\).
Their sum is deterministic while their individual first moments vanish at every nontrivial coordinate of \(N\).

For a fixed order \(s\), the distinct maximal ideals \((p,f)\) contain both defining relations.
Simultaneous reduction is onto and kills \(\Phi_s(\alpha)\) by separability and the divisor factorizations.
The principal index and v2 (5) give (19), including \(s=1\).
Since \(s\mid n\), both \(\varphi(s)\le\varphi(n)\) and \(\tau(s)\le\tau(n)\).
Voutier and (15) give \(d\tau(n)\log(2n)/\lambda\le n^{-\kappa/(1+\kappa)+o(1)}\).
Thus \(\varphi(n)/n\to0\) suffices for (18) with the order blocks.
A single field contributing at least \(c_0\lambda\) would require \(\log p\ge c_0\lambda/d\), larger than any fixed multiple of \(\log n\) eventually.

For each member of any hypothetical shrinking sequence choose \(M=\lceil e^{d^2}\rceil\), then \(n=M!\).
Now \(d^2\le\log n\), so (15) holds eventually for each fixed \(\kappa>0\), and Voutier gives (2).
One fixed exponent suffices throughout (16).
The Euler product contains the reciprocals through \(M\), giving \(d\varphi(n)/n\le1/d\).
At most \(d\) fields occur in the first layer over each \(p\nmid n\).
Even after this factor the normalized error is bounded by a constant times \(d^2\tau(n)\log(2n)/(n\mu)=n^{-1+o(1)}\).
The remaining digits at these primes and the whole components at primes dividing \(n\) lie in \(N\).
This gives (12) along these choices, with no assertion for all periods or of the existence of shrinking inputs.

### Arbitrary laws and the remaining scope

For a fixed phase vector the absolute coefficient mass in the expansion is \(e^{n\mu}\).
Summing on \(K\) keeps precisely the trivial restrictions with factor \(|K|\).
Removing the phases bounds the partition sum above by the unphased one.
The entropy inequality with phases aligned to the nonzero means and arbitrary at zero gives (20) from v138 (2), agreeing with v140 (7) divided by \(n\mu\).
In the packing argument the extra \(d\) observations bound the integral coordinates of an overlap by \(4/16<1\), also for \(n<d\).
The Gram determinant bound and opposite offsets cost \(d\mu+\tfrac d2\log(n+d)+d\log(8\sqrt d)+\pi^2\mu/128\) beyond \(n\mu\).
This error is \(o(\lambda)\) under (2) since \(d\le n\) eventually.
The normalized integral in v90 has the extra factor \(e^{-n\mu}\).
Concatenation gives the supremum for the unnormalized log integral per site at fixed \(P\).
I used the independently reviewed v136 (1) for \(p_P(\mu)/\mu\to0\) after checking its normalization and order of limits, without repeating its internal proof.
There is no bound on exterior multiplicity here.
Translation preserves entropy and moment moduli, and the translated coset meets \(K\) exactly when the translation lies in \(K\).

Writing \(\bar c=n^{-1}\sum_j|c_j|\), the universal comparison is
\(t\eta_t\le\bar c\le\eta_t+t(1-\eta_t)\).
At \(t=1\), (20) gives the second inequality of (4) asymptotically.
For smaller fixed \(t\), (20) alone charges only \(t\eta_t\), while the collection of threshold bounds gives the limiting averaged upper bound on the eligible class.
For \(K\ne0\) shifting any nonzero point makes each coordinate character nontrivial somewhere, so its uniform mean vanishes.
The mixture in v143 has \(\bar c=a\) and \(\eta_t=\mathbf1_{a\ge t}\).
Conditioning on the selector gives entropy \((1-a)\log|K|\) with an unconditional increase between zero and \(\log2\).
Under (16) with \(\lambda\to\infty\), the averaged expression tends to one.
For every fixed \(0<t\le a<1\) the threshold expression tends to \(2-a>1\), whereas \(0<a<t\) gives a zero count.
The conditional threshold fractions average to \(a\), explaining why the selector's small entropy cannot justify averaging the threshold conclusion.

The fixed-input growth test of v76 and the reflection hypotheses of v138 supply no step here.
At bounded degree the coefficient bounds for \(m(P)\le\log2\) give finiteness.
Failure of the unrestricted gap would force strict decreases, with unit leading and constant coefficients up to sign after excluding a removable zero root.
By additivity a proper factorization would produce a lower-degree competitor of positive measure no greater than the record.
This is the part of v35 needed for the proposed contradiction.
A fixed positive excess on a subsequence of every such sequence at lengths satisfying (2) would contradict (20).
No such construction follows, and a joint correction in \(N\) or a subgroup of comparable log order escapes the stated independence or smallness argument.

### Evidence for the input versions

I checked the selected proved decisions and the relevant independent findings at the interfaces below.
The mathematical texts before assessment of C933 v2, v35, v76, v90, v97, v113, v136, v138 and C917 v223 matched the corresponding review digests.
For three further inputs I reproduced the earlier digests in memory by undoing only the later integration attribution in v66 line 171, the two method citations in v68 lines 277–278 and the repeated prime qualification for (5) in v140 line 73.
These give 27,558, 20,143 and 16,018 bytes respectively.
The cited formulas are unaffected.
I used the local source evidence for Smy08, arXiv:math/0701397v2, §1, for the measure and height conventions.
I accept Vou96, arXiv:1211.3110v1, §1, Corollary 2 on p. 4, for nonzero nontorsion inputs of degree at least two, and Hun74, III.2.27, printed p. 132, for the unital CRT applications at statement scope.
I checked applicability using the recorded inspections without reopening external originals or independently auditing their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v143 statement](../../claims/Yin_C_G0933_v143.md#statement) | The full domain, (1)–(4), all fixed thresholds, coincidences and the shift-invariant consequence. |
| [Finding](#finding) | [C933 v143 question](../../claims/Yin_C_G0933_v143.md#origin) | The scope of the comparison and the independent lifting question only. |
| [Finding](#finding) | [C933 v143 quotient](../../claims/Yin_C_G0933_v143.md#quotient) | Characters, shift action, annihilator ideal and index. |
| [Finding](#finding) | [C933 v143 window](../../claims/Yin_C_G0933_v143.md#window) | Retention, distinct values in a fiber and the averaged collision bound (5)–(7). |
| [Finding](#finding) | [C933 v143 finite estimate](../../claims/Yin_C_G0933_v143.md#finite) | Entropy of differences, cyclic translations, common set of biased positions, independence and (8)–(11). |
| [Finding](#finding) | [C933 v143 grouping](../../claims/Yin_C_G0933_v143.md#grouping) | Block orders, both errors, ordered limits and real-part excess. |
| [Finding](#finding) | [C933 v143 primary components](../../claims/Yin_C_G0933_v143.md#primary) | CRT projections, (12)–(14), the dual distinction and entropy of the first digits. |
| [Finding](#finding) | [C933 v143 higher digits](../../claims/Yin_C_G0933_v143.md#layers) | Fixed separation, (15)–(17), divisor sum, image of the order and factorization through the first residues. |
| [Finding](#finding) | [C933 v143 lifts and periods](../../claims/Yin_C_G0933_v143.md#lifts) | Grouped preimages, independence, (18)–(19), field orders and the factorial choice for whole primary components. |
| [Finding](#finding) | [C933 v143 arbitrary laws](../../claims/Yin_C_G0933_v143.md#comparison) | The finite and limiting forms of (20), phases, translates, both threshold comparisons and the mixture. |
| [Finding](#finding) | [C933 v143 scope](../../claims/Yin_C_G0933_v143.md#scope) | The two earlier comparisons, strict records, the conditional contradiction and its limits. |
| [Finding](#finding) | [C933 v66 domain](../../claims/Yin_C_G0933_v66.md#statement) | Range of the analytic estimate and admissibility of the periodic group. |
| [Finding](#finding) | [C933 v66 characters](../../claims/Yin_C_G0933_v66.md#periodic) | Transpose on coefficient columns, pairing, orthogonality and equal orders. |
| [Finding](#finding) | [C933 v66 omissions](../../claims/Yin_C_G0933_v66.md#omissions) | Mass one for the Gaussian update at a skipped position. |
| [Finding](#finding) | [C933 v66 Gram ratios](../../claims/Yin_C_G0933_v66.md#gram) | Full sequence of observations and monotone determinant ratios. |
| [Finding](#finding) | [C933 v66 Taylor bound](../../claims/Yin_C_G0933_v66.md#taylor) | Row estimates and the leverage limit used in v68. |
| [Finding](#finding) | [C933 v68 retention](../../claims/Yin_C_G0933_v68.md#statement) | Theorem 1 (1) for the expectation of the largest conditional mass on an arbitrary finite set. |
| [Finding](#finding) | [C933 v68 one observation](../../claims/Yin_C_G0933_v68.md#proof) | Central Gaussian and the factor multiplying the tail in (8). |
| [Finding](#finding) | [C933 v68 iteration](../../claims/Yin_C_G0933_v68.md#integrals) | Fixed-input limit with omissions and the error in (11). |
| [Finding](#finding) | [C933 v68 binary sampling](../../claims/Yin_C_G0933_v68.md#random) | Averaging and disjoint replication giving the finite uniform bound. |
| [Finding](#finding) | [C933 v76 cells](../../claims/Yin_C_G0933_v76.md#proof) | The finite ideal estimate (11) in the order generated by the root. |
| [Finding](#finding) | [C933 v76 entropy rules](../../claims/Yin_C_G0933_v76.md#masked) | Positive weights (15), conditioning and the chain rule. |
| [Finding](#finding) | [C933 v76 growth comparison](../../claims/Yin_C_G0933_v76.md#entropy) | Fixed input and the extra entropy growth hypothesis for its limit. |
| [Finding](#finding) | [C933 v113 periods](../../claims/Yin_C_G0933_v113.md#statement) | Unrestricted positive measure, group and pressure conventions. |
| [Finding](#finding) | [C933 v113 determinant](../../claims/Yin_C_G0933_v113.md#order) | The product (6) before the choice of primes. |
| [Finding](#finding) | [C933 v113 generator](../../claims/Yin_C_G0933_v113.md#index) | The orbit of the inverse column for every period. |
| [Finding](#finding) | [C933 v113 packing](../../claims/Yin_C_G0933_v113.md#volume) | Separation for all centers, determinant, volume and the cost of the offsets in v138. |
| [Finding](#finding) | [C933 v2 primitive ideals](../../claims/Yin_C_G0933_v2.md#statement) | The relative asymptotic (1) for fixed positive separation, including varying units. |
| [Finding](#finding) | [C933 v2 external input](../../claims/Yin_C_G0933_v2.md#inputs) | The equal-field estimate (3) and its uniform constant. |
| [Finding](#finding) | [C933 v2 divisors and norms](../../claims/Yin_C_G0933_v2.md#size) | The divisor bound, height scale and (5) for every positive order. |
| [Finding](#finding) | [C933 v2 twists](../../claims/Yin_C_G0933_v2.md#twists) | Enlarged field, discriminant (7), twists and descent of the radical. |
| [Finding](#finding) | [C933 v2 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Uniform relative error after summation over twists. |
| [Finding](#finding) | [C933 v2 simple ideals](../../claims/Yin_C_G0933_v2.md#simple) | Exact order, valuation one and separation of cyclotomic factors. |
| [Finding](#finding) | [C933 v97 divisor comparison](../../claims/Yin_C_G0933_v97.md#weights) | The earlier summation at the degree squared scale, without the split weights. |
| [Finding](#finding) | [C917 v223 source scope](../../claims/Yin_C_G0917_v223.md#sources) | Hungerford III.2.27 for pairwise comaximal ideals in a ring with identity. |
| [Finding](#finding) | [C933 v90 conventions](../../claims/Yin_C_G0933_v90.md#statement) | Cost normalization and the exterior multiplicity restriction of its separate asymptotic. |
| [Finding](#finding) | [C933 v90 Fourier expansion](../../claims/Yin_C_G0933_v90.md#elementary) | Nonnegative coefficients and concatenation at fixed input. |
| [Finding](#finding) | [C933 v136 pressure](../../claims/Yin_C_G0933_v136.md#statement) | The first conclusion of (1) at the original frequency for arbitrary monic inputs. |
| [Finding](#finding) | [C933 v136 limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of fixed-input length limits and removal of the input-dependent error. |
| [Finding](#finding) | [C933 v138 finite comparison](../../claims/Yin_C_G0933_v138.md#pressure) | Equation (2) for the full group at every length, including the complete error. |
| [Finding](#finding) | [C933 v138 reflection comparison](../../claims/Yin_C_G0933_v138.md#limit) | The additional prime, marginal and conditional hypotheses only. |
| [Finding](#finding) | [C933 v140 absolute moments](../../claims/Yin_C_G0933_v140.md#entropy) | All phases and arbitrary laws in (7), separately from the prime-period application. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, descent to monic irreducible units and the quantifier over failing sequences. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, natural logarithms and degree times absolute height. |
| [Finding](#finding) | [Vou96 Corollary 2](../literature/Vou96/Yin_U001.md#height) | Strict lower bound for total measure in degree at least two at statement scope. |
| [Finding](#finding) | [Vou96 edition](../literature/Vou96/readme.md#edition) | Author version and location of the corollary. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Pinned relative Theorem B and identification of the solution entry. |
| [Finding](#finding) | [Ope26u equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Three terms, degree bound one over the base, constant before the field and zero relative charge. |
| [Finding](#finding) | [Ope26u normalization](../literature/Ope26u/Yin_U001.md#normalization) | Height and distinct prime charges for a unit triple. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | Recorded external acceptance, reported checks and limits on source verification. |
| [Finding](#finding) | [Hun74 III.2.27](../../literature/pdf/Hun74.pdf#page=158) | Printed p. 132 via C917 v223 and R1937, used for the stated unital CRT surjections. |
| [Finding](#finding) | [C933 v2 decision](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Primitive weight and accepted equal-field input. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Strict decreases among integer competitors. |
| [Finding](#finding) | [C933 v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Periodic quotient and Gaussian ingredients. |
| [Finding](#finding) | [C933 v68 decision](../../claims/Yin_C_G0933_v68.md#decision-random-retention-and-prescribed-omissions) | Theorem 1 and later attribution scope. |
| [Finding](#finding) | [C933 v76 decision](../../claims/Yin_C_G0933_v76.md#decision-two-coordinates-and-entropy-growth) | Cell count and finite entropy rules. |
| [Finding](#finding) | [C933 v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Elementary bounds before the restricted limit. |
| [Finding](#finding) | [C933 v97 decision](../../claims/Yin_C_G0933_v97.md#decision-proper-period-reduction) | Original scope of the summation. |
| [Finding](#finding) | [C933 v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | All-period determinant, generator and volume. |
| [Finding](#finding) | [C933 v136 decision](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) | Unrestricted critical pressure and both reviews. |
| [Finding](#finding) | [C933 v138 decision](../../claims/Yin_C_G0933_v138.md#decision-conditional-reflection-laws) | Finite estimate separated from the limiting applications. |
| [Finding](#finding) | [C933 v140 decision](../../claims/Yin_C_G0933_v140.md#decision-positional-entropy-and-logarithmic-cost) | Arbitrary phases and scope of the later prime clarification. |
| [Finding](#finding) | [C917 v223 decision](../../claims/Yin_C_G0917_v223.md#decision-compatible-period-roots) | The cited unital CRT source. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Uniform simple ideal weight, source comparison and limits of external verification. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Record reduction through irreducibility and the unit condition. |
| [Finding](#finding) | [R1937](Yin_R_G1937_v1.md#finding) | Statement-level source check for Hungerford III.2.27. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | Periodic dual and Gram calculation at the original text. |
| [Finding](#finding) | [R2010](Yin_R_G2010_v1.md#finding) | Finite maximum before averaging, fixed-input replication and v66 attribution. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | Cells in the original order, complex pairs and finite entropy. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Poisson normalization and elementary length limit only. |
| [Finding](#finding) | [R2074](Yin_R_G2074_v1.md#finding) | Disjoint losses and summability at the earlier scale. |
| [Finding](#finding) | [R2128](Yin_R_G2128_v1.md#finding) | Periodic order, inverse column and all-center separation. |
| [Finding](#finding) | [R2152](Yin_R_G2152_v1.md#finding) | Full monic range of v136 (1), normalization and order of limits. |
| [Finding](#finding) | [R2153](Yin_R_G2153_v1.md#finding) | Second independent check of the same pressure theorem and uniformity. |
| [Finding](#finding) | [R2155](Yin_R_G2155_v1.md#finding) | All-period finite comparison and the separate assumptions on reflection. |
| [Finding](#finding) | [R2157](Yin_R_G2157_v1.md#finding) | All-period phase estimate (7) and the separate prime qualification for (5). |
