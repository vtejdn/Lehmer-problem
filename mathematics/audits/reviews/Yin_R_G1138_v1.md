---
author: Yin
---

# Boundary logarithms of reciprocal minima and their powers

<a id="finding"></a>
## Positive boundary means, cyclotomic cancellation and the interval implication

At 2026-12-10T09:40 UTC a separate reviewer for Yin checked the complete fixed statement and proof of the boundary estimates and the power-orbit consequences.
The reviewer had no part in developing this argument and received its fixed text without exploration notes, proof-development discussion, author explanations or earlier findings on it.
The [auxiliary inequality](../../claims/Yin_C_G0911_v4.md#outer-bound) and the [powered-resultant divisibility estimate](../../claims/Yin_C_G0911_v1.md#digits) were used at their stated hypotheses.

Both bounds for \(D_b(P)\) hold for every integer \(b\ge2\) in the stated degree range.
For even \(D\ge4\), the exponents \(D/2-1\) and \(D/2+1\) lie strictly between zero and \(D\), so \(f=T+H\) is monic of degree \(D\) with constant coefficient one.
Reversal in degree \(D\) sends \(H\) to \(-H\).
After multiplication by \(e^{-iDt/2}\), the boundary values of \(T\) are real and those of \(H\) are \(2i\sin t\).
Their squared moduli therefore add, giving both domination and the bound \(\sqrt{|T|^2+4}\le\sqrt5\max(1,|T|)\).
Integration gives the additive constant \(\tfrac12\log5\).

The monic polynomial \(B=\gcd(f,f^*)\) divides \(f-f^*=2X^{D/2-1}(X^2-1)\) over \(\mathbb Q\).
The nonzero constant of \(f\) excludes \(X\), and each of \(X-1,X+1\) has multiplicity at most one in \(B\), even if it occurs repeatedly in \(C\).
Since \(B\) divides \(f+f^*=2T\) and \(P\) has neither root, \(C/B\) is still a monic integral cyclotomic product.
Write \(B^*=\varepsilon B\) with \(\varepsilon\in\{1,-1\}\).
The identity \((f/B)^*=\varepsilon f^*/B\) shows that cancellation removes the entire common divisor with the reversal.
The residual auxiliary is integral, has nonzero constant term, and has Mahler measure \(m(f)\) because \(m(B)=0\).
Continuity extends \(|T/B|\le|f/B|\) through the removed boundary zeros.
Both residual degrees equal \(k=D-\deg B\ge d\), and the auxiliary resultant has absolute value at least one.
Setting the boundary constant to one, the term in \(m(P)\) vanishes and the remaining upper bound is \((1+\sqrt b)^2 k\,m(f)/d\).
Replacing \(k\) by \(D\) preserves this bound since \(m(f)\ge0\).
When \(C=1\) one has \(B=1\) and \(D=d\), which verifies the coefficient in (1).

For an arbitrary product of cyclotomic factors the reversal has sign \((-1)^{v_{X-1}(C)}\).
An extra \(X-1\), when needed, fixes that sign, and an extra \(X+1\), when needed, makes the degree even while retaining it.
The enlarged degree is at most \(d+\deg C+2\), and multiplication by the extra factors increases the positive logarithmic boundary mean by at most \(\log4\).
These facts give all constants in (2), for every original choice of \(C\).

Degree preservation identifies the conjugates of \(\alpha^a\) with the full powered list, gives \(m(P_a)=a\,m(P_1)\), and preserves reciprocity.
Torsion is excluded by preservation of degree \(d\ge4\) under all positive powers.
Combining \(d^{-1}\log|D_p(P_a)|\ge(v_p(a)+1)\log p\) with the preceding two bounds gives (4) and (5) at the same \(a\), uniformly over choices of multiplier made there.
Among \(N\ge1\) consecutive positive integers there are at least \(\lfloor N/p^J\rfloor\) multiples of \(p^J\).
For \(J=\lfloor\log_p N\rfloor\), at least one is present, and \((J+1)\log p>\log N\).
For this exponent the integral of the negative logarithmic part is \(A(P_a)-m(P_a)\), yielding the claimed lower estimate in a window of measures less than \(v\).
The product of \(|P(w)|\) over \(w^a=e^{it}\) equals \(\prod_{P(z)=0}|e^{it}-z^a|=|P_a(e^{it})|\).
Taking logarithms away from the finitely many unit-circle zeros proves (6), with integrable logarithmic singularities at the exceptional points.

For any proposed uniform bound \(K\) in the last assertion, the right side of (5) at the selected exponent is greater than \(\log N/(1+\sqrt p)^2\).
Thus every sufficiently long admissible window has \(N<\exp((1+\sqrt p)^2 K)\).
The descent in the [positive-interval argument](../../claims/Yin_C_G0911_v1.md#digits) would produce reciprocal, degree-preserving units of arbitrarily small positive total measure if the unrestricted gap failed.
A reciprocal quadratic unit of positive measure has minimum \(X^2+cX+1\) with integral \(|c|\ge3\), so such small measures occur in degree at least four.
Their intervals contain at least \((v-u)/m(P_1)-1\) consecutive exponents and hence become arbitrarily long.
This contradiction validates the conditional gap implication under the stated choice of multiplier and exponent.
Existence of the required uniform bound remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full resultant bounds](../../claims/Yin_C_G0911_v6.md#boundary) | Both inequalities, all integer powers \(b\ge2\), every permitted multiplier and the degree assumptions. |
| [Finding](#finding) | [Boundary construction](../../claims/Yin_C_G0911_v6.md#orthogonal) | Orthogonality, full common-factor cancellation with reversal, residual degrees and constants. |
| [Finding](#finding) | [Power orbit](../../claims/Yin_C_G0911_v6.md#powers) | Digit bounds, interval length, root-product identity, negative logarithmic part and conditional gap. |
| [Finding](#finding) | [Auxiliary Mahler inequality](../../claims/Yin_C_G0911_v4.md#outer-bound) | Applicability at equal residual degrees and boundary constant one. |
| [Finding](#finding) | [Frobenius divisibility](../../claims/Yin_C_G0911_v1.md#digits) | Degree-preserving full list, valuation bound and small-measure descent. |
| [Finding](#finding) | [Positive interval](../../claims/Yin_C_G0911_v1.md#window) | Transfer from control of the fixed positive interval to the unrestricted gap. |
