---
author: Yin
---

# Independent review of argument variation for a perturbed equation with real characteristic roots

## Finding

At 2026-12-27T13:30 UTC I independently reviewed the whole working candidate [Yin_C_G0917_v241](../../claims/Yin_C_G0917_v241.md#statement) for Sheng Yin.
The SHA-256 of the entire file was `176A2268A9D5FC114A91239BF490C191374DFF65778DEA0820D4B9B56E5B0816`.
I found no mathematical gap in the deductions of (2) and (3) from (1) or of (2a) from (1a).
The single comparison polynomial in (3) belongs to the case (1).
The variation bounds concern the complement of the exceptional set and leave the integral on that set uncontrolled.
This finding covers the intermediate claim only and makes no decision on either Task.

I worked as a separate agent in a fresh context and took no part in developing the proof.
I read the candidate with assessment history excluded, the cited comparison in v236 and the mathematical statement in the BS13 source unit.
While locating the theorem I saw the source unit's acceptance heading and inspection scope.
I formed my initial findings before reading the unit's full applicability discussion and checking the printed theorem directly.
I used no earlier project proof verdict, development discussion or author defense.
The ray comparison in [v236](../../claims/Yin_C_G0917_v236.md#variation) supplies context for counting crossings.
The present proof establishes its own crossing bound and uses no resultant estimate from that argument.

### The common solution on the half-line

Write \(M=s\log(2s)\).
The coefficient \(f_{r+1}/f\) is continuous and bounded by \(e^{-t/2}\) in (1), including when the system has one row.
The forbidden intervals for \(\sigma\) have total length at most \(2r^2/(32s^2)\le1/16\) inside a range of length \(1/8\).
For \(b=\lambda_j-\lambda_i\), multiplying the scalar integral by the weight replaces the kernel by \(e^{(b+\sigma)(t-x)}\) acting on the weighted input.
The negative of the future integral for \(b+\sigma>0\) and the past integral for \(b+\sigma<0\) both solve \(u'-bu=w\) and have norm at most \(32s^2\).
The future integral converges absolutely and differentiation at the moving endpoint gives the continuous derivative.

The commutator contributes \(U_{i+1,j}-U_{i,j-1}\) in addition to \(bU_{ij}\).
Each substitution lowers \(r-i+j-1\) by one, so at depth \(\ell\) there are at most \(2^{\ell-1}\) terms and \(\ell\le2r-1\).
The resulting geometric sum is bounded by \((96s^2)^{2s}\le e^{10M}\).
For \(a\ge512M\), the constant term of the fixed point map has norm at most \(e^{10M-a/4}\) and the linear part has norm at most \(e^{10M-a/2}\), both below \(1/2\).
Here the single entry of \(B\) avoids any matrix size factor in multiplication.
The convergent series gives a solution of weighted norm at most one, and applying the integral formulas to the limit gives \(C^1\) regularity.

The row sum bound \(r e^{-a/8}<1/2\) makes \(I_r+U\) invertible everywhere.
Substituting (4) into the derivative of \(v=(I_r+U)u\) gives \((I_r+U)(u'-Au)=0\).
The triangular equations recover every component from \(p=u_1\), so \(p\equiv0\) would force \(f\equiv0\).
Distinctness gives an exponential basis by the initial derivative determinant, with no quantitative inversion of that determinant.
The construction uses one matrix on the whole half-line, even for arbitrarily close roots or a zero root.

### Uniform interpolation and comparison

At \(w_i=e^{-\lambda_i/(rs)}\), the factor indexed by \(k<j\) in \(H\) is \(\lambda_k-\lambda_i\).
Their product over \(k<j\) is the multiplier of \(c_i e^{-\lambda_i t}\) in \(u_j\).
On the indicated disks, \(|\log w|\le3\), \(|w|\le1.1\) and the real exponent \(rs(t-x)\) lies in \([0,r]\).
Thus \(|H|\le1.1^s(4s^2)^{s-1}\).
The coefficient of degree \(k\) in the interpolant at the first \(k+1\) nodes equals \(H^{(k)}(\xi)/k!\) at a real point of their span by repeated applications of Rolle’s theorem, with direct evaluation for \(k=0\).
This works in every node order since the interpolation error is real and has those distinct zeros.
The circle estimate contributes \(10^k\) and the product of the first \(k\) linear factors has sum of absolute coefficients at most \(2^k\).
Summing over \(k<r\) bounds the final sum of absolute coefficients by \((88s^2)^s\le e^{5M}\).
All samples \(x+\ell/(rs)\) lie in the stated interval, which proves (5) uniformly even at \(w_i=1\).

Using the row sums in \(v-u=Uu\) and \(v'-u'=AUu+B(I_r+U)u\) costs at most \(((s+2)r+2)e^{-t/8}\) times the maximum component of \(u\).
Consequently \(e^{-t/8+7M}P_I\) bounds the combined error and \(e^{7M}P_I\) bounds \(|p'|\).
For \(t\ge512M\) these imply (3) and \(-t/16+2t/256+7M\le-t/32\).

### The source estimate and the exceptional set

I checked [BS13, Theorem 2.1](../literature/BS13/Yin_U001.md#bs13-u001) visually on printed page 556 of the retained Bownik and Speegle journal edition, PDF page 3.
I accept the stated Turán–Nazarov inequality as an established input at this scope.
I did not review Nazarov's original proof.
The theorem allows complex exponents and coefficients, ordinary suprema and every measurable subset of positive Lebesgue measure in a real interval.
The unit's example with imaginary frequencies is a specialization.
For the actual exponents \(-\lambda_j\) on an interval of length \(h\le1/s\), the factor \(\exp(h\max_j|\Re(-\lambda_j)|)\) is at most \(e\).

For either comparison polynomial the supremum is positive by analyticity and nontriviality.
With \(m\ge2\) nonzero terms and a positive measure sublevel set, division by that supremum and taking the \((m-1)\)-st root give
\[
 |E_I|\le A_0 h\exp((1-x/256)/(m-1))\le e A_0 h e^{-x/(256s)}.
\]
A null set already satisfies the bound and a single term stays above the threshold since its modulus varies by a factor at most \(e\).
On the regular mesh the geometric sum costs at most \(512s^2\), giving total length at most \(512e A_0 s e^{-a/(256s)}\).
Off the union, \(|p|\ge e^{-x/256}P_I\) and (3) gives \(|f|\ge |p|/2\).
Subtraction uses at most two inverse powers of the threshold, so (6) follows from the preceding exponent check and contributes at most \(128e^{-a/32}\) to the integral.

### Counting the total variation

Start with a nonzero real combination of the exponentials and drop zero coefficients.
Dividing by one of its exponentials and differentiating removes one term and preserves a nonzero coefficient at each remaining distinct exponent.
Induction using Rolle’s theorem gives at most \(r-1\) distinct real zeros, with the single term as base case.
One nonzero real projection bounds the zero set of \(p\), and an identically zero projection requires a line containing a fixed nonzero value of \(p\).
For every other line, all the partition segments of all the compact intervals together have at most \(r-1\) interior hits.
Each translate strictly between the lifted endpoint arguments requires a distinct hit, including for decreasing increments.
Integrating the translate count over \([0,\pi)\) recovers the sum of absolute increments because the translates tile the real argument axis up to endpoints.
Taking the variation of the \(C^1\) lifts and then increasing compact unions to the complement of the finite zero set gives (7) by monotone convergence.
This counts repeated turns without charging a new bound per interval or a jump across a zero.
For \(r=1\) the free variation is zero.
All zeros on the ray lie in the exceptional union, so (6) and (7) give (2).

### Uniformity in the larger error

The translation \(y=t-2r\log K\) gives \(K^r e^{-t/2}=e^{-y/2}\) and preserves both length and the variation integral.
For \(K\le s^4\) and \(a\ge1024M\), the new initial point is at least \(a/2\ge512M\).
The length estimate then has denominator \(512s\) in the exponent.
For \(K>s^4\) the tail beginning at \(b=a+2r\log K\) translates to a half-line beginning at \(a\).

The positive nondecreasing step \(h\) covers \([a,b)\) in finitely many steps since \(h(a)>0\).
On each step \(h(t)\le e^{1/4}h(x)\), including a step on which the minimum changes branch.
Counting the final step separately gives
\[
 N\le1+e^{1/4}(2sr\log K+4K e^{-a/(4r)})\le12K/r.
\]
Indeed \(2sr^2\log K/K\le8\log s/s\) by monotonicity above \(s^4\), and \(r e^{-a/(4r)}\le1\).
Any excess of the last interval beyond \(b\) lies in the domain of (1a).

Matching the initial derivatives gives \(p_I(x)=f(x)\ne0\) and zero initial values for all intermediate factors applied to \(f-p_I\).
Each kernel \(e^{-\lambda_j(t-v)}\) is bounded by one for \(x\le v\le t\) since \(\lambda_j\ge0\), with equality for the zero exponent.
The ordered integration volumes are \(h^r/r!\) and \(h^{r-1}/(r-1)!\), the latter equal to one for \(r=1\).
Subtracting \(\lambda_1(f-p_I)\) gives the derivative factor \(r+sh\) in (8).
Since \(hK\le r e^{x/(4r)}\) and \(\log(r!)\ge\int_1^r\log t\,dt\), the first error is at most \(e^{r-x/4}\|f\|_\infty\).
Absorption gives \(\|f\|_\infty\le2\|p_I\|_\infty\), and \(2(r+2)e^{r-x/4}\le e^{-x/8}\) bounds the combined relative error with the derivative weighted by \(h\).

For \(q(u)=p_I(x+sh u)\) on \([0,1/s]\) the exponents \(sh\lambda_i\) remain distinct in \([0,s]\) for every \(0<h\le1/s\).
The estimate above gives \(h\|p_I'\|_\infty=\|q'\|_\infty/s\le e^{7M}\|p_I\|_\infty\).
Thus the same sublevel argument bounds the scaled logarithmic derivative difference by \(4e^{-x/8+2x/256+7M}\le4e^{-x/32}\).
Integration cancels the scale \(h^{-1}\), giving a cost at most \(\pi(r-1)+4\le4r\) per step by (7).
The total initial cost is at most \(48K\).
Since \(h\le1\), each \(h e^{-x/(256s)}\) is bounded by \(e\) times the integral of \(e^{-t/(256s)}\) on that step.
Disjoint interiors therefore give initial exceptional length at most \(256e^2 A_0 s e^{-a/(256s)}\) even before truncating at \(b\).
Adding the translated tail proves (2a).
For example, \(C=10^4(1+A_0)\) dominates both thresholds, both exponential denominators and all resulting prefactors independently of \(K\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question on a ray](../../claims/Yin_C_G0917_v241.md#origin) | I checked how the comparison motivates the variation problem. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v241.md#statement) | I checked the hypotheses, uniform constants, exceptional length, both variation bounds and the scope of (3). |
| [Finding](#finding) | [Change of variables](../../claims/Yin_C_G0917_v241.md#system) | I checked the weighted inverse, convergence, invertibility and the common nonzero solution. |
| [Finding](#finding) | [Local size](../../claims/Yin_C_G0917_v241.md#interval) | I checked interpolation and the first derivative estimates uniformly in root separation. |
| [Finding](#finding) | [Small values](../../claims/Yin_C_G0917_v241.md#exception) | I checked the sublevel estimate, summation and logarithmic derivative error. |
| [Finding](#finding) | [Total variation](../../claims/Yin_C_G0917_v241.md#variation) | I checked real projections, partition counts, exhaustion and the integral in (2). |
| [Finding](#finding) | [Larger error](../../claims/Yin_C_G0917_v241.md#factor) | I checked both translations, the interval count, (8), rescaling and both sums in (2a). |
| [Finding](#finding) | [Exceptional set limits](../../claims/Yin_C_G0917_v241.md#limits) | I checked the restriction to the complement and the whole half-line hypothesis. |
| [Finding](#finding) | [BS13 Theorem 2.1](../literature/BS13/Yin_U001.md#bs13-u001) | I checked the statement on printed page 556 and its application to real exponents on both interval lengths. |
| [Finding](#finding) | [Earlier ray comparison](../../claims/Yin_C_G0917_v236.md#variation) | I checked the crossing comparison as context only. |
