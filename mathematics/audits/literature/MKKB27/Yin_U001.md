---
author: Yin
---

<a id="mkkb27-u001"></a>
# Mixed additive and multiplicative character sums on a translated subfield

<a id="quadratic-lines"></a>
## The complete sum along a quadratic affine line

Let \(Q\) be a prime power and let \(\theta\in\mathbb F_{Q^2}\setminus\mathbb F_Q\).
For every nonprincipal multiplicative character \(\chi\) of \(\mathbb F_{Q^2}^{\times}\) and every additive character \(\psi\) of \(\mathbb F_Q\),
\[
           \left|\sum_{t\in\mathbb F_Q}\chi(\theta+t)\psi(t)\right|
                      \le 2\sqrt Q .
\]
The argument \(\theta+t\) is always nonzero.
For a direction \(\beta\in\mathbb F_{Q^2}^{\times}\) and offset \(\alpha\) with \(\alpha/\beta\notin\mathbb F_Q\), the identical bound holds with \(\chi(\alpha+\beta t)\) since the extra factor \(\chi(\beta)\) has absolute value one.
In particular the bound applies to every additive Fourier coefficient of the function \(t\mapsto\chi(\theta+t)\), including its sum at the principal additive character. [Author edition, Theorem 1.6 and (1.2), printed p. 3](../../../literature/pdf/MKKB27--arxiv-v1.pdf#page=3)

More generally the authors assume \(\mathbb F_{Q^m}=\mathbb F_Q(\theta)\), with \(m>1\), and allow any pair of characters provided at least one is nonprincipal.
Their upper bound is \(m\sqrt Q\).
In degree two, belonging to the complement of the base field is exactly the extension-generation condition.
There is no condition on the multiplicative order of \(\theta\), or on the characteristic beyond the prime-power assumption.
The source condition on the two characters is necessary for this argument: with both characters principal the sum has size \(Q\). [Author edition, printed pp. 1 and 3](../../../literature/pdf/MKKB27--arxiv-v1.pdf#page=3)

## Source inspection

On 3 December 2026 UTC, the inspecting agent checked the local 13-page arXiv v1, read equation (1.2) and Theorem 1.6 in a rendering of printed p. 3, and inspected the function-field construction and final factor in Section 3, printed pp. 8–9.
There the modulus combines the place of the degree-\(m\) minimum of \(\theta\) and twice the infinite place.
Its degree \(m+2\) supplies the stated \(m\) via the degree-one-place character estimate (3.1).
The use here relies on the authors' theorem at statement level.
The underlying character estimate and the applications to primitive normal elements have not been independently audited. [Author edition, Section 3](../../../literature/pdf/MKKB27--arxiv-v1.pdf#page=8) · [Journal metadata and edition notes](readme.md)
