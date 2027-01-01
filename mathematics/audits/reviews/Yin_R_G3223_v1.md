---
author: Yin
---

# The exact denominator ideal at an integral critical point

## Finding

I find the proof of C1022 v10 complete for the stated intermediate result.
For every $L$ containing $\mathbb Q(y)$, the nonzero elements of $\mathfrak b_L(y)\mathfrak a_L(y)$ are exactly the possible values of $B(c)$ in (2).
The minimum in (4) equals $J(y)$ and is attained over some finite extension, even with both degrees at most three, $2[L:\mathbb Q]$ variables and an invertible Hessian.
Equations (1) through (4) and (8) hold independently of the global spectral inequality.
Equation (7) and the positive lower limit for the costs of traces require the first inequality of Ope26w, Theorem 1.1.
This finding gives no Task verdict.

I completed this review for Sheng Yin at 2027-01-01T08:09 UTC as a separate Codex agent in a fresh context with no role in developing the proof.
I checked the entire working [candidate](../../claims/Yin_C_G1022_v10.md#statement) with SHA-256 `5BC363CC6636FB470471A3D34E02C4A898E3C3080C20444BC849AF405759DD4C`.
The digest identifies this candidate alone.
I formed my initial findings from its text and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable input decisions, source evidence and the indicated passages of earlier input reviews.
I received no development dialogue or author defense and used no earlier verdict to establish a step of v10.

### The two local invariants

The local argument of C1022 v8, (7) and (8), works for every number field here.
Cofinal prime powers and the Chinese remainder theorem give the completion product on a finite free integral basis.
In $M=L_w$, lifting a simple residue generator gives the unramified subfield $M_0$ of residue degree $f_w$.
Its integer ring $R$ has a basis of powers by successive reduction and a unimodular trace pairing by residue separability.
The first $e_w$ powers of a uniformizer $\pi$ have distinct valuations modulo the value group of $M_0$, giving $\mathcal O_M=R[\pi]$ with Eisenstein relation $g$.
Interpolation extracts the coefficient of degree $e_w-1$ as the trace after division by $g'(\pi)$.
Reduction modulo $g$ gives integral traces for higher powers, so the reversed scaled basis pairs triangularly with diagonal one.
Testing also against all $R$-multiples identifies the absolute trace dual with the relative one.
Thus $\operatorname{ord}_w g'(\pi)=\delta_w$, with finite ramified support by the discriminant formula.

I checked JT26b, arXiv:2612.33963v1, §§3.1 and 3.2 and Lemma 4.2 on pages 7–9 against U001.
The unramified generator has unit derivative in its defining equation, so its differential vanishes.
The map $q(\pi)\mapsto q'(\pi)\bmod g'(\pi)$ is well defined by monic division and is a derivation sending $\pi$ to the class of one.
This verifies that $g'(\pi)d\pi=0$ gives all relations and that $a_w=(\delta_w-\operatorname{ord}_w q'(\pi))_+$, including $q'(\pi)=0$ and $e_w=1$.

I checked the unit assertion in the proof of Lemma 4.2 using the details in U001 and the slot zero conventions on pages 8 and 10 of Ope26w.
For residue size $Q$, a lift $\zeta$ of a generator of the residue units with $\zeta^{Q-1}=1$ generates $R$ over $\mathbb Z_p$.
Its compatible roots exist in the same group since $p$ is prime to $Q-1$, including the trivial group at $Q=2$.
The corresponding Teichmüller element in $A_{\rm inf}$ satisfies the same power equation.
The complementary factor to the minimal polynomial evaluates to a unit by the unit derivative of the product at $\zeta$.
The unit test thus gives a lift of $R$ to $A_{\rm inf}$ agreeing with the algebraic splitting modulo $\xi^2$ by uniqueness.

For these lifted coefficients $g(\langle\pi\rangle)=\xi U$ by evaluation.
Modulo $p$ the numerator becomes $\langle\pi\rangle^{e_w}$ and $\xi$ becomes $-\langle p\rangle$.
Both have tilt valuation $\log p$, so $U$ reduces to a unit and $\theta(U)$ is a unit.
The square-zero expansion gives $g'(\pi)\partial\pi=-\theta(U)$.
Changing the representative of $t=q(\pi)$ from $q(\langle\pi\rangle)$ to its bracket changes the evaluated first-order coefficient by an integral element.
Consequently $(-\nu(\partial t))_+=a_w\log p/e_w$.

