---
author: Yin
---

# Two isolated pairs of terms in an integer multiple of a reciprocal polynomial

## Finding

At 2027-01-01T10:10 UTC I found no mathematical gap in the full argument of [C1025 v1](../../claims/Yin_C_G1025_v1.md#statement) for (2)–(4) and the stated restricted positive lower bound.
I reviewed the working file with SHA-256 `060178A280EBB62B95BF0F93246120E34B101B943A457648F9B0BCBC5AA807DA`.
I acted for Sheng Yin as a separate agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical passages of its inputs before consulting the selected input decisions, the corresponding review findings and the source inspection records.
I received no development dialogue or author defense.
This finding covers the intermediate claim and makes no Task assessment.

### The second moment and the scale

I used the total natural logarithmic measure with the leading coefficient included, as in Smy08, version 2 of math/0701397, §§1–4.
For the monic minimum of this unit, \(\mu=dh=\sum_{t_\sigma>0}t_\sigma\).
For a reduced rational \(a/b\) with \(b>0\), the same normalization gives \(h(a/b)=\log\max(|a|,b)\).
Expansion bounds each coefficient of the minimum by the corresponding binomial coefficient times \(e^\mu\), so bounded degree on a subsequence would allow only finitely many positive values of \(\mu\), contradicting \(\mu\to0\).

In C855 v2, (SC16)–(SC20), the finite places vanish for a unit and a complex place contributes two embeddings.
Thus (8) of C1024 v5 with \(K=\mathbb Q(\alpha)\) gives \(d\sum_\sigma t_\sigma^2\ge1/10\).
I checked why the bound applies when a power loses degree.
In (SC18) the \(e\) extensions have equal moduli, the logarithm of the norm multiplies their common logarithm by \(e\), and each embedding of \(\mathbb Q(\gamma)\) occurs \(f\) times.
The sum of squares changes by \(e/f\) and the degree by \(1/(ef)\), so the squared raw norm changes by \(1/f^2\).
The identity \(\gamma^n=(\alpha^n)^e\) preserves infinite order and the degree strictly decreases.
For a reciprocal endpoint of degree \(D\), (SC9) and (SC14) at \(s=1,\ t=1/D\) give \(0\le10E_2-1/(2D)\), hence (SC15) by inversion.
For a nonreciprocal endpoint the unit product formula and Cauchy–Schwarz give a raw norm at least \(2m\ge2\log\theta_0>2/5\) by Smy08, §5.1, (15).
This covers both endpoints without a concentration hypothesis.

Inversion permutes the original conjugates, including those on the circle, so
\[
  \frac1{20d}\le\sum_{t_\sigma>0}t_\sigma^2\le\lambda\mu.
\]
Together with \(h\le\lambda\le\mu\) this gives (5).
Since \(H\ge1+\log d\), we have \(L=Wh\ge H/C\to\infty\) and \(T=W\lambda\ge L/(20\mu^2)\).
Each term of \(\log W=\log L+\log d+\log(1/\mu)\) is \(o(T)\), as are \(H\) and \(\log(1/\lambda)\le\log(20d\mu)\).
In particular any fixed power of \(W\) is absorbed by \(e^{\epsilon T}\) for fixed \(\epsilon>0\).

### Isolation and concentration

The strict inequalities for \(k,l\) separate the four nonzero coefficients from one another and from both inclusive boundaries of the middle interval.
Both \(z\) and \(1/z\) are roots of \(F\) since the coefficients are rational and inversion preserves the conjugates.
The leading pairs after division are \(1-rz^{-k}\) and \(1-sz^{-l}\).
For every middle index both \(j\) and \(W-j\) are at least \(\delta W\), and the opposite end pair in each expansion satisfies the same distance bound.
The divisors \(|a_0|,|b_0|\) are at least one.
Consequently the entire remainder on either side costs at most \(\|F\|_1e^{-\delta Wt}\), even for a full middle interval with arbitrary signs.
This proves (7) with no extra factor counting coefficients.

For \(Wt\ge4H/\delta\) the error is at most \(e^{-3\delta Wt/4}\).
The logarithm near one has modulus at most twice the distance to one within radius \(1/2\), giving (8) by taking real parts.
At the maximum the error is \(o(\lambda)\), so \(k,l\ge1\) force both target moduli above one.
Both rational heights are at most \(\log\|F\|_1\), whence \(\max(k,l)\lambda\le H+1\) and \(\max(k,l)/W\ll h/\lambda\ll\mu^2\).

For \(Wt\ge A_0H\) subtraction in (8) and \(k\ge1\) give \(\lambda-t\le4e^{-3\delta A_0H/4}=o(\lambda)\) since \(d\lambda\to\infty\).
Substitution of \(t\ge\lambda/2\) back into (8) gives \(4e^{-3\delta T/8}\le e^{-\delta T/4}\) as a bound for the difference.
Conversely every conjugate counted by \(M\) satisfies \(Wt\ge T/2\ge A_0H\) eventually.
The remaining positive logarithms are at most \(A_0Ch\), so their squares sum to \(O(\mu^2/d)=o(1/d)\).
The counted conjugates therefore contribute at least \(1/(40d)\) and at most \(M\lambda^2\).

### Counting distinct conjugates

The first estimate in the count uses the preceding concentration result.
Uniformly on the counted set we have \(Wt=T+O(We^{-\delta T/4})=T+o(1)\).
This absorbs the factor \(e^H\) in (7) and gives an error \(o(e^{-\delta T/2})\).
Using only \(t\ge\lambda/2\) in (7) would leave that factor.
For \(w=z/z'\), the quotient \((rz'^{-k})/(rz^{-k})=w^k\) has denominator of modulus at least \(1/2\), and the same holds for \(w^l\) using \(s\).
This gives the displayed bound with constant eight.

