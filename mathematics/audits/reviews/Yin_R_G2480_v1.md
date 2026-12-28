---
author: Yin
---

# Independent review of integral borders and the number of effective blocks

<a id="finding"></a>
## Independent finding

At 2026-12-28T10:04 UTC I found no gap in the statement or proof of [C959 v12](../../claims/Yin_C_G0959_v12.md#proposal), including (1)–(13) and both examples.
I reviewed the unassessed file with SHA-256 `B0495D8507149EA8E0D70D0ED3C3323AF7DA9FA2239490ED9899BC16395D1BEA`.
I worked for Sheng Yin in an isolated agent context and took no part in developing the proof.
I formed and reported my initial findings from the fixed text and the relevant mathematical arguments before consulting prior assessments, reviews, source inspections or the motivation in S41.
I received no draft, development discussion or author defense.

The eventual bound of two effective blocks holds for every sequence in (1)–(2) with \(\log\lambda\to0\), allowing all dimensions, entries and decompositions to vary.
The divergence of \(\max_i\big((\log D_i)/n_i\big)\) following (12) assumes exactly two effective blocks and \(c\to0\).
The affine estimate (13) has its own support and energy hypotheses.
These results leave the construction of a sequence and the general Lehmer problem open.

### Borders, energy and exterior roots

Each principal block has positive symmetric part, and normalization by that part reduces positivity of the determinant to the factors \(1+\theta\) from real skew planes.
This includes determinant one on the empty complement.
The positive solution criterion in (1) follows by translating an integral solution by positive multiples of \((d,D)\).
The first diagonal cofactor of \(zB+B^\top\) is \(Q_C\), so opposite signs on the skew border give the positive square term of (2).
The leading and constant coefficients are \(bD-kd=1\), and transposition gives reciprocity.
The cofactor argument works for real \(\sqrt b\), and (2) itself has integral coefficients.
In the converse direction an integral unimodular basis change \(U\) sends the nonzero covector to \(U^\top u\) supported on the first coordinate by the integer Euclidean algorithm.
The two adjugate images transform by \(U^{-1}\), preserving the energy for the congruent form.
The remaining principal matrix can always serve as one block.

For the added positive coordinate the two cofactors contribute \(t^2D\) to the determinant and \(t^2(z-1)^2Q_C\) to the pencil.
Deleting the first coordinate gives \((z+1)Q_C\), hence the final pencil is \((z+1)P\) when \(s^2-kt^2=b\).
The two adjugate columns for \(e_1\) acquire last entries \(tD,-tD\) and retain their old entries elsewhere.
Thus the new energy is \(s^2\ell_0\), and \(s^2D=k(d+t^2D)+1\) gives the same \(c\) in (3).

Subtracting the columns \(f_i\) in the congruence gives the positive Schur complement \(a_*\) and opposite couplings \(g_i,-g_i^\top\).
The difference \(Y_i\) uses the sum of the two inverse skew factors on \(H_i^{-1/2}g_i\).
Multiplication by \(2A_i\) then gives the first identity in (4), while the difference of those inverse factors gives the second.
Completing the square on the adjugate sum gives \(4D^2h\), a positive integer because the vector is integral and \(H_B[x]=x^\top Bx\).
Since \(1<1+1/(kd)\le2\), the small relative energy test is equivalent to \(c\to0\).

In the Schur quotient the constant part of \(1/(1+\theta t^2)\) at infinity is \(1/(1+\theta)\), and its residue in \(X\) is \(4\theta/(1+\theta)^2\).
Together with \(1/t^2=1+4/(X-2)\) this gives (5), with the zero eigenspace contributing no residue.
Equation (4) gives squared projected norm \(16D_i^2w_{i\theta}\), so the total weight is \(c\).
After collecting repeated poles, strict increase gives one simple zero per internal interval and one beyond two, exhausting the degree even with only the pole at two.
The exterior trace has exactly one exterior lift, simple since \(1-\lambda^{-2}>0\).
All cancelled or remaining roots of \(Q_C\) are on the circle, including the possible kernel root at \(-1\).
The denominators at \(L\) lie between \(L-2\) and \(L+2\), proving (3).
For an ineffective block the other factors still provide every pole below two, even at shared eigenvalues.
Its full factor therefore divides \(P\) over the rationals, and its monic normalization is integral with nonzero constant term and all roots on the circle.
This is the precise domain of the cited Kronecker criterion.

### Arithmetic of visible poles

The symmetric part of \((I+N_i)^{-1}\) is positive definite and bounded above by the identity.
Since \(2A_i\) and the adjugates are integral, this proves the integer lower bound on \(E_i\) and its upper bound in (6).
Summing gives \(\sum c_i\le4c\), and any three costs have product at least one.
In the triangular example \(Y_1=e_2\), \(Z_1=e_1\), \(E_1=1\) and \(d=aT-1\).
The stated Schur complement is positive already at \(T=2,a=1\).
At \(T=4,a=6\) the identity \(29\cdot4-5\cdot23=1\) holds, and multiplication by \(9+4\sqrt5\) preserves the norm of \(7+2\sqrt5\) while both coordinates grow.

In (7) the squared projected norm is multiplied by \(1/((1+\theta)(X-\rho_\theta))\).
Only positive \(\theta\) survive, so regularity at \(z=-1\) forces the adjugate numerator to contain \(z+1\) even if \(Q_i(-1)=0\).
Monic division retains integrality and the leading coefficient \(E_i\).
Writing \(X-2=(X-\rho_\theta)-(2-\rho_\theta)\) in (5) gives (8) with coefficient \(kM_i^2\) on each correction.
A prime common to two block determinants would divide every term of the expansion for \(d\), contradicting (1).
Thus the other product has unit leading coefficient modulo \(D_i^2\) and cancels in (9), with the congruence vacuous for \(D_i=1\).

The reduced quotient in \(X\) has simple poles and positive residues, so its numerator has degree exactly \(n_i-1\) and strictly separates consecutive poles.
The centered lifts are coprime because neither vanishes at zero and a common nonzero root would give a shared trace.
Primitive division and the monic trace recurrence preserve integrality.
The content formula permits cancellation of \(G_i\) even when its leading coefficient is a nonunit modulo \(D_i^2\).
Descending through the top Laurent powers recovers coefficientwise divisibility in \(X\).
The leading coefficient in (10) is therefore the integer \(M_i/a_i\), forcing \(a_i=1\) since \(a_i\mid D_i\).

For \(n=n_i\), evaluating (10) on the roots of \(U_i\) brings in \(D_i^2\) from the degree difference \((n+1)-(n-1)\) in the two resultants.
Neither resultant vanishes, and \(\gcd(kM_i,D_i)=1\) gives divisibility by \(D_i^{2n-2}\) in (11).
For the monic quotient the residues sum to one, so their product is at most \(n^{-n}\).
The product of absolute derivatives is the squared Vandermonde determinant.
The monic trace basis preserves this determinant, and its column Gram matrix is positive definite with diagonal at most \(4n\).
Hadamard's inequality gives \((4n)^n\) for the square, yielding (11) upon restoring \(D_i^{n-1}E_i^n\).
For \(n=1\) the derivative and normalized residue are both one, and the argument still applies.

### Varying blocks and the affine bound

The function \(D(1/R-1)\) equals \((z-1)^2Q_C/P-D\).
Division by \(z+1\) in odd degree and centering give a monic integral trace denominator, hence integral power moments of every nonnegative order.
The residues \(D/R'(y)\) are positive and sum to \(Dc=k\ell_0\).
The trace polynomial for \(|j|\), including the constant two at \(j=0\), gives integral moments for every integer \(j\).
The mass at the two circle lifts of each compact trace uses the full residue at each lift.
Thus a bounded subsequence of \(Dc\) bounds the circle mass by \(2Dc\) and the positive exterior weight by \(Dc\), contradicting C904 v159 even if the exterior weight tends to zero.
Consequently \(Dc\to\infty\), and \(c\le4+o(1)\) forces \(D\to\infty\).

On a subsequence with three effective blocks their bounded cost product bounds all three \(E_i\) and the remaining determinant product.
Each effective determinant satisfies \(D_i^3\gg D\), excluding a fourth and forcing all three selected determinants to diverge.
If any selected \(n_i\ge2\) persisted, (11) would give \(E_i\ge\sqrt{D_i}/4\).
Hence (5) eventually has at most four distinct poles, so its rational trace numerator gives exterior degree at most eight.
The monic integral minimal polynomials then have bounded coefficients because all conjugates have modulus at most two eventually.
The resulting finite set cannot approach one strictly from above.
For two blocks, multiplying the lower bounds from (11) and using \(c_1c_2\le(\sum c_i)^2/4\) proves (12).
Since \(kD/(D_1D_2)\ge1\), vanishing \(c\) forces \((\log D_1)/n_1+(\log D_2)/n_2\to\infty\), hence divergence of the maximum.

In (13) the varying skew part of \(K\) has rank at most two, and every varying column in either replacement determinant is supported in the same plane.
This proves the degree bounds for \(q,d,x\), with \(d>0\) and \(q\ge0\) on the real line.
For nonzero \(t\), divisibility deals with \(\det K(0)\ne1\).
Otherwise \(q_0\le2kd_0\), and for \(j=|Q-kD|\ge1\) the two discriminant bounds and \(Q\le2kDj\) give the factor \(4/\sqrt j+2/j\le6\).
If \(j=0\), both \(0,t\) solve the remaining linear equation, so \(\det K(s)\equiv1\).

In that last case \(x_2=0\) would give opposite rational limits of the inverse images, with \(H[h]=k\) and \(Jh=z_0\).
The unchanged rows put both residuals in the plane, and the cross terms cancel in \((a+g)^\top\operatorname{adj}(B(s))a=q(s)-kd(s)=1\).
The linear term of the upper adjugate block is \(-DJ_2\), so \(a=\alpha g\) with \(g\ne0\) and rational \(\alpha\).
Positivity gives \(\alpha(1+\alpha)>0\).
Using \(u_0^\top h=k+2k\alpha\) then produces a rational eigenvalue \(1+1/\alpha\) different from both units \(1,-1\), impossible for the indicated unimodular integral operator.
Thus \(H[x_2]\ge1\) by integrality.
The bounds at \(s,-s\) and minimization give \(\|x_1\|\le2(1+\sqrt2)\sqrt{kd_0D}\), and \(\|x_0\|\le2\sqrt{2k}\,d_0\).
Using \(\sqrt{d(t)}\le\sqrt{d_0}+|t|\sqrt D\) yields \(t^2\le5W|t|+3W^2\), whose positive endpoint is below \(6W\).
The case \(t=0\) is immediate, and \(\lambda\le2\) gives \(L+2\le9/2\) in the original border.

### Sources and limits

I checked the adopted construction and measure obstruction against the [border review](Yin_R_G2464_v1.md#finding) and [bounded mass review](Yin_R_G0562_v1840.md#finding).
The latter uses Sanders's integer Fourier–Stieltjes representation on discrete integer lattices at the recorded statement scope.
For the Vandermonde formula and the Gram bound I checked the [recorded source identifications](Yin_R_G1613_v1.md#finding) of Krattenthaler (2.1) and Lin and Sinnamon (1), respectively.
I found no missing substantive source for the new proof.

The path estimate restricts the positive form, and the signed numerator estimate uses the surviving degree ratio and the number of changes of sign.
The construction for a fixed Salem number has \(d_n\asymp n^2\) with unchanged polynomial and input-dependent constants.
I checked these comparisons at their stated scopes and the matching bindings in [R2467](Yin_R_G2467_v1.md#finding), [R2022](Yin_R_G2022_v1.md#finding) and [R2474](Yin_R_G2474_v1.md#finding).
I also checked the published [McKee and Smyth article](https://doi.org/10.4153/CJM-2011-051-2) at Theorem 3.1 on page 352 and Theorems 5.1–5.2 on page 358.
All three impose monicity on the input denominator and supply no simultaneous matrix construction with the energy and determinant conditions here.
I used those statements solely for comparison.
I did not re-audit the entire earlier proof chains or original literature proofs, investigate priority, reconstruct draft history or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two borders](../../claims/Yin_C_G0959_v12.md#proposal) | All admissible inputs, (1)–(2), both changes of presentation and nonsquare coefficients. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0959_v12.md#energy) | Equations (3)–(4), positivity, integrality and the enlarged presentation. |
| [Finding](#finding) | [Poles](../../claims/Yin_C_G0959_v12.md#poles) | Equation (5), multiplicities, endpoints, repeated poles, both energy bounds and ineffective factors. |
| [Finding](#finding) | [Integer costs](../../claims/Yin_C_G0959_v12.md#charge) | Equation (6), the three-block product, the triangular example and norm recurrence. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G0959_v12.md#congruence) | Equations (7)–(10), division at minus one, coprimality, trace reduction and monicity of the common divisor. |
| [Finding](#finding) | [Block bound](../../claims/Yin_C_G0959_v12.md#bound) | Equations (11)–(12), resultants, all integer moments, varying inputs and the two different convergence hypotheses. |
| [Finding](#finding) | [Affine slope](../../claims/Yin_C_G0959_v12.md#slope) | Equation (13), every branch including constant determinant, support, norm estimates and the exterior threshold. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0959_v12.md#limits) | Restrictions and comparisons, with no conclusion on unrestricted constructions. |
| [Finding](#finding) | [Original pencil](../../claims/Yin_C_G0959_v1.md#construction) | Integral border, adjugate energy and (1) for the upper bound at exterior root two. |
| [Finding](#finding) | [Original poles](../../claims/Yin_C_G0959_v1.md#poles) | Schur quotient, root count and applicability for real coupling after checking monicity separately. |
| [Finding](#finding) | [Original moment calculation](../../claims/Yin_C_G0959_v1.md#costs) | Centering, inverse expansion and two lifts in comparison with (5). |
| [Finding](#finding) | [Measure obstruction](../../claims/Yin_C_G0904_v159.md#statement) | All two-sided moments, bounded positive circle mass and bounded positive exterior weight allowed to tend to zero. |
| [Finding](#finding) | [Fourier representation](../literature/San20/Yin_U001.md#fourier-stieltjes) | Section 12, (12.2) and Corollary 12.4 as used in the accepted measure obstruction. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 for monic integral factors without zero roots in the closed disk. |
| [Finding](#finding) | [Vandermonde](../../claims/Yin_C_G0917_v80.md#determinant) | Square determinant on distinct nodes and the attribution to Krattenthaler (2.1). |
| [Finding](#finding) | [Hadamard](../../claims/Yin_C_G0917_v80.md#differences) | Positive definite Gram determinant bound in Lin and Sinnamon (1). |
| [Finding](#finding) | [Path restriction](../../claims/Yin_C_G0960_v1.md#pencil) | Fixed path symmetric part with unrestricted skew part, for comparison. |
| [Finding](#finding) | [Integral numerators](../../claims/Yin_C_G0917_v234.md#statement) | Shifted trace and surviving nodes in the comparison. |
| [Finding](#finding) | [Sign changes](../../claims/Yin_C_G0917_v234.md#sign-test) | Both growth assumptions in (1) and the ratio after removing zero residues. |
| [Finding](#finding) | [Fixed Salem number](../../claims/Yin_C_G0959_v8.md#sharp) | Same polynomial with unbounded positive determinant, for comparison. |
| [Finding](#finding) | [One-pair constructions](../literature/MS12b/Yin_U002.md#ms12b-u002) | Published Theorems 3.1, 5.1 and 5.2 and their denominator hypotheses only. |
| [Finding](#finding) | [Motivation](../../strategies/Yin_S_G0041.md#mechanism) | Positive symmetric part, integral border and sufficient energy test as read on 28 December 2026. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited continuation only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure and scope of the open question only. |
