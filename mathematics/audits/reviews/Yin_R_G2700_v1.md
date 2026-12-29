---
author: Yin
---

# Independent review of joint heights of weighted products on inverse pairs

<a id="finding"></a>
## Scalar minimizers, uniform errors and the disk quotient

At 2026-12-29T16:22 UTC I found no gap in the full statement and argument of [C981 v3](../../claims/Yin_C_G0981_v3.md#statement), including (1)–(6) and the limiting assertions under their stated conditions.
The candidate before assessment had SHA-256 `4551CCE23CE817E6208C02724A47C1F4FE7D28E981D8B927859FB92B8789E447`.
Sheng Yin is the human record author.
I worked as a Codex reviewer in an isolated context and took no part in developing the proof.
I received the candidate locator and digest, review instructions and startup facts without development discussion or author defenses.
I formed and reported my first findings from the candidate and the necessary mathematical passages before consulting the selected assessments, earlier findings and source evidence for the inputs.

### The powers and group actions

A torsion quotient of distinct conjugates would identify their images under some positive power, reducing its degree.
Thus each torsion class is a singleton, and reciprocity makes the multiplicative labels precisely the inverse pairs.
The strict record argument supplies these hypotheses eventually in the conditional example.
Indeed below \(\log 2\) a strict minimum gives a monic irreducible unit polynomial after a choice of sign, and below \(\log\theta_0\) Smyth's theorem gives reciprocity, where \(\theta_0>1\) solves \(\theta_0^3-\theta_0-1=0\).
A degree drop for a power would yield a lower-degree unit by relative norm, of positive measure at most the record measure since the extensions above each embedding have identical root moduli.

For fixed \(M\), the common block size in the alternating theorem tends to infinity and in particular exceeds the coupling threshold.
In the first alternative the fourth power of a lift of a three-cycle clears all signs off the triple and has order three, so the remaining signs have product one and can be removed by a supported even inversion.
In the other alternative the pure lifts act on either chosen half.
The actions fix every other block pointwise, so choices on different blocks are compatible.
Taking a common power in each block preserves these actions and the absence of torsion quotients there.
An equality between any two powered roots or inverses forces equal exponents by positivity of the original height, then identical original roots by degree preservation.
This proves the required distinctness even across blocks.

### Local costs and equality

For either sign of each weight the two linear factors have unit extreme coefficients and integral products, so each unscaled polynomial has finite coefficient maximum one.
Distinctness ensures coprimality including after sign changes and repetitions.
In a containing number field \(E\) the weight for \(v\mid p\) is \(d_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]\).
Thus for \(s_v=\log|\lambda|_v\), the term \(d_vs_v\) equals \(-\operatorname{ord}_v(\lambda)\log\mathrm N v/[E:\mathbb Q]\), in agreement with the joint height.
The scalar outside the archimedean absolute difference contributes
\[
  \mathbb E_\tau t_\tau+2\sum_{v\ {\rm finite}}d_v\max(0,s_v)
      =\sum_{v\ {\rm finite}}d_v|s_v|
\]
by the product formula.
Both linear factors are nonzero at the center, and Jensen's formula gives the same mean \(\log^+|\tau y_i|\) for each, including integrable boundary zeros.
The average of this mean is \(h_B\) because the roots are units.
Thus the two unscaled means contribute \(2H_a\) with all multiplicities in (2).

For the difference \(F=\sum_i a_iL_{\tau y_i}\) one has \(F(\bar z)=-F(z)\) almost everywhere.
Averaging the two absolute values gives \(\max(|t_\tau|,|F|)\).
No powered root is one, so \(F\) is continuous near one and vanishes there, giving strict increase on a positive-length arc whenever \(t_\tau\ne0\).
Together with the finite absolute values this forces unit modulus at every place for a minimizer.
Its powers are algebraic integers of bounded degree with conjugates of modulus one, so bounded integral coefficients give repetition and hence torsion.
Every root of unity attains equality.
All automorphisms of the splitting field have equally many extensions to embeddings of \(E\), giving the asserted unshifted formula for \(D_a\).

### Centering and the two limits

C981 v2 applies with every block designated in the inversion case and none in the oriented case.
Its squared error is \(O(\sqrt\Delta\|c\|_2^2)\), so the probability space of the samples and the circle gives the first moment error in (1) by Cauchy–Schwarz.
Only the marginal uniformity of the automorphism acting on the full product is needed.
The automorphism in \(Z_\sigma\) is independent of the sampled variables.
At each common evaluation point the independent sum is symmetric by conjugating those variables.
Averaging over the two signs conditional on \(Z_\sigma\) proves (3), and vanishing block means give (4).
When \(c=0\) the coupling error vanishes exactly and the lower bound is zero.

