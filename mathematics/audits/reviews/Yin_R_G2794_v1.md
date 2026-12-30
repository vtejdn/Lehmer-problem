---
author: Yin
---

# Universal divisibility and the number of correcting atoms for the cubic Salem family

<a id="finding"></a>
## Independent examination of the proof

At 2026-12-30T00:06 UTC an isolated agent for Sheng Yin found the full [claim](../../claims/Yin_C_G0904_v306.md#statement) mathematically supported, including the assertion for one Laurent polynomial of arbitrary span.
The reviewed file had SHA-256 727B320055E415E4B9340AF1FEEF992E65E135CE21EB3FF0EB84FDA416DFEAC2.
I took no part in developing the proof and received the fixed text and its necessary inputs without development discussions or prior verdicts.
I reported my initial findings from the mathematics before consulting the selected assessments, earlier reviews, attribution evidence and the cited question.

### Integrality and isolation of a residue

For each fixed shift and prime-to-\(p\) index, the trace differences have the required divisibility even for reducible inputs with repeated roots.
The map on characteristic coefficients induced by raising the roots to the \(p\)-th power reduces to coordinatewise Frobenius, so its linear terms in an increment acquire an extra factor of \(p\).
Iteration from congruence modulo \(p\) proves the successive trace congruences, also for the inverse of the unimodular companion matrix.
The prefix through \(a\) is divisible by \(p^{\max(0,e-a-1)}\) under (1), which suffices in the telescoping identity.
The zero sequence and \(N=1\) require no correction.

The derivative identity gives a nonzero polynomial of degree at most six even when \(p\mid m\), since then the linear coefficient is \(-1\) modulo \(p\).
The multiplicities of nonsimple roots sum to at most twice the gcd degree, so removing these roots and at most five further roots from the degree \(d+5\) numerator leaves at least \(d-12\) simple roots of \(\bar P\).
For \(w=\gcd(i,j)\) the \(w\) cosets in the parametrization exhaust all pairs because \(i/w\) and \(j/w\) are coprime.
The two powers of \(g/f\) have first nonconstant terms of degrees \(j/w\) and \(i/w\), with nonzero coefficients since \(p\nmid ij\).
At equal indices the coefficients disagree off the diagonal.
Clearing denominators costs degree at most \(6ij/w\) on each component, hence at most \(6ij\) first coordinates, or \(6i(i-1)\) for equal indices.
Substituting the simple lift of the Frobenius image of a residue generator induces an automorphism of the unramified ring since its determinant is a unit, including at two.
Uniqueness of simple lifts and inverse Frobenius now give exactly the terms in (3) for the retained class.

The bilateral sequence is periodic modulo \(N\) because the companion matrix is invertible there.
The atomic criterion applies to the one-sided correction by any finite complex measure.
The atomless moments have vanishing mean square, and almost periods of the atomic moments along multiples of the residue period have bounded gaps.
Together these give bilateral integrality for the atoms alone, whose moments then lie in a discrete lattice and have an exact period.
Fourier inversion of rational periodic values gives full primitive orbits, so the annihilator has degree exactly \(S\), including zero for empty support.
In the integers of a splitting field modulo \(p^e\), unit differences separate factors in different residue classes even if some roots ramify.
The shift projector isolates (3), and \(C\) is a unit on that component if \(\bar C(z^i)\ne0\).
Divisibility descends by the valuation normalized at \(p\).

### The first surviving coefficient

At \(x^p\) the error in \(X^m-g/f\) is \(pJ(x)/(f(x)^pf(x^p))\).
The increment to \(\sigma x\) is \(px^p\sigma u\) modulo \(p^2\), and \(X\,d/dX\) applied to \(X^m-g/f\) gives \(W/f^2\) at the residue root.
The two denominators agree after reduction, and simplicity makes \(W(z^p)\ne0\).
This gives the minus sign in (4).
Since \(J'(0)=(-1)^{p-1}\) and the denominator is a polynomial in \(X^p\), \(D_p'\ne0\) as a rational function.

The common root of unity allows the constant terms for each \(b\) to be collected before division by \(p^\delta\).
For odd \(p\) every higher binomial term at precision \(v\ge1\) has valuation at least \(v+2\).
At two the first square contributes \(t+t^2\) at precision two and subsequent squares preserve this digit.
Taking the integer power \(i(n+b)\) multiplies the digit by that integer, including for negative powers by inversion.
Thus (5) holds at the stated precision.
If all \(B_{a,b}\) vanish, some \(A_b\) survives and the exponent span bounds the exceptional set by \(iB\).
This includes \(ip>k\), when \(\delta=\min_b v_p(c_{i,b})\).

Otherwise put \(Y=D_p(X)^{1/p^{l+1}}\).
A minimal polynomial of degree \(p^st<p^{l+1}\) with \(p\nmid t\) would equal \((T-Y)^{p^st}\) over the algebraic closure and have coefficient \(-tY^{p^s}\) at degree \(p^st-p^s\).
Rationality of this coefficient would make \(D_p\) a \(p\)-th power, contradicting its derivative.
The distinct powers \(Y^{p^{l-a}}\) are therefore independent over \(\mathbb F_p(X)\), and at two the extra summand in \(V_a\) is the power indexed by \(a-1\) for \(a\ge1\).
Some Laurent polynomial in \(X^i\) multiplying a \(V_a\) is nonzero, so the slope in (5) survives as a function.
After a monomial shift, powering and clearing denominators give degree at most \(p^{l+1}(iB+6)\le k^2(B+6)\) since \(p^l,p\le k/i\).
Outside those zeros, testing \(n=0,1\) suffices even in characteristic two.
As \(\delta<e\), every remaining residue must satisfy \(\bar C(z^i)=0\).

### Counting and quantifiers

Distinct prime-to-\(p\) parts \(a\) of the orders in \(C\) have total totient at most \(S\), and each retained original root satisfies \(z^{ia}=1\) for some such \(a\).
For this negative cubic completion the signed short relation with \(H=\lceil\sqrt{ia}\rceil\) bounds the gcd degree by \(3H+ia/(H+1)\le4H\).
The ratio \(g/f\) is nonconstant and a unit at zero in every characteristic, which excludes an identity in that relation.
The fourth-moment estimate for \(a/\varphi(a)\) and dyadic summation in the packing argument give the stated absolute \(C_0\).
The upper count \(8C_0\sqrt i\,S^{3/4}\) now yields (2) with the positive part and either indicated improvement.
Since \(J_{p,i}\le3ik(k+1)\), the lower bound for combinations failing (1) is uniform when \(k^3+k^2B=o(d)\), and its ratio to \(d\) tends to infinity.
For necessity one fixes the failing combination and prime power first, then takes \(h\) large enough to rule out the zero measure on \(P_h\).
This contradicts universality without requiring failure on every member of the family.

For a single Laurent polynomial the simple class contributes exactly \(F(x)x^n\).
If \(v_p(F(x))<e\), evaluation at zero forces \(\bar C(z)=0\) even when \(z^5=1\).
Reduction modulo \(P\) preserves the values, and cancelling a common divisor changes numerator and denominator together.
At each prime of the remaining denominator the reduced numerator is nonzero and has at most \(B\) nonzero residue roots by its exponent span.
This proves both the count at precision \(e\) and the span bound.

### Sources and limits

The seven cited Claim versions select proved assessments.
I checked their indicated arguments and comparisons and used the [earlier review of the Salem family](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) for the underlying exterior-root and cyclotomic classification.
At \(m=60h+2\) only orders one and five occur, both simple, and the geometric sum gives the required height, degree and unit constant term.
The measures increase from a value above one, so this family supplies no shrinking strict records.
For the atomless calculation I checked the [recorded source identification](Yin_R_G1940_v1.md#wiener-source) against the cited one-sided formula and the bibliography entry CEF19.
The local geometric-kernel proof suffices, and I found no outstanding attribution or unresolved input in the reviewed use.
I did not re-audit the original literature proofs, the earlier torsion classification or unrelated conclusions of the input Claims.
This finding covers the intermediate result only and makes no decision on Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v306.md#statement) | All monic integral inputs with unit constant term, arbitrary finite shifts and powers, equivalence, support bounds and uniform range. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v306.md#scope) | Choice of denominator, earlier order obstruction and limitation to the given Salem family. |
| [Finding](#finding) | [Universal congruences](../../claims/Yin_C_G0904_v306.md#universal) | Prefix divisibility, repeated roots, inverse powers and order of quantifiers for necessity. |
| [Finding](#finding) | [Collisions](../../claims/Yin_C_G0904_v306.md#collisions) | Simple roots, all cosets, diagonal exclusion and inverse Frobenius. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0904_v306.md#projection) | General circle measures, full orbits, arbitrary residue groups and descent of divisibility. |
| [Finding](#finding) | [First digit](../../claims/Yin_C_G0904_v306.md#digit) | Lift, sign, nonzero denominator, degree and nonvanishing derivative. |
| [Finding](#finding) | [Slope](../../claims/Yin_C_G0904_v306.md#slope) | Minimum precision, dyadic square, independence, exceptional roots and tests at zero and one. |
| [Finding](#finding) | [Count](../../claims/Yin_C_G0904_v306.md#count) | Original roots, totient budget, constants, asymptotics and universal necessity. |
| [Finding](#finding) | [Laurent shifts](../../claims/Yin_C_G0904_v306.md#shifts) | Every simple class at the chosen precision, reduction, cancellation and exponent span. |
| [Finding](#finding) | [Salem polynomials](../../claims/Yin_C_G0345_v286.md#statement) | Exact progression, irreducibility, degree, height and monotone measure limit. |
| [Finding](#finding) | [Salem factor](../../claims/Yin_C_G0345_v286.md#salem) | Specialization of the accepted classification and nonvanishing at the fifth roots. |
| [Finding](#finding) | [Totient estimate](../../claims/Yin_C_G0904_v60.md#packing) | Distinct positive orders, fourth moment, dyadic estimate and absolute constant. |
| [Finding](#finding) | [Earlier example](../../claims/Yin_C_G0904_v60.md#sharpness) | Comparison with the single-prime order budget on this same family. |
| [Finding](#finding) | [Trace differences](../../claims/Yin_C_G0147_v193.md#generating) | Coefficient contraction and integrality for invertible integral matrices at every prime. |
| [Finding](#finding) | [Derivative calculation](../../claims/Yin_C_G0901_v259.md#coverage) | Elimination identity and gcd bound for the negative cubic completion. |
| [Finding](#finding) | [Atomic criterion](../../claims/Yin_C_G0147_v190.md#atomic) | One-sided data, arbitrary modulus, full primitive orbits and necessary recurrence. |
| [Finding](#finding) | [Cyclotomic reduction](../../claims/Yin_C_G0147_v190.md#local) | Reduction identity alone, valid also at two. |
| [Finding](#finding) | [Local projection](../../claims/Yin_C_G0147_v191.md#paired) | Simple-root Frobenius lift and comaximal residue factors, independently checked for general groups at every prime. |
| [Finding](#finding) | [Cubic return estimate](../../claims/Yin_C_G0904_v3.md#salem) | Negative sign and every prime for the monic factor of degree \(60h\). |
| [Finding](#finding) | [Finite-field argument](../../claims/Yin_C_G0904_v3.md#finite-field) | Signed short relation and its nonvanishing at the order \(ia\). |
| [Finding](#finding) | [Divided traces](../../strategies/Yin_S_G0066.md#support) | Comparison only with the question allowing a positive integer denominator. |
