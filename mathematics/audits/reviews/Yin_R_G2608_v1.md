---
author: Yin
---

# Counting coprime polynomial sums from a divisor of one term

<a id="finding"></a>
## Independent review of C147 v321

At 2026-12-29T07:31 UTC I found the full statement and proof of [C147 v321](../../claims/Yin_C_G0147_v321.md#statement) valid at the source scopes below.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting the upstream assessments, reviews and source evidence.
I received no development discussion or author defense.

The original candidate had SHA-256 `E15303C3EDCC019C90061F125209546837FDD04EA2C87976CBA4EAA4F70DBCB9`.
I flagged the omitted dependence on \(u\) in the intermediate degree bound and the suggestion that \(q\) must grow even for fixed \(M,u\).
I reread the clarified candidate at SHA-256 `2D1DE04438DBFBE03C1E9CD3AA1DE41AAF27F26DD67B52A097CA46A64C0DD24C` and verified that reversing just those two clarifications recovers the first digest.
Both points are now explicit and the numbered estimates and their proofs are unchanged.

### Comparison and counting

Coprimality precludes any two entries vanishing at zero.
When \(b>0\), the determinant against the constant row is \(B(0)A\), \(-A(0)B\) or \(-A(0)C\) according as \(A,B\) or \(C\) vanishes there.
It has exact order \(b\) in every case.
Jensen's formula bounds the costs of nonzero constants, and C917 v64 (2) permits the one zero entry.
In both comparisons all entries are integral and the six costs sum to at most \(6M\).
At determinant order \(N>0\) the logarithmic error in that estimate vanishes.
In the extraction from C917 v20 (5), two product maxima dominate half the determinant modulus and the third can be chosen to dominate half the product of the row maxima.
The mean logarithmic modulus of the determinant is at least \(-1\) by its initial integer coefficient.
Each row height is nonnegative by a nonzero constant coordinate.
Replacing \(B\) by \(C\) in the first pair adds at most \(\log 2\) to its height, so \(M\ge1\) gives (4) with one absolute constant.

Divisibility gives \(0<\mu\le m(A)\le H\).
The length bound in C147 v320 depends only on \(H\), so its exclusion of short relations by C944 v28 (2) fixes \(\delta_M\) independently of \(\eta,d\) and the auxiliary degrees.
For \(N\ge b\) both pairs satisfy the order restriction on the original entries.
At (5) take tolerance \(\eta/4\) for each pair with the same constants.
The total interior weight of \(W\) is \(\mu\) by \(|W(0)|=1\).
The union of the two discarded sets has weight at most \(\eta\mu/2\), and restricting both injections to the intersection preserves distinctness within each term.
Each full image separately gives a measure at least \((1-\eta/4)\mu>(1-\eta)\mu\).
Under the alternative hypothesis, matching at any integer satisfying (5) also works at the ceiling of its right side because the allowed distance there is at least as large.

Thus \(b\) lies strictly below the threshold, including \(b=0\).
A second positive determinant order reaching the threshold would then exceed \(b\) and give the same contradiction.
Order zero needs no comparison and the second triple needs no divisor.
Voutier's Corollary 2 applies to a nonzero nontorsion root of a factor of degree \(k\le d\) for \(k\ge2\), giving \(\mu\ge m(p)>2/\log^3(3k)\).
A nonzero rational nontorsion root has measure at least \(\log 2\).
This gives the seventh logarithmic power in (2).

In each orientation the denominator is a unit in \(\mathbb Q[[z]]\), so the first difference occurs at the determinant order.
Inversion preserves the three measure bounds and changes the determinant only by sign.
The prefix length is \(O_{M,\eta}(D^3)\) for \(D\ge2\).
With \(K=\exp(c(1+M))\) from C147 v319 (1), the polynomial exponent \(3K\) is at most \(\exp(C_1M)\) for an absolute \(C_1\).
The two groups and the common sign cost at most a factor four, since coprimality including content leaves only the units of \(\mathbb Z[z]\) as common multipliers.
This counts triples across all witnesses \(W\) at once.

### Products and limits

For a root \(\beta\) of \(P(z^r)\), separability and \(\beta\ne0\) give \(r\beta^{r-1}P'(\beta^r)\ne0\).
The absolute height satisfies \(r h(\beta)=h(\beta^r)=\lambda/d_0>0\) by the place formula in a common field.
This rules out torsion and any second exponent for the same root.
Each irreducible factor has positive measure at most \(\lambda\), since the power map preserves probability arclength and integer factors have nonnegative measure.
The union of all admissible exponents for one triple has cardinality at most \(\lfloor M/\lambda\rfloor\) by pairwise coprimality.
It contributes at most \(\binom{\lfloor M/\lambda\rfloor}{q}\) choices, zero when \(q\lambda>M\).
Taking \(D=2d_0qR\) in (3) proves (7) for positive integers \(q\le R\), also for failure of matching at the threshold for each actual \(W_S\).

In the root-count version of (8), \(W_S\mid A\) ensures \(t\ge1\) and the hypothesis gives \(t\le(\deg W_S)^u\le(2d_0qR)^u\).
With \(\varepsilon=1\), C933 v221 (1) gives maximum degree \(O_M(t^3)=O_{P,q,M,u}(R^{3u})\).
The direct degree assumption gives the same bound immediately.
C147 v319 (1) now costs exponent \(3uK\) in \(R\), covered by \(u\exp(C_1M)\) with the same enlargement as above.
The per-triple count is unchanged and neither version requires \(\lambda<\delta_M\).

For a strict record below \(\log 2\), removing a zero root or selecting a proper positive-measure factor would contradict minimality against smaller degrees.
Thus \(P\) is irreducible and \(1\le |P(0)|\le e^\lambda<2\).
Degree one is then impossible.
For \(q=\lfloor\lambda^{-1/2}\rfloor\) we have \(q\lambda\le\sqrt\lambda\), and \(q>u\exp(C_1M)\) eventually for every fixed \(M,u\).
At each such fixed record the union of the two exceptional families has size \(O_{P,q,M,\eta,u}(R^{u\exp(C_1M)})=o(\binom Rq)\).
A fixed integer above the same exponent also works for fixed parameters.
There is no uniform limit asserted as \(P\) varies with \(R\).
The obstruction is conditional on shrinking records and concerns uniform constructions on products.
Substituting a common power into a single identity preserves the sum, the measures and coprimality, since a shared root would map to a shared root and contents are unchanged.

### Source evidence and limits

The pre-assessment texts of C147 v319 and v320, C917 v64 and C933 v221 and v35 match the respective digests in R2604, R2607, R2606, R2601 and R1890.
I used these reviews for the unchanged inputs and checked their applications above.
I found no missing source support at the inspected interfaces.
The individual factor threshold retains the arithmetic and geometric scope of Nguyen-Dang, Hexagon 2612.05226v1, including the reported checks of the exported Witt declarations.
Only the passage from \(t\) to the degree in (8) uses the equal-field theorem through C933 v221.
For triples its exceptional polynomial is one and its constant precedes the field choice.
I used the recorded source inspections without rereading the original publications, replaying external formal checks or reauditing the transitive proofs.
I did not review strategy or authorization history, priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v321.md#origin) | Degree count versus counting from a divisor, finite-radius comparison and power products. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v321.md#statement) | All quantifiers, unrestricted auxiliary degrees, (1)–(3), both alternatives and individual factor scope. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0147_v321.md#comparison) | Both scales, (4)–(6), intersection, injections, threshold, determinant order and prefix count. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0147_v321.md#products) | Squarefreeness, heights, multiplicity of choices, (7), both versions of (8) and constant dependence. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0147_v321.md#records) | Conditional limits, fixed and growing numbers of powers, simultaneous exceptions and single substitutions. |
| [Finding](#finding) | [Two rows](../../claims/Yin_C_G0917_v64.md#separate) | Equation (2) at the determinant order with integral entries and possible zero coordinate. |
| [Finding](#finding) | [Cross products](../../claims/Yin_C_G0917_v20.md#determinant) | Endpoint (5) over the rationals and centered formula (4). |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0147_v320.md#statement) | Uniform threshold, original orders, individual image weights and distinct nonzero interior roots. |
| [Finding](#finding) | [Individual factors](../../claims/Yin_C_G0147_v320.md#gap) | Length depending only on the radial height and factor exclusion before the tolerance choice. |
| [Finding](#finding) | [Short relations](../../claims/Yin_C_G0944_v28.md#statement) | Equation (2) with bounded length, bounded generator count and radius one. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_G0147_v319.md#statement) | Both bounds of (1), orientation at zero, common sign and exponential dependence on the measure ceiling. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0933_v221.md#statement) | Equation (1) for positive distinct root count with exponent loss one. |
| [Finding](#finding) | [Root counts](../../claims/Yin_C_G0933_v221.md#orders) | Passage to the maximum degree with zero and torsion roots allowed. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), irreducibility and endpoint coefficients below \(\log 2\). |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability integral, total measure and root product. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2) with nonzero center and possible boundary roots. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Individual degree, place formula, power scaling and positivity. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for individual nonzero nontorsion numbers of degree at least two. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 and primitive divisibility in the quotient count. |
| [Finding](#finding) | [Arithmetic input](../literature/ND26/Yin_U001.md#conclusion) | Accepted range and proof depth of Theorem 2.1 upstream of the factor threshold. |
| [Finding](#finding) | [Geometric input](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | Verification limits of the geometric steps used upstream. |
| [Finding](#finding) | [Witt input](../literature/Ser26/Yin_U001.md#verification) | Scope and limits of reported external checks for the two steps. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative degree one, triples and uniformity for C933 v221. |
| [Finding](#finding) | [External verification](../literature/Ope26u/Yin_U001.md#evidence) | Basis and limits of acceptance for the root-count version of (8). |
| [Finding](#finding) | [R2604](Yin_R_G2604_v1.md#finding) | Prefix and reduced-degree estimates and uniqueness for integral coprime triples. |
| [Finding](#finding) | [R2607](Yin_R_G2607_v1.md#finding) | Matching with both weight bounds and individual threshold at the recorded source scope. |
| [Finding](#finding) | [R2606](Yin_R_G2606_v1.md#finding) | Endpoint extraction of the two individual heights and zero coordinates. |
| [Finding](#finding) | [R2601](Yin_R_G2601_v1.md#finding) | Positive root count, degree estimate and scope of the relative theorem. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict record properties needed for the eventual choice of \(P\). |