A common embedding in $\mathbb C_p$ now gives the same normalized charge over any finite extension at a place above $w$.
The integral exponent scales by the relative ramification index, as does $\max(0,-\operatorname{ord}_w y)$ for the denominator ideal.
Factorization gives $\mathcal F=O+yO=\mathfrak b_L(y)^{-1}$.
Each prime step has index $p^{f_w}$, so the contribution to (1) is $f_w a_w\log p/n$.
The local degrees above a fixed place sum to the relative degree, justifying passage to a Galois field for $J_0$.
At $y=0$ the chart is always zero, $d0=0$, both ideals are $O$ and $J(0)=0$ without evaluating $J_0(0)$.

### Necessity and reconstruction over the prescribed field

Since $b\ne0$, the quotient rule identifies stationarity with $\nabla A(c)=y\nabla B(c)$ at the given value.
In the integral chart differentiating $u=A(c)=yb$ kills $b\,dy$ by this gradient identity.
In the other chart $u$ is nonzero and integral, $b=t_w u$ and $\nabla B(c)=t_w\nabla A(c)$.
Hence $u\,dt_w=0$, so $\operatorname{ord}_w b\ge a_w-\operatorname{ord}_w y$ there.
These inequalities give precisely the local requirements in (3).
The two gradients can be nonzero when $y\ne0$, as occurs with a nonconstant linear denominator in the construction.

Conversely, the relation for one reduces constants and the multiplication table reduces all higher monomials to integral linear forms.
Their evaluation is injective by basis independence.
The gradient of a polynomial in the relation ideal evaluates to an $O$-linear combination of the $v_j$, and every derivation of $O$ kills these relations on the generator values.
This proves the claimed differential presentation.
Separability kills every basis differential after extension to $L$, giving full column span over $L$.

The same reduction works over $\mathbb Z_p$.
For any idempotent $E$, the equation $(1-2E)dE=0$ implies $dE=0$ since $(1-2E)^2=1$, also above two.
Thus the presentation splits into the required local differential modules.
For (5), clearing a common denominator embeds the coefficient lattice into $O$ by a full rank integral matrix.
Its determinant stays nonzero in $\mathbb Q_p$, so the embedding remains injective over $\mathbb Z_p$ even at primes dividing that determinant.
The image with the denominator restored is the product of the local sums $\mathcal O_{L_w}+y\mathcal O_{L_w}$.
Right exactness of tensor product gives the corresponding cokernels, and full rank makes the global cokernel finite.

In the first chart the class is $du-y\,db=b\,dy$.
In the second, dividing the coefficient lattice and the relation submodule by $y$ sends the class to $t_w\,du-db=-u\,dt_w$.
In (3), $b$ belongs locally to the annihilator of $dy$ in the first case, and $u=yb$ belongs locally to the annihilator of $dt_w$ in the second.
Each primary part of a finite abelian group survives tensoring with its own $\mathbb Z_p$, so the global class vanishes.
The decomposition of each coefficient as $r_j-y s_j$ is exactly membership in $\mathcal F$.

At $\omega$ both $\ell_{r_j}R_j$ and $\ell_{s_j}R_j$ vanish.
Their gradients there are $r_jv_j$ and $s_jv_j$ respectively.
Their subtraction therefore preserves both values and cancels the gradient difference in (6).
For integral $y$ one can take $s_j=0$, giving the linear denominator $\ell_b$.
For $b=1$ in this case, replacing $\nabla\ell_1$ by zero before choosing the coefficients is valid since $d1=0$.
This permits the constant denominator even when the linear form for one has nonzero gradient.

