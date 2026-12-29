---
author: Yin
---

# Independent review of the coupling for alternating blocks

<a id="finding"></a>
## One coupling gives both estimates for every real weight list

At 2026-12-29T16:13 UTC I found no gap in the full statement and proof of [C981 v2](../../claims/Yin_C_G0981_v2.md#statement), including (1)–(7).
The candidate before assessment had SHA-256 `4ED2AFAC659AA3FC08043C26AD18D13B436B93C29B1460F0D159273D63D30A3E`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I received the candidate locator and digest, the review scope and the applicable startup facts without development discussion or author defenses.
I formed and reported my first findings from the candidate and the necessary mathematical passages before consulting the input assessments and prior findings.

### Relative means and boundary norms

Let \(H\) be the subgroup acting by even permutations within the chosen block and fixing the other entries.
For every positive integer \(j\), the \(H\)-orbit of \(y_i^j\) consists of all \(b\) powers because the block action is transitive and a collision would give a torsion quotient.
The monic product over this orbit has coefficients in \(L^H\), and the minimal polynomial over \(L^H\) must vanish at every orbit point.
Thus the relative degree is exactly \(b\), even if some phases coincide.
Every embedding of \(L^H\) has \([L:L^H]\) extensions, all automorphisms by normality, and each extension transports the full list of roots.
The height of the power is \(jh\) by averaging the positive parts of the logarithms over these same automorphisms.
This verifies the use of (3) of C904 v271 with the base \(L^H\) and equal weights on its embeddings.
In that proof the factor \(t=(b-1)/b\) cancels the factor on \(2h(y_i^j)\) in the off-diagonal bound, and replacing reflected points by phases costs at most \(4h(y_i^j)\).
With \(N=\lfloor1/h\rfloor\ge1\), summing through \(N\) costs \(O(h(1+\log N)+\log(2b)/b)\), and the tail costs at most \(1/N\le2h\).

For \(r=1\) the radially damped cosine series is Cauchy in \(L^2\) by orthogonality and \(\sum j^{-2}<\infty\).
Its pointwise limit away from the singularity identifies the \(L^2\) limit.
For \(w=e^{i\theta}\), the two constant terms cancel and the coefficient of \(\sin(jt)\) in \(L_{rw}(e^{it})\) is
\[
                 -2e^{-j|\log r|}\sin(j\theta)/j.
\]
The radial and angular changes in the numerator are each \(O(\min(1,jx))\) for the corresponding \(x\) in (5), absorbing the conversion from turns to radians.
Summing the squared coefficients on either side of \(1/x\) gives \(O(x)\), with zero change at \(x=0\).
The squared norm of the phase average is \(2\sum_{j\ge1}(\operatorname{Im} S_j)^2/j^2\) for probability arclength.
For each unit the mean log modulus is zero by its norm, and its mean positive part is \(h\), so the mean absolute value is \(2h\).
Convexity bounds the squared radial error of a block average in expectation by \(O(h)\).
Together with (4) this gives \(O(\Delta)\) for the mean squared norm of that average, including \(h=1\).
Multiplying by \(b|m_B|\) after taking square roots and using the triangle inequality gives (2), with no contribution from designated blocks.

### Matching and conditional distribution

At a cut coordinate \(s\) the ranks below \(s\) in each ordered list form initial segments, even with repeated target angles.
Their symmetric difference counts crossing intervals, so integration gives exactly the mean absolute coordinate difference and bounds the mean circle distance.
For uniform cuts, \(F(s)\) is an average of translates of an arc indicator of length \(s\).
Its constant coefficient is \(s\) and the other coefficients have moduli \(|S_j||\sin(\pi js)|/(\pi |j|)\) for \(j>0\) and the same moduli at negative frequencies.
The indicator is square integrable, so Parseval and (4) bound \(\mathbb E\int_0^1|F(s)-s|^2\,ds\) by \(O(\Delta)\).
For the independent sample, \(G(s)\) has mean \(s\) and variance \(s(1-s)/b\) conditionally on the cut.
Cauchy–Schwarz gives the claimed \(O(\sqrt\Delta)\) matching cost, since \(1/b\ll\Delta\).
Changing two matches for parity and including the radial error preserve this bound in (6) by (5) and \(1/b+h\ll\sqrt\Delta\).

Condition on \(\sigma\), all cuts, the sorted values of the samples and the uncorrected parities.
Sample ties have probability zero, and the target order is fixed by the tie rule.
Within each block, before revealing parity, the uniform sample labels give a uniform bijection onto the targets.
On the odd class the correction composes this bijection with the fixed transposition of the first two targets, mapping that class bijectively onto \(A_b\).
The sample value assigned to each target is fixed under the conditioning, so all \(D_j\) are fixed while each corrected permutation is uniform on \(A_b\).
The samples and cuts were independent across blocks given \(\sigma\), and each extra condition involves only its own block once \(\sigma\) is fixed.
Thus the corrected permutations remain conditionally independent.

### Uniformity and cancellation

The extra signs are independent of the samples, cuts and \(\sigma\).
For any fixed signs, coordinatewise inversion preserves the product law of the samples, which proves the asserted independence of \(W\) from \(\sigma\).
The corrected permutations and signs have a joint law independent of \(\sigma\).
The prescribed actions compose on the entries, including their inverses, because every action fixes the entries of all other blocks.
A fixed lift for each action therefore gives \(s\) independent of \(\sigma\), and right multiplication by that lift preserves the uniform law of \(\sigma\).
This proves the required marginal law of \(\tau\) without asserting independence of \(\tau\) from the samples or from \(\sigma\).

Inversion negates \(L_y\), and where signs are absent the block sum of the \(L_{\sigma y_j}\) is permutation invariant.
These facts give (7) exactly in \(L^2\).
In a designated block any prescribed two signs have \(2^{b-3}\) completions, so all off-diagonal terms vanish and the diagonal contributes the stated factor \(1/b\).
Elsewhere the zero sum of the \(c_i\) allows replacement of \(D_j\) by \(D_j-\bar D\).
Writing \(Q=\sum_j\|D_j-\bar D\|_2^2\), the conditional diagonal and distinct-pair inner products then average to \(Q/b\) and \(-Q/(b(b-1))\).
Indeed a prescribed ordered pair leaves at least two positions for adjusting parity, even for \(b=4\).
Since \(\sum_{i\ne k}c_i c_k=-\sum_i c_i^2\), this gives \(Q\sum_i c_i^2/(b-1)\).
The contribution (7) has conditional mean zero by sign symmetry on designated blocks and by transitivity and centering elsewhere.
Conditional independence eliminates the cross terms, and \(Q\le\sum_j\|D_j\|_2^2\) lets us apply (6) to obtain (1) with an absolute constant for any finite number of blocks.
No random choice uses the weights, and the calculation also covers zero weights and constant weights on blocks without signs.

### Sources and limits

I found the source evidence adequate for the uses below.
I checked the height normalization, relative mean argument and logarithmic Fourier expansion at their specified interfaces.
The independent model in C981 v1 uses the same boundary logarithm and evaluation point, and none of its sharp inequalities is needed here.
I did not re-audit the original external proofs or the unrelated applications of the input Claims.
This review concerns an intermediate result under the stated group actions and makes no finding on Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C981 v2 statement](../../claims/Yin_C_G0981_v2.md#statement) | All finite lists, unit and action hypotheses, either block type, marginal and joint laws, common coupling for all real weights and absolute estimates (1)–(2). |
| [Finding](#finding) | [Phase estimates](../../claims/Yin_C_G0981_v2.md#phases) | Relative degrees, uniform restrictions, (3)–(5), radial error and the block average for (2). |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0981_v2.md#matching) | Ranks, cuts, discrepancy, ties, parity correction, conditional law and (6). |
| [Finding](#finding) | [Coupling](../../claims/Yin_C_G0981_v2.md#coupling) | Lift, marginal uniformity, independence from the first automorphism, (7), conditional independence and both second moments for (1). |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | Recorded edition arXiv:math/0701397v2, printed pp. 322–327, normalization scope only. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height, unit specialization and multiplicities of embeddings. |
| [Finding](#finding) | [C904 v271 relative means](../../claims/Yin_C_G0904_v271.md#phases) | Equation (3), its reflected mean proof and its application over the fixed field to every positive power. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | Selection of the relative phase estimate and its evidence. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | Prior independent coverage of relative averaging, reflection, finite places and constants. |
| [Finding](#finding) | [C933 v4 heights](../../claims/Yin_C_G0933_v4.md#weights) | Product formula and place weights entering the relative estimate only. |
| [Finding](#finding) | [Mil22 field facts](../literature/Mil22/readme.md#finite-splitting-field) | Recorded characteristic-zero separability and conjugate counts in the embedding argument. |
| [Finding](#finding) | [C147 v16 logarithm](../../claims/Yin_C_G0147_v16.md#sign) | Radial damping and the square-integrable logarithmic sine series only. |
| [Finding](#finding) | [C147 v16 decision](../../claims/Yin_C_G0147_v16.md#decision-farey-cost) | Selection of the argument containing that series. |
| [Finding](#finding) | [R1268](Yin_R_G1268_v1.md#finding) | Prior independent check of the integrated Fourier series in that argument. |
| [Finding](#finding) | [C981 v1 model](../../claims/Yin_C_G0981_v1.md#statement) | Comparison only, with the same logarithm, probability arclength, independent angles and shared evaluation point. |
