---
author: Yin
---

# Independent review of short presentations for signed logarithmic derivatives

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T01:36 UTC I found **no mathematical gap in (3)** of [Yin_C_G0917_v70](../../claims/Yin_C_G0917_v70.md#statement), lines 1–234, SHA-256 `950413FD1F4FEECEFB8115422D076322D7B6E6A413E466C1A5A5ECEE7F71A90B`.
I recommend acceptance for one sequence of pairs working eventually at every fixed multiple, with the length bound depending only on (1).
The source identifications below include the Newton recurrence used in the proof.
No independent input required for this implication remains pending.
This finding makes no adoption decision and gives no completion judgment for [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

I reviewed for Yin as a separate Codex agent outside development and repair, without proposer discussion.
I took the fixed candidate, review instructions, applicable rules and mathematical inputs, checked the whole proof and formed my findings on the dependency premises before consulting prior review conclusions.
I then compared the relevant findings and checked the intervening edits to v68 and v69 against the versions first read.
This is a mathematical review of the written proof without proof-assistant verification.

### Hypotheses and scope

The congruence uses only coefficients below \(m_i\), including the integer constant \(F_i(0)=K_i(0)\).
No convergence of \(K_i\) is needed.
At a listed point \(a\), (2) gives
\[
  \operatorname{Res}_{z=a} F_i
    =-\frac{a^{1-N_i}}{b_iN_i}\sum_{l:z_{i,l}=a}\epsilon_{i,l}.
\]
Thus the integral residues in the title refer to the logarithmic derivative after undoing the weight, namely \(-b_iN_i z^{N_i-1}F_i\).
The ordinary residues of \(F_i\) can be nonintegral.
Each actual pole away from zero is at most simple.
The clearing hypothesis counts **all** occurrences at \(a\), including equal and opposite ones, even if the displayed sum vanishes.
The proof uses this stronger count for the specified list and makes no necessity assertion about other presentations.

For the comparison with [v51](../../claims/Yin_C_G0917_v51.md#witness), the list consists of the retained occurrences \(l\in S\).
For \(D_l=(z-z_l)/(1-\bar z_l z)\),
\[
 \frac{zD_l'}{D_l}=\frac z{z-z_l}+\frac{z\bar z_l}{1-\bar z_l z}.
\]
The second term is regular in the disk and the interpolation contributes no punctured-disk poles.
The minus sign in \(U_S\) and \(b_i=a_i\) therefore give (2), and \(B_*=\prod_{l\in S}D_l\) has all the required zeros.
For the translated \(F_*\), [v51 (2)](../../claims/Yin_C_G0917_v51.md#witness) supplies the real pair, the bounds with \(|B_*(0)|\ge e^{-M_0}\) and the integer congruence with \(m_i=h_i\).
Indeed the multiplier at \(N_i+j\) is \(1+j/N_i\).
The [scale choice](../../claims/Yin_C_G0917_v51.md#scales) gives \(D_i>1\) eventually, \(h_i/D_i\ge\sqrt{\log a_i}-1/D_i\) and \(h_i/N_i\le1/\sqrt{\log a_i}\).
The same principal-part calculation applies to the angular auxiliary function \(\mathcal W\) with its own cutoff.
I use no assertion of the same integer congruence for it.
The v51 construction illustrates the hypotheses, and its arithmetic conclusion is unnecessary.

### Normalization and the strict coefficient bound

For the original entries let \(H_*=\sup_i\|A_i\|_{H^1}\), \(M_*=\max(1,\sup_i\|B_i\|_\infty)\) and \(\beta=\inf_i|B_i(0)|\).
In [v40 (5)](../../claims/Yin_C_G0917_v40.md#entropy) one can take
\[
                       c_0=\frac{\beta}{(1+H_*)M_*}.
\]
For \(0<r<1\) the boundary modulus of \(A_i(r\,\cdot)\) is even.
Its analytic Poisson integral \(g_r\) with real constant has real coefficients, and positivity and reproduction give \(\Re g_r\ge |A_i(r\,\cdot)|\) inside.
Thus \((1+g_r)^{-1}\) and its product with that dilation have modulus at most one.
A compact limit of the multipliers as \(r\uparrow1\) for each fixed \(i\) has value at least \((1+H_*)^{-1}\) at zero.
After division by \(M_*\) the common multiplier preserves the meromorphic quotient, reality and all clearing orders as lower bounds.
Both new entries have supremum at most one.

Apply [C0147 v199](../../claims/Yin_C_G0147_v199.md#entropy) to the real lists of \(B_i A_i,B_i^2\), whose combined squared sum is at most two by orthogonality on increasing circles.
Use parameter \(c=c_0^2/2\) in its (4)–(7), so the rounding mesh is \(u=c/4=c_0^2/8\).
For an independent centered digit sum \(Z\) with squared weight \(v\), the second and fourth moments are at most \(M^2v\) and \(3M^4v^2\) by expansion.
A nearest integer \(J\) to \(Z/u\) satisfies \(J^2\le4Z^2/u^2\) and \(J^2\le16Z^4/u^4\), including ties.
Comparison with normalized masses proportional to \(e^{-t j^2}\) gives \(\mathcal H(J)\le t\mathbb E J^2+\log\sum_j e^{-t j^2}\) by concavity of the logarithm.
At \(t=M^{-2}\) the sum is at most \(1+\sqrt\pi M\), and at \(t=\log(1+1/v)\) for \(v>0\) it is at most \(1+2v\).
Consequently one may take
\[
   C_u=8/u^2+\log(1+\sqrt\pi),\qquad C_{u,M}=48M^4/u^4+2
\]
in the bounds \(\log M+C_u\) for \(v\le2\) and \(C_{u,M}v\) for all \(v\), with zero entropy at zero.
Choosing \(M\) sufficiently large and then \(\epsilon>0\) small gives the strict inequality in v199 (5).

For the [shifts](../../claims/Yin_C_G0147_v199.md#supports), \(|k\Lambda|\le(k+1)^D\) for \(0\in\Lambda\) and \(|\Lambda|\le D\) forces some growth ratio at most \(3/2\) before a fixed \(k=k(D)\).
This supplies \(S\) of size at most \(N(D)\) independently of the exponents.
Choose the thresholds starting at two with \(4M N(D_j)t_{j+1}<c/2\), \(D_j=1+\lceil2/t_j^2\rceil\).
Among \(J_0>2/\epsilon\) disjoint bands one has squared weight at most \(\epsilon\).
Retention at its positive lower threshold is finite, and adjoining zero to the indices at or above the upper threshold gives \(|\Lambda|\le D_j\).
Each shifted output has squared weight at most two and the sum outside \(S+\Lambda\) is at most \(|S|\epsilon\).
Comparison with the product of the marginals bounds the joint entropy by
\[
 |S|\big(\tfrac32(\log M+C_u)+C_{u,M}\epsilon\big)
        <2|S|\log(2M+1).
\]
Thus [a collision](../../claims/Yin_C_G0147_v199.md#collision) occurs before any integer separation argument.
For the differences \(Q_i=X'\), \(P_i=-Y'\), rounding and restoration cost at most \(u+4M|S|t_{j+1}<3c_0^2/8\) at every index.
Their total length is at most \(4M\max_{j<J_0}N(D_j)\).
All choices for this bound depend only on \(c_0\).

Removing a common monomial preserves the estimate and leaves at least one nonzero constant.
The constant discrepancy \(B_i(0)^2(Q_i(0)K_i(0)-P_i(0))\) has modulus below \(c_0^2/2\), so the integer in parentheses vanishes and \(Q_i(0)\ne0\).
This permits \(K_i(0)=0\) and \(P_i=0\).
Neither v40's pole probability nor v199's exactness for polynomial inputs has been used.

### First disagreement and the inputs on the circle

The collision pairs are chosen before \(C\).
Failure for these pairs would give **one fixed** \(C>0\) and an infinite subsequence with
\[
  1\le j_i<\lfloor CD_i\rfloor,\quad
  j_i/m_i\to0,\quad j_i/N_i\le C/\log b_i\to0,\quad
  |d_i|\ge1,\qquad d_i=[z^{j_i}](Q_iK_i-P_i).
\]
Here \(j_i\) is the first nonzero order, so a zero or unit horizon cannot witness failure.
Truncation through \(j_i\) retains \(d_i\), the earlier agreement and the coefficient at \(j_i\) in (6).
No bound from (6) at higher orders of the truncated pair is needed.

Integrality and bounded length fix the ordered nonzero coefficient lists on a further subsequence.
The [v39 extraction](../../claims/Yin_C_G0917_v39.md#finite) stabilizes all countably many signs including equality, with \(j_i\) among the generators.
Modulo eventual equality this gives a finitely generated ordered torsion-free group, hence a free lattice.
Evaluation on representatives of a basis extends additively and agrees eventually on the finite generator list.
Every fixed element has image \(O_\gamma(j_i)\).
The support of \(Q\) is nonnegative, with \(q_0=Q_i(0)\ne0\) eventually.

The successive basis maxima of [v68](../../claims/Yin_C_G0917_v68.md#statement) are eventually at least one and \(O(j_i)\).
The limiting basis ratios have maximum absolute value one, giving a nonzero nondecreasing weight.
The image is free of positive rank, so lifting a basis splits the kernel off and the rank drops.
Every basis vector in the kernel has image \(o(R_{i,l})\), so \(R_{i,l+1}=o(R_{i,l})\) when the next scale exists.
A bounded scale forces trivial kernel by integrality and eventual signs.
An omitted exponent of \(Q\) had strictly positive weight at its first omission, so its ratio to each later scale tends to positive infinity.
Its term vanishes uniformly on compact subsets of the right half-plane.
This proves the [v69 phase limit](../../claims/Yin_C_G0917_v69.md#statement) for \(q_i\) with only the current subgroup phases prescribed.

With subscripts suppressed, put \(\mathcal D=\partial/N\), \(W=Q\mathcal D P-P\mathcal D Q\) and \(Z=QK-P\).
Since \(j<m\) eventually, the product rule gives
\[
 z^jH=QE-BW
 \equiv B\{Q(1+\mathcal D)Z-(\mathcal D Q)Z\}\pmod {z^{j+1}}.
\]
Thus (7) defines a holomorphic \(H\) and \(H(0)=B(0)Q(0)(1+j/N)d\), since \((\mathcal D Q)(0)=0\).
The bound \(\|W\|_\infty\le2\ell(P)\ell(Q)j/N=o(1)\) gives a uniform bound for \(z^jH\).
Taking circles of radius tending to one for each fixed input gives the same bound for \(H\).

In the [v69 residual](../../claims/Yin_C_G0917_v69.md#residual) use \(r=1\) for the power of \(B_i\).
At \(z=r_i w\), \(|w|=1\), \(r_i=\exp(-1/(i(1+j_i)))\), one has \(r_i^{-j_i}\le e^{1/i}\), \(r_i^{|\nu_i(\gamma)|}\to1\), and \(|Q_i(w)-Q_i(z)|\le\ell(Q_i)/i\).
Both \(f_i\) and \(S_i\) are uniformly bounded, with \(f_i\) continuous and \(S_i\) holomorphic.
In fact
\[
 Q_i(w)f_i(w)-S_i(z)
 =z^{-j_i} B_i(z)
    \{(Q_i(w)-Q_i(z))E_i(z)+B_i(z)W_i(z)\}
\]
tends uniformly to zero.
The normalized circle mean of \(f_i\) extracts exactly \([z^{j_i}]B_iE_i\), since the radial powers cancel.
This uses only the preliminary facts of v69, independently of its splitting hypothesis and its conclusion (1).

### Local comparison at both scales

Fix any stage, any subsequence with the prescribed phase and numerator limits and any \(q=q_{l,\chi}\not\equiv0\).
Local Cauchy estimates and diagonal extraction give the three limits in v70, preserving the given numerator limit \(S=BH\).
The case \(B\equiv0\) gives the zero extension.
Further extraction may separate bounded \(j_i/R_i\) from \(j_i/R_i\to\infty\).
In the bounded case \(|z_i^{-j_i}|=\exp((j_i/R_i)\Re s)\) is bounded on each compact.
Hence \(z_i^{-j_i}E_i(z_i)\) has a holomorphic subsequential limit \(V\), and (7) gives \(H=qV\) because the shifted derivative error tends locally uniformly to zero.
This includes bounded \(j_i\) and all situations with bounded \(D_i\).

In the unbounded case along the chosen extraction, \(R_i=o(j_i)\) implies \(R_i=o(D_i)\).
Now \(t_i=N_i/R_i\to\infty\), \(\log b_i/t_i=R_i/D_i\to0\) and \(\eta_i=R_i/N_i\).
At a zero \(s_0\) of \(q\) of order \(m\), take radius \(\rho<\min(\pi/2,\Re s_0/3)\) sufficiently small to isolate the possible zeros of \(B,q\).
Then \(\delta=2v_--v_+=\Re s_0-3\rho>0\).
Both boundary minima are positive, so each uniform approximation error is eventually strictly smaller there than the corresponding minimum.
Rouché on the disk and on smaller concentric disks gives \(k=\operatorname{ord}_{s_0}B\) and \(m\) zeros counted with orders for the two approximants, all tending to \(s_0\).
Only the first count bounds the total number of signed lifts.
Indeed \(z_i'=-z_i/R_i\ne0\), the period is \(2\pi\mathrm iR_i\) and the disk cannot contain two lifts of one occurrence.
Extra clearing zeros can make the count inequality strict.
Also \(F_i(z_i)\) is bounded on the boundary by the normalized numerator and the lower bound for \(|B_i(z_i)|\).

For each lift, \((\log(z_i-a))'=-z_i/(R_i(z_i-a))\) as a logarithmic derivative.
Subtracting the simple fraction of residue one in \(s\) leaves a holomorphic remainder.
Thus (2) gives the **positive** prefactor \(z_i^{-N_i}/(b_i t_i)\) in (4), with repetitions added and opposite signs subtracted.
The factor \(z_i^{-N_i}\) is holomorphic throughout the disk.
For signed power sums \(p_n^+-p_n^-\) the contour bound is
\[
 |p_n^+-p_n^-|
 \le \rho\,\sup_{\partial\mathcal E}|F_i(z_i)|
       \max_{\partial\mathcal E}|s|^n\,\Delta_i,\qquad
 \Delta_i=b_i t_i e^{-t_i v_-}\to0 .
\]
This follows after multiplication by \(b_i t_i z_i^{N_i}s^n\) and division of the integral by \(2\pi\mathrm i\).
At \(n=0\) the integer difference must eventually be zero.
After fixing the bounded degrees we have common degree \(e\) with \(2e\le k\), including \(e=0\).

For either monic polynomial let \(a_j\) be its descending coefficients, \(a_0=1\).
Newton's identities \(j a_j=-\sum_{n=1}^j a_{j-n}p_n\) through \(e\) give coefficient differences \(O(\Delta_i)\) by induction since all roots stay bounded.
This recurrence also follows by expanding the logarithmic derivative at infinity.
As \(C_i^-\to(s-s_0)^e\), its boundary modulus is eventually at least \(\rho^e/2\).
Consequently \(J_i,J_i'=O(\Delta_i)\) there by the quotient rule.
The difference \(J_i'/(1+J_i)-J_i'=-J_iJ_i'/(1+J_i)\) is quadratic in this bound.
The error in (5) is therefore
\[
 O\left(\frac{e^{t_i v_+}}{b_i t_i}\Delta_i^2\right)
      = O(b_i t_i e^{-\delta t_i})=O(e^{-\delta t_i/2}).
\]
Here \(\log(b_i t_i)=o(t_i)\).
After the additional shift the error is \(O(e^{-\delta t_i/4})\) eventually since \((j_i/R_i)v_+=t_i(j_i/N_i)v_+\le\delta t_i/4\).
The disk and the constants may depend on the limiting zero.
No passage to a bound uniform over characters or zeros is needed.

### The change of exponent and the polynomial test

The substitution sends \(\partial/N_i\) to \(-\eta_i\,d/ds\).
Differentiating \(z_i^{-N_i}\) multiplies it by \(t_i\), so
\[
 -(1-\eta_i\,d/ds)L_i
       =\frac{z_i^{-N_i}}{b_i t_i}J_i'.
\]
By the quotient rule, \(W_i/Q_i^2=(\partial/N_i)(P_i/Q_i)\).
Dividing (7) on the boundary therefore gives
\[
 \frac{H_i(z_i)}{B_i(z_i)q_i^2}
 = z_i^{-j_i}\left(F_i(z_i)-\frac{p_i}{q_i}
                   +\eta_i\left(\frac{p_i}{q_i}\right)'\right).
\]
For \(V_i=L_i+p_i/q_i\),
\[
 z_i^{-j_i}(1-\eta_i\,d/ds)V_i
       =(1+j_i/N_i-\eta_i\,d/ds)(z_i^{-j_i}V_i).
\]
Indeed \((z_i^{-j_i})'=(j_i/R_i)z_i^{-j_i}\).
In particular the exponent on the \(J_i\) term is now \(-(N_i+j_i)\), and \(\eta_i(N_i+j_i)/R_i=c_i\).
This verifies both signs and the scalar in (8).

The full monic product \(T_i\) clears \(p_i/q_i\), even for split or repeated roots.
Also \(C_i^-L_i=b_i^{-1}z_i^{-N_i}(C_i^+-C_i^-)\).
Hence \(C_i^-T_iY_i\) is holomorphic even if the two clearing polynomials have common roots.
For fixed \(f\), \(h_i^*=C_i^-T_i f\) converges coefficientwise to \((s-s_0)^{e+m}f\).
For \(f\ne0\) the inverse
\[
 g_i=\sum_{a=0}^{\deg h_i^*}
        \frac{(-\eta_i)^a}{c_i^{a+1}}(h_i^*)^{(a)}
\]
gives \(c_i g_i+\eta_i g_i'=h_i^*\) by telescoping since the next derivative is zero.
Bounded degree, \(c_i\to1\) and \(\eta_i\to0\) give the asserted uniform limit of \(g_i\), also for \(f=0\).

The integral of \((g_iY_i)'\) on the circle vanishes.
Thus the first term of (8) paired with \(g_i\) integrates to \(-\oint h_i^*Y_i\,ds=0\).
The integral against \(z_i^{-j_i}U_i\) is exactly zero by holomorphy, irrespective of size.
The remaining error is uniformly small against bounded \(g_i\).
The left side has a uniform boundary limit since both denominators stay separated from zero there.
Taking \(f=(s-s_0)^a\) for each \(a\ge0\) kills every negative Laurent coefficient of \((s-s_0)^{e+m}H/(Bq^2)\).
For \(H\not\equiv0\) this gives
\[
  \operatorname{ord}_{s_0} H\ge k+2m-(e+m)=k+m-e\ge m.
\]
It includes \(k=0\), and \(H\equiv0\) is immediate.
Each further extraction tests the same prescribed \(S/q\), so choosing disks and subsequences separately for each zero suffices.
If \(q\) is zero-free the test is vacuous.
The discarded identically zero restrictions are Haar null since \(q_\chi(0)\) is a nonzero Laurent polynomial in the character with coefficient \(q_0\ne0\).
This checks every subsequential limit required at each stage.

### Successive constant terms

I checked [v68 (2)](../../claims/Yin_C_G0917_v68.md#statement) through the full descent.
On a further extraction of any subsequence all tested Fourier coefficients converge simultaneously by countability.
The phase law tends to Haar on each subgroup torus since every nontrivial frequency is eventually nonzero and trigonometric polynomials approximate continuous functions uniformly.
A limiting test functional for data bounded by \(M\) is bounded by \(M\|T\|_1\le M\|T\|_2\).
Hilbert representation and approximation in \(L^2\) extend the first bound to measurable \(L^2\) tests, yielding a representative bounded by \(M\).
The radial condition removes the factors \(r_i^{\nu_i(\gamma)}\) at nonnegative indices by Cauchy's coefficient bound.
Initially it is the numerator \(g^{(l)}\) that has no negative ordered frequencies.
The circle error tending to zero in \(L^1\) gives \(Q f^{(0)}=g^{(0)}\) by finite convolution using additivity.

At one stage the nonnegative weights in \(g_s\) give uniform square tail bounds by orthogonality.
The disk mean inequality on a larger compact neighborhood bounds the integrated squared supremum of a finite tail on a compact set by a constant times its squared coefficient sum.
Summable successive differences along a compact exhaustion give a measurable, almost surely holomorphic version.
Testing \(S_i(\exp(\mathrm i\theta-s/R_i))\) at a character gives the multiplier \(e^{-\nu_i(\gamma)s/R_i}\) at a nonnegative index.
This proves v68 (5) by uniform approximation, and yields the common bound for \(g_s\) by countable density and continuity.
Dominated convergence of the square sums gives \(g_v\to g\) in \(L^2\) as \(v\downarrow0\).

In v68 (6), the reciprocal of the limiting phase denominator is uniformly bounded on the test support times the contour.
Thus the tested integrals pass through (5) by domination.
For any positive threshold, the decreasing closed tails of bad phases have null intersection.
Otherwise a good limiting phase in that intersection would admit a converging subsequence of bounded analytic numerators whose limiting contour integral still meets the threshold, contradicting removability.
The closed-set upper bound for weak convergence then gives vanishing bad probabilities, and boundedness gives vanishing averages.
Testing against continuous functions supported away from boundary zeros gives the contour identities almost everywhere there.
Countably many rational disks and monomials suffice to isolate each zero and remove its full principal part.
The extended ratio \(u_\chi\) can be taken measurable by limits at \(s+1/n\) at isolated zeros.

For the boundary step, the [v37 separating coordinate](../../claims/Yin_C_G0917_v37.md#means) retains a coefficient of modulus \(|q_0|\) on every slice of each face.
With degree span \(d\) and coefficient sum bounded by \(A\), root expansion and the one-variable mean formula give
\(\log|q_0|-d\log2\le m(P)\le\log A\) for each shifted slice \(P\).
The centered logarithm is a sum of at most \(d\) rotated or reflected logarithms of \(|1-r e^{it}|\).
For \(1/2\le r\le1\), \(|1-r e^{it}|^2\ge 2t^2/\pi^2\) on \([-\pi,\pi]\), and for \(0\le r\le1/2\) the modulus is at least \(1/2\).
The modulus is always at most two.
This gives the uniform logarithmic square bound, including complex coefficients and unit roots.

For \(C_*=\max(1,\|f\|_\infty)\), bounded \(g_s\) and this estimate give uniform integrability of \(\log^+(|u_\chi(v)|/C_*)\).
The face identity and almost everywhere nonzero \(q_\chi(0)\) give \(u_\chi(v)\to f(\chi)\) in probability at zero.
Hence the Haar average of the positive logarithm is continuous with limit zero there.
At a center where \(|u_\chi|>C_*\) the centered Jensen formula gives the submean inequality, and elsewhere it is immediate.
Imaginary translation preserves Haar measure, so the averaged function depends only on the real part.
Its submean inequality gives convexity by smoothing inside the half-plane, where the smoothed Laplacian is the real second derivative.
Being bounded above, it has no positive secant slope.
Nonnegativity and the limit zero force it to vanish.
A countable dense set then yields the simultaneous bound \(C_*\) on the holomorphic quotients.

The coefficient \(U_\gamma\) of this quotient is holomorphic by integration of Cauchy's formula.
Translation by \(\gamma\mapsto e^{-\mathrm it\lambda(\gamma)}\) gives \(U_\gamma(v+\mathrm it)=e^{-\mathrm it\lambda(\gamma)}U_\gamma(v)\).
Thus \(e^{\lambda(\gamma)s}U_\gamma(s)\) is constant, and for negative weight its modulus is at most \(C_*e^{v\lambda(\gamma)}\to0\) along the positive real axis.
Bounded convergence in probability at zero gives \(\widehat f(\gamma)=0\) at those weights.
For \(\alpha\in\ker\lambda\), every omitted term in the convolution has \(\lambda(\alpha-\beta)=-\lambda(\beta)<0\).
The remaining coefficients are precisely the next face identity by the common extraction.
This passes Fourier coefficients to the subgroup without restricting an almost everywhere defined function to a null set.
At rank zero \(q_0\lim\int f_i=\lim S_i(0)\).
The extraction works on every subsequence of the chosen failure sequence, so v68 gives there
\[
 [z^{j_i}]B_iE_i
   =\frac{B_i(0)H_i(0)}{Q_i(0)}+o(1)
   =B_i(0)^2(1+j_i/N_i)d_i+o(1).
\]
The main term has modulus at least \(c_0^2\), contradicting the preserved bound below \(c_0^2/2\).
Since only a hypothetical failure used \(C\), the original pairs suffice for all fixed \(C>0\) with possibly different starting indices.
The argument establishes neither a full rational identity nor agreement at a prescribed growing multiple.

### Dependency status and source completeness

I compared [R1473](Yin_R_G1473_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding) through restoration of the discarded coefficients, [R1561](Yin_R_G1561_v1.md#finding) for sign stabilization, [R1559](Yin_R_G1559_v1.md#finding) for the phase and logarithm estimates and [R1572](Yin_R_G1572_v1.md#finding) for the translated witnesses and signed moments.
Their inspected scopes agree with the uses above.
The shifted test with extra zeros and arbitrary splitting is checked here directly.

[R1598](Yin_R_G1598_v1.md#finding) recorded a pending v68 review at its own inspection time.
[R1597](Yin_R_G1597_v1.md#finding) covers the exact v68 proof first read here.
The selected [v68 decision](../../claims/Yin_C_G0917_v68.md#decision-successive-analytic-division) and [v69 decision](../../claims/Yin_C_G0917_v69.md#decision-first-disagreement-splitting) of 2026-12-13T01:32 UTC both record proved status.
I recovered the two original SHA-256 values reported in those reviews by comparing the file contents after excluding the new decisions, the v68 subsequence clarification and source section, and the explicit positive integer qualification on \(m_i\) in the separate v69 application.
The additions leave the used premises unchanged.
The v68 clarification applies because the entire contradiction is on the extracted failure sequence.
The use of v69 stops before its separate theorem on splitting, so there is no circular dependence on a prior proof of removability for these inputs.

I found adequate source support at the following scopes.
I used the repository's recorded passage inspections and checked applicability here without re-auditing the external proofs.

* [ABR01, 1.15–1.16 and 1.20–1.21, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) gives the positive disk kernel and reproduction on the continuous harmonic components of the dilation.
  [GMR18, arXiv:1512.05444v2, §7, p. 14](../literature/GMR18/Yin_U001.md#gmr18-u001) agrees with the Blaschke convention in the witness comparison.
* [Sha23, 14 May 2023, Theorem 7.43 and Corollary 7.44, pp. 81, 83–84](../literature/Sha23/Yin_U001.md#rouche-disk) counts orders under strict boundary domination on disks with holomorphic neighborhoods.
  For Cauchy estimates, isolation and contour residues I used the Sha23 passages identified in [R1597](Yin_R_G1597_v1.md#source-completeness-and-inspection-limits) and [R1572](Yin_R_G1572_v1.md#sources-and-limits-of-reliance), §§6–7, pp. 46, 50, 53, 69, 71–73.
* Line 95 names Newton's identities without a direct source locator.
  [Mas12, Problem 7(a), p. 2](../literature/Mas12/readme.md#newton-identity-selected-attribution) identifies the general formula before the finite-field exercise.
  It applies to the \(e\) complex roots with repetition by taking \(a_j=(-1)^j\) times the elementary symmetric polynomial.
  This supplies the attribution for the recurrence above, with no external stability estimate assumed.
* I checked the [v68 source conventions](../../claims/Yin_C_G0917_v68.md#sources) against R1597 and the relevant units.
  [Hun74, IV.6.1 and IV.6.5](../literature/Hun74/Yin_U005.md#main-proof-chain) applies to the finitely generated lattices and [Keh25, Theorem 5.17](../literature/Keh25/Yin_U001.md#keh25-u001) represents the bounded functional on complex \(L^2\) with the representing vector conjugated.
  Each repeated integral uses the measure of its own variable.
  The [polynomial mean](../literature/Den09/Yin_U001.md#mahler-measure) allows unit roots, whereas the analytic submean argument uses [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) only at a nonzero center value.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v70 statement](../../claims/Yin_C_G0917_v70.md#statement) | All hypotheses, signed lists and clearing multiplicity, (1)–(3), witness comparison, dependence of length and simultaneous choice of pairs. |
| [Finding](#finding) | [v70 balance](../../claims/Yin_C_G0917_v70.md#balance) | Complete local calculation (4)–(5), sign, repeated and canceled lifts, degree inequality, power sums and exponential margin. |
| [Finding](#finding) | [v70 collision](../../claims/Yin_C_G0917_v70.md#collision) | Normalization and (6), inclusive truncation, ordered group, exact residual (7), bounds, radius and circle agreement. |
| [Finding](#finding) | [v70 removability](../../claims/Yin_C_G0917_v70.md#removability) | All subsequences and scales, degenerate limits, exponent changes, shifted error, (8), polynomial inverse, arbitrary splitting and limiting orders. |
| [Finding](#finding) | [v70 conclusion](../../claims/Yin_C_G0917_v70.md#conclusion) | Full mean recovery, both constant factors, final contradiction and limits of the assertion. |
| [Finding](#finding) | [v70 entire candidate](../../claims/Yin_C_G0917_v70.md) | Whole hashed proof, lines 1–234. |
| [Finding](#finding) | [v40 entropy](../../claims/Yin_C_G0917_v40.md#entropy) | Common holomorphic multiplier in (5), individual bounds, real coefficients and collision before exactness. |
| [Finding](#finding) | [C0147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Both digit estimates in (4), constants, ties and strict parameter choice (5). |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform growth, thresholds, band energy and finite retention in (6)–(7). |
| [Finding](#finding) | [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy, differences and uniform tail restoration through line 119 only. |
| [Finding](#finding) | [v39 norm](../../claims/Yin_C_G0917_v39.md#statement) | Hardy norm with probability arclength only. |
| [Finding](#finding) | [v39 sign selection](../../claims/Yin_C_G0917_v39.md#finite) | Ordered group and basis evaluations applied to the exponents and the discrepancy order. |
| [Finding](#finding) | [v39 scales](../../claims/Yin_C_G0917_v39.md#complete) | Basis maxima and smaller kernel ranks only. |
| [Finding](#finding) | [v51 scales](../../claims/Yin_C_G0917_v51.md#scales) | Parameters and horizon for the translated example. |
| [Finding](#finding) | [v51 witness](../../claims/Yin_C_G0917_v51.md#witness) | Retained list, regular terms, signs and (2) for the translated function. |
| [Finding](#finding) | [v51 multiplicity](../../claims/Yin_C_G0917_v51.md#multiplicity) | Origin of the local power sums and polynomial test, with the changed hypotheses checked in v70. |
| [Finding](#finding) | [v69 scales](../../claims/Yin_C_G0917_v69.md#statement) | Initial data and convergence to the current face through line 32 only. |
| [Finding](#finding) | [v69 residual](../../claims/Yin_C_G0917_v69.md#residual) | Equation (2), leading value, uniform bounds, radius and mean for the first power of the clearing factor. |
| [Finding](#finding) | [v68 theorem](../../claims/Yin_C_G0917_v68.md#statement) | Full assumptions of (2) on the extracted sequence, chain, radii, (1) and universal local test. |
| [Finding](#finding) | [v68 limits](../../claims/Yin_C_G0917_v68.md#limits) | Common coefficient extraction, bounded representatives, initial and successive product identities. |
| [Finding](#finding) | [v68 analytic representatives](../../claims/Yin_C_G0917_v68.md#analytic) | Square tails, holomorphic version, (5) and convergence at zero. |
| [Finding](#finding) | [v68 division](../../claims/Yin_C_G0917_v68.md#division) | Closed exceptional sets, contour transfer (6) and removal of every principal part. |
| [Finding](#finding) | [v68 bound](../../claims/Yin_C_G0917_v68.md#bound) | Complex slices, logarithmic integrability, boundary limit, convexity and simultaneous bound. |
| [Finding](#finding) | [v68 support](../../claims/Yin_C_G0917_v68.md#support) | Fourier sign, descent through every kernel and constant term on the chosen sequence. |
| [Finding](#finding) | [v68 sources](../../claims/Yin_C_G0917_v68.md#sources) | Source identifications for the mean theorem at the indicated application depth. |
| [Finding](#finding) | [v36 characters](../../claims/Yin_C_G0917_v36.md#statement) | Character evaluation and Haar normalization. |
| [Finding](#finding) | [v36 null sets](../../claims/Yin_C_G0917_v36.md#coprime) | Nonzero Laurent polynomials have Haar null zero sets. |
| [Finding](#finding) | [v37 phases](../../claims/Yin_C_G0917_v37.md#coprime) | Eventual nonzero frequencies and weak convergence. |
| [Finding](#finding) | [v37 compactness](../../claims/Yin_C_G0917_v37.md#transfer) | Compact extraction for bounded analytic compositions only. |
| [Finding](#finding) | [v37 means](../../claims/Yin_C_G0917_v37.md#means) | Uniform logarithmic square estimate on each fixed complex face. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison for clearing factors and specialized denominators with multiplicities. |
| [Finding](#finding) | [Mas12 attribution](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Coefficient recurrence through the common degree. |
| [Finding](#finding) | [ABR01 attribution](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive disk kernel and reproduction for the normalization. |
| [Finding](#finding) | [GMR18 U001](../literature/GMR18/Yin_U001.md#gmr18-u001) | Single Blaschke factor convention in the witness comparison. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | Freeness and the rank argument over the integers. |
| [Finding](#finding) | [Keh25 U001](../literature/Keh25/Yin_U001.md#keh25-u001) | Representation for the limiting torus tests. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Polynomial formula and probability measure for the slice integral. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered analytic Jensen formula on interior disks. |
