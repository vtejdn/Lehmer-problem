---
author: Yin
---

# Uniform lower bound for the full lift of the finite critical values in C1022 v5

## Finding

I found no mathematical gap in the full statement and argument of [C1022 v5](../../claims/Yin_C_G1022_v5.md#statement).
For the stated monic pair with unit resultant the lower bound is $\log(4/3)/5$ outside the simultaneous conditions $L=1$ and $A=B^2+1$.
In that case (3) gives exactly twice the total logarithmic Mahler measure of the indicated polynomial $Q$.

I conducted this review at 2027-01-01T05:35 UTC as an isolated Codex agent for Sheng Yin with no role in developing the proof.
I checked the entire working file through the scope section with SHA-256 `34FB287A1A29DCE003AF9E66A9207C90CF7C95EE859C72877D9130D6580211FE`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories and selectors withheld.
I received the requested points to test and used no development dialogue or author defense.
I then checked the source evidence, the relevant input decisions and the selected findings for their actual coverage.
The [v3 decision](../../claims/Yin_C_G1022_v3.md#decision-critical-values-at-all-poles) was added during this review.
I verified that the preceding proof still matched the bytes examined initially and identified by [R3178](Yin_R_G3178_v1.md#finding) and [R3179](Yin_R_G3179_v1.md#finding).
I also compared the polynomial area calculation selected in [v1](../../claims/Yin_C_G1022_v1.md#decision-critical-values) with the corresponding passages of [R3152](Yin_R_G3152_v1.md#finding) and [R3153](Yin_R_G3153_v1.md#finding).
I checked the arguments needed here independently, including the passage to all boundary components in v5.

### Critical values and arithmetic at the poles

Write $c$ for the content of $W$ and $H=W/c$ as in v3.
The expression $W=A'S-A(B'/G)$ gives degree $h=a+\ell-1$, leading coefficient $n$ and $W(r)=-m_rA(r)S'(r)\ne0$ at every pole $r$.
Elsewhere in the finite plane $f'=GW/B^2$ gives multiplicity $d-1$ at a point of local degree $d$.
Infinity is a pole.

The determinant of multiplication modulo a monic polynomial gives the resultant even with repeated roots, since the successive products of linear factors form a triangular basis for multiplication by $X$.
In particular the unit determinants give integral inverses for $A$ modulo $B$ and $B$ modulo $A$.
Modulo each prime the primitive $H$ remains nonzero, and any common root with $A-YB$ over the algebraic closure of the rational function field would be algebraic over the constant field.
Transcendence of $Y$ would then force both reduced polynomials $A,B$ to vanish there, contrary to those inverses.
The determinant for $H$ is therefore primitive even when the degree of $H$ drops on reduction, and replacing $H$ by $W$ multiplies the determinant by $c^a$.
Reversing the resultant and taking the highest power of $Y$ gives
$$
 L=(n/c)^a\prod_{H(\xi)=0}|B(\xi)|=(n/c)^n|\operatorname{Res}(H,B)|.
$$
All $h$ factors survive, including coincident critical values.
Each lifted quadratic contributes $\rho(f(\xi))$ by reciprocity, with zero contribution at the double roots over $\pm2$.
Thus $\mu=\log L+\sum_\xi\rho(f(\xi))$ bounds every finite critical height and gives $\mu\ge\log 2$ if $L>1$.

For $L=1$ both integer factors force $c=n$ and $|\operatorname{Res}(H,B)|=1$.
For $n>1$ reduce $A'B-AB'=nGH$ in $(\mathbb Z/n\mathbb Z)[X]/(A)$ and in $(\mathbb Z/n\mathbb Z)[X]/(B)$.
The inverses give vanishing of $A'$ in the first and $B'$ in the second, coefficientwise by their degrees and monicity of the moduli.
This works for composite $n$, and divisibility for $n=1$ is automatic.
The leading coefficient of $B'$ gives $n\mid b$, monic division gives integral $U=B'/(nG)$, and $H(r)=-A(r)U(r)$ gives $|\operatorname{Res}(B,U)|=1$ by multiplication with weights $m_r$.

From $A=FB+R$ the quotient of $(A'-FB')/n$ by $B$ is $F'/n$ since $R'/n$ is zero or has degree below $b$.
This quotient is monic integral of degree $n-1$, including the constant case $n=1$.
The exponent $nm_r$ in $B^n$ captures the entire order $h_r-1$ of $F'$ at each $r$ in the gcd $K$.
Thus $V(r)\ne0$ and $N=\ell+\deg K\le b+n-1$.
Clearing denominators in the monic rational factors $K,V$ yields primitive factors whose product has content one, forcing both positive leading coefficients to be one.
The same reasoning applies to $G,S$.
Since $h_r\le n\le nm_r$, the monic polynomial $KS$ divides $B^n$ with integral quotient.

### Simultaneous inverse branches and the area identity

For $J(v)=v+v^{-1}$, the sum of distances from $J(v)$ to $\pm2$ is $2(|v|+|v|^{-1})$.
This gives continuity and properness of $\rho$, with a unique exterior quadratic root at positive height.
At $t=1/w=0$ the two rescaled equations in v3 have derivatives in the unknown equal to $n$ at the chosen root $1$ and $-m_r\kappa_r^{m_r-1}B_r(r)$ at $\kappa_r$, where $B_r=B/(X-r)^{m_r}$.
Both are nonzero since $\kappa_r^{m_r}=A(r)/B_r(r)\ne0$.
A small separating circle gives a strictly positive minimum modulus, so the perturbation for nearby parameters satisfies the strict disk comparison.
The integral of the variable times the logarithmic derivative, divided by $2\pi i$, then returns the unique enclosed root holomorphically by factorization and uniform separation on the circle.
This uses simplicity only of the chosen root at zero.

For $0<|t|<\exp(-\mu/e_p)$ the respective leading coefficients are $1$ and $t^a$.
A multiple root would give a critical value of height $e_p\log(1/|t|)>\mu$.
A finite chain of local branches along each radial segment thus continues the initial choice, and local uniqueness at the joins preserves the same chain for nearby endpoints.
This yields a holomorphic choice throughout the disk even if other roots escape at zero.

Take a common multiple $M$ of all $e_p$.
Over $J(u^M)$ with $|u|>\exp(\mu/M)$ the rotations $x_p(\zeta u^{M/e_p})$ for $\zeta^{e_p}=1$ separate near infinity by their leading terms.
A coincidence would persist locally by simplicity and hence throughout the connected exterior.
These $n+\sum_r m_r=a$ distinct entries exhaust the fiber.
Equality of two branch images forces equality of the exterior powers by uniqueness of the outer quadratic root, and the rotation list then forces the same pole and parameter.
The derivative $e_p w^{e_p-1}(1-w^{-2e_p})$ never vanishes there, so each branch is regular.

For $s>\mu$ the whole level of height $s$ is therefore covered once by the images of the circles $|w|=R_p$ under the branches in (5).
Divergence at the poles and infinity makes the closure of $\Omega_s$ compact and free of poles.
The smaller-radius side of each circle maps locally into $\Omega_s$ and stays on the left as the angle increases, giving clockwise orientation at the finite holes.
There is no extra factor $e_p$ in the boundary integral.

Writing $F=u+iv$, integration by parts on each closed curve reduces $(2i)^{-1}\int\overline F\,dF$ to $\int u\,dv$.
The right minus left endpoints of horizontal intervals and lower minus upper endpoints of vertical intervals give $\partial_x(uv_y)-\partial_y(uv_x)=|F'|^2$ after integration over the slices.
Each nonconstant analytic coordinate has only finitely many stationary points on its circle, so the argument includes the holes and all intervals outside finitely many exceptional levels.
This calculation allows a many-to-one $F$.
The Laurent series and their angular derivatives converge absolutely and uniformly on these circles.
Integration against the conjugate retains $j|b_{p,j}|^2R_p^{2j}$ after division by $2\pi i$.
At infinity $R(x_\infty)/B(x_\infty)=O(w^{-1})$ leaves just $w^n$ among positive powers.
At $r$ the nonzero linear term of $x_r-r$ in $w^{-1}$ gives the first term $a_rw^{-h_r}$ after the constant.
The area is nonnegative, so discarding the other negative modes gives exactly
$$
 \sum_r h_r|a_r|^2 e^{-2s h_r/m_r}\le n e^{2s}.
$$

### Cancellation and the constants for larger ratios

The coefficient of $(X-r)^{h_r-1}$ in $F'=nKV$ gives $h_ra_r=nV(r)\kappa_r^{h_r}\prod_{t\ne r}(r-t)^{h_t-1}$.
Substituting $U(r)=(m_r/n)\prod_{t\ne r}(r-t)$ yields
$$
 \frac{h_ra_r}{m_r}=\frac{V(r)}{U(r)}\kappa_r^{h_r}\prod_{t\ne r}(r-t)^{h_t}.
$$
After taking absolute values to the power $m_r$, the explicit product contributes $m_rh_t$ and the formula for $\kappa_r^{m_r}$ contributes $-h_rm_t$ to the exponent of $|r-t|$.
The reverse ordered pair has the opposite exponent for each distinct pair, even when both the orders and multiplicities vary.
The remaining $A$ factors give $|\operatorname{Res}(KS,A)|=1$ because this and the complementary absolute resultant are positive integers with product $|\operatorname{Res}(B,A)|^n=1$.
The $U$ factors give one with weights $m_r$.
Thus the product in (8) equals $|\operatorname{Res}(B,V)|\ge1$ since $V$ is integral and nonzero at every pole.

With $p_r=m_r/b$ and $y_r=(h_r/m_r)|a_r|^2e^{-2sh_r/m_r}>0$, the area bound controls $\sum_r p_ry_r$ by $ne^{2s}/b$.
Using (8) in the weighted logarithm gives
$$
 \log(ne^{2s}/b)\ \ge\ \sum_r p_r\log(m_r/h_r)
 +\frac{2}{b}\log|\operatorname{Res}(B,V)|-\frac{2sN}{b}
 \ \ge\ \log(b/N)-\frac{2sN}{b}.
$$
The second inequality uses $\sum_r p_r h_r/m_r=N/b$ and concavity of the logarithm.
Consequently $(4+2/k)s\ge 2s(1+N/b)\ge\log(b^2/(nN))\ge\log(k^2/(k+1))$ since $s>0$ and $N/b\le1+1/k$.
Only the scalar inequality passes to $s\downarrow\mu$.
For every integer $k\ge2$ the logarithm is at least $\log(4/3)$ and the divisor is at most five.

### The ratio one and the exceptional reduction

I checked the separate estimate from v3 at $b=n$.
On each branch divide $B(x_p)$ by $\eta_pw^{q_p}$, with $(\eta_\infty,q_\infty)=(1,b)$ and $(\eta_r,q_r)=(A(r),-m_r)$.
The quotient extends to a zero-free function of $1/w$ with value one at zero, so its normalized logarithm has a convergent series $\sum_{j\ge1}d_{p,j}w^{-j}$.
On the common domain $v=\log|B|$ is harmonic and $d\arg B=-v_y\,dx+v_x\,dy$ is single valued.
Integrating $v\,d\arg B$ over the oriented boundary gives the integral of $|B'/B|^2$ by the same slice argument.
Each real logarithmic mode enters the angular derivative of the argument with multiplier $-j$, giving $-\pi j|d_{p,j}|^2R_p^{-2j}$ on integration.
The constants satisfy $\sum_p q_p\log|\eta_p|=-\log|\operatorname{Res}(B,A)|=0$ and $\sum_p q_p^2/e_p=b^2/n+b=2n$.
After division by $\pi$ the sum of the positive coefficient costs in v3 (9) is therefore at most $4sn$.

If $E=A-B^2-1\ne0$, set $\alpha=\operatorname{lc}E$ and $j=2n-\deg E$.
Leading cancellation gives $1\le j\le2n$ and $E'/n$ integral gives $n\mid j\alpha$, also for constant $E$.
Hence $j|\alpha|^2\ge n$.
For $T=B(x_\infty(w))\sim w^n$ the identity $E(x_\infty)/T=(w^n-T)(1-w^{-n}/T)$ gives the first term $-\alpha w^{-j}$ in $\log(T/w^n)$.
Retaining this cost yields $ne^{-4s}\le j|\alpha|^2e^{-2js/n}\le4sn$.
Passing to the scalar limit gives $1-4\mu\le e^{-4\mu}\le4\mu$, so $\mu\ge1/8$.
Together with $\log(4/3)/5\le1/15<1/8<\log 2$ this covers the remaining nonexceptional cases.

For $A=B^2+1$ we have $b=n$ and $W/b=(B^2-1)U$.
The two conditions on $U$ are necessary by the preceding arithmetic.
Conversely they make $W/b$ monic integral with unit absolute resultant against $B$, and $A(r)=1$ gives the original unit resultant.
Thus $c=b=n$ and the leading coefficient formula gives $L=1$.
The two fibers $B=\pm1$ each contribute $b$ roots with multiplicity and lift to double roots at the respective signs.
Every root $\xi$ of $U$ contributes its own multiplicity even on those fibers.
The multiplication determinant gives monic integral $Q$ of degree $\ell-1$ with $|Q(0)|=1$.
All the $B(\xi)$ are nonzero and the sum of their logarithmic moduli vanishes.
The reciprocal pairs therefore contribute the sum of the absolute logarithms, twice the sum of their positive parts, giving $\mu=2m(Q)$.
For $\ell=1$ both $U$ and $Q$ are one.

### Tests, source evidence and limits

For $B=X^n(X-1)^n$ the values of $U=2X-1$ are $-1,1$ at the poles and $A=X^n B+1$ gives monic integral $W/n=X^{n-1}BS-U$ with unit absolute resultant against $B$.
Both $|\kappa_r|$ equal one, so $F=X^n$ gives costs $ne^{-2s}$ and $n^2e^{-2s/n}$, including $n=1$.
For $A=B^2+1$ the alternatives $w^{e_p}$ and $w^{-e_p}$ for $B(x_p)$ stay distinct on the connected exterior.
The leading behavior chooses the positive power at infinity and the negative power at every finite pole.
Thus $h_r=m_r$, $a_r=1$ and the inequality becomes $ne^{-2s}\le ne^{2s}$, with limiting equality for $B=X^n$.

I checked the cited editions, statements and hypotheses through the local source records in the bindings below.
JT26 supplies the resultant convention and Den09 supplies the natural logarithm and Haar probability normalization.
The root sum follows by applying the centered formula in Hay59 at radius one to $P,Q$, whose constant terms are nonzero, and combining the interior corrections with the logarithm of the constant term.
Boundary logarithms are integrable and contribute zero correction.
I accepted the recorded primitive product lemma over $\mathbb Z$ and the strict disk comparison for the polynomial perturbations above.
I found no missing source input at these interfaces.
I used the existing source inspections without reopening the original publications.

The uniform bound forces every sequence in this family with $0<\mu\to0$ eventually into (3), with $0<m(Q)\to0$.
Conversely any such sequence of denominators gives the required full lifts by taking $A=B^2+1$.
The existence of that sequence remains unresolved here.
The review concerns the whole lift with all multiplicities and implies no bound for an individual positive factor or representation of arbitrary small positive measures.
It makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v5 motivation](../../claims/Yin_C_G1022_v5.md#origin) | I checked how the polynomial part and its first nonconstant terms enter the argument at all poles. |
| [Finding](#finding) | [C1022 v5 statement](../../claims/Yin_C_G1022_v5.md#statement) | I checked the monic and resultant hypotheses, normalization, all bounds, exceptional identity and converse. |
| [Finding](#finding) | [C1022 v5 orders](../../claims/Yin_C_G1022_v5.md#orders) | I checked integral division, the gcd, residual nonvanishing, the bound for $N$ and the divisibility of $B^n$ by $KS$. |
| [Finding](#finding) | [C1022 v5 area](../../claims/Yin_C_G1022_v5.md#area) | I checked the full oriented boundary, polynomial Jacobian, signed Fourier weights and inequality (7) for all $s>\mu$. |
| [Finding](#finding) | [C1022 v5 product](../../claims/Yin_C_G1022_v5.md#product) | I checked the coefficient at each pole, the two ordered exponents per distance and all three resultant products. |
| [Finding](#finding) | [C1022 v5 bound](../../claims/Yin_C_G1022_v5.md#bound) | I checked both weighted logarithmic inequalities, the scalar limit and the constants in every degree range. |
| [Finding](#finding) | [C1022 v5 exception](../../claims/Yin_C_G1022_v5.md#exception) | I checked both directions of the arithmetic criterion and the measure identity with shared roots and empty products. |
| [Finding](#finding) | [C1022 v5 tests](../../claims/Yin_C_G1022_v5.md#checks) | I recomputed both finite pole terms and the exact exceptional branch values. |
| [Finding](#finding) | [C1022 v5 scope](../../claims/Yin_C_G1022_v5.md#scope) | I checked the two sequence implications and their restriction to full lifts. |
| [Finding](#finding) | [C1022 v3 statement](../../claims/Yin_C_G1022_v3.md#statement) | I matched the input family, definitions, leading coefficient formula, ratio bound and exceptional conditions. |
| [Finding](#finding) | [C1022 v3 elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked ramification, the multiplication determinant, primitivity, leading coefficient and critical heights. |
| [Finding](#finding) | [C1022 v3 denominator](../../claims/Yin_C_G1022_v3.md#denominator) | I checked derivative divisibility, the resultant of $U$ and the numerator construction used in the example. |
| [Finding](#finding) | [C1022 v3 branches](../../claims/Yin_C_G1022_v3.md#branches) | I checked both local equations, continuation, expansions, fiber exhaustion, disjointness and regularity. |
| [Finding](#finding) | [C1022 v3 area](../../claims/Yin_C_G1022_v3.md#area) | I checked the common domain and the logarithmic energy bound used when $b=n$. |
| [Finding](#finding) | [C1022 v3 coefficient](../../claims/Yin_C_G1022_v3.md#coefficient) | I verified the discrepancy, first logarithmic term and $1/8$ bound at $k=1$. |
| [Finding](#finding) | [C1022 v3 exception](../../claims/Yin_C_G1022_v3.md#exception) | I verified the full factorization, multiplicities and doubling of the logarithmic measure. |
| [Finding](#finding) | [C1022 v3 example](../../claims/Yin_C_G1022_v3.md#checks) | I checked the two-pole denominator and unit resultant test at $k=2$. |
| [Finding](#finding) | [C1022 v1 elimination](../../claims/Yin_C_G1022_v1.md#content) | I compared the monic quotient and reduction argument with its rational version in v3. |
| [Finding](#finding) | [C1022 v1 continuation](../../claims/Yin_C_G1022_v1.md#branch) | I checked the local continuation method extended in v3 to a selected simple root at each pole. |
| [Finding](#finding) | [C1022 v1 area](../../claims/Yin_C_G1022_v1.md#area) | I checked the normalization and slice argument of (8) as applied to the polynomial $F$ on the domain in v5. |
| [Finding](#finding) | [C1020 v4 contour calculation](../../claims/Yin_C_G1020_v4.md#motion) | I checked the integral for a single separated root used in v3. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I matched the arXiv v1 Section 2 convention for the leading power and all root multiplicities. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalization recorded for arXiv v1 Section 1, pages 1–2, including natural logarithms and Haar probability. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I verified the local deduction retaining the leading coefficient for the full polynomials $P,Q$. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) in Part I, Section 1.2, pages 3–4 of the TIFR electronic edition, including the boundary terms. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked Lemma III.6.11, pages 162–163, for the primitive integral multiples of the monic factors. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked Corollary 7.44, pages 83–84 of the May 2023 notes, for the disk, strict inequality and preserved multiplicity in v3. |
