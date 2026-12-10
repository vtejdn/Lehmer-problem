---
author: Yin
---

# Integral differences on a prime-power orbit and the cost of boundary corrections

An agent outside proof development independently inspected the three sections of \(G0911\), physical version 7, on 2026-12-10T10:05 UTC.
The inputs were the fixed proof, the stated review scope and the mathematical interfaces listed below.
The reviewer received no proof-development dialogue or explanation and consulted no previous finding on this version.

<a id="finding"></a>
## Orbit differences, correction costs and the optimum for a common correction

Estimates (1)–(5) have the stated constants and apply to the full powered lists, including repeated roots, zero roots and collisions after powering.
Formula (6) gives an attained minimum over all real integrable corrections of mean zero.
The conclusion about many distinct corrections is conditional on failure of the unrestricted gap and concerns a block with measures tending to zero.

### The congruence and the boundary norms

The coefficient map for \(p\)-th powering is integral and is coordinatewise the \(p\)-th power modulo \(p\).
Consequently its first iteration on integral coefficients preserves them modulo \(p\), and it sends two coefficient vectors congruent modulo \(p^v\) to vectors congruent modulo \(p^{v+1}\) for \(v\ge1\).
These polynomial identities hold for any monic input, including reducible polynomials and inputs with zero constant term.
Telescoping from \(ap^r\) to \(ap^s\) gives coefficientwise divisibility of the difference by \(p^{j+r+1}\).
The root product gives \(m(P_n)=n m(P)\), so this difference is nonzero, even if the two polynomials have common roots or cancellation lowers its degree.
The remaining integral polynomial has measure at least zero, including when it is constant.
Taking logs of the pointwise triangle inequality therefore gives \(\int\max(g_u,g_w)\ge (j+r+1)\log p-\log2=L\).
The identity for the maximum of two real numbers and \(\int g_i=i\,m(P)\) then give the second inequality in (1).
Circle zeros are finite and their logarithmic singularities are integrable, so these arguments also apply to powered polynomials having such zeros.

Factoring \(Z^p-e^{it}\) against each root gives \(S_p g_a=g_{pa}\) almost everywhere, counting every occurrence of each root.
Changing variables on the \(p\) arcs gives \(\int S_p|f|=p\|f\|_1\) and \(\int(S_p f)_+\le p\int f_+\).
Using \(\max(g_a,g_{pa})\le(g_a)_++(g_{pa})_+\) in (1) proves (2) with denominator \(p+1\).
On the common domain with the earlier resultant bound this gives a strictly larger lower estimate, since \(p+1<(1+\sqrt p)^2\) and \(\log 2/(p+1)<\tfrac12\log5\).

### General and cyclotomic corrections

For every real \(h\in L^1\) of mean zero, the triangle inequality gives
\[
 \|g_{pa}-g_a\|_1
 \le (p+1)\|g_a+h\|_1+\|(S_p-I)h\|_1 .
\]
Here \(\|g_a+h\|_1=2\int(g_a+h)_+-a\,m(P)\).
The resulting mean term cancels the one for \(u=a,w=pa\) in (1), proving (3), including the factor \(1/2\).
For a cyclotomic product \(C\), \(m(C)=0\) and the same root factorization gives \(S_p h=\log|C_{[p]}|\) for its boundary log \(h\).
Powering permutes each entire primitive orbit whose order is coprime to \(p\), with its original multiplicity.
For arbitrary \(C\), after \(p^e\)-th powering all remaining orbits have this property, including the empty product at \(e=0\).
The valuation of the new exponent is \(j+e\).
Applying (3) there and iterating the positive-part bound gives (4).
When \(A(P_aC)\le B\) along a sequence with \(j\to\infty\), (4) forces \(B>0\) and \(p^e\ge((j+1)\log p-\log2)/((p+1)B)\).
For transported multipliers, \(P_{a/p^j}B\) is monic integral of positive measure by additivity and \(m(B)\ge0\).
Its full \(p^j\)-th power polynomial is precisely \(P_a B_{[p^j]}\), so the same (2) holds even for a different monic \(B\) at each \(a\).

### The attained minimum and the counterfactual

For separate mean-zero \(h_u,h_w\), decomposing \(g_w-g_u\) into the two corrected logs and their correction difference yields (5) after the same mean cancellation.
For a common \(h\), the sum of the corrected positive parts bounds both the sum of the corrected values and their maximum pointwise.
Integration and \(\int h=0\) give the two lower bounds in (6).
Write \(K=\int|g_w-g_u|/2\), \(k=|g_w-g_u|/2\), and \(s_0=(g_w+g_u)/2\), of mean \(\mu>0\).
For \(K>0\) the proposed \(h=\mu k/K-s_0\) is real, integrable and of mean zero.
Its two corrected values are \((\mu/K\pm1)k\) up to permutation.
Their positive parts have sum with integral \(2\mu\) for \(\mu\ge K\) and \(\mu+K\) for \(\mu\le K\), with equality of the expressions at the endpoint.
When \(K=0\), \(h=\mu-s_0\) gives \(2\mu\).
These values give precisely \(\max(2\mu,\mu+K)\).
The admissible class for this minimum consists of all real integrable functions of mean zero.

Under failure of the gap, take a positive measure below each of \(\log2,\log\theta,p^{-2J}/J\), where \(\theta>1\) satisfies \(\theta^3-\theta-1=0\).
Factoring and the norm descent in the cited reduction give a nontorsion unit whose positive measure has not increased and whose powers all preserve degree.
The nonreciprocal bound gives reciprocity.
For exponents \(p^i\) with \(J\le i\le2J\), the full power polynomials are thus irreducible minima of mean \(p^i m(P)<1/J\).
For each distinct pair, (1) with \(a=1\) gives the claimed distance bound since the smaller index is at least \(J\).
If both positive-part integrals after correction are bounded by \(B\), (5) gives the correction distance at least \(2((J+1)\log p-\log 2-2B)\).
For fixed \(p,B\) this is strictly positive for all sufficiently large \(J\), forcing at least \(J+1\) distinct corrections on that block, even for cyclotomic choices of unrestricted degree or conductor.
These near-zero blocks leave open the stated question about a prescribed positive interval.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Orbit differences](../../claims/Yin_C_G0911_v7.md#difference) | Full-list hypotheses, divisibility and nonvanishing, bounds (1) and (2), and comparison with the previous estimate. |
| [Finding](#finding) | [Multiplier costs](../../claims/Yin_C_G0911_v7.md#multipliers) | All mean-zero corrections in (3), cyclotomic orbit clearing and (4), growth of the largest prime power, and transported monic factors. |
| [Finding](#finding) | [Common and adaptive corrections](../../claims/Yin_C_G0911_v7.md#common-correction) | Estimates (5) and (6), explicit attainment in the full real class, and conditional separation on a near-zero block. |
| [Finding](#finding) | [Coefficient congruence and descent](../../claims/Yin_C_G0911_v1.md#digits) | Congruence for every full power polynomial and extraction of reciprocal full-power-degree minima under gap failure. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Integral polynomial map and gain of one \(p\)-adic digit on iteration. |
| [Finding](#finding) | [Earlier single-power estimate](../../claims/Yin_C_G0911_v6.md#powers) | Constants and domain of the resultant-based lower bound compared with (2). |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Preservation of positive measure up to a nonincreasing factor and termination at full power degree. |
| [Finding](#finding) | [Nonreciprocal bound](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Lower measure threshold used to ensure reciprocity of the descended unit. |
