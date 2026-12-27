---
author: Yin
---

# Independent review of the two resultant bounds for a reciprocal rational map

## Finding

I found no mathematical gap in (1) or (2) of [C944 v11](../../claims/Yin_C_G0944_v11.md#statement) for any fixed integer $n\ge1$.
The height estimate uses the primitive part of $A$.
The comparison uses the full coefficient norms of $A$ and $Q$ and is uniform in the map for $j/q\le\epsilon_n$.

I performed this review for Sheng Yin (Yin) at 2026-12-27T20:58 UTC as a separately delegated agent in a fresh isolated context.
I had no role in developing the proof.
I checked the entire working file with SHA-256 `F9F41FEBBE8D5E37952AAACB692BA1E1F6FBAA02BCD055986245E21A16BB73AC`, including its scope and all mathematical arguments.
I formed my initial findings from the assignment, the candidate and the cited mathematical passages with assessment histories withheld.
Only then did I consult the relevant input decisions, review passages and source inspection details.
No previous verdict supplies a step of this review.

### Ramification and the two formal degrees

Coprimality over $\mathbb Q$ gives a polynomial Bézout identity that remains valid over $\mathbb C$.
The leading coefficients preclude a common zero at infinity, and proportionality would contradict coprimality since $n>0$.
Thus every finite fibre polynomial is nonzero.
The Wronskian $W$ cannot vanish identically since that would force $U$ to divide $U'$.
Reversing both polynomials cancels the derivatives of the common factor $s^n$ and leaves $-s^{2n-2}W(1/s)$.
Differentiation of the local target coordinate gives order $e_z-1$ for the local Wronskian, including at a pole where the coordinate is $V/U$.
The order $2n-2-\deg W$ at infinity completes the count (3).

Both determinants have $2n$ columns affine in $X$, including the columns involving $jXF_X=-jXV$.
For a first polynomial of degree $n$, elimination of the top block contributes $a_n^n$.
The remaining block acts on residues of degree below $n$ by multiplication by the second polynomial.
Evaluation at distinct roots diagonalizes that action, so the factor $a_n^n$ survives even if the second polynomial drops degree or vanishes.
In the universal determinant for $f,Yf'$, the two outer rows give divisibility by $a_0a_n$.
The products of the roots and of the derivatives contribute signs $(-1)^n$ and $(-1)^{n(n-1)/2}$ and leave the power $a_n^{2n-2}$ after division by $a_0a_n$.
This verifies (5) as a polynomial identity, including $A=-c_0c_1$ for $n=1$.

Both endpoint factors remain when the endpoint images coincide.
At $R(\infty)$ the reversed fibre has order $e_\infty$, so its affine degree is $n-e_\infty$ and the top row vanishes even for a constant fibre.
Evaluation at any finite multiple root annihilates the image of the Sylvester map, also on a fibre containing infinity.
Away from the endpoint images and finite branch values, coprimality excludes poles among the roots and (4) gives $A(t)\ne0$.
This proves nonvanishing and characterizes every fibre used in the comparison.
A repeated pole can kill the coefficient of $X^{2n}$ through the determinant for $-V,-YV'$.
The system imposes its ramification directly on the denominator.

### Integer equations and local invertibility

At $1$ the cleared reciprocal identity and coprimality imply $U(1)=\pm V(1)\ne0$.
The sign fixes that image even if the mark is ramified, its image is shared, or its image is absent from the zeros of $A$.
For every other finite image in the system, differentiation of $a=A_{\rm prim}$ to order $m_z-1$ gives a simple zero.
Separate image variables therefore have zero variation even over a common root of high multiplicity.

Each mark occurs once, so (7) contributes $(2n-2)+(3+r)=2n+1+r$ equations.
The $b$ image equations balance the $b$ image variables, and $b\le r+2$ gives $M\le6n-1$.
All unmarked positions are finite variables.
Reversal at infinity uses the fixed position zero, and the leading coefficient of $\widehat V$ is fixed at one.
Thus (7) has integral coefficients bounded in terms of $n$ and total degree at most $n+2$.
Equation (6) has degree at most $2n$ and coefficient bound $(2n)!H$ with $H=\|a\|_\infty\ge1$.

The moving position term in the linearization vanishes through order $e_z-2$, and a fixed mark retains the equation of order $e_z-1$ as well.
Substitution of $G_z=\widehat U_z-L_z\widehat V_z$ or $G_z=\widehat V_z$ transfers these bounds on the order of $\delta G_z$ to $B_z$.
The sum of the lower bounds is $2n-2+3=2n+1$ at distinct source points.
A nonzero $B$ has only $2n$ zeros counted with multiplicity using $s^{2n}B(1/s)$ at infinity.
Hence $B=0$, so $\widehat V$ divides $\delta\widehat V$ of degree below $n$ and both coefficient variations vanish.
The final equation at each unmarked point now kills $\delta p_z$ since $G_z^{(e_z)}(p_z)\ne0$.
This proves invertibility even for $n=1$, when the three marks alone force $B=0$.

### Elimination and scale

In (8) the perturbation contains $\tau$, so the unknown coefficient at each new order enters only through the original invertible Jacobian.
This gives a formal lift at the specified solution regardless of other solutions or components.
With $d_0=2n+3$, every replacement lowers total degree in $Z$ by at least one.
For $D_0=M(d_0-1)+1$ the depth is at most $D_0$, the branching is at most $N=d_0^M$ and each product contains at most $D_0$ coefficients.
Consequently the matrix entries and then the determinant have coefficients bounded by $C_n' H^{C_n'}$ for a constant depending only on $n$.