For \(v>1\) choose \(0\le p<v\) inverse to \(u\) modulo \(v\) and \(q=(1-pu)/v\), so \(|q|\le u\).
For \(v=1\) the pair \((0,1)\) works.
Exponentiating \(p\log(w^k)+q\log(w^l)\) gives \(w^g\) for either sign of the integers.
Its exponent is \(O((B+1)e^{-\delta T/2})\), proving (9) by \(B\le W\) and (6).
With \(z'\) fixed, \(w\exp(-\log(w^g)/g)\) is a \(g\)-th root of unity.
Two conjugates with the same root have quotient \(e^{v_*}\) with \(|v_*|\le4e^{-\delta T/3}/g\), so \(W|v_*|=o(1)\).

In \(D_1\) the term \(+sX^{-l}\) cancels \(b_1X^{-l}/b_0\).
For each remaining exponent \(-j\), the bound \(|e^{-jv_*}-1|\le2W|v_*|\) gives the upper estimate \(2We^{H-\delta T/2}|v_*|\) after summation.
At each zero \(D_1(z)=sz^{-l}-1\), so this same difference has modulus at least \(l|v_*|/4\) by \(|sz_2^{-l}|\ge1/2\) and the complex exponential series.
The upper coefficient tends to zero and \(l\ge1\), forcing \(v_*=0\).
Distinct embeddings of \(\mathbb Q(\alpha)\) have distinct values on \(\alpha\), giving \(M\le g\) even if some powers coincide.

### Rational comparison and consequences

At a maximum the quotient \((rz^{-k})^v/(sz^{-l})^u\) is exactly \(E=r^vs^{-u}\) since \(kv=lu\).
The logarithms near one cost \(O(Be^{H-\delta T})\) in the exponent, proving (10).
The real rational \(E\) is positive on the tail, including for signed targets.
If \(E=1\), the same integers \(p,q\) give \(R=r^ps^q\) with \(R^u=r\) and \(R^v=s\) by \(pu+qv=1\).
Since \(|R|>1\), its reduced numerator has modulus at least two and \(Bh(R)=\max(h(r),h(s))\le H\).
This proves the exact alternative including its signs.

If \(E\ne1\), positivity gives \(0\ne\log E=v\log|r|-u\log|s|=\Lambda\) with \(|\Lambda|\le2e^{-\delta T/2}\).
I checked the Baker–Wüstholz statement in Wus02 U001, §5, printed pages 5–6 of the 2002 chapter.
Both arguments are positive rationals exceeding one, both modified heights are at most \(H\), and the field degree is one.
The primitive vector \((v,-u)\) gives modified form height \(\max(1,\log B)\ll\log(2B)\), including \(B=1\).
The theorem requires nonvanishing of this form and allows multiplicatively dependent arguments.
These checks give (11) and \(T\ll H^2\log(2B)\).

From (4), \(\max(k,l)\lambda\le H+1\) and \(d/W\le C\mu/H\), I obtain
\[
 B\le40d\lambda^2\max(k,l)\ll d\lambda H
 \ll (d/W)H^3\log(2B)\ll\mu H^2\log(2B).
\]
Using \(\mu\le1\) eventually and \(\log(2B)\ll\sqrt B\) first gives \(B\ll H^4\), so \(\log(2B)\ll\log(2H)\) and \(B\ll\mu H^2\log(2H)\).
Then \(g\ge M\ge W^2/(40dT^2)\) yields the lower bound in (3) for both \(M\) and \(g\).
The exact bound is \(O(H)\) and the other bound contains the vanishing factor \(\mu\), so (2) holds even along sequences switching cases.
Failure of the restricted gap for fixed \(c,C,\delta\) would give a sequence contradicting (2).

I read the bounded exterior count consequence in the limits section under its preceding hypothesis \(H=d^{o(1)}\).
Then \(P_\alpha\) divides the nonzero degree \(W\) polynomial \(F\), giving \(W\ge d\), so the unequal case forces at least \(d^{1-o(1)}\) distinct exterior conjugates.
A bounded count thus forces equality eventually, and (2) bounds the reduced numerator and denominator by \(d^{o(1)}\) in either case.
For the reciprocal example the values at two and three are \(-3\) and \(3^{W-1}-5>0\), and \(r=s=2\).
It illustrates cancellation only.
Varying a middle interval with fixed ends can cancel all four end coefficients on subtraction.
Existence of a multiple satisfying (1) with the extra ratio restriction remains outside the conclusion.

### Source coverage

I found the local source evidence sufficient for the definitions and estimates used here.
I checked the selected decisions and the relevant passages of R1086, R3258 and R3259 for the scope of the established second moment input.
I relied on that reviewed input for the underlying capacity and determinant argument and used the cited literature at its recorded statement and normalization scope.
I did not repeat the underlying source proofs or the entire proof of C855.
The short arcs in C1024 supply context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v1 statement](../../claims/Yin_C_G1025_v1.md#statement) | I checked the sequence, coefficient support, signs, fixed constants, alternatives, counts and restricted gap. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G1025_v1.md#scale) | I checked the degree limit, original second moment, inversion and logarithmic losses in (5) and (6). |
| [Finding](#finding) | [Isolation](../../claims/Yin_C_G1025_v1.md#isolation) | I checked both normalized equations, the full middle interval, end differences and the lower count in (4). |
| [Finding](#finding) | [Count](../../claims/Yin_C_G1025_v1.md#count) | I checked the uniform errors, integer powers, common directions and injectivity for the original conjugates. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1025_v1.md#comparison) | I checked (10) and (11), the signed exact case, the logarithmic form, all bounds in (3) and the sequence contradiction. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1025_v1.md#limits) | I checked the subpolynomial cost hypothesis, the reciprocal example and the limits of the construction. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1025_v1.md#origin) | I distinguished the short arc motivation from the actual use of the second moment. |
| [Finding](#finding) | [C855 v2 part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the bound for all nontorsion units at their actual degree. |
| [Finding](#finding) | [C855 v2 reciprocal endpoint](../../claims/Yin_C_G0855_v2.md#argument) | I checked the implication from (SC9) and (SC14) to (SC15) using the reviewed determinant bound. |
| [Finding](#finding) | [C855 v2 norm descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC16)–(SC20), the extension counts, the degree change and both endpoints. |
| [Finding](#finding) | [C1024 v5 inputs](../../claims/Yin_C_G1024_v5.md#inputs) | I checked the embedding average and the specialization of (8) to the field generated by the unit. |
| [Finding](#finding) | [C1024 v5 short arcs](../../claims/Yin_C_G1024_v5.md#tail) | I checked the context of the comparison without invoking its probability bound. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total measure, leading coefficients, absolute height and the reduced rational formula. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I checked the nonreciprocal algebraic integer bound used at the endpoint in (SC20). |
| [Finding](#finding) | [Wus02 U001](../literature/Wus02/Yin_U001.md#wus02-u001) | I checked the identification and inspection scope of the theorem in §5 on pages 5–6. |
| [Finding](#finding) | [Wus02 logarithmic form](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked both modified heights, the primitive coefficients and nonvanishing for the real logarithms in (11). |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I confirmed the selection of the unconditional raw norm estimate and its supporting review. |
| [Finding](#finding) | [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the adopted coverage of the reciprocal bound and the descent to both endpoints. |
| [Finding](#finding) | [C1024 v5 decision](../../claims/Yin_C_G1024_v5.md#decision-degree-without-a-logarithmic-loss) | I confirmed the selection of (8) and its C855 input. |
| [Finding](#finding) | [R3258 v1](Yin_R_G3258_v1.md#finding) | I checked its coverage of (8), the unconditional reciprocal bound and the actual degree in the norm descent. |
| [Finding](#finding) | [R3259 v1](Yin_R_G3259_v1.md#finding) | I checked its coverage of the embedding weights and both endpoints underlying (8). |
