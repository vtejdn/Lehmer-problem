---
author: Yin
---

# Polynomial weights at conjugate roots and under quadratic substitution

## Finding

At 2027-01-01T07:05 UTC I found no mathematical gap in the full statement and proof of [C1022 v7](../../claims/Yin_C_G1022_v7.md#statement), including the exact examples and the qualifications on their use.
The review covers the entire working file with SHA-256 `8C290933CB066338118F53CD696D84817B7E3992928CB24FC401ED99C09C4BEF`.
The two estimates are conditional on the specified arithmetic hypotheses on $B$, and the identity for conjugate pairs holds for every real monic $F$ of positive degree.
The existence of a uniform excess for all sufficiently small positive $\tau$ remains open here.
This finding concerns an intermediate claim and gives no Task verdict.

I worked for Sheng Yin as an isolated Codex reviewer in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical sections of C1022 v1, v3, v5, v6 and C345 v310 with assessment histories withheld.
I then checked the relevant source units, the fixed input decisions and the corresponding portions of the selected reviews.
I received no proof development discussion, author defense or earlier verdict on this candidate.
I checked the reasoning directly and recomputed the series and rational sum by finite coefficient arithmetic.

I checked the area and lift interfaces of [v5](../../claims/Yin_C_G1022_v5.md#decision-all-nonexceptional-pole-ratios) against [R3183](Yin_R_G3183_v1.md#finding) and [R3188](Yin_R_G3188_v1.md#finding), and the limiting comparison of [v6](../../claims/Yin_C_G1022_v6.md#decision-one-positive-exterior-power) against [R3196](Yin_R_G3196_v1.md#finding) and [R3197](Yin_R_G3197_v1.md#finding).
For [v3](../../claims/Yin_C_G1022_v3.md#decision-critical-values-at-all-poles) I checked the branch and orientation coverage in [R3178](Yin_R_G3178_v1.md#finding) and [R3179](Yin_R_G3179_v1.md#finding).
For [v1](../../claims/Yin_C_G1022_v1.md#decision-critical-values) I checked the differential substitution in [R3152](Yin_R_G3152_v1.md#finding) and [R3153](Yin_R_G3153_v1.md#finding).
For [C345 v310](../../claims/Yin_C_G0345_v310.md#decision-ambient-exterior-growth-reviewed) I checked the real unit product in [R562 v310](Yin_R_G0562_v310.md#ambient-exterior-growth-review).
These comparisons cover only the cited uses of the earlier work.

### Normalization and earlier tests

I found the local source evidence adequate for the uses below.
I checked the statements, conventions and applications in the cited units without reopening the original publications or independently auditing their proofs.
Den09 supplies natural logarithms and Haar probability on the circle.
After dividing out all powers of $z$ at zero, Hay59 (1.2) applies with radius one and nonzero center value.
Each interior zero contributes $-\log|\alpha|$ to the mean minus the central log modulus, canceling its term in the central value.
The boundary singularities are integrable and contribute zero to the correction.
This gives the stated total measure including $\log|c|$, with the empty sum for a constant.
The Hay59 unit resolves the electronic display issue by the centered formula and boundary argument.

At a root of order $m_r$, the derivative has order $m_r-1$ since $m_r L_r(r)\ne0$.
Consequently $U_F$ is monic, has no root in common with $F$ and retains the full multiplicities of the remaining zeros of $F'$.
The JT26 convention gives the indicated product for $Q_F$ even when values coincide.
For $B$ as in (1), the symmetric coefficients of that product are integral polynomials in the coefficients of $B$ and the elementary symmetric functions of the roots of $U_B$.
Reversing the resultant changes at most its sign, so $|Q_B(0)|=1$.
For $U_B=1$ the product is one and both logarithmic sums are zero.
In the full lift in v5 the factors over $1$ and $-1$ cost zero, and each remaining reciprocal pair contributes $\bigl|\log|B(\xi)|\bigr|$ with its multiplicity.
The unit product balances the two signs, giving $\sigma_B=2\tau$ and the stated interpretation of the cost.

In v6 the hypotheses include $\tau<(\log 2)/4$, a monic test of degree $k\ge b$, an integral derivative after division by $k$ and only $w^k$ at positive indices.
For a fixed denominator the common power description gives a single finite exponent $-km_r/b$ at each $r$ with coefficient of modulus one.
Equal degrees combine up to constants and distinct degrees remain orthogonal on each circle.
Thus each surviving degree contributes its squared coefficient times $k(e^{2sk/b}-e^{-2sk/b})$.
The limiting equality mentioned in the introduction is possible at $\tau=0$ as $s\downarrow0$, for instance for $B=X^b$ and $H=X^k$.
At fixed $\tau>0$ the limit as $s\downarrow2\tau$ is strictly positive for every nonconstant combination.
The new estimates use neither the smallness restriction nor the common power conclusion.

### Inverse branches and boundary integrals

For the branch at infinity the polynomial at $t=0$ is $V^d-1$, with derivative $d$ at one.
For a finite pole the derivative there at the chosen root is $m_r/\kappa_r$.
The possible drop in degree at zero causes no difficulty for this simple root.
For $t\ne0$ the changes of variable are invertible and the leading coefficients in $V$ are $1$ and $t^{d-m_r}$ respectively.
The target values have moduli above $e^{\sigma_F}$ or strictly between zero and $e^{-\sigma_F}$, excluding every critical value.
The small circle comparison satisfies the strict boundary inequality of Sha23 by uniform continuity and the positive minimum on the circle.
It counts one root with multiplicity, and the contour integral gives that root holomorphically by factorization and uniform separation from zero on the contour.
After the initial germ, finitely many neighborhoods with separated roots cover the remainder of each radial segment.
Subdividing inside those neighborhoods leaves the same local branches matched on open overlaps for nearby endpoints, so radial continuation is holomorphic throughout the disk.

The exterior rotations have distinct leading terms.
In the small fibers the common multiple $N$ puts all finite branches over $u^{-N}$, and different entries have different limits or different coefficients of $u^{-N/m_r}$ at the same root.
A coincidence is both open by simplicity and closed by continuity on the connected parameter domain.
Thus each list exhausts its fiber in $d$ distinct entries.
Equality of images forces equality of the target values, so the lists also prove injectivity and disjointness, with the two ranges of moduli separated.
Differentiating (4) gives nonzero branch derivatives.
These checks cover $d=1$, a single repeated root and $\sigma_F=0$.

For $s>\sigma_F$ the two levels account for the full boundary of the bounded region.
On every parametrizing circle a small inward displacement puts the target modulus strictly between the levels.
Local holomorphic coordinates preserve the left side, giving the required orientation also on the inner components.
For $H=u+iv$ the closed boundary integral of $\overline H\,dH/(2i)$ equals that of $u\,dv$ by integration by parts.
Right minus left and lower minus upper endpoints give $\partial_x(uv_y)-\partial_y(uv_x)=|H'|^2$ on integration over the slices.
The coordinate functions on the regular analytic Jordan curves are nonconstant, so only finitely many critical levels in either direction need exclusion.
The calculation includes every interval of each regular slice and imposes no injectivity condition on $H$.
Absolute uniform convergence of the Laurent series and differentiated series on these circles leaves precisely $l|c_{p,l}|^2e^{2sl/e_p}$ after division by $2\pi i$ and angular integration.

The differential of $H(\psi_F(w))$ has zero residue, hence $p_{-d}=0$, and its positive primitive modes have $l=d+j$ and coefficient $dp_j/(d+j)$ for $-d<j<d$.
At a finite pole the derivative starts with $-m_rP(r)w^{-m_r-1}$, allowing a zero coefficient.
The retained term in (5) there is $-m_r|P(r)|^2e^{-2s}$.
All omitted terms are nonpositive, giving (6) with the indicated sign.
Multiplication by $e^{2s}/d$ changes the exponent to $2s(2+j/d)<6s$ and the coefficient factor to $1/(1+j/d)$.
Taking the limit in this finite inequality proves (7) without integrating on a critical level.
The leading term of any nonzero $P$ survives in the retained range, so $R_F(P)>0$.
Both forms vanish for $P=0$.

### Quadratic substitution and conjugate pairs

The first estimate follows from $6\sigma_B=12\tau$.
Since $B(a)\ne0$, each root of $B$ has two distinct unramified preimages of unchanged multiplicity.
This gives $G_{B_a}=G_B(X^2+a)$ and differentiation divided by $2bG_{B_a}$ gives $XU_B(X^2+a)$.
If $U_B$ vanishes at $a$ to order $h$, the new order at zero is $2h+1$, also covering $h=0$.
Every other critical point counted by $U_B$ contributes twice, so (8) holds with coincident values counted.
The extra factor has measure zero and zero absolute logarithm because $|B(a)|=1$.
Thus $m(Q_{B_a})=2\tau$ and $6\sigma_{B_a}=24\tau$ for complex centers as well.
For $XV(X^2)$ both preimages contribute $|r-a|\,|V(r-a)|^2$ before multiplicity weighting and normalization.
Uniqueness of the normalized germ makes the inverse odd for the even polynomial $B_a$, which explains the odd indices.

For real $F$, uniqueness gives $\overline{\psi_F(\bar w)}=\psi_F(w)$, so $P^*(\psi_F(w))$ has coefficients $\bar p_j$.
Near infinity $W/X\to1$ selects the inverse of $\psi_F$ since the intervening $d$th root of unity tends to one.
In a differential every Laurent monomial except $w^{-1}\,dw$ has a Laurent primitive, and $W'/W$ has coefficient one at $X^{-1}$.
The negative tail below order $-1$ cannot reach that coefficient.
Applied to $(PP^*)(\psi_F(w))\,dw/w$, this change of variable gives (9) since $W'/W=F'/(dF)=\sum_r m_r/(d(X-r))$ and $[X^{-1}]\bigl(A(X)/(X-r)\bigr)=A(r)$ for a polynomial $A$.
The two upper cutoffs at $d-1$ leave only the constant term and the paired indices in (9).
The two roots in a conjugate pair have equal multiplicity, so subtracting their entries of (9) from the corresponding terms of $M_F$ gives $m_r|P(r)-P(\bar r)|^2/d$.
The real roots cancel.
For $x=j/d$, expanding the first square divided by $1+x$ gives the cross term $-2\operatorname{Re}(p_j\bar p_{-j})$ and coefficient $1+x$ on $|p_{-j}|^2$.
The remaining coefficient is $1/(1-x)-(1+x)=x^2/(1-x)$.
Each summand in $E_F$ vanishes exactly when both coefficients vanish because $0<x<1$.
This proves (2), strictness for nonconstant weights on real roots by the highest positive coefficient, and equality for constants, including the entire degree-one case.

### Real critical values and powers

When all roots of $B$ are real, the imaginary part of $B'(z)/B(z)$ is $-\operatorname{Im}(z)\sum_r m_r/|z-r|^2$ off the real axis.
It never vanishes there, so all zeros of $U_B$ are real and their images under $B$ are real.
For positive $\tau$, removing every factor at $1$ and $-1$ leaves a nonconstant monic integral $J$ with unit constant term and unchanged measure.
For each remaining real root $\beta$ the factor $|\beta^2-1|$ equals $|\beta|\cdot\bigl||\beta|-|\beta|^{-1}\bigr|$.
The product of the first factors is one and $|J(1)J(-1)|$ is a positive integer, so at least one $v=\max(|\beta|,|\beta|^{-1})$ satisfies $v-v^{-1}\ge1$.
Solving this inequality gives $v\ge\varphi$.
Both signs of the logarithms have total magnitude $\tau$, whence $\log v\le\tau$ whichever sign occurs at this root.
This proof works for real roots of $Q$ alone and uses the product from C345 v310 without any abelian extension hypothesis.

For the comparison, each such $\beta$ is a unit with all conjugates real since its minimal polynomial divides $J$.
Over $\mathbb Q(\beta)$ the linear polynomial $z-\beta$ has nonzero constant coefficient, $|\beta|\ne1$ and conjugate reciprocal not proportional to itself.
In the corrected first case of Sch73 Theorem 2 both ideal norms are one.
The bound gives $h(\beta)\ge(\log\varphi)/2$, hence at least $[\mathbb Q(\beta):\mathbb Q](\log\varphi)/2$ in total logarithmic measure for that factor.
The degree is at least two because the only rational algebraic units are $\pm1$.
This comparison strengthens the dependence on degree and is independent of the product argument.

Raising $B$ to $q$ increases each order to $qm_r$, giving $G_{B^q}=B^{q-1}G_B$ and $U_{B^q}=U_B$ after derivative normalization.
The root product raises the absolute resultant to the $q$th power and scales the positive logarithms by $q$, even when powered values merge.
The same normalized inverse germ works with the new cutoff and weights at degree $qb$.
For $X^b-1$ we have $U_B=X^{b-1}$ and $Q=(T+1)^{b-1}$, with the empty product for $b=1$.
Root averaging kills each off-diagonal term since $0<|h-k|<b$ there.
For $0<h<b$ the only retained exponents are $h,h-b$, with coefficients $1,h/b$ for the monomial, and the next exponent is below $-b$.
Distinct indices do not overlap.
With $x=h/b$ the difference is $1/(1+x)+x-1=x^2/(1+x)$, giving (10) and $1/(b(b+1))$ for $X$ when $b\ge2$.
The power formula and (1) exclude strict excess for all the stated powers at zero measure.

### Exact examples and scope

Multiplication gives $D=X^4-4X^2-4X-1$ with roots $-1,-1,1\pm\sqrt2$ and $D'=4(X+1)(X^2-X-1)$.
Thus $G_D=X+1$ and $U_D=X^2-X-1$.
At its roots $\xi$, the relations $\xi+1=\xi^2$ and $\xi^2-2\xi-1=-\xi$ give $D(\xi)=-\xi^5=-(5\xi+3)$.
The critical values sum to $-11$ and have product $-1$ since $\xi=\varphi,-1/\varphi$.
This verifies $Q_D=T^2+11T-1$, the unit resultant and $m(Q_D)=5\log\varphi$.
The power identities and real-rooted case of (2) give the full first row of (3) for all $q$, with degree cutoff $4q$.

For $D(X^2)$ the center is admissible since $D(0)=-1$.
The double root contributes $2\cdot9/4$ since $V(-1)=-3$.
For $y_\pm=1\pm\sqrt2$ the relation $y^2=2y+1$ gives $V(y)=y-4$ and $yV(y)^2=5y-6$.
Taking the difference of these last values to account for the opposite signs and dividing by four gives $5/\sqrt2$.

I obtained (11) by dividing the equation for $F_1$ by $w^8$ and the weight by $w^7$.
The indices are $7-2k$, so exactly $0\le k\le7$ enter the calculation before zero coefficients are removed.
I recomputed each $[t^k]v$ for $1\le k\le7$ by setting that coefficient to zero, subtracting the coefficient of $v^8$ from that of the right side and dividing by eight.
For $u=v-1$ I obtained the coefficients $(4,4,2,-2,-7,-10)/8$ in degrees two through seven and zero in degree one.
Convolution modulo $t^8$ gives $u^2=(t^4+2t^5+2t^6)/4$, $u^3=(t^6+3t^7)/8$ and $u^4=0$.
Both sides of the first equation give $(1,0,4,4,9,12,14,11)$ in ascending order.
The second gives $(8,0,-4,-20,8,-2,-2,-1)/8$.
Multiplying the squared coefficients by $8/(15-2k)$ and then by $27720$ gives
$$
(14784,0,5040,154000,31680,2772,4620,3465).
$$
Their sum is $216361$, so the two values are $M_{F_1}(P_1)=9/2+5/\sqrt2$ and $R_{F_1}(P_1)=216361/27720$.
The inequality $10\cdot216361<79\cdot27720$ gives $R_{F_1}(P_1)<79/10$.
Since $50>49$ gives $5/\sqrt2>7/2$, the numerator exceeds eight and the ratio exceeds $80/79>101/100$.

All roots of $D$ and $U_D$ are nonzero, so substitution by $X^{2n}$ produces $2n$ distinct preimages per root with its original order.
The normalized derivative after removing the gcd is $X^{2n-1}U_D(X^{2n})$.
The new zero contributes $2n-1$ copies of the value $-1$, yielding $(T+1)^{2n-1}Q_D^{2n}$ with unit constant term and measure $10n\log\varphi$.
The integer coefficients and degree bound $7n<8n$ hold for every $n\ge1$.
For $F_n=F_1(X^n)$ the $n$ equal weight values per root cancel the additional normalization in $M$.
Scaling $Y$ by $w^n$ in $F_1(Y)=w^{8n}$ gives a simple limiting root at one, so $\psi_{F_n}(w)^n=\psi_{F_1}(w^n)$.
Every Laurent index is multiplied by $n$ while the normalized index and both strict cutoffs correspond exactly, preserving $R$.

Taking logarithms of (1) with a ratio at least $1+\delta$ yields the bounds on $\tau$ with divisors $12$ and $24$ respectively.
The area estimate and (8) hold at complex centers, and I apply (2) to $B_a$ only when its coefficients are real.
The first family precludes an excess for all the original weights despite positive measure, and the second preserves an excess while its measures grow.
A uniform gap for the full exceptional family and a representation of arbitrarily small positive measures by this family remain unresolved here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1022_v7.md#origin) | I checked the interpretation of the critical lift and the limiting equality for the earlier tests. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v7.md#statement) | I checked the hypotheses, multiplicity conventions, two forms, degree restrictions and conclusions (1) through (3). |
| [Finding](#finding) | [Branches](../../claims/Yin_C_G1022_v7.md#branches) | I checked simple roots, holomorphic continuation, rotated fibers, injectivity, disjointness and regularity for complex coefficients. |
| [Finding](#finding) | [Area](../../claims/Yin_C_G1022_v7.md#area) | I checked all boundary components, orientations, signed coefficients, discarded terms, the exponent six and the finite limit in (5) through (7). |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G1022_v7.md#centers) | I checked the ramification at zero, repeated values in (8), both constants in (1) and the odd tests for arbitrary allowed centers. |
| [Finding](#finding) | [Conjugate pairs](../../claims/Yin_C_G1022_v7.md#pairs) | I checked the residue, multiplicity weights, complex cross terms, positive squares and equality cases in (2) and (9). |
| [Finding](#finding) | [Real roots](../../claims/Yin_C_G1022_v7.md#real) | I checked the critical points, unit product, logarithmic balance and comparison for totally real units. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1022_v7.md#powers) | I checked the normalized derivative and inverse, the measure scaling, the zero boundary and every coefficient in (10). |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G1022_v7.md#quartic) | I checked the factorization, critical values, resultant, exact measure and obstruction for every positive power. |
| [Finding](#finding) | [Quadratic example](../../claims/Yin_C_G1022_v7.md#quadratic) | I checked the radical sum, both expansions in (11), the exact rational sum and both strict ratio bounds. |
| [Finding](#finding) | [Unbounded degrees](../../claims/Yin_C_G1022_v7.md#degrees) | I checked all preimage orders, the new critical point, the scaled germ and the unchanged forms for every positive integer $n$. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1022_v7.md#scope) | I checked both conditional lower bounds and the limits of the two families for the uniform gap question. |
| [Finding](#finding) | [C1022 v1](../../claims/Yin_C_G1022_v1.md#change) | I checked preservation of the coefficient of order minus one under the normalized change of variable. |
| [Finding](#finding) | [C1022 v3 branches](../../claims/Yin_C_G1022_v3.md#branches) | I checked how radial continuation and simultaneous fiber counting apply separately to the two target ranges in (4). |
| [Finding](#finding) | [C1022 v3 orientation](../../claims/Yin_C_G1022_v3.md#area) | I checked the orientation from the side of smaller parameter modulus on all components. |
| [Finding](#finding) | [C1022 v5 area](../../claims/Yin_C_G1022_v5.md#area) | I checked the polynomial slice argument and the signed angular sum in v5 (6) for the primitive used here. |
| [Finding](#finding) | [C1022 v5 exception](../../claims/Yin_C_G1022_v5.md#exception) | I checked the unit constant term, repeated critical values and twice the total logarithmic measure in the full lift. |
| [Finding](#finding) | [C1022 v6 hypotheses](../../claims/Yin_C_G1022_v6.md#statement) | I checked the degree, derivative, single positive power and small measure restrictions in the comparison. |
| [Finding](#finding) | [C1022 v6 equality](../../claims/Yin_C_G1022_v6.md#equality) | I checked the finite combinations and the precise zero level at which limiting equality is possible. |
| [Finding](#finding) | [C345 v310](../../claims/Yin_C_G0345_v310.md#abelian) | I checked the product for real units and its use here without a field restriction on the splitting field. |
| [Finding](#finding) | [Den09 conventions](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in section 1 of the first arXiv version. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction from Jensen’s formula with the leading coefficient and all root locations. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, section 1.2, pages 3–4, formula (1.2), the center hypothesis and the treatment of boundary zeros. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the normalization implicit in section 2 of the first arXiv version for the monic resultant product. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict circle comparison and multiplicity count of Corollary 7.44 on pages 83–84 of the notes of 14 May 2023. |
| [Finding](#finding) | [Sch73 corrected theorem](../literature/Sch73/Yin_U001.md#theorem-2) | I checked the first case of Theorem 2 on page 386 and the correction on page 331 of the 1975 addendum. |
| [Finding](#finding) | [Sch73 comparison](../literature/Sch73/Yin_U001.md#linear-height) | I checked the linear specialization and conversion of absolute height to total logarithmic measure for a totally real unit. |
