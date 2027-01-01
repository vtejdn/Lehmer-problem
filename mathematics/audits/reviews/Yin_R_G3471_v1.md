---
author: Yin
---

# Independent review of the two arithmetic tests for weighted powers

## Finding

At 2027-01-01T21:47 UTC I found **no mathematical gap** in the complete intermediate argument of [C1039 v8](../../claims/Yin_C_G1039_v8.md#statement) under its simultaneous realization hypothesis.
The whole working file, including its header, had SHA-256 `2499BC2D7EE3DF344C7119F5B097059FE9FE378ACFD35225DD11CD2CD8EDB0F6`.
I reviewed it for Sheng Yin in a fresh isolated agent context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical passages of its fixed inputs with assessment histories and selectors withheld.
I then checked the applicable input decisions, earlier findings and local source records.
I used no development dialogue or author defense.
This review makes no Task decision.

### Which coefficients are tested

Since each $Q(1/x_i)$ is nonzero and $D$ has degree $s$, the reduced fraction $Q/D$ has exactly the indicated poles.
The polynomial $Q-D$ has degree $s$ and constant term zero, so its order $N$ lies in $[1,s]$ and its leading term at zero is $az^N$.
In (7) the denominator has constant term one, so $R-aQ$ either vanishes identically or has order $k=l-N$ in $[1,s-1]$ with coefficient $c$.
For example, nodes $2,1$ with weights $-1,2$ give $N=s=2$, $a=-2$ and $l=3$ with $c=-6$.
The identity $D=(1-az^N)Q$ forces $Q=1$ by coprimality and normalization.
The full root set then has $s=N$, and its uniform weights give exactly $g_j$ by geometric summation.
The first $N$ moments starting at zero determine these weights by the Vandermonde determinant, including $s=1$.
This also covers departures at multiples of $N$, where the tested discrepancy is $a_l-a^{l/N}$.

### Phase and cost at one embedding

For complex weights the conjugation in $v$ gives $v^*u=\sum_i p_i=1$ and $v^*(I-zX)^{-1}zXu=B-1$.
The rank-one expansion therefore gives $D-(Y-1)(Q-D)$, with the sign in (8).
When $V=1$ equality in the triangle inequality forces positive weights.
For $V>1$ the perpendicular component of $v$ has squared norm $V-1/V$, giving the stated off-diagonal entry on the plane.
If the two singular values there are $e^r,e^{-r}$ with $r\ge0$, the sum of their squares gives $4\sinh^2 r=|Y-1|^2(V^2-1)$.
Averaging $r$ gives exactly the stated charge, and concavity with mean absolute half-angle sine $2/\pi$ gives the upper bounds.

Triangularization counts expanding eigenvalues with algebraic multiplicity, even for a defective product.
On the corresponding exterior degree, singular bases bound the two norms separately by $e^M$ and $e^r$, including degree zero.
Each eigenvalue contributes $\log^+|\lambda|$ through $1-z\lambda$, so the phase slice has finite mean between zero and $M+r$.
For a constant upper bound $C$ on the joint logarithm, Tonelli applies to $C-\log|Q-Yz^NR|$ on the two probability circles, including the value $+\infty$ at zeros.
The preceding slice bounds give a finite integral.
In the reverse order the linear polynomial has mean $\log\max(|Q|,|R|)$, including a zero coefficient, since a common zero would contradict $Q(0)=1$ or coprimality with $D$.
This proves $J\le L$ for each list separately.

### Coefficients and their equality condition

Let $O$ be the common exponential of the analytic Poisson integral and put $F=Q/O$ and $G=R/O$.
For $|b|<1$ the identity $|1-\bar b z|^2-|z-b|^2=(1-|b|^2)(1-|z|^2)$ verifies reflection of an interior zero.
Exterior factors have harmonic logarithms.
For circle zeros the real parts of the radial logarithm series converge in $L^2$ by square summability of $1/n$ and give the boundary logarithm almost everywhere.
This verifies the majorization for complex coefficients and hence the two disk bounds.
In particular $A=|F_0|=e^{-J}$ and $b=|G_0|=t e^{-J}$ are positive and at most one.

The numerator in $F_0G-G_0F=(R-aQ)/(e^JO)$ starts at order $k$, so the coefficient there is $e^{-2J}c$.
The scalar called $\Delta$ in C904 v282 is $c$ here, and the product of the original constants is $a$.
For either disk function $T$, rotation averaging selects $T_{nk}$, and the derivative at zero in the new variable is $T_k$.
For $|T_0|<1$ the disk automorphism taking $T_0$ to zero and the maximum principle give $|T_k|\le1-|T_0|^2$.
When $|T_0|=1$ the maximum principle forces $T$ to be constant.
Equality for $|T_0|<1$ forces the averaged function to be an automorphism, with coefficient energy $|T_0|^2+(1-|T_0|^2)^2/(1-|T_0|^2)=1$.
The determinant bound is $(A+b)(1-Ab)$ and the slack to $1-(Ab)^2$ is $(1-A)(1-b)(1-Ab)$.
After rescaling, both bounds for $|c|$ increase strictly with $J$ at fixed $t>0$, which justifies (2) and the later use of strictness.

### Finite places and the common tangent

With each complex embedding counted separately, the mean logarithm of a nonzero element is the signed sum of its prime orders times log ideal norms divided by the field degree.
Keeping only negative terms gives the lower bound $-h_f$.
The data $a,c$ and the indices $N,l$ are common across embeddings, so $g_l$ and $a_l$ transport correctly even if all other data vary.
For integral $a$, adding $g_l$ preserves every negative order of $c$ and creates none elsewhere.
This includes $a_l=0$ under the usual convention $\operatorname{ord}_{\mathfrak p}(0)=+\infty$ and $h_f(0)=0$.
The product formula is applied only to the nonzero elements $a,c$.

The second coefficient bound makes $2u_\sigma-4L_\sigma<0$ since $\sigma c\ne0$.
Concavity of $\log(1-e^x)$ gives the upper bound at the mean argument, and its decrease permits replacing the mean of $u_\sigma$ by $-h_f(a)$.
Exponentiation gives (3), with the negative term $-e^{-2\bar L-2h_f(a)}$.
For integral observations $y=e^{2\bar L}$ therefore satisfies $y^2-y-1\ge0$, excluding zero maximum cost.

For the common ceiling I checked the tangent independently by subtracting the slopes.
With $D_0=e^{2H}$ and $0<t=e^u\le\sqrt{D_0}<D_0$, the result is
$$
 f'(u)-f'(0)=
 \frac{(1-t)\big[D_0(3-D_0)+(3D_0-1)t\big]}
 {2(1+t)(D_0-t)(D_0-1)} .
$$
The bracket is strictly positive for $1<D_0\le3$, including $D_0=3$.
Thus $f(u)-f'(0)u$ has its unique maximum at zero throughout the allowed range.
This confirms the derivative split in the candidate even where $f$ lacks concavity.
Since $f'(0)=1/2-1/(D_0-1)\le0$ and the mean of $u_\sigma$ is nonnegative, the upper mean is at most $\log(4\sinh H)$.
Equality here requires every $u_\sigma=0$ and equality in the local coefficient bounds at the ceiling.
This proves (4), including the denominator growth since $4\sinh H\sim4H$.
Inverting at $1/4$ gives (5) with $\operatorname{arsinh}(1/4)=\log((1+\sqrt{17})/4)<\tfrac12\log3$.
A larger maximum already suffices.

### Strictness on partial supports

For a monic integer polynomial, each allowed distinct root is charged at most its contribution with multiplicity, and the added roots of unity and the positive weights cost zero.
This gives $J\le M=L_\sigma\le m(P)$ independently at every embedding, proving (6).
When $0<H=m(P)\le\tfrac12\log3$, the constant term after removing zeros at the origin has absolute value between one and $e^H<2$, hence one.
The list can still omit every contracting root.
If $J<H$ anywhere, strict increase of $(1+t)(e^J-te^{-J})$ makes the averaged bound strict.
Otherwise every list has $J=M=H>0$ and contains an expanding coordinate.

Suppose a list also contains a contracting coordinate.
For $Y\ne1$, take the expanding generalized eigenspace $W$ of $XU$ and an orthonormal frame $Z$ of $UW$.
Since $XU$ is invertible, $XUW=W$.
The squared modulus of the determinant of $XU$ on $W$ is $\det(Z^*X^*XZ)$, the sum of $\prod_{i\in I}|x_i|^2$ with weights $|\det Z_I|^2$ summing to one.
Equality to $e^{2M}>1$ rules out dimension zero and requires every nonzero minor to contain every expanding index and omit every contracting index, allowing arbitrary neutral ties.
If an expanding coordinate vector were absent from $UW$, deleting that row would preserve rank and give a forbidden minor.
A nonzero contracting row could be extended to a row basis and would also give a forbidden minor.
Diagonal invertibility transfers these inclusions to $W$.
For an expanding $e_i\in W$, the contracting entry of $Ue_i$ at index $j$ is $(Y-1)u_j\overline{u_i}\ne0$, contradicting the restriction on $UW$.
The nonnegative loss is positive off the single phase $1$, forcing $J<M$.

If all listed moduli are at least one, positivity and a strict expansion give $\Re(Q/D)<1/2$ away from the finitely many circle poles.
Thus $|Q|<|Q-D|=|R|$ almost everywhere.
The boundary log maximum is continuous, so its Poisson means converge uniformly by the kernel mass and the vanishing mass outside each fixed arc about the center.
The squared radial moduli of $F$ are bounded by one and converge to a ratio strictly below one almost everywhere.
Orthogonality on radii and bounded convergence give $\sum_n|F_n|^2<1$ by taking increasing radii.
The coefficients on multiples of $k$ therefore have squared sum strictly below one.
As $|F_0|=e^{-H}<1$, the coefficient estimate for $F$ is strict and enters the determinant with positive multiplier $|G_0|$.
This proves strictness in (4) even for these partial supports and excludes equality in (6).

### Application and source scope

A nontorsion root and a second permitted node have nontorsion quotient under the stated pairwise condition, excluding the full root set of the exceptional case.
An integral prefix containing a departure would supply both integral observations.
I read the $a_1=1$ example with the same simultaneous realization and positive weights at every embedding.
A single realization of general algebraic integer observations gives no automatic realization of their conjugates.
Rational integer observations allow the same list throughout, and conjugation in a common field preserves distinctness, the two first indices and positivity for totally positive weights.
The comparison supplies no general existence assertion for the lists and gives no unrestricted Mahler measure bound.

I found one imprecise locator in the phase argument.
The linked C904 v276 statement concerns integer Laurent polynomials.
Its sublevel estimate (5) covers the complex polynomial in (8) because its constant coefficient is one, and integrating the exponential tail gives logarithmic integrability.
The separate Tonelli argument above already justifies the interchange.

I accepted the recorded statements and conventions at the passages bound below without reopening the original publications or auditing their full proofs.
Tao11 in the preliminary edition supplies both orders in Theorem 1.7.15, so the duplicated order recorded for Theorem 1.7.21 has no effect.
Den09 v1 supplies the normalization and the local root sum follows from the centered formula in the Hay59 electronic edition, with the recorded boundary correction.
The height wording flagged in Den09 plays no role.
The complex Gram expansion conjugates the first factor in the transpose convention of Kni14 v3.
ABS17 identifies Wiener's bound, whose equality case I checked from the disk argument.
The cited C904 v282 decision and its two findings record the separate boundary series checks despite the older C147 v199 digest discrepancy.
I checked the analytic step directly without assuming historical byte identity.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v8.md#statement) | I checked the quantifiers for the two observations, the costs and the conclusions (1)–(6). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G1039_v8.md#origin) | I checked which finite data enter the comparison with the earlier determinant method. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G1039_v8.md#series) | I checked the location and coefficient of the departure and both directions of the exceptional case. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_G1039_v8.md#phase) | I checked the determinant, complex projection, singular values, exterior powers and interchange in (8)–(9). |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G1039_v8.md#coefficients) | I checked simultaneous normalization, the coefficient determinant and both bounds in (2). |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G1039_v8.md#mean) | I checked the finite signs, concavity, common tangent, endpoints and constants in (3)–(5). |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G1039_v8.md#strict) | I checked the root budget and both strictness arguments for arbitrary allowed supports. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G1039_v8.md#limits) | I checked the torsion exclusion and the prefix conclusion under the stated realization hypothesis. |
| [Finding](#finding) | [C904 v288 comparison](../../claims/Yin_C_G0904_v288.md#unrestricted) | I checked the role of the finite cost of the entire determinant in the earlier setting. |
| [Finding](#finding) | [C904 v288 phase](../../claims/Yin_C_G0904_v288.md#phase) | I checked the unitary case and the scope of its extension to complex weights. |
| [Finding](#finding) | [C934 v9](../../claims/Yin_C_G0934_v9.md#plane) | I checked the exterior power estimate after (7) for a diagonal times a unitary. |
| [Finding](#finding) | [C926 v1](../../claims/Yin_C_G0926_v1.md#statement) | I checked the singular basis norm formula and degree zero. |
| [Finding](#finding) | [C904 v276 statement](../../claims/Yin_C_G0904_v276.md#statement) | I checked the integer coefficient restriction at the linked location. |
| [Finding](#finding) | [C904 v276 estimate](../../claims/Yin_C_G0904_v276.md#sublevel) | I checked (5) for complex coefficients and its integrable lower tail at fixed support. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#slice) | I checked (5)–(7), the equality case and the two scalars compared in (8). |
| [Finding](#finding) | [C904 v282 decision](../../claims/Yin_C_G0904_v282.md#decision-minimum-over-number-fields) | I checked the scope of the separate verification of the logarithm series. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked boundary majorization directly at the current mathematical text. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#gap) | I checked the disk coefficient calculation cited in C904 v282. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked the product formula with all embeddings and integer prime orders. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the norm identity (16) and the conversion to negative orders. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I checked the total logarithmic root formula with leading coefficient and multiplicities. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | I used Theorem 1.7.15 for the nonnegative difference on two circles. |
| [Finding](#finding) | [Tao11 U001 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | I used Theorem 1.4.49 and Remark 1.4.50 for squared radial moduli bounded by one. |
| [Finding](#finding) | [ABS17](../literature/ABS17/readme.md#edition) | I checked the recorded attribution of the disk bound in Section 2, (2.11). |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked (1) and the transpose convention for the complex Gram determinant. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithm in Section 1. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for zero, interior and boundary roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the centered formula (1.2) with the recorded boundary justification. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the norm and valuation convention in Section 2 of v5. |
| [Finding](#finding) | [R2218](Yin_R_G2218_v1.md#finding) | I checked the recorded radial series verification and its digest limitation. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | I checked the separate verification of circle factors and the complex disk estimate. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | I compared the scope of the older denominator check without assuming byte identity. |
| [Finding](#finding) | [R1943](Yin_R_G1943_v1.md#finding) | I compared the exterior norm argument and the attribution of the singular product bound. |
| [Finding](#finding) | [R2226](Yin_R_G2226_v1.md#finding) | I checked the scope of the earlier unitary phase calculation. |
| [Finding](#finding) | [R2210](Yin_R_G2210_v1.md#finding) | I compared the lower tail calculation for the normalized polynomial. |
| [Finding](#finding) | [R3417](Yin_R_G3417_v1.md#finding) | I compared the finite norm identity and product formula conventions. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I compared the recorded sources for the one-variable formula. |
