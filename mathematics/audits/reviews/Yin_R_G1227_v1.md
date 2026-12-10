---
author: Yin
---

# Review of the absolute discrepancy and radius comparison at a bounded type IV limit

On 2026-12-10T16:20 UTC a reviewer outside the development of G0914 physical version 18 independently inspected both prepared sections and the fixed mathematical interfaces below.
The reviewer previously examined the lower bound for the smaller radius in physical version 16.
The present review used the candidate and its cited results without development notes, author explanations or previous review conclusions.

<a id="finding"></a>
## Two fixed-radius evaluations give absolute joint and individual constants

Take the bounded limiting subsequence before making a further profile extraction.
The two limit points satisfy \(0<b=1/R<a=1/r<1/2\) and \(a/b=R/r\ge\kappa>1\) for an absolute \(\kappa\).
The interior-zero formula \(r+r^{-1}=q+1+K_*(2+r+r^{-1})\) gives \(q+1<r+r^{-1}\) even at \(q=1\), since the limiting positive measure has strictly positive mass.
The same cited radius bound gives \(2(q+1)<r^2\).
The profile satisfies \(\|J\|_1\le2(q+1)\), and evaluation of the normalized discrepancy at zero gives \(c_i\to-J(0)\).
The integer coefficients thus stabilize to a nonzero value on the extraction.
Bounding the positive-index coefficients of \(J\) by \(\|J\|_1\) and summing the geometric series gives an upper error at either node of at most \(2(q+1)/(r-1)\).
For \(r>2\) this is at most \(2(r+r^{-1})/(r-1)\le5\), hence an absolute multiple of \(|J(0)|\).

For \(J(z)/(zB_a(z)B_b(z))\), the residue at zero is \(J(0)/(ab)\).
The two other residues are \(J(a)(1-a^2)(1-ab)/(a(a-b))\) and \(J(b)(1-b^2)(1-ab)/(b(b-a))\).
The boundary integral has modulus at most \(\|J\|_1\) after normalization.
Multiplying by \(ab\) gives the candidate's inequality, including the factors \(b\) and \(a\) at the respective nodes.
The integral error \(ab\|J\|_1\) is smaller than \(r/R\le1/\kappa\), which is at most \(|J(0)|/\kappa\).
The sum of the node weights is at most \((a+b)/(a-b)\le(\kappa+1)/(\kappa-1)\).
This proves an absolute lower multiple for the larger evaluation even when the radii vary between branches.

The compact-disk bound for the normalized outer factors controls both their moduli and their reciprocals at both nodes by absolute constants.
Their disk limits inherit the same bounds.
Differentiating \(I_s(z)=(1-sz)/(1-z/s)\) at \(1/s\) gives \(-s/(1-s^{-2})\), so \(|U_*'(a)|\asymp r\) and \(|V_*'(b)|\asymp R\) with absolute constants.
In the two displacement formulas the division by \(r\) or \(R\) from the exponent \(N_i-1\) cancels precisely the remaining linear derivative scale.
All factors involving \(1-a\), \(1+a\) and \(1-b\) stay bounded above and below absolutely.
Every further sequence of indices has a profile extraction with the same absolute upper and lower ratio bounds, so a fixed enlargement of the upper constant and reduction of the lower constant give eventual bounds on the original bounded limiting subsequence.
This argument allows the first valid index to depend on that subsequence.

With a single Blaschke factor the same residue calculation gives \((1-s^2)|J(s)|\ge |J(0)|-s\|J\|_1\).
At \(a\) the error is strictly below \(2+2/r^2<5/2\), so a value \(|J(0)|\ge3\) retains a uniform positive fraction.
At \(b\) the zero of \(V_*\) gives \(M_*(1/R)=1/2\); substitution in the positive-transform formula gives \(R+R^{-1}=2q+2K_*(2+R+R^{-1})>2q\).
For \(q\ge2\), inversion on \(R>1\) yields \(R>q+\sqrt{q^2-1}\).
Accordingly the error \(2(q+1)/R\) is at most \(6/(2+\sqrt3)<2\), by monotonicity of the displayed numerator and denominator after division by \(q\).
For \(q=1\), \(R\ge\kappa r>2\kappa\) gives the separate bound \(4/R<2/\kappa<2\).
The margin from two is absolute in both cases.
Reapplying the profile extraction only to the indices satisfying the specified integer threshold proves the individual assertions with the stated eventual quantifiers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Joint estimate](../../claims/Yin_C_G0914_v18.md#uniform) | Required statement and proof of the absolute joint evaluation and radius bounds, including the subsequence quantifiers. |
| [Finding](#finding) | [Individual estimates](../../claims/Yin_C_G0914_v18.md#individual) | Required statement and proof of the two integer thresholds, the margins and passage to the selected indices. |
| [Finding](#finding) | [First-discrepancy profiles](../../claims/Yin_C_G0914_v17.md#profile) | Required extraction, nonzero integer constant coefficient, sign and \(L^1\) bound independent of the individual profile. |
| [Finding](#finding) | [Displacement formulas](../../claims/Yin_C_G0914_v17.md#displacements) | Required two zero perturbation limits, powers of \(r,R\) and derivative factors. |
| [Finding](#finding) | [Input-radii separation](../../claims/Yin_C_G0914_v8.md#radii) | Required absolute separation of \(R/r\) from one for every near-one bounded limit. |
| [Finding](#finding) | [Smaller-radius inequality](../../claims/Yin_C_G0914_v16.md#radius) | Required \(r>2\), \(r^2>2(q+1)\) and the positive transform at the smaller radius. |
| [Finding](#finding) | [Normalized factors](../../claims/Yin_C_G0914_v8.md#outer) | Required absolute compact-disk bounds for the outer factors and their reciprocals. |
| [Finding](#finding) | [Disk limits and zeros](../../claims/Yin_C_G0914_v8.md#limits) | Required limit factorizations and simple zeros at the two reciprocal radii. |
| [Finding](#finding) | [Positive limit transform](../../claims/Yin_C_G0914_v14.md#measure) | Required positive mass and transform identity for the sharper outer-radius threshold. |
| [Finding](#finding) | [Earlier bounded-branch comparison](../../claims/Yin_C_G0914_v17.md#radii) | Supporting scope and prefix notation; its branch-dependent comparison by itself does not give absolute constants. |
