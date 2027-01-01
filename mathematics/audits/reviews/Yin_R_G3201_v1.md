---
author: Yin
---

# Independent review of polynomial weights and quadratic substitution in C1022 v7

## Finding

I found no mathematical gap in (1)–(3) or in the stated implications and limitations of the full [working candidate](../../claims/Yin_C_G1022_v7.md#statement).
I reached this finding at 2027-01-01T07:05 UTC as a separately delegated agent for Sheng Yin in a fresh context, with no role in developing the proof.
The reviewed file was `mathematics/claims/Yin_C_G1022_v7.md` with whole-file SHA-256 `8C290933CB066338118F53CD696D84817B7E3992928CB24FC401ED99C09C4BEF`.
I first examined the candidate and the cited mathematical arguments with assessment histories withheld, including an independent calculation of the coefficients.
After forming my initial findings I checked the relevant fixed input decisions and the cited source units.
I received no proof-development discussion or defense and used no earlier review verdict to establish the candidate.
This finding covers the intermediate claim only.

### Inputs and scope of the comparison

I accept the Haar normalization of Den09 and the centered Jensen formula in Hay59 at the passages recorded below.
Removing the power of the variable at zero leaves the boundary modulus unchanged and gives a nonzero center value.
Adding the interior corrections to its logarithm cancels precisely the negative root logarithms, retains the logarithm of the absolute leading coefficient and permits logarithmically integrable zeros on the circle.
This also gives the constant case.
The JT26 convention evaluates the second polynomial at all roots of a monic first polynomial with multiplicities, so reversing the order preserves the absolute resultant.
Dividing $F'/d$ by the monic gcd removes exactly the orders $m_r-1$ at the roots of $F$.
The remaining polynomial $U_F$ is monic, and its degree is the number of distinct roots minus one.
A single distinct root gives $U_F=Q_F=1$.

For $A=B^2+1$ we have $A(r)=1$ at every root of $B$, and the two assumptions on $U_B$ are precisely the converse hypotheses of v5 (3).
The full lift there has cost $2\tau$.
The contextual tests in v6 require $\tau<(\log 2)/4$, integral normalized derivative and a single positive exterior power.
After equal degrees are combined, distinct degrees give distinct powers also at each finite pole, since their indices are $-dm_r/b$ for test degree $d$.
The resulting differences in v6 vanish as $s$ decreases to zero when $\tau=0$.
For positive $\tau$ that calculation requires $s>2\tau$.
The argument in v7 works for arbitrary $\tau$ under its own arithmetic hypotheses.

### Complex branches and area

At $t=0$ the two derivatives in $V$ at the chosen roots are $d$ and $m_r\kappa_r^{m_r-1}L_r(r)$, both nonzero.
I accept the disk comparison of Sha23 here because the two polynomials in $V$ are entire and the perturbation on the isolating circle is strictly smaller than the minimum modulus there.
The contour integral gives the unique enclosed root with multiplicity one, holomorphically in $t$, even if the degree drops at zero.
Away from zero the degree is fixed and the target has modulus strictly above $e^{\sigma_F}$ or strictly below $e^{-\sigma_F}$ and positive.
All roots are then simple.
A finite chain of separated root neighborhoods along each radial segment still works for nearby endpoints by compactness of the subdivided segments and uniqueness at the joins.
This verifies single-valued holomorphy on the disk.

For a fixed outer value the $d$ rotations have distinct leading terms.
For an inner value the common multiple parametrization gives $\sum_r m_r=d$ entries distinguished by their limits and their nonzero first corrections.
A coincidence in either list would be open by simplicity and closed by continuity on its connected parameter domain.
Thus each list exhausts its fiber without repetition, which gives injectivity within a branch and disjointness between branches.
The inner and outer values lie in disjoint modulus ranges, including when $\sigma_F=0$.
Differentiating (4) gives nonzero derivatives on the branch domains.

For $s>\sigma_F$ both boundary levels are regular and exhausted by the indicated circles.
The smaller-radius side maps locally inside $\Omega_s$ on every component, so the positive orientation includes clockwise inner curves.
The slice calculation of v5 (6) applies to these bounded regions and the polynomial $H$ because the boundary curves are simple and real analytic with nonconstant coordinates.
It gives the Jacobian $|H'|^2$ with the factor $1/\pi$ in (5).
Absolute uniform convergence on each circle permits differentiated Laurent series and angular integration, which gives the signed multiplier $l$.

The missing residue of the exterior derivative gives $p_{-d}=0$.
For $l=d+j>0$ the area coefficient is $l|c_{\infty,l}|^2=d^2|p_j|^2/(d+j)$.
At $r$ integration of $-m_r w^{-m_r-1}(P(r)+O(w^{-1}))$ gives exactly $P(r)$ at index $-m_r$, including when it vanishes.
The retained finite contribution is therefore $-e^{-2s}\sum_r m_r|P(r)|^2$.
All omitted terms have nonpositive sign.
Multiplication of (6) by $e^{2s}/d$ leaves the factor $\exp(2s(2+j/d))\le e^{6s}$ in each term of $R_F$.
Only a finite inequality passes to $s\downarrow\sigma_F$, so no regularity or convergence at a critical level is required.

### The two exponents and the center

For $B$ the monic integral resultant $Q$ has absolute constant term one, so the positive and negative logarithms balance and $\sigma_B=2\tau$.
Since $B(a)\ne0$, every root of $B$ has two unramified preimages with unchanged multiplicity.
This gives the gcd in (8), and dividing the differentiated composition by $2bG_{B_a}$ gives $XU_B(X^2+a)$.
If $U_B$ has order $h$ at $a$, the order at zero is $2h+1$, including $h=0$.
All other critical points counted by $U_B$ lift twice.
Consequently $Q_{B_a}=(T-B(a))Q^2$ even for coincident values.
The extra factor has zero logarithmic cost, giving $m(Q_{B_a})=2\tau$ and $\sigma_{B_a}=4\tau$.
Substitution in (7) gives both exponents in (1) for every admissible center, without using reality or integrality of the new coefficients.
For the odd test, each square root of $r-a$ has squared modulus $|r-a|$, and uniqueness at infinity makes the inverse odd.
These facts give the stated average and the restriction to odd indices.

### Real coefficients and boundary cases

For real $F$, conjugation preserves the normalized branch and pairs the coefficients of $P$ with those of $P^*$ by complex conjugation.
The substitution in (9) preserves the residue coefficient because every monomial differential except $dw/w$ is exact and $W'/W$ has leading term $1/X$.
The upper degree bound leaves just the opposite indices in the stated range.
Using $W'/W=F'/(dF)$ and extracting the coefficient from each simple fraction gives the multiplicity-weighted cross term in (9).
Subtracting it from $M_F$ cancels real roots and leaves one squared difference per pair, even for complex $P$.
In $R_F$ the coefficient left after completing the square is $1/(1-x)-(1+x)=x^2/(1-x)>0$ for $0<x<1$.
This proves (2) and forces every positive coefficient to vanish in the real-root equality case.
The highest power of any nonconstant $P$ survives substitution, and all constants, including zero, give equality.
Degree one admits only constants.

For real-rooted $B$ the imaginary part of $B'/B$ excludes nonreal critical points.
If $\tau>0$, removing the factors at $\pm1$ leaves a nonconstant integral monic $J$ with absolute constant term one.
The nonzero integer $|J(1)J(-1)|$ is the product of the factors $v-v^{-1}$ in the candidate because the roots are real and their absolute product is one.
Some $v$ is at least $\varphi$, and the logarithms on each side of the circle have absolute sum $\tau$, so $\tau\ge\log v$.
This proves the alternative also when only $Q$ is real-rooted.
The unit product in C345 and the corrected Sch73 height estimate are comparisons.
For a totally real unit $\beta\ne\pm1$ the linear polynomial has $|\beta|\ne1$, as required by the cited first case.
I checked the cited local source evidence at these interfaces and did not re-audit the original source proofs.

Multiplying multiplicities by $q$ gives $G_{B^q}=B^{q-1}G_B$, leaves $U_B$ unchanged and raises every critical value to its $q$th power.
The absolute resultant remains one and the measure scales by $q$.
The normalized inverse stays fixed while the index window uses $qb$.
For $X^b-1$, orthogonality on the roots of unity gives the stated mean.
For $x=h/b$ in $(0,1)$ the only retained indices are $h,h-b$ with coefficients $1,x$ for that monomial.
Their excess in $R_B-M_B$ is $1/(1+x)+x-1=x^2/(1+x)$, giving (10) and $1/(b(b+1))$ for $P=X$ when $b\ge2$.
For $b=1$ the sum is empty, and for every power the zero measure case of (1) excludes strict excess.

### Strict excess and its extent

Expansion gives $D=X^4-4X^2-4X-1$ and $D'/4=(X+1)(X^2-X-1)$.
Only $-1$ is repeated, and the two other roots $1\pm\sqrt2$ are real.
At a root $\xi$ of $U_D$, the two factors of $D$ give $-\xi^5=-(5\xi+3)$.
The critical values have sum $-11$ and product $-1$, giving $Q_D=T^2+11T-1$, unit absolute resultant and measure $5\log\varphi$.
The power and equality checks above apply for every $q\ge1$.

For $F_1$ the double root of $D$ contributes $2|V(-1)|^2/4=9/2$ since $V(-1)=-3$.
At $y_\pm=1\pm\sqrt2$, reduction modulo $Y^2-2Y-1$ gives $V(y)=y-4$ and $yV(y)^2=5y-6$.
The opposite signs of $y_\pm$ turn their contribution into $5(y_+-y_-)/4=5/\sqrt2$.

I recomputed (11) in exact rational arithmetic through degree seven in $t$.
The coefficient of $t^7$ in $u^2$ cancels, $u^3=(t^6+3t^7)/8$ and $u^4=0$ modulo $t^8$.
Both sides of the equation for $v$ give the coefficient list $(1,0,4,4,9,12,14,11)$, with successive unknowns determined by the multiplier eight.
As a separate check, changing variables in $P_1(\psi_{F_1}(w))w^{-j-1}\,dw$ and taking the residue of the derivative of $P_1 W^{-j}$ gives, for $j=7-2k$ and $0\le k\le7$,
$$
p_j=\frac1j[t^k](7-12t^2-6t^3)(1-4t^2-4t^3-t^4)^{-j/8}.
$$
Here $W=F_1^{1/8}$ near infinity, and the derivative has zero residue.
The binomial expansion needs at most the cubic term because the perturbation begins in degree two.
Both computations give $(1,0,-1/2,-5/2,1,-1/4,-1/4,-1/8)$, including the zero coefficient at index $5$.
Even indices vanish by oddness, and the next possible index is $-9$.
The weighted sum is
$$
\frac8{15}+\frac2{11}+\frac{50}9+\frac87+\frac1{10}+\frac16+\frac18
=\frac{216361}{27720}=\frac{79}{10}-\frac{2627}{27720}.
$$
Since $25/2>49/4$, the mean exceeds eight and the ratio exceeds $80/79>101/100$.

All roots of $D$ and $U_D$ are nonzero.
The $2n$ preimages of each retain their multiplicities, and $F_n'$ has an additional zero of order $2n-1$ at the origin where $F_n(0)=-1$.
This gives integral $U_{F_n}$ and $Q_{F_n}=(T+1)^{2n-1}Q_D^{2n}$, with unit absolute constant term and measure $10n\log\varphi$.
In the comparison to $F_1$ the $n$ copies cancel against the degree in $M$, while uniqueness of the scaled root tending to one gives $\psi_{F_n}(w)^n=\psi_{F_1}(w^n)$.
The indices and degree scale together, preserving the strict window and the denominators of $R$, with $7n<8n$ throughout.

For nonzero $P$ its leading term ensures $R_F(P)>0$.
Taking logarithms of (1) gives the conditional bounds $\log(1+\delta)/12$ and $\log(1+\delta)/24$ for $\tau$ in the two cases.
The area estimate and (8) suffice for complex centers, and (2) requires real coefficients of $F$ while allowing complex $P$.
The first family precludes a general inference of strict excess on the original branches from positivity alone.
The second family has increasing measure and leaves uniform excess for small positive measures unresolved.
The argument supplies no representation of general small measures and yields no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Setting](../../claims/Yin_C_G1022_v7.md#origin) | I checked the cost of the exceptional composition and the scope of the earlier tests. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v7.md#statement) | I checked all hypotheses, degree ranges, normalizations and conclusions of (1)–(3). |
| [Finding](#finding) | [Inverse branches](../../claims/Yin_C_G1022_v7.md#branches) | I checked continuation, complete fibers, injectivity, separation and regularity for complex coefficients. |
| [Finding](#finding) | [Area](../../claims/Yin_C_G1022_v7.md#area) | I checked orientations, the signed area identity, coefficient extraction and the finite limiting estimate. |
| [Finding](#finding) | [Centers](../../claims/Yin_C_G1022_v7.md#centers) | I checked both exponents, critical multiplicities, collisions and the odd test at every allowed center. |
| [Finding](#finding) | [Conjugate pairs](../../claims/Yin_C_G1022_v7.md#pairs) | I checked (9), pair multiplicities, the square completion and equality for complex weights. |
| [Finding](#finding) | [Real roots](../../claims/Yin_C_G1022_v7.md#real) | I checked the reality implication and the lower bound after removing the factors at $\pm1$. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G1022_v7.md#powers) | I checked the power law, the unchanged inverse and the zero measure examples including (10). |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G1022_v7.md#quartic) | I checked the factorization, critical values, resultant and absence of excess for all powers. |
| [Finding](#finding) | [Odd weight](../../claims/Yin_C_G1022_v7.md#quadratic) | I checked the finite mean, both series in (11), the exact weighted sum and the strict ratio. |
| [Finding](#finding) | [Degree growth](../../claims/Yin_C_G1022_v7.md#degrees) | I checked the arithmetic hypotheses, measure and preservation of both forms for every $n\ge1$. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1022_v7.md#scope) | I checked both conditional lower bounds and the limits of the two examples. |
| [Finding](#finding) | [C1022 v5 (3)](../../claims/Yin_C_G1022_v5.md#statement) | I matched both arithmetic hypotheses to the converse for the exceptional composition. |
| [Finding](#finding) | [C1022 v5 critical values](../../claims/Yin_C_G1022_v5.md#exception) | I checked the monic integral product, its unit constant term in absolute value and the log balance. |
| [Finding](#finding) | [C1022 v6 tests](../../claims/Yin_C_G1022_v6.md#statement) | I checked the restrictions on the earlier tests for the introductory comparison. |
| [Finding](#finding) | [C1022 v6 combinations](../../claims/Yin_C_G1022_v6.md#equality) | I checked the distinct indices and the parameter range for the limiting equality. |
| [Finding](#finding) | [C1022 v3 continuation](../../claims/Yin_C_G1022_v3.md#branches) | I checked the use of simple local roots and the common parameter for pole orders in the adapted construction. |
| [Finding](#finding) | [C1022 v3 orientation](../../claims/Yin_C_G1022_v3.md#area) | I checked the side giving positive orientation on each level curve. |
| [Finding](#finding) | [C1022 v5 (6)](../../claims/Yin_C_G1022_v5.md#area) | I checked the slice argument and Laurent integration with the new polynomial primitive. |
| [Finding](#finding) | [C1022 v1 substitution](../../claims/Yin_C_G1022_v1.md#change) | I checked preservation of the differential coefficient at infinity for the new inverse coordinate. |
| [Finding](#finding) | [C345 v310 product](../../claims/Yin_C_G0345_v310.md#abelian) | I compared the product for real units with the direct integer product for the roots of $J$. |
| [Finding](#finding) | [Den09 v1 §1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization on the circle. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, multiplicities and zero roots. |
| [Finding](#finding) | [Hay59 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen hypotheses, sign and integrability of boundary zeros. |
| [Finding](#finding) | [JT26 v1 §2](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant order and the monic root product with multiplicities. |
| [Finding](#finding) | [Sha23 Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict circle comparison and multiplicity count on each isolating disk. |
| [Finding](#finding) | [Sch73 Theorem 2](../literature/Sch73/Yin_U001.md#theorem-2) | I checked the first case and the 1975 correction for the height comparison. |
| [Finding](#finding) | [Sch73 linear specialization](../literature/Sch73/Yin_U001.md#linear-height) | I checked applicability to totally real units other than $\pm1$. |
