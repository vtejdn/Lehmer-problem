---
author: Yin
---

# Review of the half-plane indices and degree of a rational trace correction

At 2026-12-10T16:49 UTC the reviewer completed the review of the four sections of registered G0917 physical version 12 and their mathematical inputs.
The reviewer worked on the negative plastic example in physical version 11 and on the older trace pencil, and did not develop the rational index, correction or density argument under review.
The inputs were the text under review and its directly relevant fixed materials, without the development discussion for version 12.
The preliminary density argument cited a source whose inspected prime-count statement concerned the relative frequencies of fixed progression classes.
The registered version instead cites the weighted sum over all primes, whose strength for both endpoint estimates is verified below.

<a id="finding"></a>
## Pole orientations, Euclidean degrees and prime counts

The two half-plane counts have the stated order of signs.
The ratio tends to one at negative infinity, so each sign-negative real interval begins at the first entry of one paired block and ends at its second.
A real pole at the left end has negative residue since the ratio is negative on its right.
A right-end pole has positive residue.
Among the \(g-\nu_0\) real poles exactly \(2P_{00}+M_{01}+M_{10}\) are accounted for by the disjoint pairs, whence \(D=2P_{00}+\nu_0\).
For \(w=iT\) the nearby displacement is \(\rho/(iT)+O(T^{-2})\), putting a negative-residue pole's preimage in the upper half-plane.
Each nonreal pole pair gives one preimage on each side for large \(T\).
For every finite nonreal target the degree is \(g\), no preimage lies on the extended real line, and collisions inside a half-plane preserve its total multiplicity.
The counts therefore extend to the entire upper half-plane, and conjugation interchanges them on the lower half-plane.

The trace polynomials inherit coprimality and simplicity from full degree, and the lifts have difference divisible coefficientwise by \(q=p^{1+v_p(n)}>0\).
The first power of \(z\) in \(z^g(z+z^{-1})^j\) is \(g-j\) and has coefficient one.
Removing the term of successively largest \(j\) therefore proves divisibility of the trace coefficients by the same modulus.
Monic division at infinity gives integral moments for the proper quotient \(B/S_0\).
Its residues are \(\rho_a/q\), since subtracting one from \(R\) preserves its finite principal parts.
For a real polynomial \(v\) of degree below \(g\), summing the moments against its coefficients gives exactly \(\sum_a(\rho_a/q)v(a)^2\).
Evaluation in real and conjugate-pair coordinates is invertible by interpolation.
Each nonreal pair gives a real two-dimensional block with determinant \(-4|\rho_a/q|^2\).
The real one-dimensional blocks are positive at positive residues and negative at negative residues.
Thus the nonsingular Hankel matrix has positive index \(k_-\) and negative index \(k_+\).
The prior parity-quotient calculation provides the analogous moment-form method, and the conjugate-pair block and its sign are justified directly here.

In Euclidean division the degree drops telescope from denominator degree \(g\) to zero, including the final polynomial quotient, since the initial polynomials are coprime.
Their common leading coefficient gives \(q_0=1\), and \(-S_0/(S_1-S_0)\) gives \(d_1=r\) under the trace normalization.
Every nonconstant real rational map has extended-real value at infinity, so a nonreal target has a constant upper and lower root count on each target half-plane.
The inversion \(-1/w\) preserves the target half-plane.
Adding a polynomial preserves the leading polar term at each finite pole of the strictly proper part.
The scaled roots near a real pole of order \(m\) obey \(y^m=c/i\), which has distinct nonreal roots, including for even \(m\) and either sign of the real coefficient.
A nonreal pole's cluster stays in its open half-plane.
For the polynomial part of degree \(d>0\) the remaining \(d\) solutions escape to infinity, with limiting directions solving \(y^d=i/\operatorname{lc}(q_j)\).
Opposite directions pair when \(d\) is even, and when \(d\) is odd the excess is one on the side of the sign of the leading coefficient.
A constant adds no preimage near infinity in this limit.
These clusters exhaust the degree, including the last division with no proper tail, proving the signed sum over odd degrees.
Since \(g=2\sum_j\lfloor d_j/2\rfloor+N_++N_-\), subtraction of \(|N_+-N_-|\) gives the asserted exact expression for twice the smaller count.
Equation (1) gives its lower bound \(D\).

For an additive correction regular at every old pole, each old residue and nonreal polar cluster persists after reduction to lowest terms.
New poles and any change in the value at infinity may contribute more solutions for large imaginary target.
They leave the \(D/2\) preimages already forced on each side by paired real poles and conjugate pole pairs.
The reduced map is nonconstant since at least one old pole persists, and its extended-real value at infinity again permits the argument for every nonreal target.
When the lower trace is irreducible, a reduced rational denominator of degree less than \(g\) is coprime to it.
The correction \(-R\) of denominator degree \(g\) cancels it entirely.

