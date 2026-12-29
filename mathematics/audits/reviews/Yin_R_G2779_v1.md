---
author: Yin
---

# Independent review of label counts in selected signed returns

<a id="finding"></a>
## The common set and the count bound

At 2026-12-29T22:56 UTC an isolated agent acting for Yin checked the full statement and argument of [G0987 v13](../../claims/Yin_C_G0987_v13.md#statement) at SHA-256 `37D5A89DC008152CB2060C0E398E25EBFCEF06D4F3AE3B49C067A3755F9D5301`.
The reviewer had no part in developing the proof and formed the first findings from the supplied claim before checking its contextual links.
No earlier assessment, review, development discussion or author defense entered the judgment.
The argument establishes (2)–(4) under (1) and the selected mass hypothesis, including \(h=1\) and \(z=h\).
The set \(E\) depends on the selection and precedes every test, while the tolerance in (4) may depend on the individual sequence \(A,E'\) and the fixed \(z\).

**Splitting and normalization.**
Each permutation maps ordered returns bijectively to ordered returns and preserves the unselected weight \(w_{2\mu}\), including for repeated letters.
Averaging thus gives the stated pair measure even when the selection depends on order, with factor \(2^{-k}k!/(\ell!q!)=\beta\) and \(\log\beta=o(a)\).
The word series has absolute mass \(e^a\) at each input, so character orthogonality and coefficient convolution apply even with coincident frequencies or zero vectors.
Sign reversal gives \(d(U)>0\) regardless of the availability of a length \(q\) completion.
The bound \(b(U)\le\widehat F_q(-S_U)\le d(U)\) puts every restricted \(H_{\mathcal U}\) below \(F\) coefficientwise.
Pairing with the real \(F\) cancels \(d(U)\) and bounds the squared norm as in (5), even for complex \(H_{\mathcal U}\).
For (6), Cauchy–Schwarz bounds \(M^2\) by the product of \(\sum_U w_\mu(U)b(U)^2/d(U)\) and \(\sum_U w_\mu(U)d(U)\).
The first factor is at most \(\int HF_q\) and the second at most \(Z(2\mu)\) by the Fourier comparisons, with no pointwise sign assumption on the odd powers.

**Localization.**
In \(\int HR\), the multiplier of \(\int HF_q\) is \(e^{-a}a^m/m!=\exp(o(a))\) by the integral bounds for \(\log(m!)\).
Every other pairing is nonnegative, giving (7).
For fixed \(\eta>0\), the complement of the cosine band has \(\lvert u-r\rvert\ge\eta a/2\) eventually.
Since \(r/a\to1+h\), the function \(y-1-\log y\) has a positive lower bound there at \(y=u/r>0\), and \(R=0\) at \(u=0\).
This argument allows \(r>2a\) near the endpoint \(h=1\).
On the other excluded set, \(\lvert H\rvert R\le e^{-\eta a}F^2\).
Together with \(\|H\|_2\le\|F\|_2\), these bounds make the excluded integral exponentially small for each fixed \(\eta\).
The successive tail choices of \(\eta\) therefore preserve half of (7) before any test is specified.
Cauchy–Schwarz on \(E\) now forces \(\int_E F^2=\exp(o(a))\), and the uniform value \(F^2=\exp(2ha+o(a))\) gives (2).
The pointwise lower bound for \(\lvert H\rvert/F\) on this same set yields (9) on every subset of the required exponential measure.

**Tilting and returning to the whole word.**
For \(N_A(U)<B\), one has \((1-t)^B b(U)/d(U)\le(1-t)^{N_A(U)}\).
The nonnegative Fourier coefficients of \(e^{t\mu G_A}\) preserve this comparison under multiplication in (10).
Thus \(\|(1-t)^B e^{t\mu G_A}H_{\rm low}\|_2^2\le Z(2\mu)\).
The lower bound for \(G_A\) on \(E'\) gives exponential rate at most \(-2tz-2(z-\epsilon/4)\log(1-t)\) for \(\int_{E'}\lvert H_{\rm low}\rvert^2\).
The derivative at zero is \(-\epsilon/2\), so a fixed positive tilt makes that part exponentially small.
The triangle inequality on \(E'\), followed by (5) and \(M_{\rm high}\le M\), forces \(M_{\rm high}=\exp(o(a))\).

If \(L<(2z-\epsilon)a\), the marked count must exceed its mean by at least \(\epsilon a/4\) to reach \(B\).
The centered moment generating function is \(\cosh(s/2)^L\), and the stated elementary bound with \(s=\epsilon/3\) and \(k\le3a\) gives probability at most \(e^{-\epsilon^2a/24}\).
Conditioning on \(\ell\) marks costs at most \(1/\beta\), canceled by the pair measure factor even for odd \(k\).
The contribution from such words is therefore exponentially small compared with \(M_{\rm high}\).
The remaining mass gives (4) for each fixed \(0<\epsilon<z\), and successive tail bounds for its normalized logarithm give the claimed vanishing tolerance.

**Interpretation and sources.**
The introductory upper bound applies within \(E\) with slack in the threshold.
For example, if \(\nu\{N_A\ge(2z-\delta)a\}\le e^{-ca}\) for fixed \(c>0\) and \(0<\delta<z\le h\), then for any \(\rho_a\to0\) the part of \(E\) where \(G_A/n\ge z-\rho_a\) has measure at most \(e^{-2ha-c'a}\) eventually for some \(c'>0\).
Otherwise (2) gives a subsequence on which this part has measure \(\exp(-2ha+o(a))\).
Applying the argument from (9) onward on that subsequence contradicts the assumed loss once \(\epsilon_a<\delta\).
The conclusion gives separate count events and makes no assertion about their intersection.

All substantive estimates are local to the claim.
The reviewer found no external theorem, prior project result, comparison or computation requiring additional evidence.
The three links in the opening paragraph resolve to contextual strategy and Task headings.
The reviewer checked those locators only and did not verify development history, establish novelty or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0987_v13.md#origin) | Unrestricted completion weights, common test set and upper bound within that set with threshold slack. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0987_v13.md#statement) | Weighted signed returns, arbitrary selection, exponential scales, quantifiers and endpoints in (1)–(4). |
| [Finding](#finding) | [Split](../../claims/Yin_C_G0987_v13.md#split) | Permutation law, Fourier expansions, positive denominators and both pair estimates (5)–(6). |
| [Finding](#finding) | [Region](../../claims/Yin_C_G0987_v13.md#region) | Shifted power, exponential separation, diagonal choice and subset estimate (7)–(9). |
| [Finding](#finding) | [Tilt](../../claims/Yin_C_G0987_v13.md#tilt) | Coefficient inequalities (10), restricted norm and high first-half mass. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_G0987_v13.md#counts) | Conditional sampling, exponential error, original selected mass and final tolerance. |
