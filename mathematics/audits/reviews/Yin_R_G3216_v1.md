---
author: Yin
---

# Critical values and individual trace lifts in C1022 v9

## Finding

I found no mathematical gap in the conditional implication (1), the individual factor bounds or the full lift bound (2) of [C1022 v9](../../claims/Yin_C_G1022_v9.md#statement).
The sole spectral hypothesis is the first inequality of OpenAI, *Absolute spectral height inequalities on the projective line*, 14 December 2026, [Theorem 1.1 on page 1](../../literature/pdf/Ope26w.pdf#page=1).
The implication leaves that hypothesis open and gives no Task verdict.

At 2027-01-01T07:44 UTC I completed the mathematical review for Sheng Yin as an isolated Codex reviewer with no role in developing the proof.
I checked the entire working candidate through its scope section with SHA-256 `AE959A9CE575248A1B1020947236BC483BD79488DFF8F755BDCE71DF94C008E0`.
I received the fixed input, the objective and the requested checks.
I formed my initial findings from the candidate, the cited mathematical arguments, the normalization definitions and the local spectral source with assessment histories withheld.
I then checked the relevant input decisions, the scope of the source audits and the selected findings on the uniform bound in v5.
I received no development dialogue or author defense.

### Scope of the spectral input

I compared the displayed first inequality and its definitions on page 1 with the candidate, including the positive part outside the difference of square roots.
In a finite Galois field containing the points, $\nu_v(p)=\log p$ and $n_v=[E_v:\mathbb Q_p]/[E:\mathbb Q]$ give the same finite terms in $h_2$ and $h$.
At infinity, counting each complex conjugate pair twice agrees with summing over embeddings.
The Euclidean norm of $(1,\sigma x)$ is at most $\sqrt{2}$ times its maximum norm, so $2h_2(x)\le 2h(x)+\log 2$.

Here $c_v=|\nu_v(x)|$ and $d_v=\min(c_v,\nu_v(\partial t_v(x)))$ use the integral coordinate prescribed on page 1.
For $d_v<0$ the penalty vanishes and $b_2(c_v,d_v)=d_v=-j_v(x)$.
For $0\le d_v\le c_v$ the penalty is at most $(\sqrt{2}-1)^2d_v$, including $d_v=0$, and $j_v(x)=0$.
Thus the finite sum is bounded below by $-J_0(x)$.
The stated finite support suffices since a positive charge requires $d_v<0$.
The strict upper bound in the hypothesis gives $2h(x)+J_0(x)>0.8588-\log 2>0.1656$ for each nonrational $x$.
This uses no restriction to totally real points.

### Evaluation and critical points

I checked slot zero on [page 8](../../literature/pdf/Ope26w.pdf#page=8) and the unit test and algebraic lift on [page 10](../../literature/pdf/Ope26w.pdf#page=10).
With $A=A_{\rm inf}$ and $\xi=p-\langle p\rangle$, the two relevant kernels are $\xi A$ for $A\to\mathcal O_{\mathbb C_p}$ and $(\xi)$ for $H=A[1/p]/(\xi^2)\to\mathbb C_p$.
Regularity before taking the quotient makes division of an element of the second kernel by $\xi$ unique modulo $\xi$.
The first kernel shows that changing an integral representative shifts the evaluated coefficient by an integral element.
Such a shift preserves a negative valuation and preserves integrality in the other case.
Only this charge invariance is needed for arbitrary integral representatives.

For a simple algebraic root, the derivative of its minimal polynomial evaluates to a nonzero element of $\mathbb C_p$ and hence is invertible in $H$.
The unique correction in the square-zero ideal gives the compatible algebraic lift on finite extensions, so rational functions over $\mathbb Q_p$ commute with this lift wherever defined.
For $a=\langle t\rangle$ and $\delta=\widetilde t-a$, a unit $V(t)$ makes $V(a)$ invertible already in $A$ by evaluation.
Modulo $\delta^2=0$ the inverse is $V(a)^{-1}-V'(a)V(a)^{-2}\delta$.
Multiplication by $U(a)+U'(a)\delta$ gives the coefficient $G'(a)$ of $\delta$ for $G=U/V$.
Since $G(a)$ is integral and evaluates to $G(t)$, the difference between $\partial(G(t))$ and $G'(t)\partial t$ is integral, as required in (4).

The integral source pair $(t,1)$ or $(1,t)$ reduces to a projective point even at an extension place.
The two form values are integral and at least one is a unit.
For $|y|_v\le1$ the denominator must be a unit, and for $|y|_v>1$ the numerator must be a unit and serves as denominator for $1/y$.
The chosen coordinates are local parameters after subtracting their values, including the reciprocal source parameter at infinity.
Local degree greater than one kills the linear term in characteristic zero.
Thus (4) makes $\partial t_v(y)$ integral for every nonzero finite critical value, including rational values and those with denominators.
For nonrational $y$ this gives $h(y)>0.0828$.
The value zero belongs to the rational case and its lifts satisfy $z^4=1$.

### Pullback and numerical bounds

A nontorsion lift has $y\ne0$ and $z^2\ne1$.
At $|z|_v=1$ the trace is integral and (4) makes $(1-z^{-2})\partial z$ integral.
The derivative has valuation $\nu_v(z^2-1)\ge0$, so the bound for $j_v(z)$ accounts for proximity to both branch points even above 2.
At $|z|_v\ne1$ the integral coordinate $t$ has modulus below one and the trace has modulus above one.
The reciprocal trace $t/(1+t^2)$ has unit denominator and derivative since both $1+t^2$ and $1-t^2$ are units.
Here $j_v(z)=0$ and $|z^2-1|_v=\max(1,|z^2|_v)$.
This establishes (5) with no integrality hypothesis on $z$.

In C345 v730 take $w=z^2$, which still has infinite order even if its degree drops.
The finite sum on the right of (5) is precisely $L_1(w)$ because $\Phi_1(X)=X-1$.
I checked the auxiliary product $\prod_{j=1}^{N-1}(X^j-1)^{N-j}$ at $w$.
It is nonzero there, has degree $N(N^2-1)/6$ and contains $\Phi_1$ with exponent $N(N-1)/2$.
The Vandermonde determinant on the circle has column norms $\sqrt N$, giving the bound $N^{N/2}$ which extends inside by the maximum principle and outside by reversal with the degree factor.
The product formula adds the finite height contributions, and all other cyclotomic costs are nonnegative by monicity and integral coefficients.
Dividing by the exponent of $\Phi_1$ gives $J_0(z)\le\log N/(N-1)+(N+1)h(w)/3$.
The local formula gives $h(w)=2h(z)$ in the same field, even for rational $w$.

The exponential partial sums through degrees seven at $0.6932$ and ten at $3.74$ exceed $2.0001$ and $42.026$ respectively by rational arithmetic.
For nonrational $z$, combining (3) and (6) at $N=42$ gives the coefficient $2+86/3=92/3$ and the strict margin $0.1656-3.74/41-(92/3)0.0024=4/5125>0$.
This proves $h(z)>0.0024$ even when $y$ is rational.
The primitive minimal polynomial retains the finite contribution $\log a$ in $d h(z)$, so $d\ge2$ gives $m(P_z)>0.0048$.
For rational $z=r/s$ in lowest terms with $s>0$, nontorsion excludes $0$ and $\pm1$, giving $m(P_z)=h(z)=\log\max(|r|,s)\ge\log2$.

### Primitive outputs and scope

For the monic pair the determinant of multiplication by $B$ modulo $A$ is $\prod_{A(\alpha)=0}B(\alpha)$, with multiplicities by triangularization.
Its absolute value one gives an inverse over $\mathbb Z$ by the adjugate, which survives reduction at every prime.
At infinity the homogenized numerator is one.
I read the inclusion of monic polynomials under the standing nonconstancy hypothesis.
It follows by taking $B=1$, with the linear case giving the empty lift.

In v1 the normalized derivative has exactly the finite critical points as roots.
In v3 dividing by $G=\gcd(B,B')$ leaves $W(r)=-m_r A(r)S'(r)\ne0$ at a pole $r$ of multiplicity $m_r$, where $S=B/G$.
Off the poles $f'=GW/B^2$, and infinity is a pole.
The resultant products therefore count only finite critical values and preserve their multiplicities after taking primitive parts.
For either primitive value polynomial $D$ of degree $q$, the lift $z^qD(z+z^{-1})$ has constant and leading coefficients equal to the leading coefficient of $D$.
It stays primitive since the highest surviving term of $D$ modulo each prime gives a unique highest power in the reduced lift.
Thus there is no zero root or nonunit content.
Each irreducible factor is up to sign the primitive minimal polynomial of a root.
A torsion root gives a cyclotomic factor of measure zero, and every other root gives the strict factor bound above.
Additivity with multiplicities and leading coefficients proves the positive full measure assertion.

For (2) I used the proved full lift estimate of v5 for exactly the same pair with $\deg B\ge1$ outside $L=1$ and $A=B^2+1$ holding together.
I checked the division into $L>1$, ratio one and larger integral ratios, including $\log(4/3)/5\le1/15<1/8$.
I relied on the selected independent coverage in R3183 and R3188 for the underlying area estimates.
The v5 body through its final sentence with one terminal newline matches the hash in both findings.

In the simultaneous exception $W/b=(B^2-1)U$ with $U=B'/(bG)$.
The fibers $B=\pm1$ lift to torsion, and the roots of $U$ contribute reciprocal pairs with multiplicities even when the fibers overlap those roots.
The monic integral $Q$ of v5 has $|Q(0)|=1$, so the logarithms of the root moduli sum to zero and the sum of their absolute values is $2m(Q)=m(P)$.
The empty product gives zero measure.
Every root of $Q$ is a critical value of the nonconstant polynomial $B$ since $U$ divides $B'$.
A rational root of this unit polynomial is $\pm1$.
Positive $m(Q)$ forces a nonrational root of modulus greater than one, whose minimal polynomial divides $Q$ and contributes more than $2(0.0828)=0.1656$.
Hence $m(P)>0.3312$ in this positive case.

For a positive measure strictly beating every smaller degree, deleting a zero root or a cyclotomic factor would preserve the measure at a smaller degree.
Thus such records tending to zero eventually have only nontorsion roots, and each factor costs at most the total measure.
The uniform factor bound excludes the stated critical traces even for varying maps.
The examples give $z^2+z+1$ and $z^2-3z+1$, respectively, with torsion roots in the first case and real reciprocal roots off the circle in the second.
The argument supplies no representation of general small points.

### Source limits

The cited definitions, the first inequality and the ring conventions agree at the passages used.
I used the local source units for the classical height, root product and resultant conventions.
The JT26b comparison explains the motivation and supplies no premise.
I checked the local use of the ring facts and the stated spectral hypothesis.
The global spectral comparison, the foundational construction of the period ring and proofs of the classical source theorems are outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v9 context](../../claims/Yin_C_G1022_v9.md#origin) | I distinguished the local motivation from the single spectral premise. |
| [Finding](#finding) | [C1022 v9 statement](../../claims/Yin_C_G1022_v9.md#statement) | I checked both alternatives, the hypotheses on the map, the strict bounds and the full output inequality. |
| [Finding](#finding) | [C1022 v9 charge](../../claims/Yin_C_G1022_v9.md#charge) | I checked the derivative, both signs of the truncated valuation, the height comparison and (3). |
| [Finding](#finding) | [C1022 v9 critical points](../../claims/Yin_C_G1022_v9.md#chain) | I checked the quotient expansion, the unit denominator in each chart and vanishing at a critical point. |
| [Finding](#finding) | [C1022 v9 trace lifts](../../claims/Yin_C_G1022_v9.md#lift) | I checked both local cases, the power estimate, the numerical margin and the rational case. |
| [Finding](#finding) | [C1022 v9 outputs](../../claims/Yin_C_G1022_v9.md#outputs) | I checked good reduction, primitive elimination, individual factors and the exceptional unit polynomial. |
| [Finding](#finding) | [C1022 v9 scope](../../claims/Yin_C_G1022_v9.md#scope) | I checked the degree record implication and both examples. |
| [Finding](#finding) | [C345 v730 inequality (1)](../../claims/Yin_C_G0345_v730.md#statement) | I checked the local weights and the term of order one for the square of the lift. |
| [Finding](#finding) | [C345 v730 proof](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the determinant bound, degree, product formula and coefficient of the first cyclotomic cost. |
| [Finding](#finding) | [C1022 v1 polynomial lift](../../claims/Yin_C_G1022_v1.md#statement) | I checked the primitive value polynomial and the convention for degree one. |
| [Finding](#finding) | [C1022 v1 elimination](../../claims/Yin_C_G1022_v1.md#content) | I checked the normalized derivative and the product over critical points. |
| [Finding](#finding) | [C1022 v3 rational lift](../../claims/Yin_C_G1022_v3.md#statement) | I checked the degree range, unit resultant and full polynomial with multiplicities. |
| [Finding](#finding) | [C1022 v3 elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked invertibility modulo the numerator, removal of poles and the quadratic factors. |
| [Finding](#finding) | [C1022 v5 inequality (1)](../../claims/Yin_C_G1022_v5.md#statement) | I matched the full measure, the uniform constant and the simultaneous exception. |
| [Finding](#finding) | [C1022 v5 degree ratios](../../claims/Yin_C_G1022_v5.md#bound) | I checked the case split and constants in the supplied bound. |
| [Finding](#finding) | [C1022 v5 factorization](../../claims/Yin_C_G1022_v5.md#exception) | I checked the unit constant term, shared roots, empty product and doubling of the measure. |
| [Finding](#finding) | [C1022 v5 decision](../../claims/Yin_C_G1022_v5.md#decision-all-nonexceptional-pole-ratios) | I checked the selection of the uniform estimate and its two reviews. |
| [Finding](#finding) | [R3183 v1](Yin_R_G3183_v1.md#finding) | I checked the coverage of the v5 bound and the exceptional reduction. |
| [Finding](#finding) | [R3188 v1](Yin_R_G3188_v1.md#finding) | I checked the matching v5 revision and the cases covered by the area estimates. |
| [Finding](#finding) | [Ope26w U001 inequality](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I compared the nonrational specialization at two layers with the first inequality on page 1. |
| [Finding](#finding) | [Ope26w U001 ring](../literature/Ope26w/Yin_U001.md#first-order-ring) | I checked the evaluation ideals, unit criterion, algebraic splitting and integral ambiguity. |
| [Finding](#finding) | [Ope26w U001 limits](../literature/Ope26w/Yin_U001.md#audit-scope) | I verified that the recorded deduction retains its global premises. |
| [Finding](#finding) | [Ope26w page 1](../../literature/pdf/Ope26w.pdf#page=1) | I checked Theorem 1.1 and the definitions of the weights, coordinates and spectral derivative. |
| [Finding](#finding) | [Ope26w page 8](../../literature/pdf/Ope26w.pdf#page=8) | I checked the multiplicative representatives and evaluation at slot zero. |
| [Finding](#finding) | [Ope26w page 10](../../literature/pdf/Ope26w.pdf#page=10) | I checked the unit test and the uniqueness of the algebraic lift and first coefficient. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute height over an enlarged field with finite denominators. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, additivity and the characterization of factors of zero logarithmic measure. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant root product for a monic first argument with repeated roots. |
| [Finding](#finding) | [JT26b context](../literature/JT26b/readme.md#critical) | I identified the motivation for the local calculation and excluded reliance on its comparison and optimization. |
