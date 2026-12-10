---
author: Yin
---

# Separation from rotational symmetry for polynomials of small measure

<a id="rotation"></a>
## An integral coefficient detects a missing rotation symmetry

Let \(P(z)\) be a nonconstant integer polynomial with constant coefficient one, let \(\varepsilon=m(P)\), and put \(f(t)=\log|P(e^{it})|-\varepsilon\) with normalized circle measure.
Fix \(h\ge2\) and assume \(P\notin\mathbb Z[z^h]\).
Let \(r\) be the first exponent in its support which is not divisible by \(h\), and \(m=h/\gcd(h,r)\).
Define \(\eta(\varepsilon)=2\sqrt{e^{2\varepsilon}-1}+e^{2\varepsilon}-1\).
For any integrable \(2\pi/h\)-periodic function \(v\),
\[
  \|f-v\|_1\ \ge\
     \frac{e^{-2\varepsilon}}4
       \left(2\sin\frac{\pi\lfloor m/2\rfloor}{m}-\eta(\varepsilon)\right).
                                                                    \tag{1}
\]
The sine term including its factor two is at least \(\sqrt3\), uniformly in \(h\).
The lower bound therefore tends to at least \(\sqrt3/4\) as \(\varepsilon\to0\).

Choose an \(h\)-th root \(\omega\) maximizing \(|1-\omega^r|\).
The values of \(\omega^r\) run through the \(m\)-th roots of unity, giving the displayed chord.
All terms of \(P\) below degree \(r\) are unchanged by \(z\mapsto\omega z\), whereas the coefficient difference of \(F=P\), \(G=P(\omega z)\) at \(r\) has modulus at least \(|1-\omega^r|\) by integrality.
In the [first-coefficient identity and Fejér bound](Yin_C_G0917_v5.md#coefficient) the two normalized inner factors \(B_F,B_G\) both have constant coefficient one and squared circle norm \(e^{2\varepsilon}\).
Thus the nonconstant Taylor coefficients of each have squared sum \(e^{2\varepsilon}-1\).
In the normalized coefficient of \(B_F zB_G'-B_G zB_F'\), the two endpoint terms have absolute sum at most \(2\sqrt{e^{2\varepsilon}-1}\).
The interior terms have absolute sum at most \(e^{2\varepsilon}-1\) by Cauchy–Schwarz, since their weights \(1-2j/r\) have modulus at most one.
The other term in the identity is bounded by \(2e^{2\varepsilon}\|f(\cdot+\arg\omega)-f\|_1\).
The periodic function \(v\) is unchanged by that shift, so this last norm is at most \(2\|f-v\|_1\).
This proves (1).

<a id="completion"></a>
## Applying the separation after adjoining cyclotomic factors

Let \(Q\) be the monic minimum of a nontorsion algebraic unit whose every positive power has full degree, let \(k\ge1\), and let \(C\) be any monic cyclotomic product.
Normalize the sign of \(P=CQ^k\) to give constant coefficient one.
Then \(P\notin\mathbb Z[z^h]\) for every \(h\ge2\), and (1) applies with \(\varepsilon=k\,m(Q)\).
Indeed membership in that ring would make the nonzero roots of \(P\) invariant under rotation by a primitive \(h\)-th root of unity.
Such rotations send nontorsion roots to nontorsion roots.
The only nontorsion orbit of \(P\) is the root set of \(Q\), disregarding multiplicities, so two distinct conjugates of \(Q\) would have the same \(h\)-th power, contradicting full degree.

As a consequence, fix any relatively compact set \(\mathcal K\) in the real \(L^1\) functions of mean zero on the circle.
There cannot be a sequence of these completed polynomials with \(k\,m(Q)\to0\) for which their centered boundary logarithms \(f_i\) satisfy
\[
                \inf_{b\in\mathcal K,\ h\ge1}
                     \|f_i-b(h\,\cdot)\|_1\longrightarrow0.           \tag{2}
\]
Here \(h\) ranges over positive integers, and the multipliers \(C\) and powers \(k\) may vary.
In fact (1) excludes \(h\ge2\) in every approximation with error tending to zero.
The remaining approximations with \(h=1\) would make the sequence \(f_i\) relatively compact in \(L^1\).
Changing the overall sign back to monic form preserves the boundary logarithm, and the [large-prime compactness criterion](Yin_C_G0909_v3.md#prime) excludes these positive measures tending to zero.
Consequently an approximation theorem of the form (2) for every hypothetical vanishing-measure sequence, after such completions with \(k\,m(Q)\to0\), would prove the unrestricted Lehmer gap by [degree-preserving unit descent](Yin_C_G0911_v1.md#digits).
The approximation uses the unscaled boundary logarithm of the completed integer polynomial.

## Assessment history

### Decision rotation-separation

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:15 |
| status | proved |
| reason | A noninvariant coefficient forces quantitative separation from every corresponding rotationally invariant logarithm after allowed cyclotomic completions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Separation from each missing symmetry](#rotation) | Separation from each missing symmetry. |
| argument | [Completion and compactness up to dilation](#completion) | Completion and compactness up to dilation. |
| dependency | [Coefficient identity and normalized disk factors](Yin_C_G0917_v5.md#coefficient) | Coefficient identity and normalized disk factors. |
| dependency | [Prime-transfer compactness obstruction](Yin_C_G0909_v3.md#prime) | Prime-transfer compactness obstruction. |
| dependency | [Full-degree unit reduction](Yin_C_G0911_v1.md#digits) | Full-degree unit reduction. |
| review | [Independent review](../audits/reviews/Yin_R_G1170_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-rotation-separation)