Write \(k_B\) for the support size in \(B\) and \(a_B\) for the restriction there.
In the oriented case the orthogonal projection onto block constants has squared norm
\[
  \|a-c\|_2^2=\sum_B b m_B^2
      \le\sum_B(k_B/b)\|a_B\|_2^2.
\]
In the first alternative \(a-c=0\) by definition, so the inequality still holds.
This gives both the \(\eta\) bound and the cost of replacing \(K(c)\) by \(K(a)\), since the same independent variables give the triangle inequality and \(K(a-c)\le c_\infty\|a-c\|_2\).
The residual first moment is \(O(\sqrt\Delta\sum_B|\sum_{i\in B}a_i|)\) by (2) of C981 v2, hence \(O(\sqrt{k\Delta}\|a\|_2)\).
As \(1/b\le\Delta\), these estimates give (5) with no loss depending on the number of blocks.

If \(\Delta\to0\) and either every \(m_B=0\) or \(k\Delta\to0\), then \((D_a-K(a))/\|a\|_2\to0\).
With \(p_i=a_i^2/\|a\|_2^2\) and \(p=\max_i p_i\), the bounds \(p^2\le\sum_i p_i^2\le p\) and both comparisons in C981 v1 give both directions at each endpoint.
One label and \(\lfloor\Delta^{-1/2}\rfloor\) unit weights respectively realize the two regimes eventually, since the latter count is at most \(\sqrt b\) and its product with \(\Delta\) tends to zero.
If \(\mu\to0\) and \(l_B=O(d)\) uniformly, then \(\max_B h_B\to0\) and \(\Delta\to0\).
The balance or sparsity condition still applies.
For unit powers \(H_a/\|a\|_2\le\mu\sqrt{d/2}/d\), which justifies transfer to the whole height.

### Disk normalization

For an exterior root \(\alpha\), either choice of representative with its prescribed sign contributes exactly \((1-\alpha z)/(z-\alpha)\).
Circle pairs contribute one, so multiplication gives the stated reversal quotient with no extra scalar and precisely \(k\) occupied pairs.
In an oriented block \(b=p_B+n_B+q_B\), the weight sum is \(n_B-p_B\) and the squared norm is \(p_B+n_B\).
Subtracting the squared projection gives (6).
A circle root in one half has its conjugate in the opposite half.
The action on halves therefore carries the whole chosen half to its inverse, preserving moduli under conjugation and interchanging interior and exterior under inversion.
This forces equality of the two counts, even when both vanish.
If \(k<b\), a block without a circle root would already use \(b\) labels.
With zero means, sign symmetry and deletion of zero weights give \(K(a)=K(\mathbf 1_k)\).
Here \(H_a=k\mu/d\), the error divided by \(\sqrt k\) tends to zero for bounded \(\mu\), and the maximal normalized weight is \(1/\sqrt k\).
This gives the asserted limit for growing \(k\).
For a block without a circle root the contribution to (6) reduces to \(4p_Bn_B/b\), which can give no uniform fraction from the count identity alone.

### Sources and limits

