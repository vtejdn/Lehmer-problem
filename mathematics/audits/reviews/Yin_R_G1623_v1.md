---
author: Yin
---

# Reflected Taylor blocks and the full Euler grids in C917 v84

<a id="finding"></a>
## Independent whole-proof finding

**I recommend acceptance of (1)–(8) under their stated hypotheses.**
I found no gap in the estimates or their required inputs.
The qualification on the word “essential” in line 238 concerns the scope of the conclusion.
This finding makes no adoption decision and gives no completion verdict for [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

At 2026-12-13T03:04 UTC I reviewed the [fixed candidate](../../claims/Yin_C_G0917_v84.md#statement), lines 1–239, SHA-256 `A00D3735E0DE0FDE13AFF796E6548F0735004B01988C36F4766A768AFB5DB980`, as a separate Codex agent for Sheng Yin, the record author.
I took no part in development or repair and received the fixed input and review questions without proposer discussion or defense.
I formed my findings from the candidate and the necessary mathematical premises before consulting the earlier project findings listed below.
I checked the arguments at the interfaces used here directly.

### The input at every Taylor length

The constant-one analytic root near zero agrees with the formal root by uniqueness of the coefficient recursion.
Thus \(L/t=(\partial\log X-\partial\log Y)/(bt)\).
In [v79, (4)](../../claims/Yin_C_G0917_v79.md#actual) each uncanceled finite root gives one simple pole, regardless of its multiplicity.
For the coprime representation \(L/t=A/B\), \(B(0)=1\), the interior depths contributing to \(m(B)\) are bounded by \(M\), which counts multiplicities in both displayed polynomials.
This uses total natural logarithmic measure with probability arclength and gives \(M\ge0\).

For a root \(\rho\), the contribution \(z/(z-\rho)\) is \((1-J(z/\rho))/2\) outside or on the circle and \((1+J(\rho/z))/2\) for an interior root, where \(J(u)=(1+u)/(1-u)\).
On the boundary the latter kernel is the conjugate of \(J(\bar\rho z)\).
The four unsigned sums of kernels and the absolute constant have nonnegative real parts in the disk and total value at zero
\[
 \frac{\deg X+\deg Y+|\deg X-\deg Y|}{2bt}\le V/t .
\]
Signs and boundary conjugation do not change the estimate
\(1+|L/t|^2\le\prod_i(1+5|Z_i|^2)\le\prod_i|1+\sqrt5 Z_i|^2\)
for these five groups \(Z_i\).
The first inequality uses Cauchy–Schwarz and expansion.
Each \(1+\sqrt5 Z_i\) has no interior zero or pole.
Subtracting the numerator and denominator Jensen formulas permits logarithmically integrable circle singularities and gives mean log modulus \(\log(1+\sqrt5 Z_i(0))\le\sqrt5 Z_i(0)\).
This verifies \(h_2(A,B)\le M+\sqrt5 V/t\), also for common factors in the original pair.

In [v77](../../claims/Yin_C_G0917_v77.md#corner) the upper estimate extends to every \(m\ge1\).
At power one in [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) the positive Laurent polynomial with values \(|A|^2+|B|^2\) has reciprocal conjugate root pairs after clearing its pole.
Taking the exterior half with multiplicities and adjusting the positive scale gives a factor \(P\) zero-free on the closed disk, with \(\log|P(0)|=h_2(A,B)\).
Constant boundary data use the positive square root.
Parseval and truncation make multiplication by \((A/P,B/P)\) a contraction.
The triangular multiplier \(T_m(P)\) costs \(|P(0)|^m\) in volume, and
\[
 \begin{pmatrix}T_m(A)\\T_m(B)\end{pmatrix}
 =\begin{pmatrix}F_m\\I_m\end{pmatrix}T_m(B),\qquad \det T_m(B)=1 .
\]
Hence \(g(F_m)\le m\epsilon(t)\) without a degree restriction.
For \(L=0\) the pair \((0,1)\) gives zero cost directly.
No lower Sylvester bound or arithmetic assumption on \(H\) enters.

### Reflection, rank and the diagonal

The divisor determines \(H\) up to a constant fixed at zero, even with a nonzero order at infinity.
Consequently \(d_0\) is the numerator degree minus the denominator degree and the positive log derivative coefficients are \(p_j\) with the stated minus sign.
Division by \(H\) preserves the leading discrepancy \(cz^n\), and logarithmic differentiation gives \(nc\) at order \(n\).
The reality of the orders and \(|x|=1\) give \(p_{-j}=\overline{p_j}\).
Assigning \(f_0=p_0=-d_0\) completes (3), including \(n=1\).

The difference \((F_m^*F_m+F_mF_m^*)/2-R_m^2\) is \((F_m-F_m^*)^*(F_m-F_m^*)/4\).
The determinant ratio in lines 100–104 follows by conjugation by \((I+A)^{-1/2}\) and reversing the two Gram factors.
Since \((I+A)^{-1}\preceq I\), the ratio is at most \(\det(I+B)\), including singular \(B\).
Applying this to the two half products and using their common spectrum gives
\(\det(I+R_m^2)\le\det(I+F_m^*F_m)^2\), as required in (4).

Write \(\delta=d_0/(2t)\).
The diagonal of \(R_m\) is zero, so the reflected array is \(R_m-\delta I_m\).
At \(m=n\) it equals \(-U_n\operatorname{diag}(w_x)U_n^*/(2t)\).
Its rank is at most \(r\), even with zero weights or both signs.
For \(r<n\) the kernel therefore contributes at least \((n-r)\log(1+\delta^2)/2\) to \(g(R_n)\le2n\epsilon(t)\).
The scalar bound \((1+|\delta|)^2\le2(1+\delta^2)\) gives exactly (2).
There is no division by \(n-r\) in (1), which includes \(r=n=l\).
For \(r>n\) neither estimate is asserted.

### The two blocks

Here \(U_j\) is the adjoint of the node matrix \(V_j\) of [v80](../../claims/Yin_C_G0917_v80.md#vandermonde).
The first \(r\) rows give an invertible square minor for \(j\ge r>0\).
Thus \(EU=U_+\), and reversing the Gram factors of \(U_+(U^*U)^{-1/2}\) gives (5) since \(U,U_+\) stack to \(U_{2l}\).
For \(r=0\) the prescribed zero map and empty determinants give the same identities.

The indices of \(D\) lie in \([n-2l+1,n-1]\subset[1-n,n-1]\).
The coefficient of column \(x\) of \(U\) in column \(j\) of \(D\) is \(-w_x\bar x^{n-l-j}/(2t)\), valid also at negative exponents.
Applying \(E\) advances the exponent by \(l\), so \(ED\) has entries \(p_{n+i-j}/(2t)\) even beyond the matched range.
For \(i<j\) the index in \(C\) lies between \(n-l+1\) and \(n-1\).
For \(i=j\) it equals \(n\).
This gives a lower triangular difference of determinant \((nc/(2t))^l\) without any assumption below the diagonal.

The stack uses rows \([n,n+l-1]\) then \([n-l,n-1]\) of the first \(l\) columns of \(R_{n+l}-\delta I\).
They are disjoint, and \(2l\le n+l\) with equality at \(l=n\).
The coordinate maps are contractions even at equality.
In singular vector bases the \(l\)-th exterior norm of the full row rank map \([I_l,-E]\) is the product of its \(l\) singular values, hence \(\sqrt{\Delta_{2l}/\Delta_l}\).
Wedges containing a kernel vector vanish.
For the shifted Hermitian factor each selected modulus satisfies
\(|\lambda-\delta|\le(1+|\delta|)\sqrt{1+\lambda^2}\).
The omitted square roots are at least one, so submultiplicativity on the exterior power gives
\[
 \left(\frac{n|c|}{2t}\right)^l
 \le\sqrt{\frac{\Delta_{2l}}{\Delta_l}}\,(1+|\delta|)^l
       \exp g(R_{n+l})
 \le\sqrt{\frac{\Delta_{2l}}{\Delta_l}}\,(1+|\delta|)^l
       \exp(2(n+l)\epsilon(t)).
\]
Taking twice the logarithm gives both coefficients \(2l\) and the loss \(4(n+l)\epsilon(t)\) in (1).

### Rounding and the lower limit

For the same nodes, appending one row adds a positive semidefinite matrix to the Gram matrix.
The exact difference between the left side of (6) and the sum of the log ratios in (1) is
\[
 \sum_{j=0}^{J-1}\log\frac{\Delta_{l_j}}{\Delta_{2l_{j+1}}}\ge0,
 \qquad l_j-2l_{j+1}\in\{0,1\}.
\]
All indices are admissible by the last length condition.
This includes the empty sum at \(J=0\).
With the same \(t>0\) at every length the accumulated loss is \(4((J+1)n+S_J)\epsilon(t)\).

Let \(D_n=\log(n/W)\to\infty\), so \(n\to\infty\).
For each fixed \(J\), \(r=o(n)\) eventually gives the length condition and \(r\le n/2\).
At \(t=W\), \(\epsilon(W)\le M+\sqrt5=O(1)\) and (2) bounds the diagonal logarithm by \(\tfrac12\log2+4\epsilon(W)\).
Changing the denominator to \(\Delta_r\) increases the left side weakly.
The right side is at least \(2S_J D_n-O_J(n)\) because \(\log|c|\ge0\).
There is no upper bound assumed on \(|c|\).
The error in \(S_J\) from \(n(2-2^{-J})\) has magnitude less than \(J+1\).
Dividing by \(nD_n\) and taking the lower limit first gives \(4-2^{1-J}\) for each fixed \(J\), whose supremum is four.
This proves (7) without a uniform choice of threshold in \(J\).

### Euler weights, the lcm and (8)

At each step of [v22](../../claims/Yin_C_G0917_v22.md#euler), dividing out the previous binomials preserves integrality for either sign of the exponents.
The negative of the next residual coefficient uniquely determines the next exponent, and each coefficient uses finitely many factors.
At an occupied \(n\), \(c=-e_n\ne0\).
Each point of exact order \(d\) has weight \(\sum_{j<n,\ d\mid j}e_j\), since the individual roots are simple.
Thus \(d_0=\sum_{j<n}j e_j\), including all cancellations.
For \(r<n\), (2) bounds its absolute value by
\(2t(\sqrt2\exp(2n\epsilon(t)/(n-r))-1)\).
This is \(O(W)\) in the regime of (8) at \(t=W\) and controls only the signed sum.
If \(r=0\), then \(d_0=0\) and (1) at \(l=n,t=W\) forces \(\log(n|e_n|/(2W))\le4\epsilon(W)\).
Hence eventually \(r>0\) and \(a>0\) before taking \(\log a\).

The square Vandermonde determinant is the product of pair differences up to sign by divisibility, total degree and the coefficient of successive powers.
Its squared modulus gives \(\Delta_r=D(P)\).
For the full union each lcm step preserves complete primitive classes.
Monic division over the proper divisors proves integrality inductively, so \(A,B,C,A/B\) in lines 213–216 are integral.
The new \(C\) is disjoint from all of \(A\).
Multiplication by \(C\) modulo \(A/B\) has integral matrix and nonzero determinant \(\prod_{(A/B)(x)=0}C(x)\) by evaluation.
Dropping its squared modulus in the pair decomposition gives
\[
 \frac{D(AC)}{D(A)}
 \ge D(C)\prod_{B(x)=0}|C(x)|^2
 =\frac{D(z^h-1)}{D(B)}\ge\frac{h^h}{h^{h-s}}=h^s .
\]
Each derivative modulus is \(h\) and each squared row norm for the square matrix on \(B\) is \(h-s\le h\).
Empty products cover \(A/B=1\), \(B=1\) and \(s=0\), and the calculation includes \(h=1\).

Writing \(s_h\) for the new node count at each step gives \(\sum_h s_h=r\).
The row bound at length \(2n\), the lcm increments and convexity of \(x\log x\) at \(x\ge0\) give the weighted comparison
\[
 \log\frac{\Delta_{2n}}{\Delta_r}
 \le\sum_h s_h\log(2n/h)
 \le r\log a+r\log(2n/r).
\]
Indeed \(s_h\le h\) and \(\sum_h s_h\log s_h\ge r\log(r/a)\), with zero terms taken by continuity.
The last error is at most \(2n/e\).
This gives (8) from (7), with the same coefficient four.
Keeping \(\log|e_n|\) in (6) gives the lower bound \(2S_J\log(n|e_n|/W)-O_J(n)\) for the weighted sum under the same hypotheses.
The weights here count newly added distinct nodes, independently of the signs or magnitudes of the exponents.

### Scope and neighboring arguments

The comparison with [v82, (6)](../../claims/Yin_C_G0917_v82.md#orders) is correct for the full-grid order count, improving one to four.
The [positive blocks](../../claims/Yin_C_G0917_v82.md#blocks) there require \(l\le\lfloor n/2\rfloor\).
The comparison in v84 makes no claim about the arc or progression constants.
For the surviving nodes alone (1) and (7) use their own \(r\) and hypotheses.
Cancellation can remove part of a grid, so the lcm increment used for (8) is unavailable from that argument alone.

The identity in [v83](../../claims/Yin_C_G0917_v83.md#blocks) is \(D_0=-2(R_n-\delta I)\) in the present notation.
Its nonzero weights give the same matrix after padding by zeros.
The proof of (2) here uses \(g\) directly and requires only \(r<n\).
The [separate sign and multiplicity bounds](../../claims/Yin_C_G0917_v83.md#multiplicities) concern the reduced divisor, with \(r\le n/2,\ n\ge W\) for (9) and \(n>2r,\ n\ge W\) for (10).
None of these bounds, a verdict on v83, or a later projection estimate is needed for v84.
I make no separate whole-proof finding on adjacent versions.

In lines 66 and 238, \(|c|\) is indispensable in the exact determinant calculation without a lower bound on the discrepancy.
For example \(X=G=1-z,\ Y=1,\ b=1,\ H=1-e^{i\theta}z,\ Z=\{e^{-i\theta}\}\) gives \(r=l=n=1\) and \(0<|c|=|e^{i\theta}-1|\to0\) as \(\theta\downarrow0\).
This rules out inferring \(|c|\ge1\) from the general assumptions.
It does not refute a hypothetical stronger inequality obtained by other means with \(|c|\) replaced by one.
I would exclude that stronger reading of “essential” from adoption without separate evidence.
The estimates supply no sparse order for every shrinking family and do not resolve the [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Prior findings and source completeness

After checking the premises I compared the relevant arguments and bindings in [R0562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review), [R1607](Yin_R_G1607_v1.md#finding), [R1609](Yin_R_G1609_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding), [R1613](Yin_R_G1613_v1.md#finding), [R1614](Yin_R_G1614_v1.md#finding) and [R1615](Yin_R_G1615_v1.md#finding).
Their applicable checks agree with the interfaces above.
I used the current upper bound in v77 and the cited versions' actual mathematical text without assuming identity of later assessment or attribution edits with earlier candidate hashes.

I accept the [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59 centered formula (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) at their recorded scopes.
The [DR10 scalar attribution](../literature/DR10/Yin_U001.md#dr10-u001) applies to the positive Laurent polynomial, and [Bel17, Theorem 7](../literature/Bel17/Yin_U001.md#bel17-u001) matches the monic division.
For the classical identities I reused the recorded source checks in R1613–R1615 at statement and applicability depth.
These cover Kra99 §2.1 (2.1), p. 5 for the square determinant, Tro22 §2.5 Proposition 2.36, p. 18 for square exterior powers, and [v81's references](../../claims/Yin_C_G0917_v81.md#discriminant) to Mil22 Propositions 4.35(b) and 4.36, p. 58 and LS20 §1 (1), p. 1 for the monic products and positive definite row Gram bounds.
The rectangular step follows in the two singular bases as above.
For explicit attribution of the Euler recursion at line 195 the matching locator is [Sok12, §1, p. 3, footnote 1 and text before Conjecture 1.4](../../claims/Yin_C_G0917_v81.md#prefix), with \(c_q=-e_q\).
Line 195 of v84 cites the local proof in v22.
I found no unresolved external proof premise and performed no new audit of complete external works or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v84 statement](../../claims/Yin_C_G0917_v84.md#statement) | All data, conventions, admissible ranges, constants and conclusions (1)–(8) of the fixed candidate. |
| [Finding](#finding) | [v84 reflection](../../claims/Yin_C_G0917_v84.md#reflection) | Entire proof of (2)–(4), all lengths, diagonal sign, rank, multiplicity and endpoints. |
| [Finding](#finding) | [v84 coefficient lists](../../claims/Yin_C_G0917_v84.md#reflected-list) | Positive Taylor orders, conjugate reflection, assigned zero order and the complex discrepancy. |
| [Finding](#finding) | [v84 two blocks](../../claims/Yin_C_G0917_v84.md#blocks) | All of (5) and (1), including zero weights, extrapolation, indices, exterior norms and the full length. |
| [Finding](#finding) | [v84 decreasing lengths](../../claims/Yin_C_G0917_v84.md#telescoping) | Entire proof of (6) and (7), rounding, monotonicity, errors and order of limits. |
| [Finding](#finding) | [v84 lengths](../../claims/Yin_C_G0917_v84.md#lengths) | Fixed node set, integer floors, last admissible length and sum. |
| [Finding](#finding) | [v84 Euler orders](../../claims/Yin_C_G0917_v84.md#orders) | All of (8), occupied and empty prefixes, weighted estimates, lcm discriminant and full grids. |
| [Finding](#finding) | [v84 limitations](../../claims/Yin_C_G0917_v84.md#scope) | Comparison with v82, reduced nodes, qualification on line 238 and scope relative to Lehmer's problem. |
| [Finding](#finding) | [v79 data](../../claims/Yin_C_G0917_v79.md#statement) | Polynomial and root hypotheses, measures and scales only. |
| [Finding](#finding) | [v79 height](../../claims/Yin_C_G0917_v79.md#actual) | Proof of (4) at all positive scales, including cancellations, the five groups and boundary singularities. |
| [Finding](#finding) | [v77 Taylor sections](../../claims/Yin_C_G0917_v77.md#statement) | Basis, truncated multiplication, volume and logarithmic height conventions. |
| [Finding](#finding) | [v77 upper bound](../../claims/Yin_C_G0917_v77.md#corner) | Unrestricted positive lengths, contraction, triangular factor and zero numerator. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive scalar factor at power one, including constant boundary data. |
| [Finding](#finding) | [v80 Gram matrices](../../claims/Yin_C_G0917_v80.md#vandermonde) | Adjoint orientation, lengths, empty set and normalization. |
| [Finding](#finding) | [v80 square determinant](../../claims/Yin_C_G0917_v80.md#determinant) | Alternation, degree, coefficient, rank and absolute square only. |
| [Finding](#finding) | [v22 Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) | Existence, uniqueness and integrality with either sign, applied to the first omitted occupied order. |
| [Finding](#finding) | [v81 lcm](../../claims/Yin_C_G0917_v81.md#discriminant) | Full-grid increment, integral factors, row bounds and convexity only. |
| [Finding](#finding) | [v81 absolute discriminant](../../claims/Yin_C_G0917_v81.md#absolute-discriminant) | Monic squarefree convention, derivative and cross products, including empty cases. |
| [Finding](#finding) | [v81 prefix](../../claims/Yin_C_G0917_v81.md#prefix) | Euler attribution, exponent convention and signed orders only. |
| [Finding](#finding) | [v82 block comparison](../../claims/Yin_C_G0917_v82.md#blocks) | Positive-index length range, extrapolation and exterior-power attribution only. |
| [Finding](#finding) | [v82 order comparison](../../claims/Yin_C_G0917_v82.md#orders) | Full-grid count and coefficient one in (6) only. |
| [Finding](#finding) | [v83 diagonal comparison](../../claims/Yin_C_G0917_v83.md#blocks) | Signed matrix identity and kernel dimension only, checked independently in v84. |
| [Finding](#finding) | [v83 multiplicity conditions](../../claims/Yin_C_G0917_v83.md#multiplicities) | Separate hypotheses of (9) and (10) for comparison only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure with probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary zeros for polynomial factors. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar factor and reciprocal conjugate pairing attribution. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Divisor partition and monic integrality only. |
