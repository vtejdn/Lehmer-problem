---
author: Yin
---

# Independent review of the original-discriminant discrepancy bound

At 2026-12-11T04:03 UTC a reviewer for Yin independently checked the three sections of G0147 v120 and the fixed estimates used in the proof.
The reviewer received the statement and proof separately from their development.

<a id="finding"></a>
## Both reflected energies, their common discriminant bound and the dyadic window

I find both inequalities in (1) valid for each individual prime satisfying \(mp\mu\le v\), with constants depending only on \(v,W\).
The dyadic inequalities (4) and (5) apply at the first nonzero coefficient of the uncorrected comparison at the specified power \(n\).
The lower bound (5) is conditional on the stated lower bound for this particular discrepancy fraction.

The first-coefficient result in v119 applies to a nonempty finite row indexed by positive integers and gives \(g\le d\sum_e|c_e|\le Wd\) and \(|b|\ge p^{1+v_p(m)}\).
Write \(b_j=[z^j]B\) for the coefficients of the product of the normalized inner factors, one for each active input and each active output.
Its constant term is one, so multiplication by \(B\) leaves the first nonzero coefficient of the logarithmic derivative equal to \(gb\).
The sum of the inner derivative terms, after division by \(g\), has modulus at most \(2l e^{A_*}\) by the inner-factor estimate in v119.
The remaining coefficient before division is, up to sign,
\[
  \sum_{n=1}^g b_{g-n}\sum_e c_e(S_{emp,n}-S_{em,n}).
\]
Parseval gives \(\sum_{j<g}|b_j|^2\le e^{2A_*}\).
Two applications of Cauchy–Schwarz give (2), using total absolute weight \(2l\) in the second application even when a powered polynomial occurs more than once.
The factor \(A_*\le2Wv\) is uniform because each positive index occurs with \(|c_e|\ge1\).
This extraction controls the output directly through its reflected power sums.

For \(a=em,emp\), the algebraic integers \(\alpha^a\) and \(\alpha\) generate the same degree-\(d\) field by the hypothesis on powers.
The power bases of their generated orders are related by an integral square matrix with determinant of absolute value \([\mathbb Z[\alpha]:\mathbb Z[\alpha^a]]\).
Taking the determinant of the trace Gram matrix gives the square of that index multiplying the original polynomial discriminant.
Every layer has Mahler measure \(a\mu\le Wv\), and Hadamard's inequality gives nonnegativity of each deficit.
Subtraction of the logarithm of the squared index therefore proves (3) with the indicated direction.

At \(t=1/g\), the v45 energy bound for the degree-\(d\) polynomial of \(\alpha^a\) has diagonal contribution \(d\log(1/(d(1-e^{-t})))\) after subtracting \(d\log d\).
Its upper bound is \(O_W(d)\) because \(g\le Wd\), and the off-diagonal smoothing term is at most \(d^2/(2g)\).
The comparison of the positive pairwise Poisson kernels in v119 works for \(s\ge t\) at this \(t\), since \(1-e^{-t}\ge(1-e^{-1})t\) and \(1-e^{-s}\le s\).
Integrating and using \(H(t)=\int_t^\infty D(s)\,ds\) yields
\[
 D(t)\log J\ll H(t)/t+Jd^2 .
\]
For \(J=2+\delta L\), the two terms on the right are \(O_{v,W}(gdL+d^2)\), including the term \(\delta Ld^2=gdL\).
The first \(g\) undamped coefficients cost at most \(\mathrm e D(t)\).
The term \(d^2\) is at most \(gdL\) when \(\delta L\ge1\) and at most \(4gdL\) when \(g>d/4\).
In the remaining range \(g\le d/4\), the low-frequency weights in v119 are at least \((3/4)^3/g\) for \(1\le n\le g\), within its support \(n\le d-2\).
This gives \(O(g\Delta_a)\), sufficient because \(\log(2+\delta L)\) is bounded there.
Combining with (2) yields the first inequality in (1) after absorbing the bounded coefficient cost using \(\delta\le W\) and \(L\ge1\).
The inequality \(L\gg_{v,W}\delta q^2\) then gives \(\delta L\gg_{v,W}(\delta q)^2\), which justifies the logarithmic factor \(\log(2+\delta q)\) in the second inequality even for small \(\delta q\).

For \(0<\mu<u\), minimality of \(n=2^j\) gives \(u\le n\mu<2u\) and \(2n\mu<4u\).
Thus \(v=4u\) is available for both layers, and the congruence modulus is \(q=2^{1+v_2(n)}=2n\).
The coefficient is the one at index \(g\), which can exceed one.
For example, an independent resultant computation for \(P=(z^9-1)^2-3z^8(z^2+1)\) gives \(P_4-P_2=-12z^2+O(z^3)\) in the constant-one convention.
Since the original discriminant is a nonzero integer, \(L\le1+\log d+2\mu\).
Now \(n\ge u/\mu\), so (1) gives (4), including the constants inside the logarithm by comparability with constants depending on \(u\).
When \(\delta\ge c_0/(\log(2d))^\gamma\), set \(T=\log(2d)\).
In the first range \(\mu\ge T^{-(1+3\gamma)/4}\), its ratio to \(T^{-(1+\gamma)/2}\sqrt{\log T}\) is at least \(T^{(1-\gamma)/4}/\sqrt{\log T}\), which tends to infinity.
In the other range, \(\delta/\mu\ge c_0T^{(1-\gamma)/4}\) gives \(\log(2+\delta/\mu)\gg_{c_0,\gamma}\log T\) for large \(d\).
Substitution in (4) gives (5), and bounded degrees follow from the positive lower bound for \(\delta\) and (4).
This derivation uses \(0\le\gamma<1\) and supplies no unconditional lower bound on the first index.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Symmetric first coefficient](../../claims/Yin_C_G0147_v120.md#symmetric) | Single-prime hypotheses, positive exponents, squared coefficient inequality, both reflected layers, full-rank order indices and deficit bounds. |
| [Finding](#finding) | [Moving scale](../../claims/Yin_C_G0147_v120.md#scale) | Variable smoothing radius, Poisson comparison, choice of integration range, low-frequency case, absorption of coefficient costs and both bounds in (1). |
| [Finding](#finding) | [Dyadic discrepancy](../../claims/Yin_C_G0147_v120.md#dyadic) | Least dyadic power, congruence modulus of the first nonzero coefficient, constants in the measure window and logarithmic inversion for \(0\le\gamma<1\). |
| [Finding](#finding) | [First-coefficient estimate](../../claims/Yin_C_G0147_v119.md#coefficient) | Finite first index, congruence, normalized product, inner derivative cost and outer coefficient extraction. |
| [Finding](#finding) | [Polygon inequality](../../claims/Yin_C_G0147_v119.md#polygon) | Exact deficit with unweighted partial sum through \(g\le d/4\). |
| [Finding](#finding) | [Poisson comparison](../../claims/Yin_C_G0147_v119.md#deep) | Kernel ratio for all \(s\ge t\) and positive scale integration at \(t=1/g\). |
| [Finding](#finding) | [Smoothed discriminant energy](../../claims/Yin_C_G0147_v45.md#energy) | Arbitrary-radius reflected energy with the actual discriminant, diagonal term and off-diagonal smoothing cost. |
| [Finding](#finding) | [Dyadic congruence](../../claims/Yin_C_G0147_v118.md#coefficient) | Divisibility by \(2n\) at the first raw discrepancy after moving to a fixed positive measure window. |