I found the recorded source evidence sufficient for the uses below.
The mathematical texts of C981 v1 and v2 preceding their assessment histories match the candidate digests in R2696 and R2697.
I checked the selected decisions and the relevant prior coverage at the indicated interfaces.
The disjoint-factor and single-pair formulas are comparisons, since the argument here derives the local costs and minimizers directly for arbitrary signed multiplicities.
I did not repeat the underlying group classification, other applications of the input Claims or original external proof audits.
This review makes no finding on Task completion or on a gap for Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C981 v3 statement](../../claims/Yin_C_G0981_v3.md#statement) | All sufficiently large degrees for fixed measure bound, both actions, all allowed block powers, every nonzero integer list, minimizers and (1). |
| [Finding](#finding) | [Scalar optimization](../../claims/Yin_C_G0981_v3.md#optimization) | Distinctness and reduction, both local terms in (2), strictness, equality, embedding restriction and coupling error in (1). |
| [Finding](#finding) | [Growing supports](../../claims/Yin_C_G0981_v3.md#bounds) | Equations (3)–(5), per-block support bound, both endpoint equivalences and examples, uniform powers and the full height. |
| [Finding](#finding) | [Disk quotient](../../claims/Yin_C_G0981_v3.md#disk) | Exact signs and degree, (6), circle and full blocks, vanishing means, asymptotic formula and growing degree limit. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, absolute height, local weights and the nonzero height-zero criterion. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Conditional supply of reciprocal units with positive bounded measure and degree preservation for every positive power. |
| [Finding](#finding) | [C345 v270 blocks](../../claims/Yin_C_G0345_v270.md#statement) | Original degree under singleton compression, common size bound and alternating factors on inverse pairs. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Supported even inversions or two inverse halves transported by the group. |
| [Finding](#finding) | [C953 v1 representatives](../../claims/Yin_C_G0953_v1.md#inputs) | Pure three-cycles for each block fixing all remaining roots. |
| [Finding](#finding) | [C904 v282 joint height](../../claims/Yin_C_G0904_v282.md#statement) | Reduced pair, probability arclength, finite maxima and field normalization in (1). |
| [Finding](#finding) | [C981 v1 independent model](../../claims/Yin_C_G0981_v1.md#statement) | Common point, finite real weights, normalization, sharp constants and both uniform comparisons in (1). |
| [Finding](#finding) | [C933 v4 place weights](../../claims/Yin_C_G0933_v4.md#weights) | Norms, extension degrees, product formula and both embeddings of a complex pair. |
| [Finding](#finding) | [C904 v287 disjoint factors](../../claims/Yin_C_G0904_v287.md#pairing) | Comparison with both local contributions for monic divisors in (9). |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), nonzero centers, multiplicities and integrable circle zeros. |
| [Finding](#finding) | [C904 v282 parameters](../../claims/Yin_C_G0904_v282.md#parameters) | Height zero and torsion by bounded coefficients of powers. |
| [Finding](#finding) | [C904 v287 inverse pair](../../claims/Yin_C_G0904_v287.md#inverse) | Comparison with the scalar shift, strictness and minimizers in (12)–(13). |
| [Finding](#finding) | [C981 v2 coupling](../../claims/Yin_C_G0981_v2.md#statement) | All action and unit hypotheses, independence, uniform marginal, second moment and block means in (1)–(2). |
| [Finding](#finding) | [C980 v14 reversal](../../claims/Yin_C_G0980_v14.md#height) | Exterior roots, constant term, reversal, degree and irreducible transitive mean in (1). |
| [Finding](#finding) | [C901 v98 conjugation](../../claims/Yin_C_G0901_v98.md#mass) | Transport of a half containing a circle root to its inverse, applied here to counts. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative inequality in the record specialization. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Singleton quotient classes and ordinary inverse pairs. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Size threshold and independent action on each block. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Localization, even sign changes and permutation of the two halves over each block. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | Characteristic-zero separability, Galois action and counts of conjugates. |
| [Finding](#finding) | [The26b degree formula](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8, sum of ramification indices times residue degrees. |
| [Finding](#finding) | [C981 v1 decision](../../claims/Yin_C_G0981_v1.md#decision-independent) | Selection of the two uniform comparisons and endpoint conclusions. |
| [Finding](#finding) | [R2696](Yin_R_G2696_v1.md#finding) | Independent coverage of the law, normalization, sharp constants and stability for arbitrary finite real lists. |
| [Finding](#finding) | [C981 v2 decision](../../claims/Yin_C_G0981_v2.md#decision-coupling) | Selection of the coupling and both moment bounds. |
| [Finding](#finding) | [R2697](Yin_R_G2697_v1.md#finding) | Independent coverage of phase means, matching, parity, signs, conditional centering and both moments. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Prior independent coverage of strict records and descent under positive powers. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Prior independent coverage of the canonical partition and alternating factors. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Prior independent coverage of localized cycles, inversions and orientations. |
| [Finding](#finding) | [R2436](Yin_R_G2436_v1.md#finding) | Prior independent coverage of the pure action on representatives. |
| [Finding](#finding) | [R2218](Yin_R_G2218_v1.md#finding) | Prior independent check of normalization and the torsion criterion. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | Second independent check of finite weights and the height-zero argument. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Prior independent coverage of local degree and norm conventions only. |
| [Finding](#finding) | [R2225](Yin_R_G2225_v1.md#finding) | Prior independent coverage of the disjoint-factor and single-pair comparisons. |
| [Finding](#finding) | [R2695](Yin_R_G2695_v1.md#finding) | Prior independent coverage of the normalized disk factor and the irreducible mean. |
| [Finding](#finding) | [R562 v1158](Yin_R_G0562_v1158.md#finding) | Prior independent coverage of conjugation in a half containing a circle root. |
