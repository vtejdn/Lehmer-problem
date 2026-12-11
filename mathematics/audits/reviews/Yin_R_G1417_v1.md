---
author: Yin
---

# Review of the frequency count for nearly maximal circle moments

<a id="finding"></a>
## A deficit bound independent of mass and a fixed exponent for Pisot seeds

At 2026-12-11 08:59 UTC an agent for Yin independently reviewed the complete statement and argument of G0147 v163.
The reviewer was outside proof development and received the fixed candidate, its v161 input and the review assignment without development dialogue, author explanations or previous conclusions about v163.
The absolute count and both endpoint estimates follow with the stated quantifiers.

Symmetry identifies the Haar moment of the density at \(j\) with its real coefficient \(d_j\).
The complementary moment has modulus at most \(M_0-s\), so every index counted at deficit \(t<s\) has \(|d_j|\ge s-t>0\).
This gives finiteness before choosing the largest exceptional index \(h\).
If the set is nonempty, \(a_h\) is real and nonzero, and the choice \(\epsilon=\operatorname{sgn}a_h\) gives exactly \(2(M_0-|a_h|)\) on integrating \(|1-\epsilon z^h|^2\) against the whole measure.
Restricting that integral to the density bounds the normalized Haar mean of \(E=|1-\epsilon z^h|^2D\) by \(2t\).
The product is nonzero in the integral Laurent ring, so its mean is positive, which also excludes any exceptional index at \(t=0\).
No integrality or discreteness of the complementary measure enters this calculation.

Jaming, Kellay and Saba's Theorem 1.1(i) on p. 3 of the recorded preprint gives the coefficient weight \(1/(26(k+1))\) in increasing order of all nonzero frequencies.
Page 4 identifies the integer-frequency long average with normalized integration over one period.
Every nonzero coefficient of \(E\) has modulus at least one, and integrating \(1/u\) between successive integers gives \(\log((N_E+2)/2)\le52t\).
In each occupied residue class modulo \(h\), the new Laurent polynomial is the old fiber times \((1-\epsilon X)(1-\epsilon X^{-1})\).
It is nonzero and vanishes to order at least two at \(X=\epsilon\).
A monomial has no such root, and the derivative after removing the lower monomial from a binomial is nonzero at every nonzero root.
Thus at least three distinct terms survive per occupied class, independently of cancellation within it.
Every counted positive index lies in \([1,h]\), so all of them give distinct occupied classes, with \(h\) itself contributing class zero.
The count is at most \(N_E/3\), which gives exactly the stated floor.

For the Pisot application the fixed-norm theorem permits the original return sign to vary and normalizes the quotient by the sign of the seed's constant term.
The mass is \(2(q+1)\), the Taylor coefficients of \(K\) at positive indices are the integral moments, and its constant term is \(q+1\).
The binomial tests give \(|a_j|\le2q\) at every positive index, and the v161 continuous mean at least three makes the strict condition \(2<s\) valid.
Consequently the indices with either extremal sign lie in a set of cardinality at most \(L(2)\), independent of \(q\).
For the upper bound on the pole sum, integrality allows the baseline \(2q-1\) at every other index.
Giving the full allowance of one extra unit to each of the first \(L(2)\) positions maximizes the bound because \(x^{-j}\) decreases strictly.
The geometric tail then gives \((x_q-x)(x-x_-)\ge x^{-L(2)}\), where \(x_-<1<x\le x_q\).
Here \(x-x_-\le\sqrt{q^2+10q+1}<q+5\), and the same strict upper bound on the square root gives \(x_q<q+4\).
This verifies both displayed distances, including the direction of each inequality in the denominators.

The registered v161 mathematical body agrees with the supplied fixed input.
Its count covers the entire Fourier support of the continuous density and its exponent \(\lfloor e^{52(q+1)}\rfloor\) grows with the norm.
The new count concerns only moments within an absolute deficit of the total mass and uses the small mean of the signed-binomial multiple.
At deficit two this gives a single exponent for the distance at every fixed norm.
Compactness for sequences of small strictly positive return excess gives the claimed half margin by contradiction at each fixed \(q\).
The threshold on that excess is allowed to depend on \(q\).
The v161 mean bound and the fixed-norm limit theorem were used at their established interfaces, and inspection of the external Littlewood theorem covered its statement and normalization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Uniform frequency count](../../claims/Yin_C_G0147_v163.md#frequencies) | Full statement for both moment signs, finite count, sign choice, Littlewood constant, residue fibers and integer floor. |
| [Finding](#finding) | [Polynomial separation](../../claims/Yin_C_G0147_v163.md#distance) | Fixed-norm application at deficit two, weighted tail, both inequalities and compactness at fixed norm. |
| [Finding](#finding) | [Ordered Littlewood inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) and the normalized integral for ordered integer frequencies on pp. 3–4. |
| [Finding](#finding) | [Fixed-norm limiting measure](../../claims/Yin_C_G0147_v157.md#density) | Matched return sign, normalized quotient and mass, symmetry, integral coefficients and positive complementary measure. |
| [Finding](#finding) | [Fixed-norm quadratic form](../../claims/Yin_C_G0147_v157.md#form) | Moment cap from the signed binomial tests, pole value, Taylor normalization and upper endpoint. |
| [Finding](#finding) | [Mean of the continuous density](../../claims/Yin_C_G0147_v161.md#density) | Applicability at all fixed positive integral norms, both initial signs, strict positive return excess and the strict deficit hypothesis. |
| [Finding](#finding) | [Earlier pole comparison](../../claims/Yin_C_G0147_v161.md#distance) | Previous norm-dependent exponent, order of geometric weights and quadratic factorization. |
| [Finding](#finding) | [Fixed-norm compactness bound](../../claims/Yin_C_G0147_v76.md#endpoint) | Bounded seed parameters for sufficiently small positive excess at a fixed norm. |
