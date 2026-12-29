---
author: Yin
---

# Independent review of the lower bound for square remainders in the trace coordinate

## Finding

At 2026-12-29T05:57 UTC I found the full argument of [C966 v1](../../claims/Yin_C_G0966_v1.md#statement) valid, including (1)–(5), the common divisor and rational multiplier variants and the conditional test on strict degree records.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair.
I checked the candidate before assessment with SHA-256 `E9D608527CE88805F80AED66C69BD0523955A3D996C6DA677C1533136F1DB793`.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting dependency decisions, prior findings and the assessment of the source evidence.
I received no prior verdict on the candidate, proposer discussion or defense.
I checked the mathematical description in the opening and the existence of its provenance anchors without investigating the development history.

### The circle estimates

Removing the initial power of \(z\) before taking the constant coefficient gives precisely the interior-root sum defining \(\delta\), including the case of a monomial.
The nonzero constant terms make \(aM\) coprime to \(z\).
Factoring the displayed derivative identity and using the first term \(bcM(0)^2z^{b-1}\) therefore give polynomial division by the full product and \(T(0)=\pm bc\), even with repeated common factors.
The order \(b>0\) guarantees \(d\ge1\) and a nonzero Wronskian.

The fractional moment in C345 v902 applies to all three polynomials with the same denominator \(d\), including constants.
On the unit circle the factor \(z\) in the derivative operator has modulus one.
Thus \(\int\sqrt L\,d\omega\) is bounded absolutely, and concavity gives \(\int\log L\,d\omega\le2\log\int\sqrt L\,d\omega\).
The two forms of \(W\) agree because the terms involving \(4C'C\) cancel.
The smaller pointwise bound times the larger modulus gives \(dL|C||F||a|^2\) as an upper bound on \(|W|\max(|F|,|a|^2)\).
All polynomial logarithms are integrable, including at common boundary zeros.
Substituting \(m(W)=m(a)+m(M)+\log|bc|+\delta(T)\) cancels the scale \(\log|c|\) of \(C\) and leaves \(\log(d/b)\).
Subtracting \(m(F)/2\) from the inequality for \(h-m(a)+\delta(T)\) gives (2) by the formula for the maximum of two real numbers.
Since \(h\ge2m(a)\), the same inequality gives (3).
The two triangle inequalities give \(2|C|\le\max(|a|^2,|F|)\le5\max(|C|,|F|)\), establishing the height comparison and (4).

### Signed orders and the cost of the multiplier

The degree hypothesis gives full simple power orbits and the trace field has index at most two in the power field.
The reciprocal trace basis is integral and triangular, so the two monic trace polynomials have degree \(g\) and are irreducible.
Their lifts have measures \(2\mu\) and \(4\mu\), which exclude equality and torsion.
Thus \(S\) is monic, squarefree and nontorsion at every root.
The odd-order rule is bounded by the absolute signed order and vanishes at zero order.
The square factors have even orders, so precisely the roots of \(S\) are selected once, regardless of the signs after cancellation.
This is a nonempty selection from the given integral pair of height \(h+2\log q\).
In particular (3) of C147 v290 gives, for an absolute \(C_*>0\),
\[
 \log(1/\mu)\le\log 6+C_*(1+h+2\log q).
\]
This also holds for \(6\mu\ge1\) by the positive-part convention.
Combining with (3) of the candidate yields (5) with \(\kappa=1/(2C_*)\) after absorbing \(6\mu\le6\).
For a common integral divisor with integral quotients, \(J(0)\ne0\) preserves \(b\), and removing \(J^2\) from both \(C,F\) divides \(W\) by \(J^4\).
The quotient defining \(T\) then loses exactly \(J^2\), so the losses in the two \(\delta\) terms agree and both entries defining \(d\) drop by \(2\deg J\).

### Trace substitution and the scope of the conclusion

Reciprocity identifies the constant-one reversals in C858 v4 with \(P_2,P_4\).
Their congruence modulo four passes to the traces by the highest Laurent coefficient, which survives even for a nonzero nonunit coefficient modulo four.
Since \(R\) is monic and \(\deg E<g\), the expansion of \(E/R\) at infinity contains only negative powers of \(X\) with integral coefficients.
The recursion for \(V\) determines each integral coefficient from earlier ones and proves the square identity.
Consequently \(A\) has leading coefficient \(\operatorname{lc}U\) and differs from \(UR\) by twice an integral polynomial.
Squaring proves divisibility by four.
A simple root of \(D\) gives odd order in \(DU^2\) even if \(U\) vanishes there, so \(B\ne0\).
The negative tail times a series of highest exponent \(N\) gives \(0\le r\le N-1\).

The reciprocal quadratic for a trace root contributes the logarithm of the larger modulus, including zero contribution at the double-root endpoints \(\pm2\).
The lift of \(B\) has constant term \(\operatorname{lc}B\), so \(C=z^{2N-r}B^\sharp\) gives \(\delta(C)=\rho(B)\).
This includes constant remainders and the construction allows constant \(U\).
Now \(d=4N\) and \(b\ge N+1\) uniformly, proving (1) even with \(\delta(T)\) retained on the right.
Linearity clears a rational multiplier and its polynomial part with the same denominator.

The lower bounds for \(h\) follow from \(h\ge m(F)\) and (4), while (3) bounds it above with the stated negative sign on \(2\delta(T)\).
Under gap failure, bounded-degree finiteness forces infinitely many strict drops.
Below Smyth's threshold the irreducible unit minimizers are reciprocal, and any degree loss under powering would give a lower-degree norm with positive measure at most the record value.
Thus the indicated inputs exist conditionally with \(\mu\to0\).
Along any proposed subsequence, division of (1) by \(\log(1/\mu)\) gives a positive lower limit, contradicting the proposed little-oh upper bound.
The comparison also forces small height if such an upper bound holds.
The argument supplies no construction attaining it and settles neither alternative of the unrestricted problem.

### Source coverage

I found the source evidence adequate for these uses.
I checked the selected decisions and the corresponding independent findings at the scopes below, using the accepted signed-order estimate without reauditing the entire chain behind its integer presentation.
I used the recorded Den09 normalization and Smy71 threshold inspections without rereading the original articles.
This review covers the intermediate Claim only and makes no assessment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0966_v1.md#origin) | Distinct costs of the multiplier and the remainder, necessity and the open construction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0966_v1.md#statement) | Root formula, input class, all nonzero integral multipliers, degree assertions, integrality, nonvanishing and uniform (1). |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0966_v1.md#wronskian) | General complex inputs, orders, divisibility, logarithmic integrals, (2)–(4) and comparison of both heights. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0966_v1.md#selection) | Rational pair, every common clearing denominator, odd signed orders, (5) and common divisors. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0966_v1.md#trace) | Congruence, formal square root, truncation, lift and scale, stronger (1) and rational variant. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0966_v1.md#limits) | Height and leading coefficient bounds, every shrinking record sequence and the sufficient subsequence criterion. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability measure, integrability and Jensen formula with unit-circle roots. |
| [Finding](#finding) | [Power traces](../../claims/Yin_C_G0933_v8.md#powers) | Degrees, distinct irreducibles, trace representation, reciprocity and measure scaling at exponents two and four. |
| [Finding](#finding) | [Fractional moment](../../claims/Yin_C_G0345_v902.md#derivatives) | Formula (5) with an arbitrary common positive degree bound. |
| [Finding](#finding) | [Signed selection](../../claims/Yin_C_G0147_v290.md#partners) | Formula (3) for integral pairs with common factors, absolute constants and unrestricted degrees. |
| [Finding](#finding) | [Primitive normalization](../../claims/Yin_C_G0147_v290.md#selection) | Nonzero nontorsion points and positive leading coefficient. |
| [Finding](#finding) | [Dyadic congruence](../../claims/Yin_C_G0858_v4.md#construction) | Constant-one reversal and levels one and two modulo four. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases under gap failure, reciprocal unit minimizers and all-power degree preservation. |
| [Finding](#finding) | [Unrestricted gap](../../tasks/Yin_T_G0002_v1.md#contract) | Original quantifiers and total logarithmic measure for the conditional comparison only. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, strict multiplicative threshold in the reduction to records. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Power orbits and trace degree in C933 v8. |
| [Finding](#finding) | [R1493](Yin_R_G1493_v1.md#finding) | Boundary poles, constants and uniform fractional moment in C345 v902. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Signed selectors for unreduced integral pairs and the presentation bound in C147 v290. |
| [Finding](#finding) | [R1497](Yin_R_G1497_v1.md#finding) | Extra dyadic digit and reversed coefficients in C858 v4. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict records, threshold and norm descent in C933 v35. |