With all old poles real, two consecutive residues have opposite signs exactly when the number of intervening real zeros is even, by the derivative signs and the simplicity of the zeros.
Every two-pole paired block gives a distinct such gap containing no zero.
For a rational multiplier \(A/B_0\), the identity \(AB_0^{-1}S_1\equiv W\bmod S_0\) implies that \((AS_1-WB_0)/(B_0S_0)\) reduces to a denominator dividing \(B_0\).
Common factors of \(A\) and \(B_0\) cause no difficulty, and the coprimality to \(S_0\) retains every old pole.
Each prescribed change of multiplier sign costs at least one numerator or denominator zero in its own open gap even when the multiplier has other zeros of even multiplicity.
Conversely a single rational point per change, split between the numerator and denominator within the assigned degree budgets, gives exactly the required sign pattern up to one common sign.
This works also at \(v=0\) and with either budget zero, proving the minimum total degree and the minimum maximum degree.
The corrected proper fraction has negative imaginary part in the upper half-plane when all residues are positive.
A nonreal pole there cannot support a constant imaginary sign on any punctured neighborhood, since the leading polar term takes both signs of its imaginary part there.

For the upper exponent \(m\) and any \(p\mid m\), the congruence modulus is precisely \(p^{1+v_p(m/p)}=p^{v_p(m)}\).
The pooled positive radial logs total \((1+1/p)m\mu\le3v_0/2\), and the logarithmic house satisfies \(m b_0\le m\mu<v_0\).
Using \(D\ge0\) when enlarging its coefficient gives exactly (3), also when the right-hand side is negative.
If \(1/2<\lambda<1\), two prime factors exceeding \(X^\lambda\), including repetition, would force \(m>v_0X\) eventually.
Counting open-window multiples of each such prime therefore uses no inclusion-exclusion correction and has total endpoint error \(O(\pi(v_0X))\).
For \(A(t)=\sum_{p\le t}(\log p)/p=\log t+O(1)\), partial summation on \(a=X^\lambda,\ b=v_0X\) gives \(\sum_{a<p\le b}1/p=\log(\log b/\log a)+O(1/\log a)=\log(1/\lambda)+o(1)\).
On each \((z/2,z]\) with \(z\ge\sqrt y\) and \(y\) large, the prime count is at most \(\big(A(z)-A(z/2)\big)2z/\log z\ll z/\log y\).
Summing at \(z=y/2^j\ge\sqrt y\) costs \(O(y/\log y)\), while at most \(\sqrt y\) primes remain.
Thus the same fixed weighted-sum estimate bounds the full endpoint error by \(O_{v_0}(X/\log X)\).
Division by the interval length \((v_0-u)X+O(1)\) gives the stated proportion.
The positive coefficient of \(L=p\) in (3) and the fixed additive constant yield the asserted \(X^\lambda\) bounds for every distinguished comparison when \(X\) is large.
The total correction degree requires reality of the lower trace, while the inertia bound allows nonreal trace roots.
Removing \(o(X)\) indices preserves a positive proportion for fixed \(u,v_0,\lambda\).
All resulting asymptotic constraints concern a hypothetical sequence with \(\mu\to0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Half-plane counts and moments](../../claims/Yin_C_G0917_v12.md#index) | Ordered pairs, parity, continuity through multiple targets, congruence and signs of all Hankel blocks. |
| [Finding](#finding) | [Euclidean division](../../claims/Yin_C_G0917_v12.md#euclid) | Degree drops, inversion, finite multiple poles and the signed contribution at infinity. |
| [Finding](#finding) | [Rational corrections](../../claims/Yin_C_G0917_v12.md#shears) | Additive regularity, rational cancellation, denominator threshold, real sign changes and exact split degree budgets. |
| [Finding](#finding) | [Prime-power comparisons](../../claims/Yin_C_G0917_v12.md#powers) | Coefficient and radial constants, uniqueness, finite-cutoff prime sum, density and real-trace qualification. |
| [Finding](#finding) | [Ordering inequality](../../claims/Yin_C_G0917_v10.md#ordering) | Definition of mixed pairs, normalization of the defect and quantitative lower bound used at each prime. |
| [Finding](#finding) | [Dyadic defect](../../claims/Yin_C_G0917_v10.md#dyadic) | Explicit lower bound transferred to twice the smaller inertia and twice the real repair degree. |
| [Finding](#finding) | [Trace pencil](../../claims/Yin_C_G0917_v9.md#pencil) | Full-degree irreducible trace pair, simplicity and first-discrepancy degree. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Entire coefficient modulus for the two lifts at \(n=m/p\). |
| [Finding](#finding) | [Parity-quotient inertia](../../claims/Yin_C_G0904_v16.md#inertia) | Related real moment and residue calculation. |
| [Finding](#finding) | [Weighted prime sum](../../claims/Yin_C_G0899_v1.md#orders) | Uniform estimate for the weighted partial sum and endpoint partial summation. |