At $T=\tau^{-1}$ the reductions hold on the lift, and the constant monomial gives a nonzero eigenvector even if its entries satisfy linear relations.
Monicity in $L$ ensures a nonzero determinant polynomial.
Taking its actual highest power $T^m$ accounts for cancellations.
After multiplication by $\tau^m$ all lower powers of $T$ contribute zero constant term because $Z_k(\tau)$ has no negative powers.
This yields a nonzero integer polynomial vanishing at $\zeta_k$, also when $m=0$.

For a nonzero rational coordinate the reduced numerator and denominator divide the constant and leading coefficients after removing any power of $L$.
Zero uses $0/1$.
Only the normalized rational coefficients of the map require this step.
Clearing their denominators by a product of bounded length produces an integral multiple of the original pair since its joint coefficient gcd is one.
The multiplier has modulus at least one, proving (1) on taking logs, including when $H=1$.

### Regular fibres and uniformity

There are at most $2n+n+1$ excluded finite values from $A$ and the nonzero $c_k$.
The proposed disks have spacing $4\rho$ and lie inside the unit disk, so one closed disk avoids them all.
On its half-radius disk every root $\gamma$ of a listed polynomial has distance at least $\rho/2$ from $X$.
Multiplication of $1+|\gamma|\le(1+4/\rho)|X-\gamma|$ over at most $2n$ roots gives (9) by coefficient expansion.
The empty product covers nonzero constants, and omission of zero polynomials still leaves both endpoints.

For each local circle the two integrals count and sum the enclosed roots by the geometric series inside and outside the circle.
The count stays one by continuity, and the uniform geometric expansion of the reciprocal of $F$ makes the sum holomorphic.
A finite subdivision of a radial segment has compact pieces in their respective open charts.
Small changes of the endpoint preserve this containment and the unique label matches at transitions because the roots stay distinct.
Thus the radial labels give holomorphic branches throughout the disk, with no zeros or poles.

