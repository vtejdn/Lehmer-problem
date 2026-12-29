---
author: Yin
---

# Sparse Taylor presentations over varying number fields

<a id="finding"></a>
## Independent review of C972 v3

At 2026-12-29T10:23 UTC I found the full statement and argument of [C972 v3](../../claims/Yin_C_G0972_v3.md#statement) valid at SHA-256 `EF1FAE8D4F31314BD6F4F026254FA74B73D8B58984CD1573A65FE636067B3628`.
I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
I first read the unassessed candidate, the local presentation and position count in C147 v319 and the characteristic-zero trace argument in C944 v15.
The candidate itself mentions the scope of R2604.
I formed and reported my initial findings before reading the earlier reviews, dependency assessments and source records.
I received no development discussion or author defense.

### The coefficient field

The condition \(A(0)=1\) gives integral coefficients by recursion and makes the leading coefficient of the cross product at the first discrepancy exactly \(\sigma c_j-\tau c_j\).
After division by \(z^j\) the resulting polynomial has nonzero constant term.
The centered formula (1.2) in Hay59, Part I, §1.2 gives (3) since \(-j\log r=j/N\) lies in \([0,1]\), including both endpoints.
The logarithms of the maxima are integrable even at common zeros by comparison below with the log modulus of each nonzero denominator and above with a constant.
Boundary zeros contribute zero in Jensen's sum.

In characteristic zero, extension of an embedding through a simple adjunction gives one embedding for each distinct root of the transported minimal polynomial.
Successive adjunctions give all the extensions to \(K\), even when \(K\) is nonnormal.
Thus each conjugate of \(x_j\) is a sum of \(m_j-1\) differences bounded by \(2e^{2H+1}\) in modulus.
The relative trace is integral and lies in the preceding field, so \(x_j\) is integral and generates the same extension as \(c_j\).
For each degree \(a\le D\), the number of roots allowed by the monic coefficient bounds is at most
\[
   a\prod_{k=1}^a\left(1+2\binom ak X^k\right)
       \le \exp(O_D(1+H)).
\]
This verifies the quantitative finiteness directly and agrees with the elementary coefficient argument recorded in Smy08.
The ordered generators determine the successive fields and degrees without their indices.
There are at most \(\lfloor\log_2 D\rfloor\) strict steps, and the degree of a basis monomial in the generators is at most \(\sum_j(m_j-1)\le s-1\) by multiplying out \(\prod_j(1+(m_j-1))\).
This gives the asserted count and conjugate bound for the bases, including the empty tower when \(F=\mathbb Q\).

### Traces and reconstruction

The Galois group of the normal closure permutes all \(d\) embeddings of \(K\), so the algebraic integer coefficients of \(U,V_i\) lie in \(\mathbb Q\) and hence in \(\mathbb Z\).
Formal division by \(U\) gives the full trace coefficientwise without requiring later coefficients to belong to \(F\).
Each summand in \(V_i\) is bounded by \(X^{D-1}\prod_\sigma M_\sigma\) on the rescaled circle.
Taking logarithmic means gives \(H_*\) as an upper bound, while \(U(0)=1\) gives a lower bound of zero.
For \(V_i\ne0\) the pair in C147 v319 (2) is \((V_i,U)\) in numerator and denominator order with \(j=N\).
No coprimality or degree restriction enters this estimate.
For \(V_i=0\) the pair \((0,1)\) fits (4) with one generator equal to zero.

Each embedding of \(F\) occurs \([K:F]\) times on restriction, giving the asserted integer trace matrix \(G\).
Pairing an element of \(F^\times\) with its inverse gives \(d\), so \(\Delta\ne0\).
For \(0\le j\le N\), let \(b\) be the row of basis elements and \(v\) the coordinate column of \(c_j\).
The reconstruction reads \(b\,\operatorname{adj}(G)Gv=\Delta c_j\).
After clearing the denominators, truncation preserves the congruence since all discarded powers have degree at least \(N+1\).
The constant \(\Delta\prod_iQ_i(0)\) is nonzero.
The multipliers are integral and fixed by the basis and the index \([K:F]\).
If each box has at most \(M=\exp(O(e^{8H_*}))\) vectors, then at most \(sM^s\) products contribute to any numerator coefficient and at most \(M^s\) to any denominator coefficient.
This controls collisions and proves finiteness of the coefficient set uniformly in \(N\) and \(K\).

### Counting and scope

The padded dimension and logarithm of the padded radius are both \(O(e^{4H_*})\), giving the stated bound \(M\).
One representative per occupied exponent carries both coefficients.
For at most \(D\) pairs the logarithm of the number of labelings is \(O_D(M(1+H_*))\).
The field, basis and index choices fit inside the same double exponential in (5).
For each labeling the independent occupied vectors selected in order determine the span, including the zero span.
Recording the exponent map on these vectors costs at most \(O_D(e^{4H_*})\) integers from \(0\) through \(N\).
Linearity fixes all other occupied positions, and \(Q(0)\ne0\) makes the resulting quotient segment unique.

At order \(LN\), \(\log X=\log(2D)+2H+1\) gives \(H_*=O_{D,C_0}(\log(2L))\) under the stated height hypothesis at the new radius.
One exponent \(a\) absorbs all constants and powers of \(2L\) in the three bounds, including \(L=1\).
The zero numerator example leaves \(K\) arbitrary within the degree bound.
The monomials have joint height zero and give \(LN+1\) distinct segments, which rules out an encoding independent of \(N\) with only finitely many choices for fixed \(L\).

### Source evidence and limits

I checked the cited Hay59 and Smy08 passages through their recorded inspections and found no outstanding source issue for these uses.
I did not reread the original publications.
The texts before the assessment histories of C147 v319 and C944 v15, ending with one newline, match the digests in R2604 and R2389 respectively.
I relied on R2604 for the underlying integer presentation, including its analytic and shift estimates, and checked the application and position count here.
I checked the trace formula directly and compared the embedding multiplicities with R2389.
I did not recheck the other results of those claims, the development history, a rotation argument or any Task for completion.
The conclusion requires (1) at every embedding and controls only the segment at the prescribed order.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0972_v3.md#statement) | All quantifiers, (1) and (2), varying fields, degrees, coefficient sets and the zero numerator. |
| [Finding](#finding) | [Field](../../claims/Yin_C_G0972_v3.md#field) | First discrepancy, (3), relative traces, integral generators, basis bounds and counts. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0972_v3.md#trace) | Full-field traces, joint height, (4), adjugate reconstruction, truncation and collisions. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0972_v3.md#scale) | Labels, positions, (5), bounds at order \(LN\), new radius and monomial example. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered formula (1.2), sign and boundary zeros. |
| [Finding](#finding) | [Finiteness](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Fixed-degree coefficient bound for comparison with the direct monic count. |
| [Finding](#finding) | [Trace formula](../../claims/Yin_C_G0944_v15.md#valuation) | Characteristic-zero embedding extensions, multiplicities and nondegeneracy. |
| [Finding](#finding) | [Local presentation](../../claims/Yin_C_G0147_v319.md#local) | Estimate (2) for the nonzero integer trace numerators at order \(N\) with denominator \(U\). |
| [Finding](#finding) | [Positions](../../claims/Yin_C_G0147_v319.md#positions) | Padding, joint labels, rational span and encoding without generator bounds. |
| [Finding](#finding) | [R2604](Yin_R_G2604_v1.md#finding) | Independent coverage of the local estimate, common zeros, finite truncation and position count. |
| [Finding](#finding) | [R2389](Yin_R_G2389_v1.md#finding) | Comparison of embedding multiplicities and the trace pairing only. |