The extra terms $Z_iR_{j_i}$ vanish with their first derivatives at $(\omega,0)$.
They have degree at most three, as do the earlier corrections.
Their mixed derivatives give the invertible block $V$.
A kernel vector $(x,z)$ must satisfy $V^{\mathsf T}x=0$ and then $Vz=0$.
The value and gradient of $A-yB$ vanish, so differentiating $(A-yB)/B$ twice leaves exactly the block matrix divided by $b$.
This works also for $y=0$ and degree-one fields.

### Equality and the polynomial case

The value ideal is $b\mathcal F\subseteq\mathfrak a_L(y)$.
Equality of the indices forces equality of the ideals, equivalently $(b)=\mathfrak b_L(y)\mathfrak a_L(y)$.
For $I=\mathfrak b_K(y)\mathfrak a_K(y)$ and $M=N_K(I)$, the box contains $(\lfloor M^{k/d}\rfloor+1)^d>M^k$ points even for $M=1$.
Two distinct points in the same residue class modulo $I^k$ give a nonzero difference $a_k\in I^k$ of absolute norm at most $M^k\prod_\sigma\sum_i|\sigma\eta_i|$ by multiplication over all embeddings.
The multiplication determinant gives this absolute norm as the principal index.
The ideals $(a_k)I^{-k}$ are integral with bounded index, and each index $m$ leaves only finitely many subgroups modulo $m\mathcal O_K$.
Repetition gives $I^h=(a_{k+h}/a_k)$ with the indicated direction of the quotient.
Adjoin $b$ with $b^h=a_{k+h}/a_k$.
Unique factorization cancels the equal powers of fractional ideals, giving $(b)=IO$ and $b\in O$.
Extension of both ideals and the construction over this very field prove attainment with the same restrictions.

For integral $y$ the value ideal is $(b)$, with the stated absolute norm.
Its minimum is zero in logarithmic units precisely when $\mathfrak a_K(y)=\mathcal O_K$.
Taking $b=B=1$ over $K$ gives the nondegenerate polynomial realization, and any polynomial realization over a finite extension forces $J(y)=0$ by necessity and field invariance.

### The bounds and their scope

I checked the first inequality on page 1 of Ope26w dated 14 December 2026.
For a nonrational input the summand $b_2(c,d)$ equals $-j_v$ when $d<0$.
For $0\le d\le c$ its subtraction is at most $(\sqrt2-1)^2d$, so it is nonnegative.
The sum is at least $-J$ by (1), and $2h_2\le2h+\log 2$ gives the strict inequality (7) under precisely that hypothesis.

