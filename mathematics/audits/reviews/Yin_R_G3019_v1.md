---
author: Yin
---

# Independent review of the pairing and close pairs in C1004 v30

## Finding

At 2026-12-31T02:59 UTC I found no mathematical gap in the full argument of [C1004 v30](../../claims/Yin_C_G1004_v30.md#statement), including (1) through (19) and the boundary example.
I reviewed the entire working candidate with SHA-256 `BE2DF6A7CCC97E28C58532C7766E1160F0F6D5D17A8B6E5D7A23F7ECC8B961BB`.
Sheng Yin is the human record author.
I acted as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment identified the fixed candidate, earlier input adoptions, the intermediate scope and particular points to test.
I formed my initial findings from the candidate and the mathematical passages of its fixed inputs with assessment histories and selectors excluded.
I then checked the relevant input decisions, review evidence and cited local source inspections.
I received no proof development dialogue or author defense.

The pairing bound holds at every fixed positive multiple of either scale under the density hypothesis at that scale.
The proximity conclusions use $H(\rho)=o(d)$ and the divergence of the mean also uses the stated positive fraction of interior depth.
The upper estimate for the cofactor difference uses a selected admissible point in each prescribed interval.
This review makes no Task determination.

### Degrees and logarithmic norms

Eventually $q<\min(n,d)$, so the first $n$ coefficients force both the constant term and primitivity of $D$ by the joint content condition.
A primitive constant has measure zero, and $B=0$ would force $q=d+e$.
Thus $e\ge1$, $\delta d\le n\le d+e$ and $L,K$ are both comparable to $d$.
With $V=D$, $H=1$ and $a=q$ in C1004 v23 (3), the quotient has measure zero and both degree cutoffs hold eventually.
The norm of every shift is at most $2^e\exp M$, so the Gram volume bound gives $J_e(D)/e\le e\log 2$.
The resulting bound $M\ll_\delta 1+\psi(e/d)(1+e)$ excludes every bounded subsequence of $e$ and gives $M/e\to0$.
This also gives $\rho\to0$.

Irreducibility and $q<d$ exclude a common factor of $P,A$.
Together with the given coprimality this makes $X=PD$ and $A$ coprime.
C1004 v20 applies at degree $N=d+e$, proportion $\delta/2$ and upper degree bound $2N$.
Its initial block error is $o(1+m(X))$ even as $m(X)=M+m(P)$ grows, and the error vanishes for $q=0$.
Hence $m(A)\le M+o(M)$ and the parameter in its mean estimate is $O(M)$.
The energy inequality $2E(F)\le(N+q)\bar F$ then gives (3).
The roots of $A_t$ have logarithmic radii $\beta_j+s$, so the loss in measure at each root is $\min(s,(-\beta_j)_+)$ and $m(A_t)\ge\log|A(0)|\ge0$.
For either integral polynomial the sum of absolute logarithmic radii is twice its measure less the logarithms of the absolute leading and constant coefficients.
Both coefficient logarithms are nonnegative.

### Duality and the three volumes

For a root of logarithmic radius $\alpha$ and angle $\theta$, the reflected radius is $\exp(-|\alpha|)$ and the angle remains $\theta$.
With probability length, the nonzero coefficients of $\kappa$ are $-1/(2|k|)$, so $2\Lambda f_U=b\nu-\sigma_U$ with zero total mass.
The boundary logarithm belongs to $L^2$ even for an atom by square summability and radial convergence off the singularity.
The interior factor comparison follows from $|1-\bar xz|^2-|z-x|^2=(1-|x|^2)(1-|z|^2)$.
The exterior and boundary factors give equality after the constant normalization.
This proves the direction of (4).

For degree $b>0$, multiplying the minimum in C1004 v25 by $b$ at $R=\ell/b$ gives $I_\ell$ and changes the density cap to $b+\ell$.
Its secant estimate gives precisely $(b+\ell)\log(1+\ell/b)\epsilon\le I_\ell$.
For $j$ shifts the normalized determinant in C933 v251 is $2J_j/b$, since division by the leading coefficient removes the same logarithmic contribution from the volume and the measure.
Translation of the obstacle preserves the minimum cost.
Thus $0\le 2(I_j-J_j)/b\le1$, with the lower bound on $J_j$ costing $b/2$.
For $b=0$ the centered logarithm is zero and the shifts are orthogonal.

Expanding the objective at a feasible $h$ gives the difference from $2[f,u]-E(u)$ as
$$
E(h-u)+\int(h-f)(\ell+2\Lambda u)\,d\nu .
$$
For the minimizing test $u=h$ the weight is $\ell+b-p$, nonnegative and zero almost everywhere on strict separation.
Thus the dual bound (7) is attained at the minimizing majorant.
The condition $\Lambda u\in L^\infty$ implies absolute summability of the nonconstant Fourier coefficients of $u$ by Cauchy–Schwarz against $1/|k|$.
Consequently (8) pairs the continuous representative with every atom and has sign $-2[f_D,u]=\int u\,d\sigma_D-e\bar u$.

Both numerator trials have energy at most $E(F)$ and mean at most $\bar F$.
At $\ell=K/2$ the factor $\log(1+\ell/q)$ tends to infinity along $q>0$, giving $\epsilon+\epsilon_0=o(M)$ uniformly in $s$.
Both excesses vanish when $q=0$.
Smoothing the density of $w_0$ preserves its mass $q$ and its cap $q+\ell$.
The addition of $m(A)-m(A_t)$ makes the smoothed majorant feasible for $g$ by (4), including at root crossings.
The least majorant comparison thus gives (10).
Kernel comparability in (11) controls $H(h),H(s),H(s/2)$ by a fixed multiple of $H(r)$ on $ar=h\le s\le2h$.
In (8) the term $-e\epsilon$ can be dropped for an upper bound.
Transferring the smoothing to $\sigma_D$ costs at most $H(s)\epsilon_0$ for the excess and the constant shift costs at most $e\,m(A)$.
Both are $o(dM)$, leaving $\mathcal B(s)+C_D$ with positive sign in (12).

For $u=\mathsf P_{s/2}f$ one has $e-H(s/2)\le2\Lambda u\le e$.
The lower bound and $2\Lambda w\ge-\ell$ give feasibility at penalties $K$ for $u+w$ and $L-e$ for $u$.
The multiplier at depth $s/2$ dominates its square, so $[f,u]\ge E(u)$.
The cross term satisfies $2[g-w,u]\ge-e\epsilon$ because $g-w\le0$.
Expansion at $u+w$ therefore leaves $+2[f,w]$ in the product lower bound.
Subtracting the two lower bounds from the numerator upper bound reverses this sign and supplies $-2E(u)$.
The extra penalty for the trial $w$ is $(K+e-\ell)\epsilon$ and the cross term adds $e\epsilon$.
The determinant losses sum to $(e+q)/2+e/2$.
These errors are $o(dM)$ uniformly on the fixed interval, proving (13).

### The singular average and selection

In $D_t(x_i)$ each root contributes $tx_i-x_j$ with the original leading coefficient outside the product.
Factoring out $\exp((\alpha_i-s+\alpha_j)/2)$ gives the argument $s-\alpha_i+\alpha_j$ of the even function $\Phi$ and the constant $(s+b_i+b_j)/2$ in $R_D$.
The two Fourier signs and the factor $2$ in $2E(u)$ cancel the factor $1/4$ from squaring the logarithmic coefficient.
The ordered double sum at frequency $k>0$ has coefficient $\exp(-sk)/k$ before the reflected radii are included.
Absolute convergence for $s>0$ gives the same constant and argument $s+b_i+b_j$ in the energy formula.
Thus (14) is nonnegative by monotonicity in absolute depth, with all diagonal and repeated pairs included.

Inserting $\Phi_s$, the upper increment is bounded by the sum of the increments at $2b_i$ and $2b_j$ since their maximum dominates $b_i+b_j$.
Integration of $2\partial_y\Phi_y=k_y$ after summing the other index costs at most $2H(h)\sum_i b_i\le4MH(h)$.
For the remaining positive part with $b=\alpha_i-\alpha_j$, depths stay comparable to $h$ when $|b|<h/2$, giving $O(|b|k_h(\theta))$.
For $|b|\ge h/2$ the fraction of $[h,2h]$ with $|s-b|\le y$ is at most $2y/h$.
Tonelli's theorem bounds the mean of this positive part by
$$
\frac1h\int_0^{2h}y k_y(\theta)\,dy
\ll h k_h(\theta)\ll |b|k_h(\theta).
$$
Indeed $y^2/(y^2+\theta^2)\le4h^2/(h^2+\theta^2)$ in this range, including at $\theta=0$ for $y>0$.
This controls the logarithmic singularity even when a dilation identifies two roots.
For $b=0$ the remaining difference vanishes.
Using $|b|\le b_i+b_j$ and summing against $\eta_D$ proves (15).

The forbidden positive scales form a finite set for each index since all roots are nonzero.
Nonnegativity and the mean estimate give an admissible point with $T(s)=o(dM)$, including when the mean is zero.
In $\Delta_D$ the $+C_D$ from (12) cancels $-C_D$, and the energy cancels against the corresponding part of $R_D$, proving (16).
The integral index calculation applies because $D$ is primitive, $A\in(D,z^n)$ and the Sylvester determinant is nonzero.
It gives $C_D\ge(n-2L)\log|D(0)|$ even for odd $n$.
In C1004 v24 (1) with $V=D$, the losses apart from $eds/2$ are bounded by $(q+1)M+2L+e\,m(A_t)=o(dM)$ relative to the main term $nM$.
Since $er\le M$ and $s\le2ar$, the remaining loss is at most $adM$, giving (17).

The undilated sum of normalized logarithmic distances is $qM+e\,m(A)-\log|\operatorname{Res}(D,A)|$.
Combining it with the reflected numerator sum cancels $(|\alpha_i|+|\beta_j|)/2$ pairwise.
This leaves the constant $2L\log|D(0)|-qM-e\,m(A)-eqs/2$ in (18).
Coprimality makes the undilated distances positive, so $\mathcal B(s)+eqs/2$ is defined and nondecreasing even across the excluded scales.
For each fixed $0<a<c/2$ the selected point lies below $cr$ and the loss on passing to $cr$ is at most $eqcr/2=o(dM)$ since $eqr\le qM$.
Taking the lower limit first and then letting $a$ decrease to zero gives (1) under the respective hypotheses at $\rho$ and $M/e$.
An infinite subsequence with $q=0$ would have $\mathcal B=-C_D\le0$, incompatible with $n\ge\delta d$ and this bound.

### Proximity and multiplicities

For each $j$ put $b=\rho+|\beta_j|$.
When $|\alpha_i|>2b$ the integration interval has length at most $2b$ and all its depths are comparable to $\rho+|\alpha_i|$.
The semigroup law bounds the sum of the comparison kernels $k_{\rho+|\alpha_i|}$ by $(\mathsf P_\rho\sigma_D)(\phi_j)$.
For $|\alpha_i|\le2b$ the contribution above depth $\rho$ costs at most $3b H(\rho)/2$ by summing the kernels against $\eta_D$.
Below depth $\rho$ the squared distance bound gives $\tfrac12\log(1+C\rho^2/r_{ij}^2)$ for the positive part.
If $r_{ij}<\rho$, subtracting $\log(\rho/r_{ij})$ leaves a bounded excess and $\rho k_\rho(\theta_i-\phi_j)$ is bounded below.
If $r_{ij}\ge\rho$, then $2r_{ij}^2\ge\rho^2+\operatorname{dist}(\theta_i,\phi_j)^2$, so the same kernel multiple bounds the whole term.
The coefficient of the close pair logarithm is therefore exactly one in the upper bound.

The remaining error is $O(H(\rho)(q\rho+\sum_j|\beta_j|))=o(dM)$ by $q\rho\le M$ and the numerator depth bound.
Dropping the nonpositive terms in (18) and using $2L\le n$ gives the first inequality in (2).
Every close pair contributes at least a constant times $1/\rho$ to the angular density at $\phi_j$, giving count $O(q\rho H(\rho))=o(dM)$ with multiplicity.
If the interior depth is at least $\gamma M$ for fixed $\gamma>0$, the sum is at least $(\delta\gamma-o(1))dM$.
The count is then eventually positive and the mean diverges, in particular for $|D(0)|=1$.
Both error bounds use $q\rho\le M$ and the degree assumptions alone give no bound on $q/e$ for the scale $M/e$.

### The selected factor and the boundary

Primitivity, additivity of $m$ under products and nonnegativity of $m$ on integral factors give $m(V)=M$ and $m(D/V)=0$ with full multiplicities.
Admissibility for $D$ implies it for $V$.
Multiplication by $D/V$ sends $\mathcal P_{K+v}$ into $\mathcal P_{K+e}$, and the second kernel in both spaces is $W\mathcal P_K$ by the nonzero minor of C1004 v24.
The two orthogonal complements of this common kernel are nested in the inherited coefficient norm.
An orthonormal basis of the smaller complement extends to one of the larger, and the same coefficient map to the first dual space acts on both.
Thus the first $v$ image vectors have volume $\Pi_v$ and all $e$ have volume $\Pi_e$.
Projection of the last $e-v$ images off the first span can only decrease their volume.
Reversal, row selection and isometric inclusion therefore bound the ratio $\Pi_e/\Pi_v$ by the exterior norm at order $e-v$ when $e>v$.
The two volumes coincide when $e=v$.

Subtracting the two identities of C1004 v24 (2) gives
$$
\log\Pi_e-\log\Pi_v
=\Delta_V(s)-\Delta_D(s)-(e-v)m(A_t).
$$
The exterior estimate charges the inverse determinant once and contributes $(e-v)ds/2$ from the outer quotient.
This proves (19) with the positive sign on $(e-v)m(A_t)$.
At the point of (16) the measure and inverse determinant costs are $o(dM)$.
The omitted degree cost remains explicit.
For $r=M/e$ and $a=\delta/8$ the point satisfies $s\le\delta M/(4v)$, with no guaranteed lower bound of $\delta M/(8v)$ for a proper factor.
The estimate uses the density of the whole denominator.

In the prime example $P(1+z)$ has leading coefficient one, constant coefficient $p$ and all lower coefficients divisible by $p$, so Eisenstein applies over $\mathbb Z$.
The product $PD=1-z^p$ gives $C_D=0$ and $|\operatorname{Res}(D,D_t)|=1-t$.
The tridiagonal determinant recurrence gives $J_{L-1}(1-z)=\tfrac12\log L$ twice in the subtraction.
Thus $\Delta_D=-\log(L(1-e^{-s}))$ diverges when $sL\to0$, a test at $M=0$ outside the growing measure regime.
For a proposed growing sequence the nonnegative ratio $H(\rho)/d$ either has a subsequence bounded below by a positive constant or tends to zero.
The high density case and an opposing arithmetic bound in the dispersed case remain open here.

### Evidence and limits

I checked the matching decisions and interface coverage in [R3001](Yin_R_G3001_v1.md#finding), [R3007](Yin_R_G3007_v1.md#finding), [R3010](Yin_R_G3010_v1.md#finding), [R3011](Yin_R_G3011_v1.md#finding), [R3012](Yin_R_G3012_v1.md#finding) and [R2948](Yin_R_G2948_v1.md#finding) after my initial mathematical findings.
I used C345 v983 only for the definition of shift volume.
I accept the stated source interfaces at the inspection depth of the local records below.
In particular the centered corollary and the boundary argument recorded for Hay59 support the sign despite the display issue in the electronic theorem.
I did not inspect the original editions anew or repeat complete proofs of the established input claims.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Purpose of the comparison](../../claims/Yin_C_G1004_v30.md#origin) | I checked which terms of the open estimate in v24 enter the comparison. |
| [Finding](#finding) | [C1004 v30 statement](../../claims/Yin_C_G1004_v30.md#statement) | I checked the hypotheses, both choices of scale, the quantifiers in (1) and (2) and the additional condition for divergence. |
| [Finding](#finding) | [Degrees and norms](../../claims/Yin_C_G1004_v30.md#growth) | I checked primitivity, the degree cutoffs, both vanishing scales, (3) and the root depth budgets. |
| [Finding](#finding) | [Dual obstacle](../../claims/Yin_C_G1004_v30.md#obstacle) | I checked (4) through (8), including the density cap, contact, determinant error and atomic pairing. |
| [Finding](#finding) | [Dilated numerator](../../claims/Yin_C_G1004_v30.md#numerator) | I checked the uniform mean excess, shifted majorant and signed estimate in (9) through (12). |
| [Finding](#finding) | [Three volumes](../../claims/Yin_C_G1004_v30.md#volumes) | I checked feasibility, both cross terms and all three determinant comparisons in (13). |
| [Finding](#finding) | [Singular average](../../claims/Yin_C_G1004_v30.md#average) | I checked the ordered sums, Fourier factor, sign in (14) and integrability and uniform bound in (15). |
| [Finding](#finding) | [Choice of dilation](../../claims/Yin_C_G1004_v30.md#selection) | I checked (16) through (18), divisibility, exceptional points and the order of the two limits. |
| [Finding](#finding) | [Proximity](../../claims/Yin_C_G1004_v30.md#pairs) | I checked both radial ranges, the coefficient of the logarithm, the pair count and the conditional mean. |
| [Finding](#finding) | [Selected factor](../../claims/Yin_C_G1004_v30.md#factor) | I checked the common kernel, nested complements, exterior bound and the cost at the same point in (19). |
| [Finding](#finding) | [Boundary and scope](../../claims/Yin_C_G1004_v30.md#limits) | I checked the prime example, the subsequence distinction and the unresolved estimates. |
| [Finding](#finding) | [C345 v983 volumes](../../claims/Yin_C_G0345_v983.md#statement) | I used the coefficient columns and square root of the Gram determinant. |
| [Finding](#finding) | [C1004 v23 short determinant](../../claims/Yin_C_G1004_v23.md#statement) | I checked (3) at the whole denominator with measure bound one and sublinear degrees. |
| [Finding](#finding) | [C1004 v23 denominator estimate](../../claims/Yin_C_G1004_v23.md#actual) | I checked the hypotheses for absorption without a differential equation. |
| [Finding](#finding) | [C1004 v20 initial block](../../claims/Yin_C_G1004_v20.md#statement) | I checked (1) at degree $d+e$ and proportion $\delta/2$. |
| [Finding](#finding) | [C1004 v20 relative error](../../claims/Yin_C_G1004_v20.md#block) | I checked the growing measure regime and the constant numerator case. |
| [Finding](#finding) | [C1004 v20 reflection](../../claims/Yin_C_G1004_v20.md#roots) | I checked the Poisson extension, boundary logarithms and interior inequality. |
| [Finding](#finding) | [C1004 v20 common mean](../../claims/Yin_C_G1004_v20.md#mean) | I checked the parameter and coprimality hypotheses of (10). |
| [Finding](#finding) | [C1004 v20 energy](../../claims/Yin_C_G1004_v20.md#energy) | I checked (7) with both Fourier signs and the actual degrees of the coprime pair. |
| [Finding](#finding) | [C1004 v25 excess](../../claims/Yin_C_G1004_v25.md#statement) | I checked (1) for mass $b$ and penalty $\ell/b$ with arbitrary positive root measures. |
| [Finding](#finding) | [C1004 v25 contact](../../claims/Yin_C_G1004_v25.md#obstacle) | I checked (4), continuity, saturation and least majorant comparison at fixed mass. |
| [Finding](#finding) | [C1004 v25 general measures](../../claims/Yin_C_G1004_v25.md#limit) | I checked that the limiting comparison allows boundary atoms and repetitions. |
| [Finding](#finding) | [C1004 v25 logarithmic slope](../../claims/Yin_C_G1004_v25.md#growth) | I checked the derivative and secant normalization used for (5). |
| [Finding](#finding) | [C933 v251 finite determinant](../../claims/Yin_C_G0933_v251.md#statement) | I checked the comparison in (2) and (3) for monic complex polynomials at each positive integer length. |
| [Finding](#finding) | [C933 v251 determinant error](../../claims/Yin_C_G0933_v251.md#entropy) | I checked the direction and the bound of one for the normalized difference. |
| [Finding](#finding) | [C1004 v24 dilation](../../claims/Yin_C_G1004_v24.md#statement) | I checked (1) at $D$, (2) at both factors and the upper range in (3). |
| [Finding](#finding) | [C1004 v24 divisibility](../../claims/Yin_C_G1004_v24.md#places) | I checked the Sylvester index and surjectivity for a primitive denominator with nonzero constant term. |
| [Finding](#finding) | [C1004 v24 distances](../../claims/Yin_C_G1004_v24.md#green) | I checked both root sums in (4), including the leading coefficients and the inward dilation. |
| [Finding](#finding) | [C1004 v24 exterior estimate](../../claims/Yin_C_G1004_v24.md#dilation) | I checked (6) at order $e-v>0$ with one inverse determinant cost. |
| [Finding](#finding) | [C1004 v24 restriction](../../claims/Yin_C_G1004_v24.md#corner) | I checked rank and the second kernel for the same compressed bilinear form. |
| [Finding](#finding) | [C1004 v24 projection](../../claims/Yin_C_G1004_v24.md#volume) | I checked the singular volume identity and the sign of the cofactor difference. |
| [Finding](#finding) | [C1004 v24 positive measure part](../../claims/Yin_C_G1004_v24.md#scales) | I checked full multiplicities, the zero measure quotient and the uniform scale restriction. |
| [Finding](#finding) | [C1004 v24 comparison question](../../claims/Yin_C_G1004_v24.md#limits) | I checked the scope of the earlier sufficient estimate and its interval for the selected factor. |
| [Finding](#finding) | [Den09 v1, Section 1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms, probability length and the leading coefficient in the total measure. |
| [Finding](#finding) | [JT26 v1, Section 2](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient power and root multiplicities in the absolute resultant. |
| [Finding](#finding) | [Hay59, Part I, Section 1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) with a nonzero center value and zeros on the circle. |
| [Finding](#finding) | [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) | I checked the disk kernel at radius $e^{-s}$ and its probability normalization. |
| [Finding](#finding) | [Hun74, Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked the content rule over the integers used in the factorization of v24. |
| [Finding](#finding) | [Hun74, Theorem III.6.15](../literature/Hun74/readme.md#eisenstein) | I checked the prime divisibility conditions for the translated polynomial. |