The largest term in a vanishing sum of at most $n+1$ terms is bounded by $n$ times the second largest, including a tie or a sum with only two terms.
For the indices $i<k$, the ratio of the two coefficient moduli relative to $H_i/H_k$ lies between $b_n/(2n+1)$ and its reciprocal.
This gives exactly the radius $L_n/(k-i)$ in (10).
The connected image of the half-radius disk under $\log|Y_h|$ has diameter bounded by the sum of all interval lengths, even when the maximizing indices change.
The bound $2\binom{n+1}{2}L_n$ is independent of every interval center.
The angular derivative in the circle integral has mean $\mathrm i(rM_f'(r)-M_f(r))=0$, and the limit of $M_f(r)/r$ at zero is $f'(t)$.
Applying the resulting estimate at $\rho/2$ and dividing by $|Y_h(t)|>0$ proves (11).

At this same $t$, implicit differentiation gives $F_X=-F_Y Y_h'$ and the common leading factors in (4) cancel.
Every factor $q-jtY_h'(t)/Y_h(t)$ has modulus at least $q/2$ when $j/q\le1/(2B_n)$.
Hence $(2n+1)\|Q\|_\infty\ge(q/2)^n b_n\|A\|_\infty>0$, proving (2) with the stated $K_n$.
The threshold works for every varying map of the fixed degree and hence eventually along every indicated sequence.

### Sources and limits

Over $\mathbb Q$ the finite terms of the projective height in C944 v8 subtract the log of the positive joint content, as required in (1).
The Sylvester map in C345 v929 and the product convention in JT26 U001 use actual degrees.
JT26 U001 records the implicit normalization of Section 2 of Jha and Thangadurai, *On Lehmer's Problem*, arXiv 2610.33631v1.
I checked the cited local source unit at SHA-256 `6F46C912ABF518D603FE8F22FBFE4E045C930F3E42E4A0F780F5B2B556DC8D12`.
The block computation in v11 supplies the extension to padded degrees.
C933 v46 identifies Riemann–Hurwitz in The26b, Section 53.12, Tag 0C1B, and C944 v2 describes continuation with exceptional fibres.
The Wronskian and circle arguments establish the required facts for the maps and disks in v11.
I found the local references adequate for these uses.
I did not recheck original publications or rely on the arithmetic conclusions of the cited works.

The estimates give no separate upper bound for the content of $Q$ and no exclusion of algebraic returns.
This review covers only the intermediate claim and gives no Task verdict on the unrestricted total logarithmic Mahler measure problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0944_v11.md#origin) | I checked the roles of the rational substitution problem and the motivating quartic. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0944_v11.md#statement) | I checked the hypotheses, the primitive height and full norm conventions and both bounds with their quantifiers for each fixed degree. |
| [Finding](#finding) | [Local degrees](../../claims/Yin_C_G0944_v11.md#orders) | I checked (3) in both charts, including multiple poles and degree one. |
| [Finding](#finding) | [Resultant values](../../claims/Yin_C_G0944_v11.md#values) | I checked the determinant convention, (4) and (5), exceptional fibres, degree losses and the fixed sign. |
| [Finding](#finding) | [Equations](../../claims/Yin_C_G0944_v11.md#equations) | I checked integrality, multiplicities, the equation count and all coefficient and degree bounds in (6) and (7). |
| [Finding](#finding) | [Jacobian](../../claims/Yin_C_G0944_v11.md#tangent) | I checked vanishing at each type of point and recovery of all variations from the normalized pair. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0944_v11.md#elimination) | I checked (8), reduction depth, the eigenvector, specialization, rational coordinates and primitive scaling. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_G0944_v11.md#disk) | I checked the excluded values, disk geometry and (9) for every nonzero coefficient polynomial and the resultant. |
| [Finding](#finding) | [Branches](../../claims/Yin_C_G0944_v11.md#branches) | I checked local holomorphy, unique continuation along segments and stability for nearby endpoints. |
| [Finding](#finding) | [Logarithmic derivatives](../../claims/Yin_C_G0944_v11.md#moduli) | I checked (10), connectedness across changes of dominant terms and the derivative estimate (11). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0944_v11.md#comparison) | I checked the sign, the common leading factors, the threshold and the final full norm bound. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0944_v11.md#limits) | I checked the role of reciprocity, dependence on degree and the remaining content issue. |
| [Finding](#finding) | [C944 v8](../../claims/Yin_C_G0944_v8.md#statement) | I checked the projective coefficient height specialized to an integer vector over $\mathbb Q$. |
| [Finding](#finding) | [C933 v46](../../claims/Yin_C_G0933_v46.md#belyi) | I checked the attribution and ramification multiplicity in the setting of three fibres for comparison with (3). |
| [Finding](#finding) | [C345 v929](../../claims/Yin_C_G0345_v929.md#kernel) | I checked the Sylvester map and column count against the two formal degrees in v11. |
| [Finding](#finding) | [JT26 U001 edition](../literature/JT26/Yin_U001.md#jt26-u001) | I checked the recorded edition and inspection scope for the Section 2 convention. |
| [Finding](#finding) | [JT26 U001 product](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the leading coefficient exponent for the actual degree of the second argument. |
| [Finding](#finding) | [C944 v2](../../claims/Yin_C_G0944_v2.md#grid) | I checked the simple root continuation used as context for the disk without exceptional fibres. |
| [Finding](#finding) | [C345 v1009](../../claims/Yin_C_G0345_v1009.md#statement) | I checked the rational substitution setting solely as motivation. |
| [Finding](#finding) | [C901 v625](../../claims/Yin_C_G0901_v625.md#quartic) | I checked the motivating distinction between coefficient size and content for the quartic. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope for fixed degree with the unrestricted question about total measure. |
| [Finding](#finding) | [G0001 decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | I checked the cited continuation locator as assignment context only. |
