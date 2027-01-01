---
author: Yin
---

# Independent review of the two isolated pairs in C1025 v1

## Finding

I found no unresolved mathematical gap in (1)–(11) or in the stated consequences under their sequence hypotheses.
The conclusion about boundedly many conjugates outside the circle in the last section retains the preceding assumption \(H=d^{o(1)}\).
The positive gap proved here requires a multiple satisfying (1) and the extra lower bound on \(B\).

At 2027-01-01T10:10 UTC I completed this initial independent review for Sheng Yin as a separate agent in an isolated context.
I had no role in developing the proof.
I checked the entire working copy of [C1025 v1](../../claims/Yin_C_G1025_v1.md#statement), including the example and limits, at SHA-256 `060178A280EBB62B95BF0F93246120E34B101B943A457648F9B0BCBC5AA807DA`.
I formed my initial findings from the candidate and the mathematical statements and arguments of the cited inputs before consulting assessment decisions, inspection findings or prior reviews.
I then checked the relevant coverage of R1086, R3258 and R3259.
I used no development discussion, author defense or prior verdict on C1025.
This finding concerns the intermediate claim alone and makes no Task decision.

### Normalization and uniform scale

I used the natural logarithm convention of Smy08, `arXiv:math/0701397v2`, §§1–2.
The leading coefficient enters the total measure, so the monic unit has \(\mu=dh=\sum_{t_\sigma>0}t_\sigma\), while a reduced rational \(a/b\) has height \(\log\max(|a|,|b|)\).
The latter formula counts the denominator even for a target close to one.

For a unit the finite places vanish and each complex place accounts for two embeddings.
Thus (8) of C1024 v5 and (SC16)–(SC20) of C855 v2 give \(d\sum_\sigma t_\sigma^2\ge1/10\) at the degree of \(\alpha\).
I checked that in a degree drop the norm raises each common fiber modulus to the power \(e\), with \(f\) repetitions over the field of the norm.
The square sum changes by \(e/f\) and the degree by \(1/(ef)\), so the squared raw norm changes by \(1/f^2\).
The norm stays a nontorsion unit by \(\gamma^n=(\alpha^n)^e\), and strict degree descent terminates.
At a reciprocal endpoint of degree \(D\), (SC9) and (SC14) at \(s=1,\ t=1/D\) give \(DE_2\ge1/20\), doubled by reciprocal pairing.
At a nonreciprocal endpoint the accepted Smy08 §5.1 (15) and the product formula give raw norm at least \(2\log\theta_0>2/5\), since \(\theta_0>5/4\).
I relied on the fixed R1086 coverage of the underlying capacity and determinant estimates and checked the normalization again against the two reviews of C1024 v5.
No degree preservation for powers of \(\alpha\) is needed.

Inversion pairs the positive and negative logarithms with multiplicity, so \(1/(20d)\le\sum_{t_\sigma>0}t_\sigma^2\le\lambda\mu\).
This gives (5) and positivity of \(\mu\).
Bounded degree and bounded measure would leave finitely many minimal polynomials by the coefficient bounds \(\binom dj e^\mu\), so \(d\to\infty\).
For fixed \(C,\delta\), we have \(H\ge1+\log d\), \(L\ge H/C\) and \(T\ge L/(20\mu^2)\).
Each of \(\log L,\log d,\log(1/\mu)\) is \(o(T)\), proving (6) by \(W=Ld/\mu\).
Also \(\lambda\ge h=\mu/d\) gives \(\log(1/\lambda)=o(T)\).
These bounds hold along every allowed sequence, uniformly over its conjugates, coefficients and exponents.

### Isolation and the two thresholds

Reciprocity of the conjugate set gives both zero evaluations even for a nonreciprocal \(F\).
After division the surviving pairs are \(1-rz^{-k}\) and \(1-sz^{-l}\).
Every omitted exponent has distance at least \(\delta W\) from the respective end and both divisors have coefficient modulus at least one.
The full coefficient sum therefore gives (7) for any middle.

For \(Wt\ge4H/\delta\) the error is at most \(e^{-3\delta Wt/4}\), eventually below \(1/2\), so the local logarithm gives (8).
At \(\lambda\) this error is \(o(\lambda)\), forcing both target moduli above one even when an exponent is one.
Their logarithms are at most \(H\), so \(\max(k,l)\lambda\le H+1\) and \(\max(k,l)/W\ll\mu^2\).

Fix \(A_0\) as in the proof before taking the tail.
For \(Wt\ge A_0H\), subtracting the two estimates for \(kt\) and \(k\lambda\) and using \(k\ge1\) bounds the distance by \(4e^{-3\delta A_0H/4}=o(\lambda)\) since \(d\lambda\to\infty\).
Reapplying (8) for \(t\ge\lambda/2\) gives \(4e^{-3\delta T/8}\le e^{-\delta T/4}\).
Every remaining positive \(t\) is at most \(A_0Ch\), so their square sum is \(O(\mu^2/d)=o(1/d)\).
Since \(T/2\ge A_0H\) eventually, the high group is precisely the group counted by \(M\), including the threshold convention.
Consequently \(M\lambda^2\ge1/(40d)\).

### Counting in a common angular cell

The first estimate in the counting section uses the isolation just proved.
The threshold \(t\ge\lambda/2\) alone would leave the factor \(e^H\) in (7).
Uniformly on this group \(t\ge3\lambda/4\) eventually, so (6) bounds each error in (7) by \(E=e^{-\delta T/2}\).
Dividing \(rz'^{-k}\) by \(rz^{-k}\) gives \(w^k\) within \(2E/(1-E)\) of one, and the same division works for \(w^l\).

For \(v>1\) choose \(1\le p<v\) inverse to \(u\) modulo \(v\), giving \(q=(1-pu)/v\) with \(|q|\le u\).
For \(v=1\) take \((p,q)=(0,1)\).
Exponentiating \(p\log(w^k)+q\log(w^l)\) using logarithms near one gives \(w^g\) for either sign of the exponents.
The exponent has magnitude \(O((B+1)E)\), which gives (9) by \(B\le W\) and (6).

Fix a single reference conjugate \(z'\) throughout.
For each \(w=z/z'\), use the branch at one to set \(v_0=\log(w^g)\) and \(\xi=w\exp(-v_0/g)\), so \(\xi^g=1\).
Equal labels for \(z_1,z_2\) give exactly \(z_1/z_2=\exp(v_*)\) with \(v_*=(v_{0,1}-v_{0,2})/g\) and \(|v_*|\le4e^{-\delta T/3}/g\).
In particular \(W|v_*|=o(1)\).
For \(1\le j\le W\) the complex Taylor remainder is \(O(j^2|v_*|^2)\), giving upper and lower bounds \(2j|v_*|\) and \(j|v_*|/2\) for \(|e^{-jv_*}-1|\).
The terms of \(D_1\) give an upper bound \(2We^{H-\delta T/2}|v_*|\) for the difference at the two roots.
There \(D_1(z_i)=s z_i^{-l}-1\), so \(|s z_2^{-l}|\ge1/2\) gives a lower bound \(l|v_*|/4\) for the same difference.
The upper coefficient tends to zero and \(l\ge1\), forcing equality of the roots.
There are at most \(g\) labels, and distinct embeddings of \(\mathbb Q(\alpha)\) give distinct roots.

### Signed powers and the logarithmic form

At a maximal conjugate the product \((rz^{-k})^v(sz^{-l})^{-u}\) equals \(r^v s^{-u}\) since \(kv=lu\).
The near-one logarithms have weighted sum \(O(Be^{H-\delta T})\), giving (10) by (6).
The real ratio is positive, which rules out opposite signs of the two powers even with negative targets.

In the equality case \(R=r^p s^q\) satisfies \(R^u=r^{pu+vq}=r\) and \(R^v=s^{pu+qv}=s\) with signs retained.
Its reduced numerator has modulus at least two because \(|R|>1\).
Taking powers preserves coprimality, so \(B\log2\le B h(R)=\max(h(r),h(s))\le H\).

Otherwise \(\Lambda=\log(r^v s^{-u})\ne0\) and \(|\Lambda|\le2e^{-\delta T/2}\).
I accept the Baker–Wüstholz statement in Wus02, §5, printed pages 5–6, at the recorded statement scope.
The two real logarithms have positive rational arguments \(|r|,|s|>1\), field degree one and modified heights at most \(H\) by the coefficient bound.
The primitive vector \((v,-u)\) has modified height \(\max(1,\log B)\ll\log(2B)\), including \(B=1\).
Nonvanishing suffices even for multiplicatively dependent arguments.
This gives (11) and \(T\ll H^2\log(2B)\).
I used the cited local source inspections and did not re-audit the original proofs of the external theorems.

### Growth rates and scope

Since \(g\ge M\ge1/(40d\lambda^2)\), the unequal case gives
\[
 B=\frac{\max(k,l)}g\ll d\lambda H
 \ll (d/W)H^3\log(2B)\le C\mu H^2\log(2B)
\]
where the last comparison uses \(d/W\le C\mu/H\).
For \(\mu\le1\), the bound \(\log(2B)\ll\sqrt B\) first gives \(B\ll H^4\), hence \(\log(2B)\ll\log(2H)\).
Substitution gives both the asserted bound on \(B\) and \(g\ge M\gg W^2/(dH^4\log^2(2H))\).
Divisibility by the minimal polynomial gives \(W\ge d\).
Thus when \(H=d^{o(1)}\), every unequal subsequence has \(M\ge d^{1-o(1)}\), excluding infinitely many unequal cases if the outside count is bounded.
The proof gives no such exclusion from a bounded count alone with unrestricted \(H\).

The ratio \(B/(H^2\log(2H))\) is \(O(1/(H\log(2H)))\) in the equality case and \(O(\mu)\) otherwise.
Both tend to zero even if the alternatives alternate, and \(B\) controls both reduced entries of \(k/l\).
Failure of the claimed lower bound at fixed \(c,C,\delta\) would give examples with \(0<\mu<1/n\) for each \(n\), contradicting that limit.

The reciprocal example has \(k=l=1\), \(r=s=2\) and values \(-3\) and \(3^{W-1}-5>0\) at two and three for \(W\ge5\).
It illustrates equal targets without providing shrinking measures.
Differences of middle choices can cancel the required end coefficients.
No construction here supplies both gaps, the cost and a large reduced ratio on the same multiple for arbitrary shrinking inputs.
The unrestricted total logarithmic Mahler measure problem remains open in this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v1 statement](../../claims/Yin_C_G1025_v1.md#statement) | I checked all sequence hypotheses, both alternatives, (2)–(4) and the uniform gap at fixed parameters. |
| [Finding](#finding) | [C1025 v1 scale](../../claims/Yin_C_G1025_v1.md#scale) | I checked the degree limit, reciprocal square mass and the limiting estimates in (5)–(6). |
| [Finding](#finding) | [C1025 v1 isolation](../../claims/Yin_C_G1025_v1.md#isolation) | I checked both end equations, the thresholds in (7)–(8), the dichotomy and the lower count. |
| [Finding](#finding) | [C1025 v1 count](../../claims/Yin_C_G1025_v1.md#count) | I checked (9), the common reference, the root labels and injectivity by the two difference estimates. |
| [Finding](#finding) | [C1025 v1 comparison](../../claims/Yin_C_G1025_v1.md#comparison) | I checked signed cancellation, rational powers, (10)–(11), the height estimates and every bound in (3). |
| [Finding](#finding) | [C1025 v1 limits](../../claims/Yin_C_G1025_v1.md#limits) | I checked the subpolynomial height consequence, the example and the missing existence implication. |
| [Finding](#finding) | [C1025 v1 context](../../claims/Yin_C_G1025_v1.md#origin) | I distinguished the short arc motivation from the mathematical inputs to the count. |
| [Finding](#finding) | [C855 v2 part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the unconditional raw norm bound for all nontorsion units. |
| [Finding](#finding) | [C855 v2 reciprocal endpoint](../../claims/Yin_C_G0855_v2.md#argument) | I checked how (SC9) and (SC14) imply (SC15) at the endpoint degree. |
| [Finding](#finding) | [C855 v2 descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the weights, ordinary norm, degree changes and both endpoints in (SC16)–(SC20). |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I confirmed the selection of the raw bound and R1086 at this scope. |
| [Finding](#finding) | [C1024 v5 equation (8)](../../claims/Yin_C_G1024_v5.md#inputs) | I checked the extension multiplicities and the degree multiplying the root mean square. |
| [Finding](#finding) | [C1024 v5 short arcs](../../claims/Yin_C_G1024_v5.md#tail) | I checked the comparison with the earlier angular argument as motivation only. |
| [Finding](#finding) | [C1024 v5 decision](../../claims/Yin_C_G1024_v5.md#decision-degree-without-a-logarithmic-loss) | I confirmed coverage of (8) in the selected argument and reviews. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the total measure, leading coefficient, absolute height and reduced rational formula. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I checked the applicability of §5.1 (15) at the nonreciprocal endpoint inside (SC20). |
| [Finding](#finding) | [Wus02 U001](../literature/Wus02/Yin_U001.md#wus02-u001) | I checked the identified 2002 statement and its proof inspection boundary. |
| [Finding](#finding) | [Wus02 logarithmic form](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the degree, modified heights, primitive coefficients and nonvanishing hypothesis in §5. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I verified prior coverage of the C855 v2 reciprocal estimate and descent through (SC20). |
| [Finding](#finding) | [R3258 v1](Yin_R_G3258_v1.md#finding) | I checked its treatment of the actual degree and (SC20) in C1024 v5 (8). |
| [Finding](#finding) | [R3259 v1](Yin_R_G3259_v1.md#finding) | I checked its treatment of embedding multiplicities and the norm descent in C1024 v5 (8). |