For (8) take one field containing $z$ and $y=z+z^{-1}$.
Infinite order excludes $z^2=1$ and $z^2=-1$.
For a unit denominator the first-order expansion of $G=U/V$ is legitimate since $V(\langle t\rangle)$ is invertible.
The algebraic splitting respects the quotient, so $\partial G(t)-G'(t)\partial t$ is integral.
Thus the output charge is $(j_v(z)-\nu_v(G'(t)))_+$ in these charts.
At a unit $z$, the loss is exactly $\min(j_v(z),\nu_v(z^2-1))$ since $G'(z)=1-z^{-2}$.
For $|z|_v\ne1$, the integral coordinate $t$ has modulus below one, the trace has modulus above one and the derivative of $t/(1+t^2)$ is $(1-t^2)/(1+t^2)^2$, a unit even above two.
The loss there is zero.
This argument allows positive charge on the trace.

The weighted loss is at most $L_1(z^2)$ since $\log^+|z^2|_v-\log|z^2-1|_v$ vanishes off the units.
In C345 v730 the product of consecutive power differences has factors $(X^j-1)^{N-j}$ after removal of a monomial of modulus one on the circle.
The row norms $\sqrt N$ bound the determinant by $N^{N/2}$ there, and the maximum principle for the polynomial and its reversal gives the growth exponent $N(N^2-1)/6$.
At $z^2$ the product is nonzero.
The product formula and nonnegative finite cyclotomic deficits allow retention of just the first term with weight $N(N-1)/2$ before division.
This yields $\log N/(N-1)+(N+1)h(z^2)/3$, proving (8) since $h(z^2)=2h(z)$ even if the degree drops.

For fixed $N$ the upper limit of the loss along a sequence with $h(z)\to0$ is at most $\log N/(N-1)$, which tends to zero.
Nonzero nontorsion rational numbers have height at least $\log 2$.
Applying (7) to $z$ along the tail gives $\liminf J(z+z^{-1})\ge 0.8588-\log 2$ under the spectral hypothesis, with no rationality restriction on the trace.
The record application concerns nonzero nontorsion roots with primitive minimal polynomial $P_z$.
Here $[\mathbb Q(z):\mathbb Q]h(z)=m(P_z)$ includes the logarithm of the positive leading coefficient.
For any nonzero $f\in\mathbb Z[X]$ divisible by $P_z$ in $\mathbb Z[X]$, additivity and nonnegativity give $m(P_z)\le m(f)$.
Thus shrinking positive total measure forces $h(z)\to0$ for the indicated roots.
Neither the construction nor the conditional lower bound supplies a conflicting upper bound for these minima.

### Source coverage

I accept the stated local ring properties, ideal factorization, local degree and lifting facts and height conventions at the cited interfaces.
I checked the local identification and the deductions above without relying on the transitivity reference in JT26b, Lemma 3.2.
The foundational construction of the period ring and the global spectral comparison were outside this review.
I checked Sut21d, Corollary 3.13 on page 4, BGH21, §2 on page 4 and Smy08, (2) through (5) on pages 1–2 at the level of statements and normalizations.
I used the remaining foundational statements within the scope of the cited source inspections and did not recheck their original proofs.

One attribution remains open within the permitted citations.
The classical fact that a given ideal becomes principal in a finite extension is proved directly in the minimum argument.
Sut21d, Corollary 3.13 supplies unique factorization.
I found no matching source locator for principalization itself in the assigned passages.
A source citation for this classical result would complete its attribution.
The proof of attainment uses no unverified principalization theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v10 origin](../../claims/Yin_C_G1022_v10.md#origin) | I checked the correspondence with the earlier unit condition and the differential invariant. |
| [Finding](#finding) | [C1022 v10 statement](../../claims/Yin_C_G1022_v10.md#statement) | I checked both field quantifiers, (1) through (4), the degree and dimension restrictions and the polynomial criterion. |
| [Finding](#finding) | [Local ideals](../../claims/Yin_C_G1022_v10.md#local) | I checked both exponents, the zero case, extension and normalization. |
| [Finding](#finding) | [Necessary conditions](../../claims/Yin_C_G1022_v10.md#necessary) | I checked the gradient identities and the two local divisibility conditions. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G1022_v10.md#relations) | I checked the differential presentation, the tensor comparison and the global coefficient equation. |
| [Finding](#finding) | [Critical point](../../claims/Yin_C_G1022_v10.md#point) | I checked both values, the gradient difference, the denominator choices and the two Hessians. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G1022_v10.md#minimum) | I checked the index inequality, equality, principalization and the nondegenerate polynomial case. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G1022_v10.md#bounds) | I checked the hypothesis of (7), the unconditional estimate (8) and the limiting statements. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the context of this assignment. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the application with the full total measure convention and scope. |
| [Finding](#finding) | [S86 question](../../strategies/Yin_S_G0086.md#several-powers) | I identified the cited section as motivation only. |
| [Finding](#finding) | [C1022 v8 local calculation](../../claims/Yin_C_G1022_v8.md#local) | I checked (7) and (8) for the completion product, local basis and different. |
| [Finding](#finding) | [JT26b U001 local formula](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked the cyclic differential module and the normalized annihilator formula on page 7. |
| [Finding](#finding) | [JT26b U001 comparison](../literature/JT26b/Yin_U001.md#comparison) | I checked the coefficient lift, unit calculation and identification in Lemma 4.2 on page 9. |
| [Finding](#finding) | [JT26b U001 global sum](../literature/JT26b/Yin_U001.md#global) | I checked the charts, weights and field independence in §3.2 on page 8. |
| [Finding](#finding) | [Sut21d factorization](../literature/Sut21d/readme.md#edition) | I checked Corollary 3.13 for fractional ideals, containment and cancellation of equal powers. |
| [Finding](#finding) | [C1022 v9 hypothesis](../../claims/Yin_C_G1022_v9.md#statement) | I isolated the first inequality of Theorem 1.1 with the stated conventions. |
| [Finding](#finding) | [C1022 v9 charge](../../claims/Yin_C_G1022_v9.md#charge) | I checked the local and global definitions and the deduction of (3) for nonrational inputs. |
| [Finding](#finding) | [C1022 v9 chain rule](../../claims/Yin_C_G1022_v9.md#chain) | I checked (4) modulo integral terms for a quotient with unit denominator. |
| [Finding](#finding) | [C1022 v9 trace](../../claims/Yin_C_G1022_v9.md#lift) | I checked the two charts in (5) and the summation in (6) without importing a vanishing assumption into v10. |
| [Finding](#finding) | [C345 v730 estimate](../../claims/Yin_C_G0345_v730.md#statement) | I checked the first cyclotomic term of (1) at the nontorsion square. |
| [Finding](#finding) | [C345 v730 argument](../../claims/Yin_C_G0345_v730.md#auxiliary) | I checked the determinant bound, degree, product formula and first weight. |
| [Finding](#finding) | [BGH21 U001 height](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute values, local degrees and power height. |
| [Finding](#finding) | [Smy08 U001 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked primitive normalization, the leading coefficient and the rational height floor. |
| [Finding](#finding) | [Ope26w U001 period ring](../literature/Ope26w/Yin_U001.md#first-order-ring) | I checked evaluation, units, algebraic lifts and first-order division on pages 8 and 10. |
| [Finding](#finding) | [Ope26w U001 inequality](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I checked the nonrational case and the constant for the first inequality on page 1. |
| [Finding](#finding) | [Ope26w U001 limits](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked the stated limit on the inspection of the global comparison. |
| [Finding](#finding) | [C901 v618 local basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the trace pairing in (3) and the derivative congruence for a change of representative. |
| [Finding](#finding) | [The26b U001 degree sum](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the finite separable degree formula in Tag 09E8. |
| [Finding](#finding) | [ND26 U002 local inputs](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the use of simple-root lifting and the complete local degree formula. |
| [Finding](#finding) | [ND26 U002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the trace dual convention used in C901 v618. |
| [Finding](#finding) | [Con26g U001 discriminant](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the discriminant index and the different conventions in C1022 v8. |
| [Finding](#finding) | [Sut19 power basis](../literature/Sut19/readme.md#power-basis) | I checked the attribution of the monogenic different formula to Proposition 12.23. |
| [Finding](#finding) | [C1022 v8 decision](../../claims/Yin_C_G1022_v8.md#decision-critical-fibers-and-local-differents) | I checked the selection of the local basis argument. |
| [Finding](#finding) | [C1022 v9 decision](../../claims/Yin_C_G1022_v9.md#decision-conditional-critical-heights) | I checked the conditional scope of the height conclusions. |
| [Finding](#finding) | [C345 v730 decision](../../claims/Yin_C_G0345_v730.md#decision-simultaneous-cyclotomic-norms-reviewed) | I checked the selection of the consecutive powers estimate. |
| [Finding](#finding) | [C901 v618 decision](../../claims/Yin_C_G0901_v618.md#decision-reduced-powers-and-differents) | I checked the selection of the trace dual argument. |
| [Finding](#finding) | [R3218](Yin_R_G3218_v1.md#finding) | I compared the completion and trace pairing checks for v8 after forming my findings. |
| [Finding](#finding) | [R3219](Yin_R_G3219_v1.md#finding) | I compared the local basis and different calculation for v8. |
| [Finding](#finding) | [R3215](Yin_R_G3215_v1.md#finding) | I compared the first-order quotient rule and trace estimate for v9. |
| [Finding](#finding) | [R3216](Yin_R_G3216_v1.md#finding) | I compared the unit test and chart derivatives for v9. |
| [Finding](#finding) | [R562 v870](Yin_R_G0562_v870.md#finding) | I compared the consecutive powers argument for C345 v730. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I compared the local trace dual calculation for C901 v618. |
