---
author: Yin
---
# Review of the doubling count integral on the negative Salem completions

<a id="finding"></a>
## Examination of the phase grid and its limit

On 2026-12-10T08:09 UTC a reviewing agent for Yin independently checked the complete fixed argument in G0905 v2.
The reviewer had no role in developing the proof and received the claim and its mathematical inputs without development discussion, author explanations or previous review findings.
Equations (1)–(5) and the deductions at the unit cutoff hold with the quantifiers stated.

The two nonreal roots of \(f\) have modulus \(\theta^{-1/2}<1\).
The Rouché count for \(z^nf-tg\) with \(0<t<1\) bounds the number of exterior roots of \(F_n\), with multiplicity, by one.
The sign change between \(1\) and \(\theta\), anti-reciprocity and \(F_{n+1}(\beta_n)<0\) give the claimed pair and increasing limit.
The constant coefficient of each monic irreducible factor is a unit, forcing both off-circle roots into one factor.
Kronecker's theorem applies to the remaining factors.
Exact polynomial arithmetic reproduced the three conductor eliminants and their zero remainder classes \(1,2,4,6\) modulo \(3,5,12,30\).
The progression \(8\bmod60\) avoids all four.
The identity \(F_n'(1)=7-n\) gives a simple root at \(1\), and direct division at \(n=8\) gives Lehmer's degree-ten polynomial.
For every index the two leading exponents of the quotient are consecutive.

For a root \(\alpha\) of \(P_n\), substitution of \(\alpha^n=g(\alpha)/f(\alpha)\) gives the signed numerator \(g^2 f(X^2)-f^2 g(X^2)\).
Its factor \(X^2-1\) cancels, since \(\alpha\ne\pm1\).
The norm of the remaining \(f\) denominator has absolute value one by the evaluations \(f(0)=f(-1)=f(1)=-1\).
Reduction at the third and fifth roots gives absolute norm one in each case, using \(\Phi_5(r)=r-1\) for \(r^2+2r+2=0\) in the fifth-root calculation.
The norm of \((\alpha-1)^2\) supplies \((n-7)^2\), leaving precisely \(2^d(n-7)^2\).
The exact endpoint resultant is \(1024\).

The winding number of \(g/f\) is \(1-2=-1\), giving \(n+1\) angle classes for \(F_n\) once \(n>\sup|\phi'|\).
The identity \(V_n(2t_j)=4\pi j+R(t_j)\) identifies every contributing lifted target once, including targets adjacent across an endpoint of a period.
The mean value theorem and the chord expansion give relative error \(O_\rho(n^{-1})\) in (9).
Hence the error per contributing logarithm is \(O_\rho(n^{-1})\) even for extremely small gaps, and the number of contributing indices per source is bounded at fixed \(\rho\).
Deleting the extra target at \(1\) costs \(O_\rho(1/d)\) after normalization, since sources near \(0,\pi\) have separation at least \(c/n\) from those angles.
Every pair involving a real root has a positive limiting separation in modulus after squaring the source root.

The factorization of \(e^{iR}-1\) has a nonvanishing denominator and orders \(3,1,2,1\) at the roots of unity of orders \(1,2,3,5\), respectively.
The phase defect of each nonzero singular angle is constant modulo \(2\pi\) along the progression and nonzero already at \(n=8\).
Together with deletion of the source at zero this gives the required \(c/n\) separation from every singular angle.
Integrating the uniform count \(O(nu+1)\) yields a normalized logarithmic tail bounded by \(O(\epsilon(1+|\log\epsilon|)+(\log n)/n)\) for fixed \(\epsilon\).
This justifies passage from the grid to the integral for each fixed \(\rho>0\).
The layer integral has the displayed positive sign on the omitted logarithms after solving for \(J_2\), and its Haar correction tends to \(\rho/\pi\).

At zero the factorization gives \(e^{iR(t)}-1=180it^3+O(t^4)\), with positive sign.
The two-sided cubic model contributes \(3(\rho/180)^{1/3}/\pi\), its integrated replacement error is \(O(\rho^{2/3})\), and all other zeros contribute \(O(\rho^{1/2})\) in total.
For \(\rho=1\), the nearest angular distance bounds the chord from above, giving \(K(1)\le\langle\log^-|e^{iR}-1|\rangle\).
Jensen's formula gives the signed mean \(\log2-3\log\theta\).
On \(|t|\le1/9\) the bound \(180/245<1\) removes the entire contribution to the positive logarithm from a set of normalized length \(1/(9\pi)\).
This proves the margin in (5) and the lower bound \(\log2/(27\pi)\) from the one-sided count inequality.
The asymptotics first let \(h\) tend to infinity with \(\rho\) fixed.
The limit as \(\rho\) decreases to zero concerns the resulting integral.
This review covers the stated family, with Jensen's formula and Kronecker's theorem used at the recorded statement scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim](../../claims/Yin_C_G0905_v2.md#statement) | Original polynomial and all five assertions, including their quantifiers. |
| [Finding](#finding) | [Arithmetic family](../../claims/Yin_C_G0905_v2.md#family) | Irreducibility, reciprocal pair, endpoint and full degree. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0905_v2.md#signed-resultant) | Sign, division and absolute norms for all \(h\ge0\). |
| [Finding](#finding) | [Phase and grid](../../claims/Yin_C_G0905_v2.md#phase-grid) | Winding, relative approximation, multiplicities and deletion of the target at one. |
| [Finding](#finding) | [Singular sampling](../../claims/Yin_C_G0905_v2.md#singular-sampling) | Separation along the specified progression, integrable tails and the signed limit. |
| [Finding](#finding) | [Cubic zero](../../claims/Yin_C_G0905_v2.md#cubic) | Local coefficient, two-sided normalization, positivity and remainder. |
| [Finding](#finding) | [Unit cutoff](../../claims/Yin_C_G0905_v2.md#unit-cutoff) | Chord comparison, logarithmic mean and explicit positive margin. |
| [Finding](#finding) | [Negative completions](../../claims/Yin_C_G0345_v131.md#minus) | Root count, signs, monotonicity, limit, degree-ten quotient and identification. |
| [Finding](#finding) | [Conductor test](../../claims/Yin_C_G0345_v131.md#torsion) | Three eliminants, primitive-conjugate alternatives and the four excluded classes. |
| [Finding](#finding) | [Earlier use of the progression](../../claims/Yin_C_G0904_v122.md#examples) | Identification of the same irreducible quotient for \(h\ge1\). |
| [Finding](#finding) | [Pisot cubic](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Cubic discriminant and moduli of the three conjugates. |
| [Finding](#finding) | [Signed cutoff identity](../../claims/Yin_C_G0905_v1.md#certificate) | Haar normalization, omitted logarithms, small cutoff expansion and one-sided inequality on this family. |
| [Finding](#finding) | [Arithmetic floor](../../claims/Yin_C_G0217_v2.md#statement) | Full multiplicities in the resultant and the divisibility used in the one-sided inequality, also verified directly by (1) for the present family. |
| [Finding](#finding) | [Circle mean and Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Mahler measure as a logarithmic mean with integrable cyclotomic zeros and the measure-one characterization. |
| [Finding](#finding) | [Kronecker source unit](../literature/Smy08/Yin_U001.md#smy08-u001) | Applicability to monic unit factors whose roots all lie on the circle. |
| [Finding](#finding) | [Degree-ten endpoint identification](../../computations/programs/Yin_J_G0164/readme.md#boyd-descent-search) | Identity of the endpoint named in the negative completions. |
